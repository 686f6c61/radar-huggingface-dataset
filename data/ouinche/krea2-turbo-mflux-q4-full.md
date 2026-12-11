# Ouinche/krea2-turbo-mflux-q4-full

## Resumen

Krea 2 Turbo MLX 4-bit Full es una distribucion pre-cuantizada del modelo de generacion de imagenes Krea-2-Turbo de Krea.ai, empaquetada por Ouinche para Apple Silicon mediante MLX y mflux. Frente a las distribuciones habituales, que solo cuantizan el transformer a 4 bits mientras el codificador de texto viaja en BF16 sin cuantizar (~7,5 GB), esta version aplica cuantizacion afín de 4 bits tanto al transformer como al codificador de texto basado en Qwen, reduciendo el paquete completo de ~16,5 GB a ~9,4 GB.

El modelo resuelve un problema practico de despliegue: permite ejecutar un text-to-image de gama alta en equipos Apple con 16 GB de memoria unificada, sin caidas por OOM de Metal ni swapping, y sin pasos de cuantizacion en el primer arranque. Es relevante para desarrolladores que quieren prototipar generacion de imagenes localmente en Mac sin depender de GPUs dedicadas ni de servicios en la nube.

La arquitectura subyacente es un pipeline de difusion con transformer (aproximadamente 2.004 millones de parametros segun los safetensors del repo), codificador de texto Qwen3-VL y VAE nativo en MLX. El modelo esta pensado para inferencia rapida (8 pasos en la referencia publicada) y solo declara soporte de ingles. La licencia es la Krea 2 Community License, con umbral de facturacion anual de 1 millon de dolares para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion text-to-image con transformer, codificador de texto Qwen3-VL y VAE |
| Parametros totales | 2.004.396.620 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín en transformer y codificador de texto; VAE en FP16 |
| Idiomas soportados | en (ingles) |
| Licencia | krea-2-community-license |
| Formato de pesos | safetensors en formato MLX (repo de 10,0 GB; paquete de ~9,4 GB) |

## Arquitectura y entrenamiento

El repositorio es una conversion y cuantizacion del modelo base krea/Krea-2-Turbo, no un entrenamiento nuevo. El pipeline consta de cuatro componentes: transformer cuantizado a 4 bits en formato MLX (~6,8 GB repartidos en shards), codificador de texto Qwen3-VL tambien a 4 bits (~2,15 GB en `text_encoder/0.safetensors`), VAE nativo en MLX (~483 MB) y tokenizer completo de Qwen3-VL con sus plantillas de chat. La innovacion principal respecto a otras distribuciones es la cuantizacion del codificador de texto, que en la mayoria de conversiones se mantiene en BF16 y domina el peso del paquete.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO; esos datos corresponden a la model card de krea/Krea-2-Turbo y no se detallan en esta ficha. La cuantizacion aplicada es afín de 4 bits, un esquema habitual en MLX que reduce precision de pesos manteniendo la estructura del transformer. El modelo esta optimizado para inferencia con pocos pasos (la referencia publicada usa 8 pasos a 768x768 con seed 42).

## Capacidades

- Generacion de imagenes a partir de prompts de texto (text-to-image) en resoluciones configurables, con 768x768 como referencia publicada.
- Inferencia rapida con pocos pasos de difusion (8 pasos en el ejemplo oficial).
- Reproducibilidad mediante seed fija, con imagen de referencia publicada para verificar el entorno.
- Ejecucion nativa en Apple Silicon mediante MLX, con soporte directo en mflux y en DiffusionBear.
- Carga directa desde el repositorio de Hugging Face sin pasos de cuantizacion en el primer arranque.
- Soporte de prompts en ingles; no se declaran capacidades multilingues.
- No se documentan tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo de generacion de imagenes, no un LLM conversacional.

## Casos de uso

- Prototipado local en Mac: un desarrollador con un Apple Silicon de 16 GB puede cargar el pipeline completo y generar imagenes de prueba sin GPU dedicada, gracias al paquete de ~9,4 GB y a la ausencia de OOM de Metal.
- Generacion de assets para interfaces: crear ilustraciones, banners o placeholders con prompts cortos en ingles y 8 pasos de inferencia, integrando mflux en un script Python de build.
- Iteracion creativa con seed fija: al publicarse una imagen de referencia con seed 42, se puede comparar el resultado local con la referencia para validar la instalacion y ajustar prompts de forma reproducible.
- Integracion en DiffusionBear: usar la aplicacion nativa de Apple Silicon como estudio de difusion con un clic, sin gestionar dependencias de Python ni cuantizacion manual.
- Pruebas de concepto de producto: validar ideas de generacion de imagenes en local antes de migrar a infraestructura con GPU, reduciendo coste de banda ancha y disco frente a la distribucion de ~16,5 GB.
- Educacion y experimentacion: estudiar el efecto de la cuantizacion de 4 bits en el codificador de texto comparando este repo con el modelo base sin cuantizar.
- Automatizacion de contenido visual en pequenos equipos: generar variaciones de imagen por lotes con seeds distintas dentro de las limitaciones de memoria de un Mac de 16 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una imagen de referencia generada con seed 42, 8 pasos y 768x768 como prueba de reproducibilidad, sin metricas cuantitativas (FID, CLIP score u otras).

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor indica que funciona comodamente en Apple Silicon con 16 GB de memoria unificada; el paquete ocupa ~9,4 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada (requisito de MLX); no se documenta soporte para GPU NVIDIA o AMD en esta distribucion.
- Cabe en consumer GPU: si, en equipos Apple con 16 GB o mas de memoria unificada; no aplica a GPUs discretas por el formato MLX.
- Opciones de despliegue: mflux (Python, `from mflux.models.krea2 import Krea2`) y DiffusionBear; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de pipeline.
- Latencia y throughput: no disponibles; solo se conoce el numero de pasos de inferencia de la referencia (8 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouinche/krea2-turbo-mflux-q4-full | 2.004.396.620 | no disponible | 4 bits (transformer + text encoder) | krea-2-community-license | Hugging Face, MLX/mflux |
| krea/Krea-2-Turbo (base) | no disponible en la informacion | no disponible | BF16 en text encoder, 4 bits en transformer en distribuciones estandar | krea-2-community-license | Hugging Face |
| Distribuciones estandar de Krea 2 Turbo | no disponible | no disponible | transformer 4 bits, text encoder BF16 (~7,5 GB) | krea-2-community-license | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal documentada es el tamano del paquete (~9,4 GB frente a ~16,5 GB) y la cuantizacion del codificador de texto.

## Limitaciones y advertencias

- Solo soporta prompts en ingles; no se declaran capacidades multilingues.
- Es una modificacion no oficial de Krea 2 Turbo, no respaldada por Krea; la calidad puede diferir del modelo base sin cuantizar.
- La cuantizacion de 4 bits en el codificador de texto puede degradar la fidelidad al prompt respecto a la version BF16; no se han publicado metricas que lo cuantifiquen.
- Licencia restrictiva: uso comercial permitido solo si la facturacion anual agregada de la empresa y afiliadas es inferior a 1.000.000 USD (ultimos doce meses); por encima se requiere licencia enterprise de Krea.
- El uso comercial exige medidas razonables de filtrado de contenido y cumplimiento de la Krea 2 Acceptable Use Policy.
- Riesgo de alucinacion visual y de sesgos heredados del dataset de entrenamiento del modelo base; no se documentan sesgos especificos.
- Dependencia de MLX y Apple Silicon: no es portable a CUDA sin reconversion.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; sin validacion comunitaria amplia.
- No se documentan limites de resolucion maxima ni de longitud de prompt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ouinche/krea2-turbo-mflux-q4-full
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia (PDF): https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
- Copia de la licencia en el repo: https://huggingface.co/Ouinche/krea2-turbo-mflux-q4-full/blob/main/LICENSE.pdf
- Aviso de atribucion: https://huggingface.co/Ouinche/krea2-turbo-mflux-q4-full/blob/main/NOTICE
- Politica de uso aceptable: https://www.krea.ai/krea-2-use-policy
- MLX: https://github.com/ml-explore/mlx
- mflux: https://github.com/filipstrand/mflux
- DiffusionBear: https://github.com/OuincheWinch/DiffusionBear
