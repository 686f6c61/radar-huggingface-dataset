# Rasha1975/unsloth-Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B es un modelo de lenguaje de la familia Qwen 3.5, publicada por Alibaba (equipo Qwen), de aproximadamente 9.197 millones de parametros (9,2 mil millones). Esta ficha concreta, Rasha1975/unsloth-Qwen3.5-9B-GGUF, es una conversion no oficial a formato GGUF realizada por un tercero (Rasha1975) empleando las herramientas de Unsloth, pensada para su uso con llama.cpp y llama-cpp. El modelo se distribuye ademas con un proyector multimodal (mmproj), lo que indica que la variante original incluye capacidades de vision-lenguaje.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de ~9B con vision en hardware de consumo mediante cuantizacion GGUF (se ofrece Q4_K_M y F16 para el proyector). Sin embargo, al tratarse de una conversion de terceros con cero descargas y cero likes en el momento del registro, la trazabilidad es limitada: no se documentan la licencia, los idiomas ni los datos de entrenamiento en la model card.

La informacion disponible sobre arquitectura, contexto, dataset de entrenamiento y benchmarks es muy escasa; esta ficha se limita a reflejar lo que consta en los metadatos y la model card, marcando explicitamente como "no disponible" todo aquello que no se ha podido verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5); detalles no disponibles |
| Parametros totales | 9.197.093.888 (9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (proyector mmproj) y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo original Qwen3.5-9B en la documentacion proporcionada. Por el recuento de parametros (9,2 B) y la presencia de un fichero `mmproj` (proyector multimodal), se infiere que la variante original es un modelo vision-lenguaje con un codificador de imagen conectado al decoder de texto, pero no se confirma el tipo de atencion, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El proceso de conversion a GGUF se realizo con las herramientas de Unsloth, que generan pesos compatibles con llama.cpp. La model card solo documenta dos ficheros: `Qwen3.5-9B.F16-mmproj.gguf` (proyector multimodal en precision completa) y `Qwen3.5-9B.Q4_K_M.gguf` (pesos del modelo cuantizados a 4 bits, variante K_M). No se aportan datos sobre el numero de tokens de entrenamiento, la mezcla del corpus ni innovaciones tecnicas especificas.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Procesamiento de imagenes y texto combinados (etiqueta `vision-language-model` y presencia de proyector mmproj), ejecutable con `llama-mtmd-cli`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de plantillas de chat mediante el flag `--jinja` de llama.cpp.
- Razonamiento, codigo y matematicas: no confirmado en la informacion disponible.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local de un modelo vision-lenguaje de ~9B en equipos de sobremesa: gracias a la cuantizacion Q4_K_M, el modelo puede ejecutarse en GPUs de consumo con llama.cpp, lo que permite prototipar aplicaciones multimodales sin depender de la nube.
- Descripcion automatica de imagenes en pipelines offline: usando `llama-mtmd-cli` con el proyector mmproj, se pueden generar pies de foto o descripciones para catalogos de imagenes en entornos sin conectividad.
- Asistente conversacional integrado en herramientas de escritorio: la etiqueta `conversational` y la compatibilidad con plantillas Jinja permiten montar un chat multi-turno sobre llama.cpp en aplicaciones locales.
- Extraccion de informacion de capturas de pantalla o documentos escaneados: la combinacion de vision y texto permite transcribir y resumir contenido visual en flujos de trabajo internos.
- Evaluacion y experimentacion con modelos Qwen 3.5: al ser una conversion GGUF, sirve para comparar el comportamiento del modelo frente a otras variantes antes de comprometerse con un despliegue en produccion.
- Prototipado rapido de asistentes con soporte de endpoints: la etiqueta `endpoints_compatible` sugiere que puede exponerse mediante una API compatible con el formato de endpoints, util para integrarlo en aplicaciones existentes.
- Base para fine-tuning o destilacion: al estar disponible en F16 para el proyector y Q4_K_M para los pesos, puede servir como punto de partida para experimentos de adaptacion, aunque la falta de licencia clara limita el uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M, el fichero de pesos ocupa aproximadamente 5-6 GB; sumando el proyector mmproj en F16 y el contexto, se estiman entre 6 y 8 GB de VRAM para uso basico.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 para despliegues de mayor volumen.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando Q4_K_M; en 6 GB puede requerir offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli), Ollama (previa importacion del GGUF), servidores compatibles con llama.cpp; vLLM y TGI no se confirman para este formato.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (esta conversion GGUF) | 9,2 B | no disponible | Si (mmproj) | no disponible | GGUF en HF (repo de terceros) |
| Qwen2.5-VL-7B | 7 B aprox. | no disponible en esta ficha | Si | no disponible en esta ficha | Amplia en HF |
| Llama 3.2 11B Vision | 11 B aprox. | no disponible en esta ficha | Si | no disponible en esta ficha | Amplia en HF |

No se dispone de datos de rendimiento comparativo (benchmarks) en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Repositorio de terceros con cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Idiomas no documentados: se desconoce el soporte real multilingue.
- Longitud de contexto no documentada: riesgo de truncamiento en conversaciones largas o documentos extensos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; sin benchmarks publicados no se puede estimar su magnitud.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original; el impacto en tareas de vision no esta medido.
- Solo se ofrecen dos ficheros (F16 del proyector y Q4_K_M de los pesos): no hay variantes Q5, Q8 ni otras opciones de cuantizacion.
- Al ser una conversion no oficial, no hay garantia de que los pesos coincidan exactamente con la version publicada por el equipo Qwen.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rasha1975/unsloth-Qwen3.5-9B-GGUF
- Unsloth (herramienta de conversion): https://github.com/unslothai/unsloth
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
