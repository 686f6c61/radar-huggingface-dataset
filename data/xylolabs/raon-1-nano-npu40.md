# Xylolabs/Raon-1-nano-NPU40

## Resumen
Raon-1-nano-NPU40 es el decodificador de texto de KRAFTON/Raon-1-nano compilado para tarjetas NPU PCIe mediante el compilador xylo-npu-compiler. El modelo original, desarrollado por KRAFTON AI, es un modelo denso de 1,5B de parametros efectivos (3,1B totales, incluyendo una tabla de embeddings por capa de 1,5B) disenado para seguir instrucciones, mantener contexto conversacional y llamar herramientas en coreano e ingles, bajo licencia Apache 2.0.

Esta variante NPU40 ha sido cuantizada a precision W8A16O16 (Global8) y empaquetada en formato n40pack, un unico archivo de 3,65 GB que se carga con xylo-npu-runtime v0.16.0 o superior. Es relevante para desarrolladores que necesitan desplegar Raon-1-nano en hardware NPU acelerado en lugar de GPU convencional.

La arquitectura original es hibrida densa con 24 capas: 18 capas de Raon Delta Attention (atencion lineal con estado recurrente fijo) y 6 capas de Gated MLA (Multi-head Latent Attention) con cache KV de aproximadamente 7 KiB por token en BF16. Soporta de forma nativa hasta 262.144 tokens de contexto.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Densa hibrida (18 capas RDA + 6 capas Gated MLA) |
| Parametros totales | 3,1B (incluye 1,5B de tabla de embeddings por capa) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W8A16O16 (Global8); cuantizacion unica empaquetada |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | xylolabs-proprietary-1.0 (modelo base: Apache 2.0) |
| Formato de pesos | n40pack (archivo unico de 3,65 GB para xylo-npu-runtime) |

## Arquitectura y entrenamiento
Raon-1-nano emplea una arquitectura densa hibrida de 24 capas con dimension oculta de 1.536, FFN intermedio de 6.144 con activacion SwiGLU, y sin codificacion posicional (NoPE). 18 de las 24 capas usan Raon Delta Attention (RDA), una atencion lineal con regla delta con compuertas de borrado y escritura separadas y estado recurrente de tamano fijo, con 16 cabezas de dimension 128. Las 6 capas restantes usan Gated MLA con 32 cabezas (dimensión QK 192 / V 128) y rango LoRA de consulta y KV de 512. Ademas incorpora Raon-mHC (una variante reducida de las hyper-connections con restriccion de variedad de DeepSeek) con 4 flujos, embeddings por capa de 256 dimensiones y vocabulario de 259.840 tokens con LM head atado.

El checkpoint original contiene 3,2B parametros: 3,1B del modelo principal y 55M del modulo Multi-Token Prediction (MTP). Sigue una metodologia de entrenamiento MoE-to-Dense. Los datos especificos de entrenamiento (numero de tokens, composicion del dataset, procesos de RLHF o DPO) no estan disponibles en la informacion proporcionada. Esta variante NPU40 ha sido cuantizada y empaquetada por Jiyong Youn (hletrd) de Xylolabs Inc. usando una compilacion de pesos W8A16O16 (Global8) a partir de la revision b2ad9e4ba2e3462e903b9b60cb2068c5ecd63bbb del modelo base.

## Capacidades
- Generacion de texto y razonamiento en ingles y coreano
- Seguimiento de instrucciones y conversacion multi-turno con contexto largo (hasta 262.144 tokens)
- Tool calling dentro de conversaciones para tareas como control de movil u ofimatica
- Capacidad multilingue (con enfasis en coreano e ingles)
- Decodificacion especulativa via modulo MTP (Multi-Token Prediction) de 1 capa y 55M
- Despliegue en dispositivo (formato NPU40 empaquetado para tarjetas NPU PCIe)
- Capacidades de vision, audio o modo de pensamiento: no disponibles en la informacion proporcionada

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana nativa de 262.144 tokens y sus capas RDA de estado fijo que evitan un consumo de memoria creciente con la longitud de secuencia.
- Asistentes de control de dispositivos locales: su soporte de tool calling dentro de conversaciones le permite integrarse en flujos donde el modelo invoca acciones sobre el movil u otras herramientas del sistema.
- Despliegue en dispositivo para usuarios coreanos e ingleses: el modelo rinde especialmente bien en conversacion en coreano y mantiene capacidades solidas en ingles, lo que lo hace adecuado para asistentes locales en esa comunidad.
- Integracion en hardware NPU PCIe: el formato n40pack con precision W8A16O16 permite cargar el decodificador de forma directa en una tarjeta NPU accionada por xylo-npu-runtime v0.16.0 o superior.
- Procesamiento de documentos extensos: con 262.144 tokens de contexto nativo, puede analizar manuales, contratos o expedientes largos sin troceado y mantener coherencia entre secciones.
- Generacion asistida en pipelines locales de texto: como modelo denso de 3,1B puede ejecutarse en entornos de inferencia local impulsados por NPU para tareas de resumen, redaccion y reescritura en produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- La variante NPU40 esta disenada para tarjetas NPU PCIe y se carga mediante xylo-npu-runtime v0.16.0 o superior, no para GPU convencional.
- Tamano del archivo empaquetado: 3,65 GB en precision W8A16O16 (Global8).
- La VRAM exacta requerida para inferencia en NPU no esta disponible en la informacion proporcionada.
- GPU recomendadas: no aplica, el formato n40pack esta destinado a hardware NPU.
- Opciones de despliegue: xylo-npu-runtime v0.16.0+ con el archivo n40pack; para el modelo base KRAFTON/Raon-1-nano existen formatos GGUF, MLX y LiteRT-LM para inferencia local, aunque esos formatos no estan disponibles en este pack NPU40.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Raon-1-nano-NPU40 | 3,1B totales (1,5B efectivos) | 262.144 tokens | Proprietaria (xylolabs-proprietary-1.0); base Apache 2.0 | Solo packing NPU40 para NPU PCIe |
| KRAFTON/Raon-1-nano (base) | 3,1B totales (1,5B efectivos) | 262.144 tokens | Apache 2.0 | Pesos en safetensors, GGUF, MLX y LiteRT-LM |
| Modelos open de tamano similar | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Licencia: el pack NPU40 y los textos bajo la Xylolabs Proprietary License 1.0, con restricciones de uso comercial no detalladas en la informacion proporcionada; el modelo base permanece bajo Apache 2.0.
- Portabilidad: los pesos solo funcionan con xylo-npu-runtime v0.16.0+ sobre tarjeta NPU PCIe; no son compatibles con vLLM, llama.cpp u otros runners de GPU.
- Cuantizacion: la precision unica W8A16O16 (Global8) puede afectar negativamente la calidad frente al modelo base en tareas de razonamiento o codigo de alta sensibilidad numerica.
- Idiomas: el entrenamiento se centra en coreano e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas en la informacion disponible.
- Datos de entrenamiento, sesgos y evaluaciones de rendimiento: no disponibles.
- La licencia del pack no aclara condiciones de redistribucion ni de uso en produccion; conviene revisar el archivo LICENSE antes de desplegarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-NPU40
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Revision base: https://huggingface.co/KRAFTON/Raon-1-nano/tree/b2ad9e4ba2e3462e903b9b60cb2068c5ecd63bbb
- Compilador NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de assets y licencia: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de KRAFTON AI: https://krafton.ai/en/
- Perfil de KRAFTON en Hugging Face: https://huggingface.co/KRAFTON
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- X (Twitter) de KRAFTON AI: https://x.com/Krafton_AI
- Discord de la comunidad: https://discord.gg/sDG7mmZPnc
- Paper de referencia: arxiv:2605.28207
