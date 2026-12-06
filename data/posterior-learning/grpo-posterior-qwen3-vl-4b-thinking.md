# posterior-learning/grpo-posterior-qwen3-vl-4b-thinking

## Resumen

grpo-posterior-qwen3-vl-4b-thinking es un modelo multimodal de tipo image-text-to-text publicado por el colectivo posterior-learning. No es un entrenamiento desde cero: se trata del modelo base Qwen/Qwen3-VL-4B-Thinking con un adaptador LoRA fusionado en los pesos. El adaptador se obtuvo mediante GRPO (Group Relative Policy Optimization) con una funcion de recompensa basada en creencias verificables, dentro de la linea de investigacion del paper arXiv:2611.32884.

El modelo hereda del base Qwen3-VL-4B-Thinking la arquitectura transformer multimodal con modo de razonamiento (thinking), una ventana de contexto amplia y capacidad para procesar imagenes y texto. El ajuste GRPO busca corregir el fenomeno que el paper denomina agentes perezosos, que responden en contra de sus propias creencias; el entrenamiento refuerza que el modelo actue segun lo que cree.

Con 4.437.815.808 parametros (4,44 mil millones) y un repositorio de 8,9 GB en bf16, es un modelo de tamano contenido, adecuado para inferencia en una sola GPU profesional o en GPUs de consumo con cuantizacion. Su relevancia actual radica en que aplica RL con recompensas verificables sobre un VLM pequeno con modo thinking, un enfoque poco comun en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-lenguaje con modo thinking |
| Parametros totales | 4.437.815.808 (4,44 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso un limite de thinking de 8.192 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el base admite cuantizaciones habituales de la comunidad) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL-4B-Thinking: un transformer multimodal que procesa entradas de imagen y texto y que incorpora un modo de razonamiento explicito mediante etiquetas think. Sobre este base se entreno un adaptador LoRA con rango 16 y alpha 32, con la regla de fusion W <- W + (lora_alpha / r) * B @ A (escala 2,0), calculada en fp32 y almacenada en bf16. Se fusionaron 252 modulos; el resto de tensores son identicos byte a byte al base.

El entrenamiento uso GRPO con clip 20, epsilon 0,2, normalizacion 1 y atencion flash_attention_3, con una funcion de recompensa compuesta por line_wide, line_target 0,1 y score_presence 1. La configuracion del run incluye 8 juegos de entrenamiento, 50 actualizaciones, learning rate 1e-5, temperatura 1,0 y penalizacion de presencia 1,5. El run se detuvo por una guarda KL de 0,015 nats por token: se entrenaron las actualizaciones 1-22 y 26-33, con paradas en la 22 y la 33, de modo que el adaptador final corresponde a la actualizacion 33. El paper propone RL con creencias verificables para que los agentes actuen segun lo que creen, en lugar de responder en contra de sus propias creencias.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa pares imagen-texto y produce respuestas razonadas.
- Modo thinking: el base incorpora razonamiento explicito con etiquetas think; el entrenamiento fijo un limite de 8.192 tokens de pensamiento.
- Comprension de imagenes: pipeline image-text-to-text, con preguntas y respuestas sobre contenido visual.
- Razonamiento multi-paso orientado a agentes: el ajuste GRPO busca alinear la accion del agente con sus creencias verificables.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales adicionales (audio, video): no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos escaneados: el modelo puede recibir una imagen de un documento y responder preguntas sobre su contenido, combinando vision y razonamiento en un solo paso.
- Asistencia en tareas de agentes con verificacion: el ajuste GRPO esta pensado para escenarios donde el agente debe actuar segun creencias verificables, util en pipelines de automatizacion con comprobacion de resultados.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes con justificacion razonada, aprovechando el modo thinking para explicar la decision.
- Soporte tecnico con capturas de pantalla: el usuario envia una captura de error y el modelo interpreta la imagen y propone una solucion paso a paso.
- Prototipado de asistentes multimodales: al ser un modelo de 4,44 mil millones de parametros, permite iterar rapidamente en entornos de desarrollo con una sola GPU.
- Investigacion en RL aplicado a VLMs: sirve como referencia reproducible para estudiar GRPO con recompensas verificables sobre un modelo pequeno con thinking.
- Extraccion de informacion de graficos y tablas en imagen: lectura de figuras y respuesta a preguntas cuantitativas sobre ellas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bf16, los 4,44 mil millones de parametros ocupan aproximadamente 8,9 GB de pesos; con overhead de activaciones y cache KV se recomienda al menos 16-24 GB de VRAM para inferencia comoda.
- GPU profesionales: A100, H100 y L40S son adecuadas; una sola A100 de 40 GB permite inferencia holgada en bf16.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16; en RTX 3090 (24 GB) tambien. Con cuantizacion de 8 bits o 4 bits podria caber en GPUs de 12-16 GB, aunque no se han publicado pesos cuantizados en el repositorio.
- Despliegue: compatible con transformers y con endpoints compatibles (tag endpoints_compatible); vLLM, TGI y llama.cpp no estan confirmados en la informacion disponible para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| grpo-posterior-qwen3-vl-4b-thinking | 4,44 mil millones | no disponible | no disponible | VLM con thinking y ajuste GRPO; pesos fusionados en bf16 |
| Qwen/Qwen3-VL-4B-Thinking (base) | 4,44 mil millones | no disponible | no disponible | Modelo base sin el adaptador GRPO |
| Otros VLM de ~4B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia en la model card ni en los metadatos, lo que impide confirmar el uso comercial sin consultar al autor y al base.
- Idiomas no declarados: se desconoce la cobertura linguistica efectiva.
- El adaptador se entreno solo hasta la actualizacion 33 por la guarda KL; las actualizaciones 34-50 no se aplicaron, por lo que el ajuste es parcial respecto al plan inicial.
- La fusion en bf16 puede producir diferencias numericas menores respecto a ejecutar base + adaptador por separado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en descripcion de imagenes ambiguas o de baja calidad.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Contexto: aunque el base admite ventanas amplias, el entrenamiento limito el thinking a 8.192 tokens; no se confirma el contexto maximo efectivo de esta variante.
- Uso en produccion: al ser un modelo de investigacion con pocas descargas (84) y sin benchmarks publicados, requiere validacion propia antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/grpo-posterior-qwen3-vl-4b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Paper (arXiv:2611.32884): https://arxiv.org/abs/2611.32884
- Pagina del proyecto: https://declare-lab.github.io/RLVB/
