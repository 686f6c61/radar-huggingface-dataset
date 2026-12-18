# Younicorn/distilbart-cnn-12-6-CT2

## Resumen

`distilbart-cnn-12-6-CT2` es una conversión a CTranslate2 del modelo de resumen `sshleifer/distilbart-cnn-12-6`, publicada por el usuario Younicorn. Se trata de un modelo seq2seq basado en la arquitectura BART, destilado a 12 capas en el encoder y 6 en el decoder, especializado en resumen abstractivo de textos en inglés (fine-tuning sobre CNN/DailyMail).

Su relevancia práctica no está en la arquitectura —que es la del modelo base— sino en el formato de despliegue: CTranslate2 con cuantización INT8 y FP16, pensado para inferencia eficiente en CPU y GPU, con integración en Rust. El repositorio almacena dos variantes de precisión y permite seleccionar el tipo de cómputo en tiempo de carga, lo que facilita desplegar resumen en entornos con recursos limitados.

El modelo tiene 68 descargas y 1 like en el momento de la consulta, con un tamaño de repositorio de 0,9 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART destilado (transformer encoder-decoder, 12 capas encoder / 6 capas decoder) |
| Parametros totales | no disponible (el modelo base distilbart-cnn-12-6 ronda los 306M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPUs) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` de 613 MB e `int8_float16/` de 311 MB) |

## Arquitectura y entrenamiento

El modelo es una conversión directa de `sshleifer/distilbart-cnn-12-6`, un BART destilado (12 capas de encoder y 6 de decoder) afinado para resumen abstractivo sobre el corpus CNN/DailyMail. La destilación reduce el coste computacional respecto al BART-large original manteniendo calidad de resumen en inglés.

La innovación de esta publicación es exclusivamente de despliegue: se ofrecen dos carpetas de pesos CTranslate2, `float16/` (613 MB) e `int8_float16/` (311 MB), y el tipo de cómputo se elige al cargar el modelo. La carpeta `float16/` admite carga como float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (este último para CPUs Intel); la carpeta `int8_float16/` carga como tipos int8. No se documentan datos de entrenamiento propios ni procesos de RLHF/DPO adicionales.

## Capacidades

- Generacion de texto orientada a resumen abstractivo (pipeline `summarization`).
- Resumen de articulos de noticias y documentos en ingles (fine-tuning CNN/DailyMail).
- Generacion texto-a-texto (tag `text2text-generation`, arquitectura BART).
- Inferencia en CPU y GPU mediante CTranslate2, con cuantizacion INT8 para reducir huella de memoria.
- Integracion con Rust (tag `rust`).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Resumen de noticias en un pipeline de agregacion: el modelo procesa articulos en ingles y genera resúmenes abstractivos; con 2,5-3,2 articulos/s en GPU es adecuado para lotes moderados.
- Backend de resumen en una API en Rust: la publicacion incluye el tag `rust` y pesos CTranslate2, lo que permite integrar inferencia nativa sin depender de Python.
- Resumen en entornos sin GPU: la variante `int8_float16/` (311 MB, 697 MB de memoria en carga ligera) cabe en servidores CPU modestos.
- Preprocesado de documentos largos en ingles para alimentar un LLM posterior: reduce tokens de entrada antes de pasarlos a un modelo mayor.
- Resumen de correos o tickets en ingles en una herramienta interna: la latencia y el consumo de memoria son bajos frente a modelos generativos grandes.
- Generacion de titulares o sumarios breves en un CMS: el fine-tuning sobre CNN/DailyMail esta orientado precisamente a ese dominio.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, con carga ligera:

| Variante | Tamano | Calidad (ROUGE-L, CNN/DailyMail, %) | Velocidad | Memoria |
|---|---|---|---|---|
| `float16/` | 613 MB | 33,54 | 3,2 articulos/s (GPU) | 921 MB |
| `int8_float16/` | 311 MB | 32,72 | 2,5 articulos/s (GPU) | 697 MB |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 921 MB con `float16/` y 697 MB con `int8_float16/` en carga ligera (medido en RTX 4070 Ti); un batch mayor incrementa el consumo.
- GPU recomendadas: cualquier GPU CUDA con al menos ~1 GB libre; el autor midio en RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con CUDA, y tambien en CPU.
- Opciones de despliegue: CTranslate2 (libreria nativa del repo), con soporte CUDA y CPU; la variante `float16/` admite int16 para CPUs Intel. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,2 articulos/s en GPU con `float16/` y 2,5 articulos/s con `int8_float16/`; no se proporcionan datos de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad resumen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/distilbart-cnn-12-6-CT2` | no disponible (base ~306M) | no disponible | ROUGE-L 33,54 (fp16) / 32,72 (int8) | Apache 2.0 | CTranslate2 |
| `sshleifer/distilbart-cnn-12-6` (base) | ~306M (no confirmado en la info) | no disponible | no disponible en la info | Apache 2.0 | Transformers |
| Otros modelos de resumen en ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva esta conversión; no se dispone de datos de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`language: ["en"]`); no es adecuado para resumen en castellano.
- Riesgo de alucinacion y de resúmenes que omitan informacion relevante, inherente a los modelos abstractivos.
- La cuantizacion INT8 reduce la calidad: ROUGE-L baja de 33,54 a 32,72 respecto a FP16.
- La longitud de contexto no esta documentada; los modelos BART tienen limites relativamente cortos, por lo que textos muy largos requeriran truncado o segmentacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del corpus CNN/DailyMail.
- Repositorio con muy poca traccion (68 descargas, 1 like) y sin mantenimiento documentado; para produccion conviene evaluar la conversion frente al modelo base original.
- El rendimiento medido corresponde a una unica GPU (RTX 4070 Ti) y a carga ligera; no hay datos de latencia en CPU ni de escalado con batch.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/distilbart-cnn-12-6-CT2
- Modelo base: https://huggingface.co/sshleifer/distilbart-cnn-12-6
