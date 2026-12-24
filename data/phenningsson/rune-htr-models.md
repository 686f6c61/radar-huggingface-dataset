# phenningsson/rune-htr-models

## Resumen

Rune-HTR models es un conjunto de modelos ONNX publicados por phenningsson que implementa un pipeline completo de reconocimiento de texto manuscrito (HTR) para manuscritos runicos medievales. El repositorio no contiene modelos entrenados desde cero por el autor, sino exportaciones: dos segmentadores YOLO26 derivados de modelos de Riksarkivet (regiones y lineas) y un reconocedor Kraken VGSL LSTM denominado `round2p_seed7`. El conjunto permite segmentar regiones de escritura, aislar lineas individuales y transcribir glifos runicos, todo ejecutable integramente en el navegador del visitante mediante `onnxruntime-web`.

El modelo es relevante por su nicho y su orientacion a despliegue ligero: el repositorio ocupa unos 0.1 GB y esta pensado para el Hugging Face Space Rune-HTR, de modo que cualquier investigador puede reutilizar el pipeline de segmentacion y transcripcion en entorno web o local con las especificaciones de entrada/salida documentadas. La transcripcion sigue la convencion diplomatica de Menota (dos signos de puntuacion, `:` para divisores de palabra y `.` para puntos) y el reconocedor se entreno sobre ediciones de AM 28 8vo (Codex Runicus) y SKB A 120.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: dos segmentadores YOLO26 (deteccion e instancia) mas reconocedor Kraken VGSL LSTM con CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen; reconocedor procesa lineas de altura fija 120 px) |
| Tipos de cuantizacion | ONNX sin cuantizar documentada; no se detallan variantes de cuantizacion |
| Idiomas soportados | Escritura runica medieval; idiomas naturales no disponibles |
| Licencia | AGPL-3.0 (segmentadores y exportaciones derivadas); reconocedor entrenado sobre datos CC BY-SA 4.0 |
| Formato de pesos | ONNX (`.onnx`) mas `codec.json` con el codec de 27 simbolos |

## Arquitectura y entrenamiento

El pipeline consta de tres modelos encadenados. Primero, `regions.onnx` (exportacion ONNX de `Riksarkivet/yolo26s-handwritten-regions-2`) segmenta regiones de texto con entrada `[1,3,1024,1024]` y salida end-to-end sin NMS (`output0` `[1,300,38]` con xyxy, confianza, clase y 32 coeficientes de mascara, mas `output1` `[1,32,256,256]` proto). Segundo, `lines.onnx` (exportacion de `Riksarkivet/yolo26s-handwritten-lines-within-regions-2`) segmenta lineas dentro de esas regiones con las mismas especificaciones de entrada/salida. Tercero, `recognizer.onnx` es un Kraken VGSL LSTM entrenado desde cero con el pipeline del corpus runehtr: lineas segmentadas por los dos YOLO26, recortadas con aplanamiento de pergamino y estiramiento de contraste, y alineadas a las transcripciones diplomaticas de Menota.

El reconocedor recibe imagenes en escala de grises de forma `[1,1,120,W]`, con relleno blanco de 16 px, intensidades divididas por 255 e invertidas (tinta = 1). Devuelve `probs` de forma `[N,28,1,W]`, softmax sobre CTC blank (indice 0) mas 27 runas, y se decodifica de forma voraz. No se documentan etapas de RLHF, DPO ni ajuste por preferencias, al tratarse de modelos de vision.

## Capacidades

- Segmentacion de regiones de escritura manuscrita con deteccion end-to-end sin NMS.
- Segmentacion de lineas dentro de regiones detectadas.
- Reconocimiento de caracteres runicos (27 simbolos mas CTC blank) sobre lineas individuales.
- Salida con convencion diplomatica Menota: `:` para divisores de palabra y `.` para puntos.
- Ejecucion integramente en navegador con `onnxruntime-web`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues de lenguaje natural ni modo de razonamiento.

## Casos de uso

- Transcripcion de manuscritos runicos medievales: encadenar `regions.onnx`, `lines.onnx` y `recognizer.onnx` para obtener texto diplomatico de paginas digitalizadas, aprovechando la convencion Menota de la salida.
- Investigacion en humanidades digitales: procesar corpus de codices como AM 28 8vo o SKB A 120 de forma reproducible con modelos ligeros y sin infraestructura GPU dedicada.
- Demo interactiva en navegador: integrar los tres ONNX en un Hugging Face Space o web propia con `onnxruntime-web`, sin enviar imagenes a servidores externos.
- Preservacion y catalogacion de archivos: segmentar regiones y lineas para indexar automaticamente paginas de fondos historicos antes de una revision humana.
- Alineacion con ediciones existentes: usar la salida con `:` y `.` para comparar transcripciones generadas frente a ediciones diplomaticas de Menota.
- Pipeline de investigacion reproducible: reutilizar las especificaciones de entrada/salida documentadas para construir scripts de evaluacion con conjuntos de test verificados manualmente.
- Deteccion previa de paginas con escritura runica: usar `regions.onnx` como filtro para localizar areas de texto en lotes de imagenes de archivo.

## Benchmarks y rendimiento

Resultados de error de caracter (CER) sobre conjuntos de test verificados manualmente:

| Conjunto de test | Lineas | CER |
|---|---|---|
| AM 28 8vo | 252 | 1.56% |
| SKB A 120 (no visto en entrenamiento) | 120 | 10.99% |
| Ambos | 372 | 4.43% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.1 GB en total, lo que sugiere un consumo bajo de memoria, pero no se documentan cifras exactas.
- GPU recomendadas: no disponibles; el diseno con `onnxruntime-web` apunta a ejecucion en CPU del navegador.
- Cabe en GPU consumer: previsiblemente si por el tamano del repositorio, aunque no se confirma con datos de memoria.
- Opciones de despliegue: `onnxruntime-web` en navegador, `onnxruntime` en local, y cualquier runtime compatible con ONNX para los tres grafos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rune-HTR models (este) | Pipeline HTR runico ONNX | Imagen 1024x1024 (segmentacion); lineas de altura 120 px | CER 4.43% en test combinado | AGPL-3.0 | Hugging Face |
| Riksarkivet/yolo26s-handwritten-regions-2 | Segmentador de regiones | Imagen 1024x1024 | no disponible en la informacion | AGPL-3.0 | Hugging Face |
| Riksarkivet/yolo26s-handwritten-lines-within-regions-2 | Segmentador de lineas | Imagen 1024x1024 | no disponible en la informacion | AGPL-3.0 | Hugging Face |
| Kraken VGSL LSTM generico | Reconocedor HTR | Lineas en escala de grises | no disponible en la informacion | Apache-2.0 (framework) | Repositorio Kraken |

Los dos modelos de Riksarkivet son la base de los segmentadores de este repositorio, por lo que la comparativa se limita a mostrar la relacion de dependencia. No se dispone de datos de otros modelos HTR para runas con los que comparar cifras.

## Limitaciones y advertencias

- El CER sube del 1.56% en AM 28 8vo al 10.99% en SKB A 120, conjunto no visto en entrenamiento: la generalizacion a manuscritos fuera del corpus de entrenamiento es limitada.
- El codec cubre solo 27 simbolos runicos; no reconoce otros alfabetos ni texto en idiomas naturales.
- La licencia AGPL-3.0 de los segmentadores y sus exportaciones impone obligaciones de copyleft en servicios en red; revisar antes de uso comercial.
- El reconocedor se entreno con datos CC BY-SA 4.0 (Menota), lo que introduce obligaciones de atribucion y comparticion.
- Los modelos son exportaciones, no modelos reentrenados por el autor: las limitaciones de los modelos originales de Riksarkivet se heredan.
- No hay metricas de deteccion (mAP, precision/recall) para los segmentadores en la informacion disponible.
- Riesgo de alucinacion en sentido estricto no aplica, pero si errores de transcripcion y falsos positivos en la segmentacion.
- No se documentan sesgos conocidos, aunque el rendimiento desigual entre conjuntos sugiere sensibilidad al estilo manuscrito.

## Enlaces

- Hugging Face: https://huggingface.co/phenningsson/rune-htr-models
- Modelo base de segmentacion de regiones: https://huggingface.co/Riksarkivet/yolo26s-handwritten-regions-2
- Modelo base de segmentacion de lineas: https://huggingface.co/Riksarkivet/yolo26s-handwritten-lines-within-regions-2
- Hugging Face Space Rune-HTR: no disponible en la informacion (el README lo menciona sin enlace)
- Framework Kraken: no disponible en la informacion
- Menota: no disponible en la informacion
- manuscripta.se: no disponible en la informacion
