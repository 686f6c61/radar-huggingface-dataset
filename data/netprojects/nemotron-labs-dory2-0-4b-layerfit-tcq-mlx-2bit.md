# netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit

## Resumen

Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit es una cuantización a 2 bits en formato MLX del modelo Dory 2.0 4B de NVIDIA Labs, publicada por NetProjects (Paris Michalas) para su ejecución en Macs con Apple Silicon mediante `mlx-lm`. El modelo base es un transformer "looped": un bloque compartido de 24 capas que se ejecuta de una a cuatro veces por token, combinando capas recurrentes Gated DeltaProduct con seis capas de atención. El checkpoint original en BF16 se reduce aquí a 1,36 GB mediante la técnica propietaria LayerFit con TCQ (trellis-coded quantization), que codifica los pesos de forma conjunta en lugar de peso a peso.

La relevancia de esta ficha reside en que permite ejecutar un modelo de razonamiento y tool calling de 4B parámetros en equipos con memoria unificada modesta (unos 2 GB de pico), con una fidelidad frente al BF16 (KL 0,350) comparable a la de una cuantización uniforme a 3 bits (KL 0,334) pero con 0,56 GB menos de peso. El número de bucles es configurable en tiempo de ejecución (1 a 4), lo que permite ajustar velocidad frente a exactitud sin cambiar de checkpoint. El autor no está afiliado a NVIDIA y distribuye el build bajo licencia OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque compartido ("looped"): 24 capas, mezcla de capas recurrentes Gated DeltaProduct y 6 capas de atención |
| Parametros totales | Modelo base de 4B (recuento no verificado); pesos cuantizados de 1,36 GB en este build |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens validados por NVIDIA (en el modelo base) |
| Tipos de cuantizacion | TCQ a 2 bits en las matrices principales; 8 bits en dos proyecciones de compuerta pequeñas por capa recurrente y en la maquinaria del bucle (loop conditioning, entry/exit, state update, adaptadores por capa); 3 bits en embeddings y capa de salida |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (MLX), decoder personalizado `dory2_tcq.py` incluido en el repo |

## Arquitectura y entrenamiento

Dory 2.0 4B es un modelo de lenguaje con arquitectura de bloque compartido: 24 capas que se recorren entre una y cuatro veces por token, de modo que un único conjunto de pesos puede operar con distintos presupuestos de cómputo. Las capas mezclan capas recurrentes Gated DeltaProduct, de estado lineal, con seis capas de atención completa, lo que da al modelo tanto memoria de largo alcance como coste subcuadrático en las capas recurrentes. NVIDIA valida contextos de hasta 256K tokens. El modelo piensa antes de responder por defecto (etiquetas think) y está entrenado para tool calling.

La cuantización de este repositorio aplica LayerFit con TCQ: los pesos principales se codifican a 2 bits por peso sobre una retícula (trellis), ponderando la importancia de cada entrada según texto de muestra, y el decoder incluido desempaqueta los pesos en la GPU durante la propia multiplicación. Para un modelo con bucle, LayerFit redondea cada peso considerando cómo lo usan realmente las pasadas a 2 y 4 bucles. La receta completa está en `layerfit-recipe.json`. No se dispone en la información proporcionada de detalles sobre el dataset de preentrenamiento, el número de tokens vistos ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en modo "chat" con razonamiento previo (etiquetas think) activado por defecto.
- Razonamiento matemático y de múltiples pasos, con mejora reportada al aumentar el número de bucles (94,6 en AIME25 a 4 bucles según NVIDIA).
- Resolución de tareas de ingeniería de software (65,5 en SWE-bench Verified a 4 bucles según NVIDIA).
- Tool calling y function calling, verificado en todos los builds de NetProjects de la tabla comparativa.
- Razonamiento agéntico de varios pasos, favorecido por la ventana de contexto de hasta 256K tokens.
- Ajuste de cómputo en tiempo de ejecución: 1 bucle para máxima velocidad, 2 por defecto, 3 o 4 cuando prima la exactitud.
- Capacidades multilingües: no disponible.
- No se reportan capacidades de visión ni de audio.

## Casos de uso

- Asistente local en portátil Apple Silicon: el modelo cabe en 2,0 GB de pico y rinde 107 tok/s a 2 bucles en un M5 Max, por lo que puede ejecutarse como chat privado sin conexión en Macs de gama media con memoria unificada.
- Automatización de tareas de código en local: con tool calling y 65,5 en SWE-bench Verified a 4 bucles, puede integrarse en flujos de edición de ficheros y ejecución de comandos desde el terminal del desarrollador.
- Razonamiento matemático y resolución de problemas: activando 3 o 4 bucles se aprovecha el modo de razonamiento previo y la mejora reportada en AIME25, útil en cuadernos de análisis con `mlx-lm`.
- Agentes de varios pasos con contexto largo: los 256K tokens validados permiten mantener historiales extensos de conversación o documentos largos en pipelines de agentes locales, a cambio de mayor uso de memoria KV.
- Evaluación y benchmarking comparativo de cuantizaciones: el repo publica métricas de fidelidad (KL, coincidencia de siguiente token) frente al BF16, lo que permite usar el modelo como referencia para medir el impacto de TCQ en tareas reales.
- Servidor local en Mac: mediante `mlx-lm` en modo servidor se puede exponer una API de generación de texto con tool calling para prototipos internos, ajustando `DORY2_LOOPS` según el presupuesto de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del build cuantizado en la información disponible. El autor sí publica métricas de fidelidad frente al BF16 (en 8.192 posiciones de token de documentos y código no usados para crear los builds), medidas en un MacBook Pro M5 Max de 128 GB el 23 de diciembre de 2026:

| Build | Tamano | Mismo siguiente token (2 bucles) | Mismo siguiente token (4 bucles) | KL (2 bucles) | KL (4 bucles) | Velocidad (2 bucles) | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 4,39 GB | 98,3% | 98,1% | 0,002 | 0,001 | 77 tok/s | 5,1 GB |
| 6-bit (recomendado) | 3,41 GB | 96,3% | 96,2% | 0,006 | 0,006 | 88 tok/s | 4,1 GB |
| 4-bit LayerFit | 2,40 GB | 90,1% | 90,5% | 0,051 | 0,050 | 116 tok/s | 3,1 GB |
| 3-bit LayerFit TCQ | 1,75 GB | 85,2% | 84,9% | 0,114 | 0,112 | 103 tok/s | 2,4 GB |
| 3-bit uniforme | 1,92 GB | 74,4% | 76,0% | 0,334 | 0,324 | no disponible | no disponible |
| **2-bit LayerFit TCQ (este build)** | **1,36 GB** | **75,2%** | **75,7%** | **0,350** | **0,344** | **107 tok/s** | **2,0 GB** |
| 2-bit uniforme | 1,43 GB | 37,4% | 38,6% | 2,417 | 2,351 | no disponible | no disponible |

La velocidad se mide con una petición que genera 128 tokens. Según NVIDIA, en el modelo base AIME25 alcanza 94,6 y SWE-bench Verified 65,5 a 4 bucles; no se han reproducido esas cifras con este build.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,0 GB de pico a 2 bucles (medido en M5 Max), con el peso de 1,36 GB más caché KV.
- Destino principal: Macs con Apple Silicon (M1 en adelante recomendable), único entorno soportado por `mlx-lm`.
- GPU dedicadas: no aplica; MLX solo ejecuta en Apple Silicon. Para NVIDIA o CPU, el autor remite a sus ficheros GGUF.
- Opciones de despliegue: `mlx-lm` versión 0.32.2 o posterior, con `--trust-remote-code` para cargar `dory2_tcq.py`; soporta servidor y ejecución en Python. No se indica soporte para Ollama, vLLM ni TGI.
- Latencia y throughput: 107 tok/s a 2 bucles y 128 tokens generados en M5 Max; 103 tok/s a 3 bits TCQ. No se reportan cifras de latencia ni de rendimiento a 1, 3 o 4 bucles.
- El modelo se carga con el decoder personalizado, por lo que el entorno debe permitir `trust_remote_code`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit (este) | Cuantizacion MLX 2-bit de Dory 2.0 4B | 1,36 GB | Hasta 256K (base) | 107 tok/s, KL 0,350 vs BF16 | OpenMDW 1.1 |
| Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-3bit | Cuantizacion MLX 3-bit del mismo base | 1,75 GB | Hasta 256K | 103 tok/s, KL 0,114 | OpenMDW 1.1 |
| Nemotron-Labs-Dory2.0-4B-MLX-6bit | Cuantizacion MLX 6-bit del mismo base | 3,41 GB | Hasta 256K | 88 tok/s, KL 0,006 | OpenMDW 1.1 |
| Nemotron-Labs-Dory2.0-4B-GGUF | Cuantizaciones GGUF para llama.cpp del mismo base | no disponible | Hasta 256K | no disponible | OpenMDW 1.1 |

No se dispone en la información proporcionada de comparaciones con otros modelos de 4B de otros fabricantes (por ejemplo, de razonamiento o tool calling en Mac) ni de benchmarks propios del build; la comparativa se limita a las variantes del mismo checkpoint publicadas por NetProjects.

## Limitaciones y advertencias

- La fidelidad al BF16 cae a 75,2%/75,7% de coincidencia de siguiente token y a KL 0,350/0,344; es esperable degradación apreciable en tareas sensibles a precisión frente a los builds de 6 u 8 bits.
- La cuantización TCQ exige `--trust-remote-code` y la carga de `dory2_tcq.py`, lo que implica ejecutar código de terceros en el entorno local.
- El recuento de parámetros del modelo base no está verificado y los datos de idioma no están disponibles; no se puede confirmar el soporte multilingüe.
- El repositorio no está afiliado a NVIDIA; los datos de benchmarks del modelo base (AIME25, SWE-bench) provienen de NVIDIA y no se han reproducido con este build.
- Licencia OpenMDW 1.1: es necesario revisar sus términos exactos para uso comercial antes de producción, ya que no es una licencia permisiva estándar como Apache 2.0.
- Al ser un modelo cuantizado a 2 bits, puede presentar más errores en tool calling complejo o razonamiento prolongado; para aplicaciones críticas se recomienda el build de 6 bits o al menos el de 3 bits TCQ.
- El modelo piensa antes de responder por defecto, lo que incrementa el consumo de tokens y la latencia si no se controla el número de bucles.
- Soporte exclusivo para Apple Silicon con `mlx-lm`; no funciona en GPU NVIDIA, CPU o entornos Linux sin alternativa GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit
- Modelo base BF16 en NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Ficheros GGUF: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-GGUF
- Build 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Build 6-bit (recomendado): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-3bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Explicación de TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Sitio de NetProjects: https://netprojects.com
