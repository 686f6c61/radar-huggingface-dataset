# omegalyss/Inkling-2-Small

## Resumen

Inkling 2 Small es un modelo multimodal de proposito general desarrollado por Thinking Machines (publicado en Hugging Face bajo el espacio `omegalyss/Inkling-2-Small`). Acepta entradas de texto e imagen y genera texto en UTF-8, con soporte nativo para conversacion, instrucciones, codigo, agentes y tool calling. Su arquitectura es un transformer autoregresivo de 48 capas con backbone Mixture-of-Experts (MoE) disperso y vision transformer integrado.

El modelo destaca por su escala: 594.000 millones de parametros totales con 17.000 millones activos por token, y una ventana de contexto de hasta 1 millon de tokens. Se distribuye en dos formatos de precision: NVFP4 (nativo, recomendado) y MXFP8. La licencia Apache 2.0 permite uso comercial y fine-tuning por parte de desarrolladores.

Su relevancia actual radica en la combinacion de contexto extremadamente largo, multimodalidad nativa y una huella de inferencia reducida gracias al enrutamiento MoE (8 de 384 expertos por token), lo que permite desplegarlo en clusters de 2x B300 o 4x H200 en NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de 48 capas con MoE disperso (8 de 384 expertos) y atencion hibrida local/global; vision transformer integrado |
| Parametros totales | 594B |
| Parametros activos | 17B |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | NVFP4 (nativo) y MXFP8 |
| Idiomas soportados | Ingles, con capacidades multilingues generales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints NVFP4 y MXFP8) |

## Arquitectura y entrenamiento

Inkling 2 Small es un transformer autoregresivo multimodal de 48 capas con un backbone feed-forward de Mixture-of-Experts disperso: cada token se enruta a 8 de 384 expertos. La atencion combina capas locales y globales, lo que permite gestionar ventanas de hasta 1M tokens sin un coste cuadratico completo. Las imagenes se codifican mediante un vision transformer y se proyectan, junto con el texto, a un espacio oculto compartido que procesa el decoder de forma conjunta.

El modelo fue preentrenado, midtrained y post-trained directamente en NVFP4, que es su precision nativa. Los datos de entrenamiento incluyen texto, imagenes y video, procedentes de fuentes publicas, terceros, generacion interna y datos sinteticos o aumentados, con procesos de deduplicacion y filtrado. No se especifica el numero de tokens de entrenamiento ni si se aplicaron tecnicas concretas de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en tareas de lenguaje natural.
- Comprension de imagenes (image-text-to-text) con entradas de 40px a 4096px por dimension.
- Generacion de codigo en multiples lenguajes de programacion.
- Soporte de tool calling y function calling para sistemas agente.
- Razonamiento multi-paso y uso en pipelines agenticos.
- Conversacion multiturno e instruction-following.
- Capacidades multilingues generales, con ingles como idioma principal.
- Contexto de hasta 1M tokens para documentos y conversaciones extensas.
- Compatibilidad con endpoints y despliegue en frameworks de inferencia (vLLM, SGLang, TokenSpeed, Unsloth).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multiturno con memoria de hasta 1M tokens, lo que permite mantener el historial completo de un cliente y documentacion de soporte en el mismo contexto.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion de errores con acceso a herramientas externas.
- Agentes autonomos multi-paso: el enrutamiento MoE con 17B parametros activos reduce el coste por token, haciendo viable ejecutar bucles agenticos largos con llamadas a herramientas.
- Analisis de documentos e imagenes: al ser nativamente multimodal, puede extraer informacion de capturas, diagramas y PDFs renderizados junto con texto para tareas de RAG.
- Asistentes de investigacion: la ventana de 1M tokens permite procesar articulos completos, libros o repositorios enteros sin fragmentacion agresiva.
- Chatbots de proposito general: instruction-following y conversacion en ingles con capacidades multilingues para productos orientados a usuarios finales.
- Fine-tuning por desarrolladores: la licencia Apache 2.0 y los formatos NVFP4/MXFP8 permiten adaptar el modelo a dominios especificos con herramientas como Miles, SkyRL o Snowflake Cortex Training.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. La model card menciona que el checkpoint MXFP8 obtiene una ganancia marginal de 1-2 puntos porcentuales sobre NVFP4 en evaluaciones, pero no se detallan las tareas ni los valores concretos.

## Requisitos de hardware

- VRAM agregada minima: 500 GB en NVFP4 (2x NVIDIA B300 o 4x NVIDIA H200) y 800 GB en MXFP8 (4x NVIDIA B300 o 8x NVIDIA H200).
- No cabe en GPU de consumo (RTX 4090, etc.) ni en configuraciones de una sola GPU convencional.
- GPUs recomendadas: NVIDIA B300, NVIDIA H200.
- Opciones de despliegue: SGLang, vLLM, TokenSpeed, Unsloth, Hugging Face Transformers.
- Acceso via API: NVIDIA, Fireworks, Together, Baseten, Nebius, Modal, Cloudflare.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La model card incluye referencias a categorias como "Open Weights Flash" y "Open Weights Pro" en su tabla de evaluaciones, pero el contenido de dicha tabla no esta disponible para extraer valores.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el entrenamiento con datos de internet y sinteticos implica riesgos habituales de sesgo.
- Riesgo de alucinacion: no se cuantifica; como todo modelo generativo de gran escala, puede producir contenido incorrecto, especialmente en contexto muy largo.
- Limitaciones de idioma: el ingles es el idioma principal; las capacidades multilingues son generales pero no se detallan por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card enlaza a una politica de uso aceptable (Acceptable Use Policy) que debe revisarse.
- Caveat de produccion: el modelo requiere clusters multi-GPU de al menos 500 GB de VRAM agregada; no es desplegable en infraestructura de consumo.
- La precision nativa es NVFP4; usar otras precisiones puede degradar el rendimiento o requerir conversion.
- El recuento de parametros de Hugging Face figura como no verificado; los datos de 594B/17B provienen de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/omegalyss/Inkling-2-Small
- Checkpoint NVFP4: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Checkpoint MXFP8: https://huggingface.co/thinkingmachines/Inkling-2-Small-MXFP8
- Playground: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy
- Receta SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Small
- Receta vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Small
- Receta TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2
- Receta Unsloth: https://unsloth.ai/docs/models/inkling-2
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-small
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Snowflake Cortex Training: https://github.com/snowflakedb/cortex-training
- Together: https://www.together.ai/models/inkling-2-small
- Baseten: https://www.baseten.co/library/inkling-2-small
- Nebius: https://tokenfactory.nebius.com/endpoints/public/thinkingmachines%2FInkling-2-Small
- Modal: https://modal.com/library/thinking-machines/inkling-2-small
- Cloudflare Workers AI: https://developers.cloudflare.com/workers-ai/models/inkling-2-small/
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
