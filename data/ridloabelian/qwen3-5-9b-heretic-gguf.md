# ridloabelian/Qwen3.5-9B-Heretic-GGUF

## Resumen

Qwen3.5-9B-Heretic-GGUF es la distribucion en formato GGUF del modelo Qwen3.5-9B-Heretic, una variante "abliterated" (decensored) del modelo base Qwen/Qwen3.5-9B de Alibaba Qwen, publicada por el usuario ridloabelian. El proceso de abliteracion se realizo de forma automatizada con la herramienta Heretic, que elimina selectivamente la direccion de rechazo en el espacio de activaciones, y los pesos resultantes se convirtieron a GGUF con llama.cpp (build b13097). El resultado es un modelo de ~8.950 millones de parametros que conserva la arquitectura y capacidades del original, pero con la tasa de rechazos reducida drasticamente.

La relevancia de esta ficha radica en dos factores. Primero, el modelo base Qwen3.5-9B es un transformer denso de ~9B parametros con soporte multimodal (pipeline image-text-to-text, con proyector de vision separado en el repo). Segundo, la version Heretic documenta metricas cuantitativas del proceso de abliteracion (2/100 rechazos en el dataset harmful_behaviors y divergencia KL de 0.1522 frente al modelo original en harmless_alpaca), lo que permite evaluar el compromiso entre supresion de rechazos y degradacion de capacidades.

El repo incluye tres artefactos: cuantizacion Q4_K_M (5,29 GB), cuantizacion Q8_0 (8,87 GB) y el proyector multimodal mmproj en F16 (0,86 GB). Esta pensado para inferencia local sin restricciones mediante Ollama o llama.cpp, con una ventana de contexto configurable (el ejemplo de la model card usa 32.768 tokens). La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-9B), con modulo de vision para entrada image-text-to-text |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Configurable en llama.cpp; el ejemplo de la model card usa 32.768 tokens (limite maximo del modelo base no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | Q4_K_M (5,29 GB), Q8_0 (8,87 GB); proyector vision en F16 (0,86 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base; repo GGUF de 16,1 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer denso de aproximadamente 8,95 mil millones de parametros. El repo declara el pipeline image-text-to-text y proporciona un proyector multimodal (mmproj) separado en F16, lo que indica que el modelo base incorpora un encoder de vision acoplado a la torre de lenguaje. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

La innovacion tecnica de esta variante es el proceso de abliteracion automatizada con Heretic. Heretic busca, mediante optimizacion multiobjetivo, una direccion de ablacion en el espacio de activaciones que minimice los rechazos sin degradar en exceso el comportamiento del modelo original. La model card reporta el "Pareto trial #44" seleccionado, con 2/100 rechazos en mlabonne/harmful_behaviors y una divergencia KL de 0,1522 medida sobre mlabonne/harmless_alpaca respecto al modelo sin modificar. Esos dos datasets se citan como material de calibracion/evaluacion del proceso. La conversion a GGUF se realizo con llama.cpp build b13097.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3.5-9B.
- Procesamiento de imagenes junto con texto (image-text-to-text) mediante el proyector mmproj incluido en el repo.
- Razonamiento y matematicas: capacidades propias del modelo base; no se aportan benchmarks especificos en la informacion disponible.
- Generacion de codigo: capacidad esperable del modelo base, aunque sin datos de evaluacion en esta ficha.
- Tool calling / function calling: no confirmado explicitamente para esta variante en la informacion proporcionada.
- Modo "thinking": la familia Qwen3 emplea etiquetas think; no se confirma en la informacion disponible si esta variante las conserva.
- Respuesta sin rechazos: la abliteracion reduce los rechazos a 2/100 en el conjunto de evaluacion, lo que habilita respuestas a peticiones que el modelo original rechazaria.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve para generar respuestas que el modelo original bloquearia, permitiendo a equipos de seguridad estudiar vectores de ataque, jailbreaks y comportamientos indeseados en un entorno controlado y local.
- Investigacion sobre alineacion y abliteracion: comparar las respuestas del modelo Heretic con las del Qwen3.5-9B original permite medir el efecto de la ablacion sobre sesgos, rechazos y calidad, usando la divergencia KL reportada como referencia.
- Inferencia local sin censura en estaciones de trabajo: con la cuantizacion Q4_K_M (5,29 GB) el modelo cabe en GPUs de consumo y se ejecuta con Ollama o llama.cpp sin depender de APIs externas.
- Procesamiento de documentos con imagenes: gracias al proyector multimodal, se pueden extraer y describir contenido de capturas, diagramas o formularios combinando texto e imagen en local.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o dialogos que aborden temas sensibles sin las restricciones del modelo alineado.
- Prototipado de asistentes conversacionales de contexto largo: con --ctx-size 32768 en llama-server se pueden mantener conversaciones extensas o analizar documentos largos en una sola sesion.
- Analisis de contenido sensible para moderacion: usar el modelo como generador de casos adversarios que alimenten clasificadores de moderacion o filtros de seguridad.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| Tasa de rechazos | 2/100 | mlabonne/harmful_behaviors |
| Divergencia KL vs. modelo original | 0,1522 | mlabonne/harmless_alpaca |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere aproximadamente 5,3 GB solo para los pesos, mas overhead de contexto KV; con 32k de contexto conviene reservar 8-10 GB. Q8_0 requiere unos 8,9 GB de pesos, por lo que se recomiendan 12-16 GB de VRAM.
- Proyector de vision: anade 0,86 GB en F16 cuando se procesan imagenes.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q8_0 con contexto amplio; RTX 4070/4080 o GPUs con 12-16 GB para Q4_K_M; A100/H100 solo si se busca throughput alto o despliegue multiusuario.
- Cabe en GPU de consumo: si, tanto Q4_K_M como Q8_0 en tarjetas de 12 GB o mas (Q8_0 con contexto moderado).
- Opciones de despliegue: Ollama (`ollama run hf.co/ridloabelian/Qwen3.5-9B-Heretic-GGUF:Q4_K_M`) y llama.cpp (`llama-server -hf ... --ctx-size 32768`). vLLM y TGI no soportan GGUF de forma nativa en este repo; requeririan los safetensors del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Rechazos | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen3.5-9B-Heretic-GGUF (este) | ~8,95B | Configurable (ej. 32k) | Si (mmproj) | 2/100 | Apache-2.0 | GGUF |
| Qwen/Qwen3.5-9B (base) | ~8,95B | No disponible | Si | Comportamiento alineado estandar | Apache-2.0 | Safetensors |
| ridloabelian/Qwen3.5-9B-Heretic | ~8,95B | No disponible | Si | 2/100 | Apache-2.0 | Safetensors |
| Otras variantes abliterated de la familia Qwen | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos de otros autores (p. ej. Llama o Mistral abliterated) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina el comportamiento de rechazo, pero no garantiza correccion factual: el riesgo de alucinacion persiste y puede aumentar en dominios donde el modelo original rechazaba por falta de conocimiento fiable.
- La divergencia KL de 0,1522 frente al original indica una degradacion medible de la distribucion de salida; puede traducirse en perdida de calidad en tareas generales, especialmente en las cuantizaciones mas agresivas.
- Ausencia de datos sobre sesgos: no se han publicado evaluaciones de sesgo en la informacion disponible.
- Idiomas soportados no documentados; el comportamiento multilingue puede diferir del modelo base.
- Uso comercial permitido por la licencia Apache-2.0, pero el contenido generado sin filtros puede infringir normativas locales; la responsabilidad recae en el usuario.
- La model card la destina explicitamente a investigacion, red-teaming e inferencia local sin restricciones; no se recomienda su despliegue en aplicaciones de cara al publico sin capas de moderacion adicionales.
- El contexto maximo real depende de la configuracion de llama.cpp y de la VRAM disponible; el valor de 32.768 tokens es solo un ejemplo de la model card.
- El soporte multimodal requiere cargar el mmproj por separado; algunos frontends (p. ej. ciertas versiones de Ollama) pueden no gestionarlo automaticamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ridloabelian/Qwen3.5-9B-Heretic-GGUF
- Modelo Heretic (safetensors): https://huggingface.co/ridloabelian/Qwen3.5-9B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- llama.cpp: https://github.com/ggml-org/llama.cpp
