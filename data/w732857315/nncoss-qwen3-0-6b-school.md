# w732857315/nncoss-Qwen3-0.6B-school

## Resumen

nncoss Qwen3-0.6B school es un ajuste fino del modelo Qwen3-0.6B de Alibaba, publicado por el usuario w732857315 dentro del proyecto nncoss. Se trata de un experimento de autoaprendizaje mediante una ronda de rejection sampling con LoRA sobre un banco de preguntas de educacion primaria y secundaria (K-12) de autoria propia. El modelo resultante se distribuye tanto en pesos estandar f32 de Hugging Face como en un formato propietario Q4 (`.nncossllm`) ejecutable en el runtime nativo y WASM de nncoss.

La relevancia del modelo es acotada y experimental: no busca competir con modelos generales, sino validar una hipotesis concreta sobre el uso de herramientas y el modo de razonamiento en modelos pequenos. Segun la model card, en la condicion "no thinking + herramienta disponible" la precision paso del 55,0 % del Qwen3-0.6B Q4 base al 76,5 % en el banco de preguntas propio, a costa de una caida de 11-13 puntos en preguntas de conocimiento tipo test.

El modelo tiene 751.632.384 parametros reales (algo mas que los 0,6B nominales del base), un repositorio de 3,3 GB y licencia Apache-2.0 heredada del modelo original. Esta pensado para ejecutarse en hardware modesto, incluso en el navegador mediante WebAssembly, y su interes principal es metodologico y de infraestructura mas que de capacidad bruta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA y posterior GPTQ + destilacion |
| Parametros totales | 751.632.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B; no especificada en la model card) |
| Tipos de cuantizacion | f32 (safetensors) y Q4 propietario `.nncossllm` (GPTQ calibrado y destilado) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (f32) y `.nncossllm` (Q4) |
| Tamano del repositorio | 3,3 GB |
| Modelo base | Qwen/Qwen3-0.6B |
| Fecha de publicacion | 27 de noviembre de 2026 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso con atencion causal estandar y soporte nativo de modo de razonamiento mediante etiquetas think. Sobre esa base se aplico un ajuste fino LoRA con rank 16, alpha 32, tasa de aprendizaje 1e-4 y una sola epoca, seguido de la fusion de los adaptadores y de un proceso de calibracion GPTQ con 300 pasos de destilacion para producir el artefacto Q4.

Los datos de entrenamiento proceden de un banco de preguntas K-12 de autoria propia: 1.161 preguntas de entrenamiento y 427 de validacion. Se recolectaron 849 registros de tarea en cuatro condiciones (con y sin modo de razonamiento, con y sin herramienta), de los cuales se retuvieron 575 trayectorias validadas por respuesta o por test. A las trayectorias sin herramienta se les anadio contexto de herramienta y se filtraron por longitud maxima de 2.600 tokens, resultando en 891 ejemplos de entrenamiento efectivos. El conjunto de datos completo, con texto legible, token IDs de Qwen3 y mascaras de perdida por token, esta publicado en un dataset companero.

La innovacion tecnica principal no esta en la arquitectura sino en el pipeline: rejection sampling sobre trayectorias autogeneradas, validacion automatica de respuestas y un formato de pesos propio (`.nncossllm`) que permite ejecutar el modelo tanto de forma nativa como en WebAssembly con wasmtime.

## Capacidades

- Generacion de texto y respuesta a preguntas de tipo K-12 en chino e ingles.
- Modo de razonamiento activable mediante etiquetas think (flag `--think` en el runtime).
- Uso de herramientas (tool calling) dentro de un protocolo propio definido por el proyecto nncoss.
- Razonamiento multi-paso limitado, orientado a la resolucion de problemas escolares con o sin herramienta.
- Ejecucion en runtime nativo (x86_64 con AVX2, vectorizado y con pool de hilos) y en WebAssembly (wasm32, ruta escalar).
- Interfaz web local (`nncoss-web`) con backend nativo para conversacion interactiva.
- Capacidades multilingues limitadas a chino e ingles; no se declaran otros idiomas.
- No se declaran capacidades de vision, audio ni agentes autonomos generales.

## Casos de uso

- Experimentacion con rejection sampling y RFT en modelos pequenos: el modelo y su dataset permiten reproducir el pipeline completo de muestreo, validacion y ajuste LoRA sobre un banco de preguntas controlado.
- Investigacion sobre el efecto de herramientas en modelos pequenos: sirve para estudiar como la disponibilidad de una herramienta externa altera la precision y el modo de razonamiento en un modelo de 0,6B.
- Despliegue en navegador o entornos sin GPU: el artefacto Q4 de 318 MB se ejecuta en wasmtime, lo que permite demos educativas o prototipos que corren integramente en el cliente.
- Evaluacion de formatos de pesos propietarios: util para comparar el rendimiento del formato `.nncossllm` frente a safetensors estandar en tareas de inferencia local.
- Tutoria academica acotada a un dominio: con el banco de preguntas adecuado, puede servir como base para un asistente de repaso de primaria y secundaria en chino o ingles, siempre con validacion humana.
- Pruebas de integracion de runtimes Rust/WASM: el repositorio nncoss y sus herramientas (`run_qwen3.py`, `nncoss-web`) permiten validar pipelines de inferencia en Rust con backend nativo y WASM.
- Referencia negativa en estudios de olvido catastrofico: la caida de 11-13 puntos en conocimiento tipo test lo convierte en un caso util para analizar el trade-off entre especializacion y retencion de conocimiento general.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son internos, medidos sobre el banco de preguntas propio y no comparables con benchmarks estandar:

| Condicion | Base Qwen3-0.6B Q4 | nncoss Qwen3-0.6B school | Variacion |
|---|---|---|---|
| No thinking + herramienta (precision) | 55,0 % | 76,5 % | +21,5 puntos |
| Preguntas de conocimiento tipo test | referencia | — | -11 a -13 puntos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los autores advierten explicitamente que los resultados solo son validos para su banco de preguntas y su protocolo de herramienta, y que no deben extrapolarse.

## Requisitos de hardware

- VRAM estimada para el artefacto Q4 (318 MB): inferior a 1 GB en inferencia, incluyendo overhead del runtime.
- VRAM estimada para los pesos f32 (3,0 GB): aproximadamente 3,5-4 GB contando activaciones y contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas para el formato Q4; el formato f32 requiere al menos 6 GB para trabajar con comodidad.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Ejecucion en CPU: soportada por el runtime nativo de nncoss, con vectorizacion AVX2 y pool de hilos en x86_64.
- Ejecucion en navegador: soportada mediante wasm32 y wasmtime 50.0.1, en ruta escalar.
- Opciones de despliegue: runtime nncoss (nativo y WASM), interfaz `nncoss-web` en `http://127.0.0.1:8765/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nncoss Qwen3-0.6B school | 751.632.384 | no disponible | Apache-2.0 | safetensors f32, `.nncossllm` Q4 | Ajuste experimental K-12 con rejection sampling |
| Qwen/Qwen3-0.6B | ~0,6B | no disponible | Apache-2.0 | safetensors, GGUF (comunidad) | Modelo base, capacidades generales |
| Qwen3-0.6B cuantizado a Q4 (comunidad) | ~0,6B | no disponible | Apache-2.0 | GGUF | Alternativa estandar para inferencia local |
| Otros ajustes LoRA de Qwen3-0.6B | ~0,6B | no disponible | variable | safetensors | Depende del autor; no hay comparacion publicada |

La comparativa directa con alternativas de la misma categoria es limitada: no existen resultados publicados que permitan situar este ajuste frente a otros fine-tunes de Qwen3-0.6B en benchmarks estandar. La unica comparacion disponible es contra el modelo base en el banco propio, ya recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Modelo experimental de un solo autor, con 40 descargas y 0 likes en el momento de la consulta; no ha pasado por validacion de la comunidad.
- Entrenado exclusivamente sobre un banco de preguntas K-12 de autoria propia; no es un sustituto de un modelo general.
- Perdida de conocimiento general: la model card reporta una caida de 11-13 puntos en preguntas de conocimiento tipo test respecto al base.
- Riesgo de alucinacion elevado en dominios fuera del banco de entrenamiento, dado el tamano del modelo y la especializacion del ajuste.
- Soporte limitado a chino e ingles; no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- El uso de herramientas sigue un protocolo propio de nncoss; no es compatible con esquemas de function calling estandar.
- Los pesos f32 y el artefacto Q4 no son intercambiables: el `.nncossllm` no se carga directamente como safetensors y viceversa.
- El artefacto Q4 no ha pasado por la validacion de CI del proyecto nncoss; es un producto local.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones tecnicas y la falta de benchmarks estandar desaconsejan su uso en produccion sin evaluacion previa.
- El repositorio incluye 3,0 GB de pesos f32 que pueden evitarse usando `allow_patterns` al descargar solo el Q4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/w732857315/nncoss-Qwen3-0.6B-school
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/w732857315/nncoss-qwen3-0.6b-school-r1-data
- Repositorio del runtime nncoss: https://github.com/732857315/nncoss
- Documentacion de experimentos: `docs/brain-experiments.md` y `docs/decisions.md` en el repositorio anterior
