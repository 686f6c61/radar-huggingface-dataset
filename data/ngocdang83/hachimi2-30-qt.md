# ngocdang83/Hachimi2-30-QT

## Resumen

Hachimi2-30-QT es un modelo de traduccion automatica chino-vietnamita desarrollado por ngocdang83, especializado en ficcion web del genero xianxia y wuxia con el estilo de traduccion conocido como QT o *truyen convert*. Convierte texto en chino simplificado (y acepta chino tradicional, que normaliza al simplificado) a vietnamita manteniendo el registro de pronombres caracteristico de este tipo de narrativa (*ta*, *nguoi*, *han*, *nang*). Cuenta con 31,26 millones de parametros y un vocabulario de 11.696 entradas SentencePiece.

El modelo deriva de la arquitectura Marian, pero incorpora modificaciones propias: codificacion posicional rotatoria (RoPE) y capas feed-forward SwiGLU. No puede cargarse con la clase estandar `MarianMTModel` de `transformers`, sino que requiere el constructor `load_torch` del repositorio. Se distribuye en tres formatos de pesos (INT8 para CPU, FP16 para GPU NVIDIA y FP32 para PyTorch), con un repositorio de 0,3 GB.

La relevancia de esta version reside en su eficiencia: frente a HachimiMT-60-QT v2.0 reduce el numero de parametros un 45% (de 56,96 M a 31,26 M), ejecuta 1,37 veces mas rapido en CPU y mejora ligeramente en BLEU normalizado y en errores graves evaluados mediante juicio automatico ciego. Incluye ademas una demo WebGPU ejecutable en navegador con unos 63 MB de pesos descargados en la primera visita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq tipo Marian con RoPE y SwiGLU |
| Parametros totales | 31,26 millones (31.274.032 segun metadatos del Hub) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 511 tokens SentencePiece por linea de entrada; hasta 256 tokens de salida por linea (beam 4) |
| Tipos de cuantizacion | INT8 (CPU, 31,7 MB), FP16 (GPU, 62,5 MB), FP32 (PyTorch, 125,1 MB) |
| Idiomas soportados | chino (zh, simplificado y tradicional normalizado) a vietnamita (vi) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, CTranslate2, ONNX |
| Vocabulario | 11.696 entradas SentencePiece |
| Version | v1.0 |
| Fecha de publicacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo es un traductor seq2seq basado en Marian, la arquitectura encoder-decoder de transformer que usa Hugging Face para sus modelos de traduccion clasicos. La diferencia clave frente a MarianMT estandar es la integracion de embeddings posicionales RoPE (rotary position embedding) y de capas SwiGLU en lugar de la activacion GeLU convencional. Los pesos estan particionados en tres formatos y los distintos backends de inferencia (CTranslate2, ONNX Runtime y PyTorch) usan cache KV y el mismo vocabulario de 11.696 piezas.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del corpus ni si se aplico RLHF o DPO. El modelo se ha disenado especificamente para la traduccion independiente de lineas, preservando lineas en blanco y normalizando chino tradicional a simplificado antes de traducir. Las lineas se procesan de forma independiente, con un maximo de 511 tokens SentencePiece por linea antes del token final; las entradas mas largas deben dividirse en fronteras de frase o lanzan una `ValueError`.

## Capacidades

- Traduccion chino-vietnamita registro QT/truyen convert con pronombres tipicos (*ta*, *nguoi*, *han*, *nang*).
- Normalizacion automatica de chino tradicional a simplificado antes de traducir.
- Procesamiento por lotes: el metodo `translate` acepta una cadena o una lista de cadenas y devuelve el mismo tipo.
- Preservacion de saltos de parrafo y lineas en blanco.
- Decodificacion con busqueda por haz (beam size 4 por defecto, maximo 256 tokens de salida por linea).
- Inferencia en CPU con INT8, en GPU NVIDIA con FP16 (requiere CUDA 12 cuBLAS) y via ONNX Runtime.
- Ejecucion en navegador mediante WebGPU en la demo moxhi.vietphrase.app.
- Carga en PyTorch mediante `load_torch` y el modulo `marian_arch_ext.py`.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo pensamiento.

## Casos de uso

- Traduccion masiva de novelas de cultivo (xianxia/wuxia): el modelo esta afinado para el registro QT y puede procesar capitulos linea a linea con CTranslate2 en CPU, manteniendo los pronombres arcaicos y las convenciones del genero.
- Localizacion editorial de ficcion web china: la preservacion de lineas en blanco y la division por linea permiten integrar el traductor en un pipeline que respeta la maquetacion del original.
- Demo web en navegador: los pesos INT8/ONNX de ~63 MB permiten ofrecer traduccion en cliente via WebGPU sin enviar texto a servidores, util para lectores que quieren traducir a medida.
- Servicio de traduccion de bajo coste en infraestructura modesta: al ejecutarse en CPU a 72,50 frases/s (INT8, 8 hilos, beam 4, lotes de 32), puede servir a varios usuarios concurrentes sin GPU.
- Preprocesado y mineria de datos en vietnamita: traduccion de corpus chinos de dominio narrativo para alimentar sistemas de indexacion, resumen o analisis de tramas.
- Sistema de lectura asistida: integrar el modelo en un lector de novelas que traduzca cada parrafo al vuelo mediante la API de `translate` y cachee resultados.
- Evaluacion comparativa de traductores: casos de prueba documentados (75 casos dificiles conocidos) permiten validar regresiones al actualizar el modelo o cambiar la precision.

## Benchmarks y rendimiento

Datos publicados en la model card. Todas las columnas de CTranslate2 usan 4.7.2, beam size 4, lotes de 32 y hasta 256 tokens de salida.

| Metrica | FP32 (evaluacion) | FP16 GPU | INT8 CPU |
|---|---:|---:|---:|
| BLEU normalizado, 1.368 frases | 56,76 | 56,73 | 56,46 |
| BLEU normalizado, 5.135 frases | 57,42 | 57,39 | 57,27 |

Comparativa frente a HachimiMT-60-QT v2.0:

| Medida | HachimiMT-60-QT v2.0 | Hachimi2-30-QT | Diferencia |
|---|---:|---:|---:|
| Parametros | 56,96 M | 31,26 M | -45% |
| Pesos INT8 | 58,1 MB | 31,7 MB | -45% |
| Velocidad CPU INT8 (frases/s) | 52,96 | 72,50 | 1,37x |
| BLEU normalizado, 1.368 frases | 55,89 | 56,71 | +0,82 [+0,36; +1,32] |
| BLEU normalizado, 5.135 frases | 56,53 | 57,42 | +0,89 [+0,67; +1,12] |
| Pasajes con error grave, evaluacion ciega de 1.931 pasajes | 5,44% | 4,14% | -1,29 pp [-2,43; -0,16] |
| Pasajes con cualquier error, misma evaluacion | 14,14% | 10,41% | -3,73 pp [-5,41; -2,01] |
| Pasajes con error grave, dos jueces, 220 pasajes | 2,50% | 1,36% | -1,14 pp [-2,94; +0,46] |
| Casos dificiles conocidos superados (INT8, beam 1) | 70/75 | 66/75 | -4 |

Distribucion de errores graves en los 1.931 pasajes (solo los confirmados en segunda pasada):

| Tipo de error grave | HachimiMT-60-QT v2.0 | Hachimi2-30-QT |
|---|---:|---:|
| Sentido incorrecto de palabra en contexto | 24 | 27 |
| Estructura de frase | 20 | 14 |
| Nombre traducido como palabra comun | 16 | 11 |
| Forma de nombre o termino extranjero | 11 | 7 |
| Palabra comun escrita como nombre | 8 | 5 |
| Jerga o habla coloquial | 9 | 3 |
| Lectura de caracter raro en un nombre | 3 | 3 |
| Contenido omitido o anadido | 3 | 1 |
| Otros | 0 | 1 |
| Total | 94 | 72 |

## Requisitos de hardware

- VRAM estimada: 125,1 MB para FP32 en PyTorch; 62,5 MB para FP16 en GPU; 31,7 MB para INT8 en CPU. Cualquier GPU comercial actual es suficiente.
- GPU recomendadas: NVIDIA con CUDA 12 cuBLAS para FP16. El modelo cabe holgadamente en cualquier RTX, A100 o H100; tambien funciona en CPU.
- Consumo en consumer GPU: entra con margen amplio en cualquier GPU integrada o discreta con soporte WebGPU (la demo descarga ~63 MB).
- Opciones de despliegue: CTranslate2 4.7.2, ONNX Runtime (CPU INT8 o GPU FP16), PyTorch (con `load_torch`), navegador via WebGPU.
- Latencia y throughput: 72,50 frases/s en CPU INT8 con 8 hilos, beam 4 y lotes de 32; 52,96 frases/s para el modelo mayor de 60 M. No se ha publicado throughput en GPU.
- Dependencias: `ctranslate2==4.7.2` y `sentencepiece==0.2.1` para CTranslate2; los ficheros `onnx/requirements-cpu.txt` y `onnx/requirements-cuda.txt` para ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Idiomas | BLEU normalizado (1.368 frases) | Velocidad CPU INT8 | Disponibilidad |
|---|---:|---|---|---:|---:|---|
| Hachimi2-30-QT | 31,26 M | CC BY-SA 4.0 | zh a vi (QT) | 56,71 | 72,50 fr/s | Hugging Face, demo WebGPU |
| HachimiMT-60-QT v2.0 | 56,96 M | CC BY-SA 4.0 | zh a vi (QT) | 55,89 | 52,96 fr/s | Hugging Face |
| MarianMT estandar (OPUS-MT zh-vi) | no disponible en la informacion | no disponible en la informacion | zh a vi generico | no disponible | no disponible | Hugging Face, `transformers` |

No hay en la informacion proporcionada resultados de benchmarks para modelos como OPUS-MT ni NLLB en esta combinacion de idiomas, por lo que la comparativa numerica se limita a la version anterior del propio proyecto. Frente a traductores genericos de Marian, la diferencia principal declarada es el registro QT y la normalizacion de chino tradicional.

## Limitaciones y advertencias

- El propio autor advierte de revisar nombres propios, palabras ambiguas, cantidades y roles de hablante: el modelo puede confundir nombres con palabras comunes o repetir frases.
- La precision numerica y la composicion del lote pueden afectar a la salida (diferencias observadas entre FP32, FP16 e INT8).
- Contexto limitado: 511 tokens por linea y salida maxima de 256 tokens con beam 4; las lineas largas deben dividirse o el modelo lanza `ValueError`.
- El modelo no traduce contexto entre lineas: cada linea se procesa de forma independiente, lo que puede degradar cohesion en dialogos densos.
- Menor tasa de exito en los casos dificiles conocidos que la version de 60 M (66/75 frente a 70/75), por lo que la version mayor puede ser preferible en entornos sensibles a errores raros.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige atribucion y compartir derivados bajo la misma licencia; revisar implicaciones si se integra en un producto propietario.
- No puede cargarse con `MarianMTModel.from_pretrained` ni con pipelines de `transformers`; requiere el codigo del repositorio (`marian_arch_ext.py`, `hachimi2.py`).
- Uso previsto solo chino a vietnamita; no se documenta calidad fuera de ficcion web.
- El modelo no incluye mecanismos de seguridad ni filtrado de contenido generado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ngocdang83/Hachimi2-30-QT
- Modelo precedente HachimiMT-60-QT v2.0: https://huggingface.co/ngocdang83/HachimiMT-60-QT
- Demo WebGPU: https://moxhi.vietphrase.app/?model=hachimi2-30
- Readme en vietnamita: README_vi.md (en el repositorio)
