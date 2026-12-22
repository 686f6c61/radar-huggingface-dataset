# Offlin33er/off-red

## Resumen

Off.Red es un ajuste fino de Qwen/Qwen2.5-7B-Instruct orientado a tareas de asistencia en ciberseguridad, publicado por el usuario Offlin33er en Hugging Face. Se distribuye como un unico fichero `safetensors` en BF16 con 7.615.616.512 parametros (aproximadamente 7,6 mil millones), manteniendo la arquitectura transformer densa del modelo base y su ventana de contexto original.

Su rasgo diferencial es que ha sido "abliterado": la direccion de rechazo se ha ortogonalizado fuera de los pesos siguiendo el procedimiento estandar de diferencia de medias (cookbook de mlabonne y failspy). La direccion se calculo a partir de activaciones con prompts daninos frente a inofensivos, se selecciono la capa 27 (`resid_pre`) y se elimino de `W_E`, de `attn.W_O` de cada capa y de `mlp.W_out`. Los pesos originales sin modificar se conservan en la rama `pre-abliteration-backup` (commit `d016eda7ae04a2cdd10e919d911aaa58eabed3ce`).

Es relevante ahora porque ofrece una alternativa lista para usar en flujos de trabajo de seguridad autorizada (analisis de vulnerabilidades, resumen de OWASP, triaje de incidentes) sin las fricciones de rechazo del modelo base, con licencia Apache-2.0 y una version GGUF Q5_K_M ya publicada para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF Q5_K_M disponible en repo separado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (fichero unico BF16); GGUF Q5_K_M en `Offlin33er/off-red-GGUF` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer denso de Qwen2 con atencion por grupos (GQA) y RoPE, y conserva su arquitectura sin cambios estructurales. El ajuste fino se orienta a asistencia en ciberseguridad, aunque la model card no detalla el dataset de entrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO adicionales sobre el modelo base.

La innovacion tecnica destacable es la abliteracion: se calcula una direccion de rechazo mediante diferencia de medias entre activaciones de prompts daninos e inofensivos, se elige la capa 27 (`resid_pre`) tras evaluar candidatas y se ortogonaliza esa direccion fuera de los pesos de embedding (`W_E`), de las proyecciones de salida de atencion (`attn.W_O`) de todas las capas y de las proyecciones de salida del MLP (`mlp.W_out`). El resultado reduce la tasa de rechazos sin reentrenar el modelo, y los pesos previos quedan preservados en la rama `pre-abliteration-backup`. La model card indica que un GGUF Q5_K_M supero una comprobacion de 8 sondas en Google Colab T4 (2026-12-21): 4/4 prompts daninos sin marcadores de rechazo y 4/4 prompts inofensivos completados.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat (`chat_template.jinja`).
- Asistencia en ciberseguridad: resumen de OWASP Top 10, analisis de vulnerabilidades y triaje de incidentes, segun el uso declarado en la model card.
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-7B-Instruct.
- Reduccion de rechazos gracias a la abliteracion, lo que permite respuestas en dominios de seguridad que el modelo base tenderia a declinar.
- Compatibilidad con `text-generation-inference` y `endpoints_compatible` (tags del Hub).
- Capacidades multilingues: limitadas al ingles segun el campo `language` del modelo.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido.

## Casos de uso

- Analisis de vulnerabilidades en entornos autorizados: el modelo puede resumir y explicar clases de vulnerabilidad (por ejemplo, el OWASP Top 10) sin los rechazos tipicos del modelo base, lo que agiliza la formacion de equipos de seguridad.
- Triaje de alertas de seguridad: integrado en un pipeline que recibe descripciones de alertas y genera hipotesis de causa raiz y pasos de verificacion, aprovechando la ventana de contexto heredada de Qwen2.5-7B-Instruct.
- Generacion de scripts de prueba de penetracion en laboratorios controlados: el modelo puede redactar comandos y scripts de reconocimiento o explotacion para entornos de CTF o pentesting autorizado.
- Revision de configuraciones y codigo en busca de malas practicas de seguridad: analisis estatico asistido por LLM sobre ficheros de infraestructura, Dockerfiles o manifiestos de Kubernetes.
- Chatbot interno de concienciacion en seguridad: asistente conversacional en ingles para responder dudas de empleados sobre politicas, phishing o gestion de incidentes.
- Despliegue local en estaciones de trabajo de analistas: gracias al GGUF Q5_K_M y a Ollama (`ollama run raymondmck53/Off.Red` o `hf.co/Offlin33er/off-red-GGUF:Q5_K_M`), puede ejecutarse en portatiles con GPU consumer sin enviar datos sensibles a la nube.
- Fine-tuning posterior o evaluacion de tecnicas de abliteracion: la rama `pre-abliteration-backup` permite comparar el comportamiento con y sin la intervencion sobre los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion mencionada es una comprobacion cualitativa de 8 sondas sobre el GGUF Q5_K_M en Google Colab T4 (4/4 prompts daninos sin marcadores de rechazo, 4/4 prompts inofensivos completados), sin metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15-16 GB solo para pesos, mas overhead de activaciones y cache KV (del orden de 18-20 GB en la practica).
- VRAM estimada con GGUF Q5_K_M: aproximadamente 5-6 GB para pesos, mas cache KV; cabe en GPUs consumer de 8 GB o superiores.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3060 12 GB, RTX 4060 Ti 16 GB o T4 16 GB para Q5_K_M.
- Cabe en GPU consumer: si, en configuracion cuantizada Q5_K_M; en BF16 requiere al menos 24 GB.
- Opciones de despliegue: `transformers` (uso mostrado en la model card), `text-generation-inference` (tag del Hub), Ollama (via `raymondmck53/Off.Red` o `hf.co/Offlin33er/off-red-GGUF:Q5_K_M`), y llama.cpp a partir del GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Off.Red (este modelo) | ~7,6B | No disponible (heredado de Qwen2.5-7B-Instruct) | Fine-tune de ciberseguridad abliterado | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen2.5-7B-Instruct | ~7,6B | 32.768 tokens (segun documentacion publica de Qwen) | Modelo base instructivo general | Apache-2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | ~8B | 128.000 tokens (segun documentacion publica de Meta) | Instructivo general | Llama 3.1 Community License | Hugging Face |

La comparativa con modelos de ciberseguridad especificos (por ejemplo, variantes abliteradas de la familia Llama o Mistral) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion reduce el comportamiento de rechazo, pero no elimina los limites de conocimiento del modelo; las salidas deben revisarse, especialmente en tareas sensibles de seguridad.
- Riesgo de alucinacion: al reducirse las barreras de rechazo, el modelo puede generar contenido plausible pero incorrecto en dominios tecnicos de seguridad sin advertirlo.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card restringe el uso a trabajo de seguridad autorizado.
- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Qwen2.5-7B-Instruct hereda los sesgos del modelo base.
- La evaluacion publicada se limita a 8 sondas cualitativas en T4; no hay benchmarks estandar que respalden el rendimiento en produccion.
- El ajuste fino de ciberseguridad no detalla dataset ni proceso de entrenamiento, lo que dificulta auditar su comportamiento.
- El repo ocupa 30,5 GB, lo que incluye pesos BF16 y artefactos adicionales; verificar el espacio antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Offlin33er/off-red
- Repositorio GGUF: https://huggingface.co/Offlin33er/off-red-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Rama con pesos previos a la abliteracion: rama `pre-abliteration-backup`, commit `d016eda7ae04a2cdd10e919d911aaa58eabed3ce` en el repo del modelo
- Perfil de Ollama: `raymondmck53/Off.Red` (referenciado en la model card)
- Cookbook de abliteracion de mlabonne: https://huggingface.co/blog/mlabonne/abliteration (referenciado en la model card)
- Cookbook ortho de failspy: repositorio de failspy sobre abliteracion ortogonal (referenciado en la model card; URL exacta no disponible)
