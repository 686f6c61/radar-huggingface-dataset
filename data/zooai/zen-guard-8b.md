# zooai/zen-guard-8b

## Resumen
Zen Guard (Safety Classifier) es un clasificador de seguridad de contenido y moderacion de politicas desarrollado por Hanzo AI y Zoo Labs Foundation dentro de la suite de especialistas de Zen LM. Se distribuye en el repositorio `zooai/zen-guard-8b`, una edicion "Zoo Labs Foundation Edition" obtenida mediante fine-tuning del modelo canonico `zenlm/zen-guard-8b`, orientada a investigacion abierta y evolucion federada en zoo.network.

El modelo resuelve la necesidad de moderacion fiable tanto previa como posterior a la generacion en pipelines de IA generativa: detecta contenido y politicas de riesgo antes de servir una respuesta y verifica la salida emitida. Aunque el pipeline declarado es `text-generation` y se carga con `AutoModelForCausalLM`, la model card lo describe explicitamente como clasificador de moderacion (`text-classification`, `safety`, `moderation`).

Aunque el slug y el nombre comercial sugieren 8B, los metadatos de pesos del Hub registran 5.779.996.672 parametros (aproximadamente 5,78B) sobre arquitectura Granite, con el repositorio ocupando 11,6 GB en safetensors. Todo el entrenamiento y soporte linguistico declarado se limita al ingles y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Granite (tag `granite`), dtype safetensors segun metadatos del Hub |
| Parametros totales | 5.779.996.672 (~5,78B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; cuantizacion a GGUF/INT8 posible con herramientas externas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura completa, pero las etiquetas del Hub identifican la familia Granite de IBM, lo que apunta a un transformer autoregresivo denso con llamada de atencion estandar. El modelo se presenta con `AutoModelForCausalLM`, coherente con un checkpoint de lenguaje base, aunque su tarea nominal es la clasificacion de seguridad y politicas.

Se trata de un fine-tuning del modelo canonico `zenlm/zen-guard-8b` (`base_model_relation: finetune`), reempaquetado por Zoo Labs Foundation. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de seguridad, la presencia de RLHF/DPO ni tecnicas de optimizacion como decodificacion especulativa. Tampoco se documenta la cabeza de clasificacion, las etiquetas de politicas ni el esquema de prompts; el uso recomendado es cargarlo como modelo causal y aplicar una plantilla de instruccion propia.

## Capacidades
- Clasificacion de seguridad y moderacion de contenido (entrada y salida), orientada a politicas de uso.
- Deteccion de contenido inapropiado segun etiquetas `safety`, `moderation`, `content-classification`.
- Uso como guardrail en pipelines generativos: filtro previo (pre-generation) y verificacion posterior (post-generation).
- Generacion de texto bajo `transformers` con `AutoModelForCausalLM` (pipeline `text-generation`).
- Soporte multilingue limitado al ingles (`en`).
- Etiquetas `conversational` en el Hub, aunque la model card no documenta formato de conversacion ni chat template.
- No se declara soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento think.
- No esta documentada la interfaz exacta de clasificacion (scores, etiquetas de politicas, umbrales); debe fijarse mediante prompt y post-procesado.

## Casos de uso
- Moderacion previa en APIs de chat: el modelo se coloca como filtro de entrada en un endpoint que sirve respuestas generativas y bloquea peticiones que violan politicas antes de invocar al modelo generador.
- Moderacion posterior en pipelines de codigo: se aplica sobre las respuestas de un asistente de programacion para detectar contenido inseguro o politicas de uso violadas antes de devolver el resultado al usuario.
- Revision de contenido en plataformas UGC: clasificacion automatica de comentarios y publicaciones para priorizar revision humana, dado que el modelo esta etiquetado como `content-classification` y `moderation`.
- Guardrail en entornos de investigacion y prototipado: por su licencia Apache-2.0 y distribucion abierta, puede utilizarse en entornos academicos o de laboratorio donde no se puede integrar un servicio propietario.
- Construccion de datasets de seguridad: etiquetado automatizado de pares prompt-respuesta para generar conjuntos de entrenamiento o evaluacion de politicas.
- Capa de defensa en pipelines RAG: verificacion tanto de la consulta del usuario como del fragmento generado con contexto recuperado antes de exponerlo, reduciendo riesgo de fuga de informacion sensible.
- Auditoria y red-teaming: evaluacion de la consistencia de clasificadores propios frente a este modelo base como linea base abierta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en pesos safetensors (FP16 o bf16): aproximadamente 11,5 GB, consistente con los 11,6 GB del repositorio.
- En cuantizacion 8 bits (INT8/FP8) rondaria 6 GB; en 4 bits (GGUF Q4) aproximadamente 3,5-4 GB.
- GPU recomendada para FP16: A100 40 GB, H100 80 GB o L40S. En GPU de consumo cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) para FP16 con cierta holgura; en cuantizacion 4 bits cabe en GPU de 8 GB como RTX 3070.
- Opciones de despliegue: `transformers` (documentado en la model card), vLLM, TGI y llama.cpp/Ollama si se generan conversiones GGUF. No se documentan vLLM ni Ollama de forma oficial en la informacion disponible.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 5,78B en clasificacion, la latencia dominante sera la longitud del prompt, no la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zooai/zen-guard-8b | 5,78B | no disponible | Clasificacion de seguridad y moderacion | Apache-2.0 | Hugging Face (zooai/zen-guard-8b) |
| zenlm/zen-guard-8b | no disponible | no disponible | Clasificacion de seguridad | Apache-2.0 (segun repositorio canónico) | Hugging Face (zenlm/zen-guard-8b) |
| Llama Guard (familia) | no disponible en la informacion proporcionada | no disponible | Moderacion de contenido | Llama Community License | Hugging Face |
| WildGuard | no disponible en la informacion proporcionada | no disponible | Moderacion multilingue | no disponible | Hugging Face |

Los modelos comparables se citan por categoria (clasificadores de moderacion abiertos); los datos de parametros, contexto y licencia de alternativas no se verificaron en la informacion proporcionada y no debe asumirse equivalencia.

## Limitaciones y advertencias
- Solo soporta ingles (`en`); su uso en otros idiomas no esta respaldado por la informacion disponible.
- No se documentan sesgos conocidos ni resultados de evaluacion de sesgo.
- Riesgo de alucinacion y de clasificacion erronea: al ser un clasificador, pueden producirse falsos positivos y negativos; conviene combinarlo con reglas heuristicas y revision humana.
- La model card no especifica el formato de prompt, las etiquetas exactas ni los umbrales, por lo que el uso en produccion exige calibrar y validar el esquema de clasificacion.
- El pipeline del Hub es `text-generation` y no `text-classification`; algunos frameworks de despliegue (vLLM, TGI) no aplicaran automaticamente una cabeza de clasificacion, por lo que habria que implementar el scoring manualmente.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo se distribuye como "Foundation Edition" de investigacion; revisar `LICENSE` y `NOTICE` por si hubiera condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha: no hay evidencia publica en el Hub de validacion por la comunidad.
- El modelo base es `zenlm/zen-guard-8b`; cambios en el modelo canonico no se propagan automaticamente y pueden introducir inconsistencias entre versiones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zooai/zen-guard-8b
- Modelo base canonico: https://huggingface.co/zenlm/zen-guard-8b
- Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Coleccion Zen Guard (moderacion): https://huggingface.co/collections/zenlm/zen-guard-content-moderation
- Coleccion Zen Guard (clasificacion de seguridad): https://huggingface.co/collections/zenlm/zen-3-guard-safety-classification
- Otros modelos Zen Guard: https://huggingface.co/zenlm/zen-guard, https://huggingface.co/zenlm/zen-guard-gen-8b, https://huggingface.co/zenlm/zen-guard-stream
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
