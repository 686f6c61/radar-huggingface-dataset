# richardyoung/Qwen2.5-32B-Instruct-heretic1x-general-kl0.1-GGUF

## Resumen

Qwen2.5-32B-Instruct-heretic1x-general-kl0.1-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Qwen2.5-32B-Instruct-heretic1x-general-kl0.1, un derivado "abliterated" (sin censura) del Qwen2.5-32B-Instruct de Alibaba. El autor, richardyoung, publica esta version pensada para su uso con llama.cpp y Ollama, orientada a investigacion sobre alineacion y comportamiento de modelos sin los clasificadores de rechazo habituales. El modelo conserva la arquitectura y el conocimiento del Qwen2.5-32B-Instruct original, pero con las capas de rechazo mayoritariamente eliminadas mediante la tecnica heretic/abliteration.

Con 32.763.876.352 parametros totales (aproximadamente 32,8 mil millones), se situa en la gama alta de modelos densos que aun pueden ejecutarse en hardware de consumo con cuantizaciones agresivas. La ficha tecnica del modelo original no esta disponible en la informacion proporcionada; los datos de arquitectura, contexto y entrenamiento se infieren del modelo base Qwen2.5-32B-Instruct, por lo que se marcan como no disponibles cuando no hay confirmacion explicita.

Es relevante ahora porque combina un modelo denso de 32B con una ventana de contexto amplia (heredada de la familia Qwen2.5) y una licencia Apache 2.0, lo que facilita su uso comercial, aunque el acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face. La etiqueta "heretic" y "abliterated" indica que el modelo prioriza la ausencia de rechazos sobre la seguridad alineada, un aspecto critico para cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-32B-Instruct; no confirmada en la informacion disponible) |
| Parametros totales | 32.763.876.352 (32,8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el Qwen2.5-32B-Instruct base soporta 131.072 tokens, sin confirmar para este derivado) |
| Tipos de cuantizacion | GGUF (multiples niveles de cuantizacion habituales en llama.cpp; niveles exactos no disponibles) |
| Idiomas soportados | en (ingles declarado en la model card; el base Qwen2.5 soporta multiples idiomas, no confirmado aqui) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 54,7 GB) |

## Arquitectura y entrenamiento

El modelo es un derivado del Qwen2.5-32B-Instruct, un transformer decoder-only denso de aproximadamente 32,8 mil millones de parametros. Sobre esa base se aplico la tecnica de abliteration (etiquetada como "heretic1x-general-kl0.1"), que consiste en identificar y eliminar direcciones de activacion asociadas al rechazo de peticiones, tipicamente mediante edicion de pesos o proyecciones ortogonales en las capas intermedias. El sufijo "kl0.1" sugiere un control de divergencia KL de 0,1 respecto al modelo original para preservar capacidades generales durante el proceso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO especificas para este derivado. El modelo base Qwen2.5-32B-Instruct fue entrenado por Alibaba con un pipeline que incluye preentrenamiento masivo y ajuste por instrucciones con preferencias humanas, pero esos detalles no se confirman en la informacion proporcionada. La innovacion principal de este derivado es la eliminacion selectiva de rechazos manteniendo un control de divergencia, no una mejora arquitectonica.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento general y respuesta a instrucciones heredadas del Qwen2.5-32B-Instruct.
- Generacion de codigo y matematicas (capacidad del base, no verificada en este derivado).
- Ausencia de rechazos ante peticiones que el modelo original rechazaria (comportamiento "uncensored"/abliterated).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este derivado.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: la model card declara solo ingles; el base Qwen2.5 soporta varios idiomas, pero no se confirma aqui.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta un LLM sin capas de rechazo, comparando respuestas con el Qwen2.5-32B-Instruct original para analizar sesgos de alineacion y mecanismos de negativa.
- Evaluacion de tecnicas de abliteration: util para medir el impacto de la eliminacion de direcciones de rechazo sobre capacidades generales (razonamiento, codigo) usando el control KL como referencia.
- Generacion de contenido creativo sin restricciones tematicas: escritura de ficcion, guiones o narrativa que aborde temas sensibles sin filtros de rechazo, en un entorno controlado de investigacion.
- Red teaming y pruebas de robustez: empleo como modelo adversario para generar prompts y respuestas que permitan entrenar clasificadores de seguridad o evaluar sistemas de moderacion.
- Despliegue local con llama.cpp u Ollama: al estar en GGUF, puede ejecutarse en estaciones de trabajo con GPU de consumo para experimentacion offline y privada.
- Analisis de sesgos y comportamiento en ingles: estudio de como un modelo de 32B sin alineacion de rechazo responde a peticiones de diversa indole, con fines academicos.
- Prototipado de asistentes conversacionales en entornos de investigacion donde se requiere control total sobre el comportamiento del modelo y no se depende de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 54,7 GB, lo que sugiere cuantizaciones de 4 a 8 bits. En Q4_K_M se estima un peso de aproximadamente 19-20 GB; en Q8_0, alrededor de 34-35 GB; en FP16, unos 65 GB.
- GPU recomendadas: para cuantizaciones Q4, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q8, se requiere A100 40 GB, H100 o dos GPU de 24 GB.
- Cabe en GPU de consumo: si, en cuantizaciones Q4 y Q5 en GPUs de 24 GB; en Q8 no cabe en una sola GPU de consumo.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta ollama presente), y servidores compatibles con GGUF; vLLM y TGI requeririan conversion a safetensors, no incluida en este repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-32B-Instruct-heretic1x-general-kl0.1-GGUF (este) | 32,8B | no disponible | Apache 2.0 | GGUF | Abliterated, acceso restringido |
| Qwen2.5-32B-Instruct (original) | 32,8B | 131.072 (segun documentacion de Qwen) | Apache 2.0 | safetensors, GGUF | Alineado, con rechazos |
| Qwen2.5-Coder-32B-Instruct | 32,8B | 131.072 (segun documentacion de Qwen) | Apache 2.0 | safetensors, GGUF | Especializado en codigo |
| Modelos abliterated de 32B de otros autores | ~32B | variable | variable | GGUF | Alternativas de investigacion sin censura |

Los datos del Qwen2.5 original y del Coder se incluyen como referencia de la familia; no se dispone de benchmarks comparativos especificos de este derivado en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos implica que puede generar contenido danino, ofensivo o ilegal; no es apto para produccion orientada al publico sin moderacion externa.
- Riesgo de alucinacion: heredado del modelo base; el proceso de abliteration puede degradar ligeramente la coherencia y el razonamiento.
- Idiomas: la model card declara solo ingles; el rendimiento en castellano no esta verificado y podria ser inferior al del base multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el autor y la plataforma no ofrecen garantias sobre el comportamiento del modelo; la responsabilidad legal recae en el desplegador.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la redistribucion automatica.
- Contexto: no se confirma la longitud de contexto efectiva de este derivado; no asumir los 131.072 tokens del base sin verificacion.
- Tool calling y agentes: no confirmados; no disenar pipelines que dependan de function calling sin probarlo antes.
- Fecha de creacion en la model card (2026-11-13): dato anomalo que puede indicar error de metadatos o repositorio de investigacion; verificar antes de confiar en la cronologia.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que el proceso de abliteration haya preservado las capacidades del base.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-heretic1x-general-kl0.1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-heretic1x-general-kl0.1
- Qwen2.5-32B-Instruct (modelo original): https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
