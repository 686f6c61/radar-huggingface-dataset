# nomikos-project/armenian-htr-calamari

## Resumen

`armenian-htr-calamari` es un modelo de reconocimiento de texto manuscrito (HTR, por sus siglas en ingles) especializado en lineas de manuscritos en armenio. Lo publica el proyecto nomikos-project dentro de su ecosistema BibOCR, una linea de trabajo centrada en la transcripcion de documentos historicos y manuscritos con herramientas de OCR/HTR. El modelo resuelve la conversion de recortes de linea ya segmentados (imagenes) a texto transcrito en alfabeto armenio, un dominio con muy pocos recursos publicos en comparacion con el latin o el cirilico.

La version actual es la v2, que sustituye el encoder convolucional original por un encoder ResNet "slim" con BatchNorm y anade normalizacion por centro de tinta (center normalization) como paso obligatorio de inferencia. El modelo tiene 2,68 millones de parametros, una altura de linea fija de 48 pixeles, un vocabulario CTC de 96 simbolos y se distribuye en PyTorch (`best.pt`) y ONNX (`best.onnx`, opset 17 con ancho dinamico). Es relevante porque ofrece un checkpoint ligero, entrenado especificamente para armenio, que puede ejecutarse en CPU y en GPUs de gama baja, algo poco frecuente en modelos HTR de calidad para escrituras minoritarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BibOCR: encoder ResNet slim (conv stem 3x3 + 3 bloques basicos, anchos 40/60/80, adaptador 1x1 a 60) + 2 LSTM bidireccionales de 200 unidades, dropout 0,3, decodificacion CTC |
| Parametros totales | 2,68 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por linea; altura de linea fija de 48 px, ancho dinamico en ONNX) |
| Tipos de cuantizacion | no disponible (se distribuye en float32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | armenio (`hy`) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`, formato `bibocr-pytorch-v1`, compatible como sucesor de `calamari-pytorch-v1`) y ONNX (`best.onnx`, opset 17) |

## Arquitectura y entrenamiento

El modelo sigue un esquema clasico de HTR linea a linea: un encoder convolucional que extrae una secuencia de caracteristicas a lo largo del eje horizontal y dos capas LSTM bidireccionales de 200 unidades que modelan el contexto temporal, con una cabeza CTC de 96 clases (el alfabeto armenio mas tokens especiales). El encoder de la v2 reemplaza los dos bloques convolucionales simples de la v1 por bloques basicos de ResNet con BatchNorm, en la variante de anchos reducidos ("slim"). La entrada debe estar normalizada por centro de tinta (dewarping por columna basado en el centro de la tinta); sin este paso, segun la model card, el CER empeora en decenas de puntos.

El entrenamiento es en dos fases: preentrenamiento sobre un corpus de preentrenamiento en armenio y posterior fine-tuning sobre el split de fine-tuning, con tamano de lote 16, semilla 1, EMA de 0,99, early stopping por CER de validacion y aumentacion de datos (5 copias por linea: 2 faciles, 2 moderadas y 1 dificil). La v2 se entreno sobre los splits reconstruidos en noviembre de 2026. No se documenta en la informacion disponible el numero total de tokens ni la composicion completa del dataset, ni si se uso RLHF o DPO (no aplica en un modelo CTC de vision).

## Capacidades

- Transcripcion de texto manuscrito en armenio a partir de recortes de linea ya segmentados.
- Decodificacion CTC con vocabulario de 96 simbolos.
- Procesamiento de imagenes de linea con altura fija de 48 px y ancho variable (dinamico en la exportacion ONNX).
- Inferencia en CPU y GPU gracias a su tamano reducido (2,68 M de parametros).
- Exportacion a ONNX (opset 17) con entradas `image` (1, time, 48, 1) float32 e `image_lengths`.
- Integracion con el pipeline de entrenamiento y evaluacion del repositorio `kkkamur07/nomikos` (rama `training-pipeline`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales mas alla de imagen a texto.
- No realiza segmentacion de pagina ni deteccion de lineas: solo transcribe lineas ya recortadas.

## Casos de uso

- Digitalizacion de manuscritos armenios historicos: el modelo transcribe lineas previamente segmentadas por un detector de lineas, permitiendo construir corpus de texto a partir de fondos bibliotecarios con escritura manuscrita.
- HTR con experto en el bucle (expert-in-the-loop): en proyectos de transcripcion asistida, el modelo genera una primera hipotesis que un paleografo revisa y corrige, reduciendo el coste frente a la transcripcion manual completa.
- Procesamiento de archivos eclesiasticos y notariales en armenio: al ser un modelo ligero (2,68 M de parametros) puede ejecutarse en CPU sobre lotes grandes de imagenes sin infraestructura GPU dedicada.
- Integracion en pipelines BibOCR: el checkpoint se carga directamente con `weights_source: hf://nomikos-project/armenian-htr-calamari@v2` y se evalua con `python -m src.evaluate.bibocr`, lo que facilita su uso dentro del flujo de trabajo del proyecto.
- Despliegue en entornos con recursos limitados: la exportacion ONNX con ancho dinamico permite servir el modelo en servidores sin GPU o en dispositivos embebidos para digitalizacion en campo.
- Investigacion en HTR de lenguas minoritarias: sirve como punto de partida o baseline para fine-tuning en variantes de escritura armenia o para comparar arquitecturas ligeras (ResNet + BiLSTM + CTC) en alfabetos de bajos recursos.
- Generacion de datos de entrenamiento para modelos mayores: las transcripciones del modelo, revisadas por expertos, pueden alimentar corpus para entrenar o ajustar modelos de lenguaje en armenio.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | v2 (test) | v1 (test, legado) |
|---|---|---|
| CER | 0,0654 | 0,072 |
| WER | 0,3707 | 0,34 |
| Exact match | 0,3918 | 0,458 |

La evaluacion de la v2 se realizo sobre el split de test reservado de 97 lineas con `python -m src.evaluate.bibocr`. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 dado el tamano de 2,68 M de parametros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) acelera el procesamiento por lotes.
- Cabe en consumer GPU: si, en practicamente cualquier modelo, e incluso en CPU.
- Opciones de despliegue: PyTorch (`best.pt`), ONNX Runtime (`best.onnx`, opset 17) y el pipeline de evaluacion del repositorio `kkkamur07/nomikos`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos HTR para armenio en la informacion proporcionada. Como referencia interna del propio proyecto, la v2 mejora el CER de la v1 (0,0654 frente a 0,072) a costa de un WER y exact match ligeramente peores (0,3707 frente a 0,34; 0,3918 frente a 0,458), segun los datos declarados por el autor.

| Modelo | Parametros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| armenian-htr-calamari v2 | 2,68 M | no aplica (linea de 48 px) | 0,0654 | no disponible | Hugging Face (rama `v2`) |
| armenian-htr-calamari v1 | no disponible | no aplica | 0,072 | no disponible | Hugging Face (rama `main`) |
| Otros modelos HTR para armenio | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo transcribe lineas ya segmentadas; no realiza deteccion de lineas ni analisis de layout de pagina. No debe usarse con folios sin segmentar.
- Entrenado exclusivamente para escritura armenia; no soporta otros alfabetos ni scripts.
- La normalizacion por centro de tinta es obligatoria en inferencia: sin ella, el CER empeora en decenas de puntos segun la model card.
- El WER (0,3707) y el exact match (0,3918) indican que, aunque el CER es bajo, la transcripcion completa de una linea rara vez es perfecta; se recomienda revision humana en usos criticos.
- La evaluacion se realizo sobre un conjunto de test pequeno (97 lineas), por lo que las metricas pueden tener alta varianza.
- La licencia no esta disponible en la informacion proporcionada; antes de un uso comercial es necesario verificar los terminos en el repositorio del autor.
- Riesgo de sesgo hacia el estilo de escritura y la calidad de imagen del corpus de entrenamiento; el rendimiento puede degradarse en manuscritos con tipografias, tintas o condiciones de escaneo muy distintas.
- La rama `main` contiene todavia el checkpoint v1 por compatibilidad; para usar la v2 hay que cargar explicitamente con `revision="v2"`.
- Riesgo de alucinacion en el sentido de sustituciones o inserciones de caracteres propios de la decodificacion CTC, especialmente en lineas con ruido o tinta degradada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nomikos-project/armenian-htr-calamari
- Rama v2 del repositorio: https://huggingface.co/nomikos-project/armenian-htr-calamari/tree/v2
- Perfil del autor: https://huggingface.co/nomikos-project
- Repositorio de entrenamiento (rama `training-pipeline`): https://github.com/kkkamur07/nomikos
- Registro de entrenamiento en W&B: https://forge.coreweave.com/personal-space-astha/krrishu-mari/runs/b4sdeg1x
