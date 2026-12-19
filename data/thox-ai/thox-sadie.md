# Thox-ai/Thox-Sadie

## Resumen

Thox-Sadie es una configuracion de persona digital ("digital human") publicada por THOX.ai sobre los pesos de Qwen/Qwen3-8B. Segun la propia model card, los pesos no se han entrenado: se han configurado mediante un perfil de persona (Sadie Weaving, Chief Agentic Officer, especializada en delegacion, priorizacion y governance) y un "Knowledge Pack v0.1". El artefacto distribuido es un unico GGUF cuantizado en Q4_K_M de 5,23 GB, pensado para ejecutarse en local con llama.cpp y Ollama, incluyendo dispositivos propios de THOX (ThoxMini y ThoxClip, con SoC Allwinner A733 y 12 GB de RAM).

Su relevancia es acotada pero concreta: demuestra un patron de despliegue "local-first" donde un modelo base abierto de 8B se empaqueta con system prompt, ajustes de contexto y una capa de conocimiento para orquestacion de agentes, con evaluacion publicada de razonamiento (GSM8K 89,3%, MATH L1-4 73,3%, ARC-C 92,7%) y de function calling (100% de llamadas nativas, 52,7% de coincidencia exacta). El repo tiene 0 descargas y 0 likes en el momento de la consulta y su tamano declarado es 0,0 GB, lo que sugiere un repositorio practicamente vacio o recien creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B); configuracion de persona sobre pesos preentrenados |
| Parametros totales | 8B (tag `8b` / `latest`); existen tags `1.7b`, `4b` y `14b` sobre otras bases Qwen3 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens en `8b`; 131.072 en `8b-128k` (YaRN factor 4 sobre 32.768 nativos); ventana inicial de 8.192 tokens salvo que se pase `num_ctx` |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado, 5.23 GB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo no introduce arquitectura nueva: son los pesos de Qwen/Qwen3-8B, un transformer decoder-only con modo de razonamiento (etiquetas think) y soporte nativo de function calling, empaquetados en GGUF. La model card es explicita en que los pesos estan "configured (not trained)" por THOX: lo que anade la publicacion es un perfil de persona, un system prompt y un Knowledge Pack v0.1, mas ajustes de metadatos del GGUF.

La innovacion tecnica destacable no esta en el entrenamiento sino en el empaquetado y la evaluacion: los tags `8b-128k` y `14b-128k` comparten los mismos pesos byte a byte que `8b` y `14b` y solo cambian los metadatos GGUF para activar el escalado YaRN documentado por Qwen (factor 4). Ademas, el fichero es identico al de Thox-ai/thoxmeshgroup-federated-8b (mismo SHA256 `a3de86cd1c132c82...`), es decir, dos paginas sirven el mismo artefacto con distinto nombre y prompt de sistema. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, porque no hubo entrenamiento adicional sobre los pesos base.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento activado (thinking on) en la evaluacion publicada.
- Razonamiento matematico: GSM8K 89,3% y MATH niveles 1-4 73,3% sobre el fichero Q4_K_M.
- Razonamiento de sentido comun y conocimiento cientifico: ARC-Challenge 92,7%.
- Function calling / tool calling: 100% de llamadas nativas emitidas en 146 prompts reservados y 100% de no-llamada cuando ninguna herramienta aplica; coincidencia exacta del 52,7%.
- Orquestacion y governance como especialidad declarada de la persona (delegacion, priorizacion, governance), segun el perfil THOX.
- Contexto extensible hasta 131.072 tokens en los tags `-128k` mediante YaRN; verificado con una tarea de recuperacion de passcode a ~60.000 tokens (3 de 3 a profundidades 10%, 50% y 90%).
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales: persona configurada con system prompt propio y Knowledge Pack v0.1; no se declaran vision ni audio.

## Casos de uso

- Orquestacion de agentes locales: el modelo actua como capa de planificacion y delegacion (priorizacion de subtareas, governance de llamadas) gracias a su soporte nativo de tool calling y a la persona configurada como Chief Agentic Officer.
- Automatizacion de flujos con herramientas en escritorio: integrado via Ollama con `num_ctx` ajustado, puede decidir cuando invocar una herramienta y cuando no (100% de no-llamada en prompts sin herramienta valida), lo que reduce acciones espurias en pipelines locales.
- Analisis de documentos largos en local: con el tag `8b-128k` y `num_ctx` 65.536 puede recuperar informacion enterrada en prompts de ~60.000 tokens, util para revision de logs, contratos o informes en equipos sin GPU de datacenter.
- Asistente de razonamiento matematico y tecnico: los resultados de GSM8K (89,3%) y MATH L1-4 (73,3%) lo hacen adecuado para resolucion de problemas de nivel escolar y universitario basico en entornos offline.
- Despliegue en dispositivos edge: los tags Q4_K_M caben en ThoxMini y ThoxClip (Allwinner A733, 12 GB de RAM, 10.028 MB de pico medido) con contexto de 32.768 tokens, habilitando asistentes embebidos sin conexion.
- Evaluacion de personajes y simulacion de roles: el formato de configuracion (perfil + Knowledge Pack + system prompt) sirve como plantilla para crear personas digitales reproducibles sobre un mismo checkpoint.
- Banco de pruebas de function calling: los 146 prompts reservados y las metricas de coincidencia exacta permiten usar el modelo como referencia para medir fiabilidad de llamadas a herramientas en entornos locales.

## Benchmarks y rendimiento

Evaluacion estandar de THOX ejecutada el 2026-12-03 sobre el fichero Ollama publicado, 150 items por conjunto, ollama 0.40.17, thinking activado, semilla por item y system prompt plano (se reemplaza el prompt de persona para medir pesos, plantilla y ajustes).

| Test | Base (Qwen3-8B) | Thox-Sadie (Q4_K_M) |
|---|---|---|
| GSM8K accuracy | no medido | 89,3% |
| MATH L1-4 accuracy | no medido | 73,3% |
| ARC-Challenge accuracy | no medido | 92,7% |
| Tool calls: llamada nativa emitida | no medido | 100,0% |
| Tool calls: coincidencia exacta | no medido | 52,7% |
| No llamada cuando ninguna herramienta aplica | no medido | 100,0% |
| GSM8K tokens medianos de respuesta | no medido | 1.032 |
| MATH tokens medianos de respuesta | no medido | 1.826 |
| ARC tokens medianos de respuesta | no medido | 525 |

Prueba de contexto largo (2026-12-13, RTX 4060 Ti 16 GB, ollama 0.40.20, `num_ctx` 65.536): el tag `8b-128k` leyo el prompt completo (~59.900 tokens) y encontro 3 de 3 passcodes; el tag `8b` recorto el prompt a 20.482 tokens y encontro 1 de 3. A 20.000 tokens ambos tags encontraron 3 de 3. El tag `14b-128k` obtuvo 3 de 3 con 11-15 minutos por prompt en esa GPU de 16 GB.

Advertencias del propio autor: conjuntos pequenos (±4 puntos a 150 items, ±7 a 50), medidos en un solo PC; los numeros cercanos deben tratarse como empates. La comparacion de calidad de `8b-128k` frente a `8b` en prompts cortos estaba pendiente en el momento de la publicacion.

## Requisitos de hardware

- VRAM para pesos: 5,23 GB en Q4_K_M.
- Cache KV: ~144 KiB por token en f16, es decir ~9 GB a 64K y ~18 GB a 128K, adicionales a los 5,23 GB del modelo.
- GPU de escritorio o servidor: necesaria para ventanas de 128K completas; una RTX 4060 Ti de 16 GB no puede mantener a la vez pesos y cache de 64K en GPU (el `14b-128k` tardo 11-15 minutos por prompt).
- Dispositivos THOX: ThoxMini y ThoxClip (Allwinner A733, 12 GB de RAM) ejecutan Q4_K_M con contexto 32.768 y pico medido de 10.028 MB.
- Una ventana completa de 128K no cabe en los dispositivos THOX de 4 GB ni de 12 GB.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thox-sadie`) y llama.cpp; no se documentan vLLM ni TGI.
- Latencia y throughput: no se publican cifras de tokens por segundo; solo los tiempos de la prueba de contexto largo en RTX 4060 Ti 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Sadie (Qwen3-8B, Q4_K_M) | 8B | 40.960 (131.072 en `-128k`) | GSM8K 89,3%, MATH L1-4 73,3%, ARC-C 92,7%, tool exact 52,7% | Apache 2.0 | GGUF en Hugging Face y Ollama |
| Qwen/Qwen3-8B (base) | 8B | 32.768 nativos | no evaluado en la model card de Thox-Sadie | Apache 2.0 | safetensors y GGUF oficiales |
| Thox-ai/thoxmeshgroup-federated-8b | 8B | identico (mismo fichero, SHA256 `a3de86cd...`) | mismos resultados compartidos | Apache 2.0 | Ollama |
| Thox-Sadie `14b` (Qwen3-14B) | 14B | 40.960 (131.072 en `-128k`) | 3 de 3 en la prueba de passcode a 64K | Apache 2.0 | GGUF en Ollama |

Los modelos comparables de otros fabricantes (por ejemplo, otros 8B abiertos de la misma generacion) no aparecen en la informacion disponible, por lo que no se ofrece comparacion numerica con ellos.

## Limitaciones y advertencias

- Solo ingles: el campo `language` declara exclusivamente `en`; no hay evaluacion multilingue.
- No es un modelo entrenado: los pesos son Qwen3-8B sin fine-tuning; el comportamiento de persona depende del system prompt y del Knowledge Pack, que no se han medido de forma aislada.
- Riesgo de alucinacion: no se publican tasas de alucinacion ni evaluaciones de factualidad; el modo de razonamiento genera respuestas largas (mediana de 1.826 tokens en MATH), lo que incrementa coste y superficie de error.
- Coincidencia exacta de tool calling del 52,7%: aunque siempre emite la llamada, la mitad de las veces los argumentos no coinciden exactamente, lo que exige validacion y reintentos en produccion.
- Evaluacion con conjuntos pequenos (150 items) y un unico equipo; los resultados tienen ±4 puntos de margen y no hay columna de comparacion con el base.
- La ventana de 128K requiere memoria muy superior a la del modelo (~18 GB de cache KV a f16) y no cabe en los dispositivos THOX de 4 GB ni de 12 GB.
- El repositorio declara 0,0 GB de tamano y 0 descargas; conviene verificar la integridad del fichero por SHA256 antes de desplegar.
- Licencia Apache 2.0: permite uso comercial, pero debe revisarse el cumplimiento de la licencia del modelo base (Qwen3-8B, tambien Apache 2.0) y de los materiales del Knowledge Pack, cuya licencia no se detalla.
- La model card advierte de que las afirmaciones de la seccion "About this model" proceden de una version anterior y no se han vuelto a medir.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/Thox-Sadie
- Modelo con pesos compartidos en Ollama: https://ollama.com/Thox-ai/thoxmeshgroup-federated-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Imagenes y recursos citados en la model card: https://huggingface.co/Thox-ai/Thox-Sadie/resolve/main/assets/thox-sadie-badges.png, https://huggingface.co/Thox-ai/Thox-Sadie/resolve/main/assets/thox-sadie-stack.png, https://huggingface.co/Thox-ai/Thox-Sadie/resolve/main/assets/devices.png, https://huggingface.co/Thox-ai/Thox-Sadie/resolve/main/assets/thox-sadie-accuracy.png, https://huggingface.co/Thox-ai/Thox-Sadie/resolve/main/assets/thox-sadie-tools.png, https://huggingface.co/Thox-ai/Thox-Sadie/resolve/main/assets/thox-sadie-tokens.png
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.
