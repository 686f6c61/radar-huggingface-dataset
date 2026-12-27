# Younicorn/opus-mt-pl-en-CT2

## Resumen

opus-mt-pl-en-CT2 es una conversión a CTranslate2 del modelo de traducción automática Helsinki-NLP/opus-mt-pl-en, publicada por el usuario Younicorn. El modelo traduce de polaco (pl) a inglés (en) y está pensado para inferencia eficiente en CPU y GPU gracias al formato cuantizado en 8 bits (int8) y a las variantes de precisión FP16.

El repositorio, de apenas 0.2 GB, incluye dos carpetas con pesos almacenados en distintas precisiones (`float16/` e `int8_float16/`), de modo que el usuario elige el tipo de cómputo en el momento de la carga. Se trata de un fino ajuste (finetune) sobre el modelo base Marian/OPUS de Helsinki-NLP, bajo licencia Apache 2.0, lo que facilita su integración en pipelines de traducción en producción sin restricciones comerciales.

Su relevancia radica en que reduce el coste de despliegue de un traductor pl-en de calidad razonable (chrf 54.15 en FLEURS pl-en) a menos de 100 MB por copia en int8 y con latencias de decenas de milisegundos por sentencia en una GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian/OPUS), cuantizado con CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16, BF16, int8_float16, int8_bfloat16, int8_float32, int8, FP32, int16 (este último para CPU Intel) |
| Idiomas soportados | polaco (pl) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo es una conversión a CTranslate2 del checkpoint Helsinki-NLP/opus-mt-pl-en, un modelo de traducción neuronal encoder-decoder basado en la arquitectura Marian/OPUS de Helsinki-NLP. La conversión conserva los pesos del modelo base y ofrece dos variantes almacenadas: `float16/` (158 MB) y `int8_float16/` (82 MB). La primera puede cargarse además como bfloat16, FP32, int8_float32, int8_bfloat16, int8 o int16; la segunda solo admite los tipos int8.

No se ha publicado información sobre el número de parámetros del modelo base, la composición del dataset de entrenamiento ni si hubo etapas de RLHF o DPO. La cuantización a int8 en CTranslate2 reduce el tamaño del repositorio a la mitad y ofrece una calidad prácticamente idéntica (chrf 54.38 frente a 54.15 en FLEURS pl-en), con un rendimiento ligeramente menor en GPU (88.4 frente a 116.8 sentencias/s en una RTX 4070 Ti).

## Capacidades

- Traducción automática de polaco a inglés en formato texto.
- Compatible con ejecución en CPU (incluyendo instrucciones int16 en CPU Intel) y en GPU CUDA.
- Dos variantes de precisión seleccionables para ajustar memoria y velocidad según el hardware.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al par pl-en.

## Casos de uso

- Traducción masiva de documentación técnica polaca a inglés: el modelo puede procesar lotes grandes por su elevado throughput (88-117 sentencias/s en GPU) y su reducido uso de memoria (377-473 MB), ideal para pipelines de localización.
- Traducción en tiempo real en aplicaciones web: con una latencia baja y un tamaño de 82 MB en int8, puede desplegarse junto a un servidor de inferencia para traducir mensajes de chat o comentarios de usuarios.
- Preprocesado de corpus para entrenamiento de modelos: usar el traductor pl-en para normalizar datasets multilingües antes de alimentar otros modelos.
- Subtitulado automático de vídeo en polaco: integrar el modelo en pipelines de ASR + MT donde se requiera velocidad y bajo consumo de memoria.
- Traducción en dispositivos con recursos limitados: la variante int8 y el soporte de CPU permiten ejecutar el modelo en servidores sin GPU o en edge computing.
- Análisis de reseñas y opiniones en polaco: traducir a inglés para aplicar modelos de clasificación de sentimiento entrenados en inglés.
- Herramientas de accesibilidad para navegadores o extensiones: traducción bajo demanda de fragmentos de texto con cargas rápidas y uso de memoria mínimo.

## Benchmarks y rendimiento

| Variante | Tamano | Calidad (chrF FLEURS pl-en) | Velocidad (RTX 4070 Ti) | Memoria |
|---|---|---|---|---|
| `float16/` | 158 MB | 54.15 | 116.8 sentencias/s (GPU) | 473 MB |
| `int8_float16/` | 82 MB | 54.38 | 88.4 sentencias/s (GPU) | 377 MB |

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA bajo carga ligera.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquiera de las variantes (377 MB para int8_float16 y 473 MB para float16 en inferencia ligera).
- GPU recomendadas: cualquier GPU CUDA, desde tarjetas de consumo como la RTX 4070 Ti usada en las mediciones; también funciona en CPU.
- Cabe en cualquier GPU de consumo, incluso integradas, y en equipos sin GPU mediante CTranslate2 en CPU.
- Opciones de despliegue: CTranslate2 con bindings de Python o C++, servidores compatibles con CTranslate2 como el servidor de traducción de Argos o infraestructuras basadas en CTranslate2; también puede integrarse en pipelines personalizados.
- Latencia y throughput: 88.4 sentencias/s (int8_float16) y 116.8 sentencias/s (float16) en GPU RTX 4070 Ti; latencia por sentencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Calidad pl-en |
|---|---|---|---|---|---|---|
| opus-mt-pl-en-CT2 (este) | no disponible | no disponible | pl, en | Apache 2.0 | CTranslate2 cuantizado | chrf 54.15-54.38 |
| Helsinki-NLP/opus-mt-pl-en (base) | no disponible | no disponible | pl, en | Apache 2.0 | PyTorch/safetensors | no disponible en esta ficha |
| Modelos Marian/OPUS equivalentes | no disponible | no disponible | por determinar | Apache 2.0 | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinación y errores de traducción en dominios especializados (técnico, legal, médico) no cubiertos por el entrenamiento.
- Sesgos de género y culturales heredados del corpus OPUS y del modelo base.
- La longitud de contexto no está documentada; las traducciones de documentos muy largos pueden degradarse si se fragmentan incorrectamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe cumplir con las atribuciones correspondientes.
- No incluye funcionalidades de detección de idioma ni de protección frente a contenido sensible.
- El rendimiento en GPU puede verse afectado si se usan lotes grandes, ya que la memoria indicada corresponde a carga ligera.
- Al ser una conversión de un modelo base, cualquier mejora de calidad requiere un modelo base más reciente o un fine-tuning adicional.

## Enlaces

- https://huggingface.co/Younicorn/opus-mt-pl-en-CT2
- https://huggingface.co/Helsinki-NLP/opus-mt-pl-en
- No se han proporcionado otros enlaces (paper, blog, repositorio, demo) en la información disponible.
