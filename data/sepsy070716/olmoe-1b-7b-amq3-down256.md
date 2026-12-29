# sepsy070716/OLMoE-1B-7B-AMQ3-Down256

## Resumen

OLMoE-1B-7B-AMQ3-Down256 es un checkpoint cuantizado del modelo OLMoE-1B-7B de AllenAI, publicado por el usuario sepsy070716 bajo el identificador `amq3.olmoe-full.v1`. Se trata de la primera version oficial del formato de cuantizacion AMQ 3.0 orientada a Apple Silicon, distribuida en formato MLX y con kernels Metal propios (incluidos en el directorio `runtime/amq3/` del repositorio). El objetivo del checkpoint es reducir el peso en disco manteniendo capacidad: ocupa 3.715.943.408 bytes (3,46 GiB), 53,49 MB menos que el baseline de referencia.

El modelo base es OLMoE-1B-7B, un transformer Mixture-of-Experts con 6.900 millones de parametros totales y aproximadamente 1.300 millones activos por token, segun la documentacion del modelo original. El checkpoint incluye configuracion y tokenizador, por lo que es directamente cargable en `mlx_lm` en equipos con Apple Silicon.

Su relevancia radica en que demuestra un flujo de cuantizacion especifico para MoE (con scripts de escalado por bloque MLP y capas down) que reporta simultaneamente mejor velocidad, menor memoria pico y mejor puntuacion en dos benchmarks de razonamiento que el baseline sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (OLMoE), cuantizada con AMQ 3.0 sobre MLX/Metal |
| Parametros totales | No verificados en la ficha de Hugging Face; el modelo base OLMoE-1B-7B declara 6.900 millones |
| Parametros activos | Aproximadamente 1.300 millones segun el modelo base OLMoE-1B-7B |
| Longitud de contexto | No disponible (el benchmark reportado se ejecuta con contexto de 1K tokens) |
| Tipos de cuantizacion | AMQ 3.0 (`amq3`), con variante `down256` documentada en el nombre del repo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` en formato MLX (libreria `mlx`, tags `apple-silicon`, `metal-kernel`) |
| Tamano del repositorio | 3,7 GB (checkpoint de 3.715.943.408 bytes) |

## Arquitectura y entrenamiento

La arquitectura de partida es OLMoE-1B-7B, un transformer de tipo Mixture-of-Experts que activa una fraccion reducida de sus parametros por token. Sobre esa base, el checkpoint aplica cuantizacion AMQ 3.0 con un pipeline especifico para MLX en Apple Silicon: el repositorio incluye `kernels.py`, `package.py`, `prefill.py`, `scale_down.py`, `scale_mlp.py`, `eval_mlp.py` y `ram_guard.py`, lo que indica que el proceso de cuantizacion ajusta escalas de forma separada en las proyecciones MLP y en las proyecciones *down* del bloque de expertos, y lleva control de memoria durante la conversion (`ram_guard.py`).

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el autor del checkpoint realizo fine-tuning adicional o ajuste posterior. Tampoco hay evidencia de RLHF o DPO especificos de este checkpoint. Los scripts incluidos ademas de cuantizacion son de profiling y evaluacion, no de entrenamiento.

## Capacidades

- Generacion de texto autoregresiva sobre la base OLMoE, cargable con la libreria MLX.
- Razonamiento de sentido comun y conocimiento general: valores reportados en OpenBookQA (500 ejemplos) y CommonsenseQA (256 ejemplos).
- Ejecucion en Apple Silicon mediante kernels Metal propios incluidos en el repositorio.
- Soporte de prompt largo en prefill, con un benchmark medido a 1K de contexto.
- No se han documentado capacidades de vision, audio, tool calling, agentes, modo de razonamiento explicito ni multilingue en la informacion disponible.
- No se menciona en la model card el uso de etiquetas think ni de modos de pensamiento extendido.

## Casos de uso

- Ejecucion local de un LLM de 1.300 millones de parametros activos en Mac con Apple Silicon: el checkpoint permite levantar un asistente de texto sin GPU discreta, dentro de 3,853 GiB de memoria pico MLX medidas a 1K de contexto.
- Prototipado de aplicaciones MLX en CPU/GPU unificada: al ser un checkpoint MLX nativo, se puede integrar directamente en scripts con `mlx_lm` sin pasos intermedios de conversion.
- Razonamiento breve sobre preguntas de conocimiento: los resultados de OpenBookQA (149 de 211 normalizado) y CommonsenseQA (143 de 124 normalizado) lo hacen util para respuestas cortas en tareas de sentido comun cuando la latencia importa.
- Evaluacion de cuantizacion de MoE: los scripts `scale_mlp.py`, `scale_down.py` y `eval_mlp.py` pueden reutilizarse para reproducir la metodologia AMQ 3.0 en otros modelos OLMoE.
- Generacion de texto de baja latencia en entorno local: 65,90 tok/s en decodificacion y 0,995 s de primer token lo colocan como opcion viable para chatbots con respuestas cortas en estacion de trabajo Mac.
- Despliegue con presupuesto de memoria ajustado: el checkpoint ahorra 53,49 MB frente al baseline y reduce el pico a 3,853 GiB, util para Mac con 16 GB compartidos donde varios procesos compiten por memoria.
- Servicio interno de completado de documentos: con contexto de 1K medido y sin necesidad de red, encaja en flujos de autocompletado y resumen de parrafos en entornos on-premise.

## Benchmarks y rendimiento

Los resultados publicados por el autor en `benchmarks/release-down256-verify.json` son los siguientes:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 3.715.943.408 bytes (3,46 GiB), 53,49 MB menos que el baseline |
| Throughput de decodificacion | 65,90 tok/s |
| Primer token (TTFT) | 0,995 s |
| Memoria pico MLX (contexto 1K) | 3,853 GiB |
| OpenBookQA (500) | 149 (normalizado: 211) |
| CommonsenseQA (256) | 143 (normalizado: 124) |

No se han publicado en la informacion disponible comparaciones numericas contra el baseline en los benchmarks MMLU, HumanEval, GSM8K ni similares; el autor solo afirma una mejora cualitativa en calidad, velocidad y memoria frente al baseline.

## Requisitos de hardware

- Entorno objetivo: Apple Silicon con MLX y kernels Metal; la model card y los tags `apple-silicon` y `metal-kernel` lo indican explicitamente.
- Memoria pico medida por el autor: 3,853 GiB a contexto de 1K tokens, lo que cabe en Mac con 8 GB unificados, aunque con margen reducido.
- Peso en disco: 3.715.943.408 bytes (aproximadamente 3,5 GB en el archivo `model.safetensors`, 3,7 GB totales con el repositorio).
- Hardware de referencia recomendado: Mac con chip de la serie M (M1 en adelante); no se especifica el modelo concreto con el que se obtuvieron las mediciones.
- Despliegue: libreria `mlx` / `mlx_lm`; no se han documentado variantes GGUF ni soporte oficial para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Rendimiento reportado: 65,90 tok/s de decodificacion y 0,995 s de TTFT, medidos por el autor en un entorno Apple Silicon no especificado.
- GPU discreta NVIDIA o AMD: no aplicable en el estado actual del repositorio, al ser un checkpoint MLX.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Rendimiento reportado |
|---|---|---|---|---|---|
| OLMoE-1B-7B (AllenAI) | 6.900M / aprox. 1.300M | No disponible | Apache 2.0 | safetensors (PyTorch) | Baseline de referencia |
| OLMoE-1B-7B-AMQ3-Down256 (este) | No verificado en ficha / aprox. 1.300M activos | No disponible (medido a 1K) | Apache 2.0 | safetensors MLX | 65,90 tok/s, TTFT 0,995 s, pico 3,853 GiB, OpenBookQA 149, CommonsenseQA 143 |
| Mixtral 8x7B | 46.700M / aprox. 12.900M | No disponible | Apache 2.0 | safetensors, GGUF | No disponible en esta busqueda |

La unica alternativa directamente comparable es el OLMoE original sin cuantizar, del que este checkpoint declara ser un 53,49 MB mas compacto. El resto de modelos comparables en tamano y familia no tienen datos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es un checkpoint cuantizado especifico de MLX: no es directamente cargable en entornos PyTorch, vLLM, llama.cpp ni TGI sin conversion adicional no documentada.
- Los datos de parametros de la ficha de Hugging Face aparecen como no verificados; los valores de 6.900 millones totales y 1.300 millones activos provienen del modelo base OLMoE, no de una medicion del checkpoint.
- Los benchmarks reportados son muy reducidos (500 y 256 ejemplos) y de un solo checkpoint; no son representativos de calidad general.
- No se ha documentado la longitud de contexto soportada por la version cuantizada; solo hay medicion a 1K, por lo que no debe asumirse contexto mayor.
- No existen datos sobre sesgos, riesgo de alucinacion, idiomas o comportamiento multilingue para este checkpoint concreto.
- El autor del repositorio es un usuario individual (`sepsy070716`), con 0 descargas y 0 likes en el momento de la ficha; no hay respaldo de una organizacion.
- Los scripts `runtime/amq3/` deben revisarse antes de ejecutarlos en produccion, ya que el control de memoria (`ram_guard.py`) sugiere que el proceso de cuantizacion o de carga puede consumir memoria significativa.
- La licencia Apache 2.0 es permisiva y permite uso comercial, pero no hay terminos adicionales documentados por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sepsy070716/OLMoE-1B-7B-AMQ3-Down256
- Modelo base OLMoE-1B-7B (AllenAI): https://huggingface.co/allenai/OLMoE-1B-7B-0924
- Articulo OLMoE: no disponible
- Repositorio MLX: no disponible
- Demos o espacios asociados: no disponibles
