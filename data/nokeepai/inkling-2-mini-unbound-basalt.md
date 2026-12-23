# nokeepai/Inkling-2-Mini-Unbound-Basalt

## Resumen

Inkling-2-Mini-Unbound-Basalt es un empaquetado en un unico archivo del modelo multimodal Inkling-2-Mini-Unbound (v3.1), una variante "abliterated" y sin censura del modelo de razonamiento open-weights Inkling 2 Mini de Thinking Machines Lab. El modelo original acepta texto e imagenes y genera un bloque de razonamiento privado antes de responder; la variante Unbound elimina los rechazos del modelo base y anade el denominado Prime add-on, un conjunto de cambios de pesos entrenados sobre tareas inocuas para reducir el exceso de razonamiento.

Este repositorio concreto no contiene pesos en safetensors ni GGUF, sino un unico archivo `Inkling-2-Mini-Unbound-v3.1-NVFP4-q8.basalt` de 19,73 GB con pesos cuantizados en NVFP4 (formato de 4 bits que las GPU NVIDIA Blackwell calculan de forma nativa), junto con tokenizer, plantilla de chat, la parte de vision y un "drafter" de aceleracion. Esta disenado para el motor de inferencia Basalt sobre GPU Blackwell (compute capability 12.0).

Su relevancia actual es doble: por un lado, ofrece una via de despliegue en un solo comando para modelos de razonamiento multimodal en hardware Blackwell; por otro, es un caso claro de modelo sin capa de seguridad, con implicaciones legales y eticas importantes para quien lo despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + imagen) con modo de razonamiento; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en esta ficha (la guia de Basalt para Inkling 2 Mini cubre el contexto; no se especifica cifra) |
| Tipos de cuantizacion | NVFP4 (4 bits) con cuantizacion q8 en el archivo Basalt; GGUF disponible en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (archivo unico propietario de Basalt, 19,73 GB); GGUF y safetensors en repos hermanos |
| Tamano del repositorio | 98,7 GB |
| Pipeline | image-text-to-text |
| Motor de inferencia | Basalt 0.5.5 (no compatible con 0.6.0) |
| Hardware objetivo | NVIDIA Blackwell, CUDA 13, driver R580 o superior |
| Version | v3.1 (publicada el 2026-11-30) |
| Descargas / likes | 94.519 / 43 |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini de Thinking Machines Lab, un modelo de razonamiento open-weights con entrada de texto e imagen que genera un bloque de pensamiento privado (etiquetas think) antes de la respuesta final. Sobre ese modelo, nokeepai aplica una eliminacion de rechazos (abliteration) para producir Inkling-2-Mini-Unbound, y anade el Prime add-on, un adaptador LoRA de cambios de pesos entrenado exclusivamente con tareas inocuas para reducir el razonamiento excesivo.

La version v3.1 anade 20 pasos adicionales de entrenamiento del Prime add-on contra bucles de repeticion (en el bloque de pensamiento o en llamadas repetidas a herramientas con los mismos argumentos), manteniendo el mismo modelo de partida, el mismo tamano y los mismos ajustes. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion proporcionada.

El empaquetado Basalt usa NVFP4, un formato de 4 bits que las GPU Blackwell ejecutan directamente, e incluye un drafter (ayudante de aceleracion) para decodificacion especulativa. La verificacion del archivo se hizo tensor a tensor contra los pesos v3.1 oficiales y el layout del pack de Basalt, pero el archivo no se ejecuto en GPU con Basalt antes de su publicacion, por lo que la velocidad de servicio y los contextos largos con este archivo exacto estan sin probar.

## Capacidades

- Generacion de texto y razonamiento con bloque de pensamiento privado configurable mediante `reasoning_effort` (de `none` a `max`).
- Entrada multimodal image-text-to-text: acepta imagenes junto con texto.
- Modo de razonamiento ajustable por peticion; incluso en `none` emite un bloque corto de pensamiento.
- Sin censura: responde a peticiones sensibles que el modelo original rechaza (ver limitaciones).
- Soporte de API compatible con OpenAI y Anthropic a traves del servidor de Basalt (puerto 127.0.0.1:8080).
- Uso en agentes y sesiones multi-turno con llamadas a herramientas, con advertencia de bucles en v3 corregida parcialmente en v3.1.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigacion en seguridad y red teaming: el modelo permite estudiar el comportamiento de un modelo sin capa de rechazo, comparando respuestas frente al Inkling 2 Mini original para analizar sesgos, jailbreaks y eficacia de filtros.
- Escritura de ficcion y narrativa adulta: el modelo no declina contenidos sensibles, lo que lo hace util para autores que necesitan generar escenas violentas o controvertidas sin bloqueos, bajo su propia responsabilidad editorial.
- Evaluacion de sistemas de moderacion: sirve como generador adversarial controlado para probar clasificadores de contenido y pipelines de moderacion en entornos aislados.
- Asistente multimodal en entorno local controlado: con entrada de imagen y texto, puede describir o analizar imagenes en un despliegue propio sobre GPU Blackwell, sin depender de APIs externas.
- Agentes autonomos en sandbox: el soporte de tool calling y la API compatible con OpenAI permiten integrarlo en bucles de agentes, siempre con limites de iteraciones para mitigar los bucles de llamadas repetidas.
- Generacion de codigo en pipelines internos: con `temperature` 0.6 recomendada para herramientas de codigo y agentes, puede usarse en tareas de generacion y edicion de codigo dentro de un entorno de desarrollo controlado.
- Analisis de documentos con imagenes: al aceptar image-text-to-text, puede procesar capturas, diagramas o documentos escaneados en flujos internos de extraccion de informacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha principal de Inkling-2-Mini-Unbound para la evaluacion completa, pero no incluye cifras en este repositorio.

## Requisitos de hardware

- VRAM estimada: el archivo Basalt ocupa 19,73 GB, por lo que se necesita una GPU con mas de 20 GB de memoria libre para cargarlo.
- GPU recomendadas: NVIDIA Blackwell con compute capability 12.0, como RTX 50-series o RTX PRO 6000.
- No cabe en GPU de consumo de 16 GB (RTX 5070 Ti, RTX 5080); para esas tarjetas hay que usar el repo GGUF.
- Requisitos de software: Basalt 0.5.5, CUDA 13 y driver R580 o superior. Basalt 0.6.0 no carga el archivo (error en `experts_gate_up`, issue 859 de Basalt).
- Opciones de despliegue: Basalt (`bin/basalt serve`) para este archivo; llama.cpp, LM Studio u Ollama con el repo GGUF; Transformers, SGLang o vLLM con el repo de pesos completos.
- Latencia y throughput: no disponibles; el archivo no se probo en GPU con Basalt antes de su publicacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-Basalt (este) | no disponible | no disponible | `.basalt` NVFP4, 19,73 GB | Apache 2.0 | Solo Blackwell + Basalt 0.5.5; sin censura |
| nokeepai/Inkling-2-Mini-Unbound | no disponible | no disponible | safetensors (repo de 98,7 GB) | Apache 2.0 | Pesos completos; Transformers, SGLang, vLLM |
| nokeepai/Inkling-2-Mini-Unbound-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Para 16 GB, Mac, CPU y GPU antiguas |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo original con rechazos y seguridad intacta |

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas: responde con detalle a peticiones de contenido peligroso o ilegal que el modelo original rechaza, y no tiene capa de seguridad anadida.
- No debe desplegarse a usuarios finales sin salvaguardas propias, ni en contextos donde sus salidas puedan llegar a personas que no eligieron usar un modelo sin censura.
- Riesgo de alucinacion: no se han publicado evaluaciones en esta ficha; el modelo de razonamiento puede generar contenido incorrecto con apariencia de seguridad.
- Bucles: la v3.1 reduce los bucles de repeticion en el pensamiento y las llamadas repetidas a herramientas, pero el problema era un habito del modelo y la correccion se hizo con 20 pasos de entrenamiento; conviene limitar iteraciones en agentes.
- `temperature` 0 provoca bucles en versiones anteriores; se recomienda 0.6 para agentes y codigo, 1.0 para chat y escritura creativa, con `top_p` 1.0.
- El archivo no se probo en GPU con Basalt antes de publicarse: velocidad de servicio y contextos largos sin verificar.
- Incompatibilidad con Basalt 0.6.0 (issue 859); hay que fijar la version 0.5.5.
- No cabe en GPU de 16 GB; requiere hardware Blackwell para este formato.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado y su difusion son responsabilidad del operador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-Basalt
- Modelo base Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Version GGUF: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-GGUF
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Basalt: https://github.com/jesdga95/basalt
- Guia de Inkling 2 Mini en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/inkling2.md
- API de nokeep: https://nokeep.ai/api?ref=hf-unbound
- Web de nokeep: https://nokeep.ai/?ref=huggingface
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
