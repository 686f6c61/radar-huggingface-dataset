# Xylolabs/Cosmos3-Nano-Text-MLX-4bit

## Resumen

Cosmos3-Nano-Text-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo nvidia/Cosmos3-Nano, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base es un transformer de la familia Qwen3 (segun los tags del repositorio) con 8.190.735.360 parametros totales, orientado a generacion de texto y conversacion. La cuantizacion reduce el peso de los pesos a aproximadamente 4,72 GB, lo que permite ejecutar el modelo en equipos con memoria unificada desde 16 GB.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de ~8B parametros en hardware de consumo Apple (MacBook Air, Mac mini, Mac Studio) sin GPU dedicada, manteniendo una calidad cercana al modelo de referencia en BF16. La model card reporta una divergencia KL media de 0,023283 y una coincidencia top-1 del 92,75% frente a la referencia BF16 en WikiText-2, lo que sitúa la perdida de calidad por cuantizacion en un rango moderado pero medible.

El modelo se distribuye bajo licencia "other" (no estandar), heredada del modelo base de NVIDIA, y esta empaquetado en safetensors con la libreria MLX. No se dispone de informacion sobre idiomas soportados ni sobre el proceso de entrenamiento del modelo original en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit OBS mixta (4/6/8-bit affine, group size 64, normas/escalas/sesgos en BF16); existe variante 8-bit |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es nvidia/Cosmos3-Nano, etiquetado con el tag qwen3, lo que sugiere una arquitectura transformer decoder-only de la familia Qwen3. El repositorio cuantizado no aporta detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni composicion del dataset de entrenamiento del modelo original. Tampoco se documenta si hubo RLHF, DPO u otras fases de alineamiento.

La innovacion tecnica destacable de esta publicacion es el metodo de cuantizacion: se emplea cuantizacion OBS (Optimal Brain Surgeon) basada en informacion de Hessian, con precision mixta (4, 6 y 8 bits) y group size de 64, manteniendo normas, escalas y sesgos en BF16. La model card reporta metricas de fidelidad frente a la referencia BF16 (divergencia KL y coincidencia top-1) tanto en WikiText-2 como en prosa reservada, lo que permite evaluar la degradacion introducida por la cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline text-generation.
- Razonamiento y respuesta a instrucciones (heredado del modelo base, aunque no se detalla en la model card).
- Ejecucion local en Apple Silicon mediante la libreria MLX.
- Soporte de contexto de hasta 32K tokens segun la tabla de hardware.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto en equipos con 16 GB o mas de memoria unificada, sin necesidad de GPU dedicada ni conexion a la nube.
- Prototipado rapido en portatiles Apple: desarrolladores que trabajan en MacBook Air o Mac mini pueden iterar sobre prompts y flujos conversacionales con `mlx_lm.generate` sin infraestructura adicional.
- Procesamiento de documentos largos: gracias a la ventana de 32K tokens, es adecuado para resumir o extraer informacion de articulos, informes o transcripciones de longitud media en local.
- Generacion de texto offline en entornos con requisitos de privacidad: al ejecutarse integramente en el dispositivo, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar este checkpoint para estudiar el impacto de la cuantizacion 4-bit OBS frente a la variante 8-bit y a la referencia BF16, con metricas KL y top-1 ya reportadas.
- Educacion y experimentacion: sirve como modelo de referencia para aprender a desplegar LLMs en MLX y comparar tecnicas de cuantizacion en hardware de consumo.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16 normas/escalas/sesgos) | 8,70 GB | 0,001394 | 98,08% | 0,001197 | 98,31% |
| MLX 4-bit OBS (4/6/8-bit mixta, g=64, BF16 normas/escalas/sesgos) | 4,72 GB | 0,023283 | 92,75% | 0,019598 | 93,70% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 4,72 GB para los pesos en 4-bit; con overhead de contexto y runtime, la model card indica que cabe desde 16 GB de memoria unificada.
- Hardware compatible segun la model card: MacBook Air, Mac mini, MacBook Pro y Mac Studio, desde 16 GB hasta 256 GB de memoria unificada, en todos los casos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, al ser un formato MLX para Apple Silicon; no se documenta soporte en CUDA.
- Cabe en GPU de consumo Apple: si, en cualquier Mac con 16 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx_lm.generate` (segun la model card); otras herramientas MLX compatibles no se detallan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Cosmos3-Nano-Text-MLX-4bit | 8,19B | 32K | MLX safetensors 4-bit | other | Hugging Face |
| Xylolabs/Cosmos3-Nano-Text-MLX-8bit | 8,19B (mismo base) | 32K | MLX safetensors 8-bit | other | Hugging Face |
| nvidia/Cosmos3-Nano (BF16) | 8,19B | no disponible | safetensors BF16 | other | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una degradacion medible: KL de 0,023283 y top-1 del 92,75% en WikiText-2, frente a KL de 0,001394 y top-1 del 98,08% en la variante 8-bit. Para tareas sensibles a la fidelidad, la version 8-bit es mas adecuada.
- Licencia "other": no es una licencia estandar de codigo abierto; es necesario revisar los terminos del modelo base nvidia/Cosmos3-Nano antes de cualquier uso comercial.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- El modelo esta empaquetado exclusivamente para MLX y Apple Silicon; no se garantiza su funcionamiento en CUDA u otras plataformas sin conversion adicional.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica.
- No se detallan capacidades de tool calling, agentes ni modo thinking; no deben asumirse en produccion sin verificacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Repositorio del metodo de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
