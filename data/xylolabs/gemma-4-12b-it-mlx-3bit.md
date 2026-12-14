# Xylolabs/gemma-4-12B-it-MLX-3bit

## Resumen
Xylolabs/gemma-4-12B-it-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo google/gemma-4-12B-it, desarrollada por Xylolabs para su ejecucion en hardware Apple Silicon mediante la libreria mlx-lm. El modelo base es un transformer denso de 12.000 millones de parametros de la familia Gemma 4 de Google DeepMind, disenado como un modelo unificado multimodal (texto, imagen, audio y video) sin encoders separados, con soporte de razonamiento configurable y una ventana de contexto de hasta 256K tokens en los modelos de tamano medio.

La relevancia de esta variante concreta es el ahorro de memoria: el repositorio ocupa 5,1 GB, lo que permite ejecutar un modelo de 12B con capacidades multimodales en equipos con memoria unificada limitada. El precio es una perdida de calidad notable frente a cuantizaciones superiores, documentada por el propio autor con metricas de divergencia KL y acuerdo top-1.

Esta ficha describe principalmente la cuantizacion y su comportamiento medido; los detalles arquitectonicos del modelo base se recogen segun la model card heredada de Google, con la advertencia de que no se dispone de verificacion independiente de los mismos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Gemma 4 12B Unified); cuantizacion MLX con precision mixta |
| Parametros totales | 12B (modelo base, segun denominacion del autor) |
| Parametros activos | no aplica (variante densa; la familia Gemma 4 incluye variantes MoE como 26B A4B) |
| Longitud de contexto | hasta 256K tokens (modelo base, segun model card heredada) |
| Tipos de cuantizacion | 3 bits con grupos asimetricos: affine group_size=64 en atencion, group_size=128 en MLP, embeddings y lm_head atados a 4 bits, RMSNorm y layer_scalar en BF16 |
| Idiomas soportados | mas de 140 idiomas (modelo base, segun model card); no se detalla lista en esta variante |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repositorio | 5,1 GB |
| Metodo de cuantizacion | OBS (segun el autor) |
| Modelo base | google/gemma-4-12B-it (revision 43c9d014b231) |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y MoE en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B). La variante 12B es densa y multimodal de forma nativa: procesa texto, imagen (con soporte de relacion de aspecto y resolucion variable), video y audio sin encoders separados, lo que reduce el tamano de despliegue. Incorpora modos de razonamiento configurables (thinking modes), soporte nativo del rol system y function calling. No se dispone del numero de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF/DPO en la informacion proporcionada.

Sobre la cuantizacion: Xylolabs aplica un esquema de precision mixta derivado de OBS. Las proyecciones de atencion (q, k, v, o) se cuantizan a 3 bits con group_size=64; las proyecciones MLP (gate, up, down) a 3 bits con group_size=128; los embeddings y el lm_head atado a 4 bits con group_size=64; y las normas RMSNorm y el layer_scalar se mantienen en BF16. El resultado es un peso medio por debajo de 4,5 bits por parametro, orientado explicitamente a entornos con memoria limitada.

## Capacidades
- Generacion de texto y conversacion multi-turno con soporte del rol system.
- Razonamiento con modos de pensamiento configurables (etiquetas think en el modelo base).
- Comprension de imagen con soporte de relacion de aspecto y resolucion variable.
- Comprension de audio y video de forma nativa en el modelo base 12B.
- Capacidades de codigo y matematicas, con mejoras declaradas por Google en benchmarks de coding para la familia Gemma 4.
- Function calling nativo y capacidades agenticas para razonamiento multi-paso.
- Multilingue en mas de 140 idiomas (modelo base).
- Inferencia local en Apple Silicon mediante mlx-lm.

## Casos de uso
- Prototipado en Mac con memoria unificada limitada: cargar el modelo con `mlx_lm.generate` para validar prompts y flujos conversacionales antes de pasar a una cuantizacion de 6 u 8 bits o a hardware de servidor, gracias a los 5,1 GB del repositorio.
- Asistentes de escritorio offline: un modelo de 12B con vision y audio nativos que cabe en un portatil Apple permite construir asistentes que procesan capturas de pantalla y audio sin enviar datos a la nube.
- Transcripcion y resumen de reuniones: el soporte de audio del modelo base, combinado con la ventana de contexto larga, permite resumir grabaciones y generar actas en local.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o formularios escaneados usando la entrada de imagen con resolucion variable.
- Agentes locales con function calling: integracion en automatizaciones que invocan herramientas del sistema (ficheros, calendario, scripts) mediante el soporte nativo de llamadas a funciones.
- Evaluacion de calidad de cuantizaciones: usar las metricas KL y top-1 publicadas por el autor como referencia para decidir entre 3, 4, 6 u 8 bits segun la tolerancia a degradacion del caso de uso.
- Generacion de codigo asistida en local: autocompletado y explicacion de fragmentos en editores sobre Apple Silicon, aceptando la perdida de precision de la cuantizacion de 3 bits en tareas no criticas.

## Benchmarks y rendimiento
El autor publica metricas de fidelidad frente a BF16 medidas con mlx-lm en una NVIDIA H200, sobre WikiText-2, un conjunto de chat y texto reservado. No son benchmarks de tareas (MMLU, HumanEval, GSM8K), sino medidas de divergencia respecto al modelo sin cuantizar.

| Variante | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta) | 5,071 | 2,345752 | 46,72% | 1,708824 | 60,41% | 2,014449 | 53,67% | 7/7 |
| MLX 4-bit | 6,896 | 1,145092 | 62,83% | 0,688582 | 76,06% | 0,724360 | 72,08% | 6/7 |
| MLX 6-bit | 9,676 | 0,389066 | 81,03% | 0,194013 | 89,11% | 0,302420 | 85,05% | no disponible |
| MLX 8-bit | 12,652 | 0,291552 | 84,32% | 0,179488 | 89,66% | 0,186692 | 88,50% | no disponible |

Lectura de los datos: el salto de 3 a 4 bits es el mas costoso en calidad (KL de WikiText-2 pasa de 2,35 a 1,15; top-1 de 46,72% a 62,83%), y el de 4 a 6 bits aporta la mayor mejora relativa. La variante de 3 bits obtiene 7/7 en la comprobacion de respuestas, frente a 6/7 de la de 4 bits, un resultado puntual que no compensa la degradacion general medida por KL. No se han publicado resultados de benchmarks de tareas estandar en la informacion disponible.

## Requisitos de hardware
- Memoria: el repositorio ocupa 5,1 GB; la memoria unificada necesaria para inferencia es superior al tamano de los pesos por el estado de activaciones y cache KV, y no se ha publicado una cifra exacta.
- Hardware objetivo: Apple Silicon con mlx-lm (Mac con memoria unificada; no se especifican modelos concretos de chip).
- GPU CUDA: las metricas se midieron en NVIDIA H200, pero el formato es MLX, orientado a Apple Silicon; para CUDA seria necesario reconvertir o usar otra cuantizacion.
- GPU de consumo: no se dispone de datos de ejecucion en RTX 4090 u otras GPU consumer para este formato.
- Despliegue: `mlx_lm.generate --model Xylolabs/gemma-4-12B-it-MLX-3bit --prompt "Hello"`; tambien cabe integrarlo en aplicaciones Python con mlx-lm.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Calidad relativa | Licencia |
|---|---|---|---|---|---|
| Xylolabs gemma-4-12B-it-MLX-3bit | 12B | 256K (base) | MLX, 5,07 GB | top-1 WikiText-2 46,72% | apache-2.0 |
| Xylolabs gemma-4-12B-it-MLX-4bit | 12B | 256K (base) | MLX, 6,90 GB | top-1 WikiText-2 62,83% | apache-2.0 |
| Xylolabs gemma-4-12B-it-MLX-6bit | 12B | 256K (base) | MLX, 9,68 GB | top-1 WikiText-2 81,03% | apache-2.0 |
| Xylolabs gemma-4-12B-it-MLX-8bit | 12B | 256K (base) | MLX, 12,65 GB | top-1 WikiText-2 84,32% | apache-2.0 |

La comparacion natural es con las otras cuantizaciones del mismo autor: la de 3 bits es la unica que baja de 6 GB, a costa de una fidelidad claramente inferior. No se dispone de comparacion con cuantizaciones de terceros ni con otros modelos de 12B en la informacion proporcionada.

## Limitaciones y advertencias
- Degradacion de calidad significativa: top-1 frente a BF16 del 46,72% en WikiText-2 y 60,41% en chat; no es adecuada para tareas que exijan alta fidelidad.
- El propio autor la etiqueta como variante "para uso con memoria limitada", lo que implica que no es la opcion por defecto recomendada.
- Riesgo de alucinacion incrementado por la cuantizacion agresiva de atencion y MLP a 3 bits.
- Formato MLX: no es directamente portable a vLLM, TGI o llama.cpp; requiere Apple Silicon o conversion adicional.
- Idiomas: aunque el modelo base declara mas de 140 idiomas, no se ha verificado el impacto de la cuantizacion en idiomas distintos del ingles.
- Licencia apache-2.0 declarada tanto por el autor como por Google para el modelo base; conviene revisar los terminos de uso de Gemma 4 en la documentacion oficial antes de un despliegue comercial.
- Sin datos publicados de latencia, throughput ni comportamiento en produccion; el numero de descargas (48) y likes (0) indica adopcion muy temprana y poca validacion por la comunidad.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Cuantizacion MLX 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Cuantizacion MLX 6-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit
- Cuantizacion MLX 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-3bit/blob/main/BENCHMARKS.md
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
