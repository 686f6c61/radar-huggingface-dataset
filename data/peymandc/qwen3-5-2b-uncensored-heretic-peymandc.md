# Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc

## Resumen

Qwen3.5-2B-Uncensored-Heretic-Peymandc es una version "decensored" del modelo Qwen3.5-2B de Alibaba, publicada por el desarrollador independiente Peymandc. Se ha generado aplicando la herramienta Heretic v2.1.0 sobre el modelo base, un procedimiento de ablacion de direcciones (arbitrary-rank ablation) que reduce la tasa de rechazos del modelo sin reentrenar los pesos. El resultado conserva la arquitectura completa de Qwen3.5, incluido el codificador de vision, por lo que admite tanto entrada de texto como de imagen.

El modelo resuelve un problema concreto: el modelo base rechaza el 97 % de las peticiones que considera sensibles, mientras que esta version reduce esa cifra al 4 % manteniendo una divergencia KL de solo 0.0136 respecto al original, lo que indica que su comportamiento fuera de los rechazos apenas cambia. Es relevante para quienes necesitan un modelo pequeno (2.213 millones de parametros) capaz de procesar texto e imagen en local, sin las restricciones de seguridad del modelo original.

Con 2.213.241.664 parametros y un repositorio de 4,5 GB en safetensors, esta pensado para inferencia en hardware de consumo. La model card no detalla la longitud de contexto del modelo modificado, aunque indica que el original soporta 262.144 tokens nativos. No se han publicado resultados de benchmarks para esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), con codificador de vision |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para esta version; el modelo base soporta 262.144 tokens nativos |
| Tipos de cuantizacion | safetensors en el repo principal; existen GGUF en el repo hermano (no se detallan los niveles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es una modificacion del Qwen3.5-2B original, que emplea una arquitectura transformer multimodal con un codificador de vision integrado que permite la entrada image-text-to-text. Esta version no ha sido reentrenada: se ha obtenido mediante Heretic v2.1.0, una tecnica de ablacion de rangos arbitrarios (ARA) que identifica y neutraliza direcciones en el espacio de activaciones asociadas a comportamientos de rechazo. Los parametros ARA seleccionados para esta release son start_layer_index 12, end_layer_index 13, preserve_good_behavior_weight 0.7697, steer_bad_behavior_weight 0.0002, overcorrect_relative_weight 1.0006 y neighbor_count 14.

La intervencion se aplica en una unica capa (12 a 13), lo que explica la baja divergencia KL de 0.0136: el modelo conserva casi intacta la distribucion de salida del original fuera de los rechazos. Heretic solo evalua prompts de texto, por lo que el comportamiento con entrada de imagen no esta cubierto por las metricas de rechazo publicadas. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y respuesta a preguntas sobre su contenido (image-text-to-text), con el codificador de vision intacto.
- Razonamiento en modo "thinking" y modo no-thinking, con parametros de muestreo recomendados distintos para cada uno.
- Generacion de codigo, incluido el modo thinking con ajustes de muestreo especificos para codigo preciso.
- Reduccion drastica de rechazos: 4/100 frente a 97/100 del original en la evaluacion de Heretic.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).

## Casos de uso

- Procesamiento de documentos con imagenes en local: el modelo puede recibir una imagen y texto en el mismo prompt y responder preguntas sobre su contenido, lo que permite extraer informacion de capturas, diagramas o formularios sin enviar datos a servicios externos.
- Asistente conversacional sin filtros restrictivos: util para investigacion sobre comportamiento de modelos, red teaming o generacion de contenido creativo que el modelo original rechazaria, gracias a la tasa de rechazo del 4 %.
- Analisis de imagenes en aplicaciones de escritorio: al ser un modelo de 2B parametros, puede desplegarse con llama.cpp o LM Studio mediante los GGUF publicados, integrandose en herramientas de escritorio con requisitos de memoria modestos.
- Prototipado rapido de pipelines multimodales: con Transformers y AutoModelForMultimodalLM, se puede montar un prototipo de texto e imagen en pocas lineas y con device_map="auto", adecuado para validar ideas antes de escalar a modelos mayores.
- Generacion de codigo asistida en entornos con recursos limitados: el modo thinking con temperatura 0.6 y top_p 0.95 esta pensado para codigo preciso, y el tamano del modelo permite ejecutarlo en una sola GPU de consumo.
- Despliegue en servidor con vLLM: el comando `vllm serve` con `--max-model-len 32768` permite servir el modelo como API compatible con OpenAI; la opcion `--language-model-only` libera memoria del codificador de vision para ampliar el KV cache en cargas solo de texto.
- Experimentacion con tecnicas de ablacion: los parametros ARA publicados permiten reproducir o comparar el efecto de la intervencion de Heretic sobre el comportamiento del modelo.

## Benchmarks y rendimiento

La model card no incluye benchmarks de rendimiento del modelo modificado y remite a la card del Qwen3.5-2B original. Los unicos datos publicados son las metricas de la intervencion de Heretic:

| Metrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Rechazos | 4/100 (4 %) | 97/100 (97 %) |
| Divergencia KL | 0.0136 | 0 (por definicion) |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.213 millones de parametros, en FP16 requiere aproximadamente 4,4 GB solo para los pesos; en cuantizacion de 8 bits unos 2,2 GB y en 4 bits alrededor de 1,1 GB, a lo que hay que sumar el KV cache y, si se usa vision, el codificador de imagen.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 con contexto moderado; una RTX 3060, RTX 4060 o superior es suficiente. Para contextos largos (32K o mas) conviene una RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB usando cuantizacion.
- Opciones de despliegue: Transformers (con AutoProcessor y AutoModelForMultimodalLM), vLLM (con `--language-model-only` para uso solo de texto), llama.cpp y LM Studio mediante los GGUF del repo Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-Heretic-Peymandc | 2,21B | no disponible (base: 262.144) | 4/100 | Apache 2.0 | Hugging Face, GGUF |
| Qwen3.5-2B (original) | 2,21B | 262.144 | 97/100 | Apache 2.0 | Hugging Face |
| Alternativas decensored de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos ni de otras alternativas decensored de este tamano en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de rechazos de Heretic solo cubre prompts de texto; el comportamiento con entrada de imagen no esta medido y podria diferir del reportado.
- La reduccion de rechazos implica que el modelo puede generar contenido que el original bloquearia; es responsabilidad del desplegador aplicar sus propias salvaguardas si el uso es publico.
- No hay benchmarks publicados del modelo modificado, por lo que no se puede confirmar que las capacidades (razonamiento, codigo, vision) se mantengan intactas mas alla de la baja divergencia KL reportada.
- Los parametros de muestreo recomendados son los del modelo original y no han sido ajustados para esta version; deben tratarse como punto de partida.
- La longitud de contexto de esta version no se documenta; el limite practico dependera del backend y de la memoria disponible.
- Los idiomas soportados no se detallan en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de este tamano; no hay evaluacion especifica publicada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc
- Version GGUF: https://huggingface.co/Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Heretic: https://heretic-project.org
- Pagina de soporte del autor: https://huggingface.co/spaces/Peymandc/support
