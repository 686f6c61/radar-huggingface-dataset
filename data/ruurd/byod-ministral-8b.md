# Ruurd/BYOD-Ministral-8B

## Resumen

BYOD-Ministral-8B es un modelo de lenguaje de difusión discreta enmascarada (masked discrete diffusion) obtenido a partir de mistralai/Ministral-8B-Instruct-2410 mediante adaptación con LoRA. Lo desarrolla el usuario Ruurd Kuiper y se publica como demostración del método BYOD (Build Your Own DLM), descrito en el paper arXiv:2610.41574, que propone convertir modelos autorregresivos ya entrenados en modelos de difusión de lenguaje de forma eficiente, sin reentrenar desde cero.

El modelo conserva la arquitectura transformer y el recuento de parámetros del Ministral-8B original (8 000 millones aproximados, dato no confirmado en la información disponible), pero sustituye la generación causal por un proceso de denoising bidireccional: predice en paralelo las posiciones enmascaradas de la respuesta y las refina iterativamente durante un número fijo de pasos. La adaptación se realiza con adaptadores LoRA de rango 1024 sobre las proyecciones query y value, que después pueden fusionarse con el modelo base, de modo que el incremento de parámetros es temporal.

Es relevante porque demuestra que es posible reutilizar pesos autorregresivos existentes para obtener generación no secuencial (paralela e iterativa), un paradigma que puede reducir la latencia de decodificación en respuestas largas y abrir vías de investigación sobre DLMs sin coste de preentrenamiento completo. El repositorio (2,0 GB) contiene únicamente el checkpoint `best` del experimento `ministral-8b-mask`, no una variante cuantizada, y su uso previsto es la investigación, no producción de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión discreta enmascarada (masked discrete diffusion), derivado de un transformer autorregresivo mediante LoRA |
| Parametros totales | 8B aproximados (heredados de Ministral-8B-Instruct-2410; no confirmado en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El repositorio contiene el checkpoint sin cuantizar; la API de inferencia admite `quantization="none"` y otras opciones no detalladas |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados en la model card) |
| Licencia | mrl-0.1 (Mistral Research License 0.1), sujeta además a los terminos del modelo base |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamano del repositorio | 2,0 GB |
| Libreria | peft |
| Token de mascara | `<?>` |
| Pasos de denoising | Configurables (64 en el ejemplo de la model card) |

## Arquitectura y entrenamiento

La arquitectura parte del transformer decoder de Ministral-8B-Instruct-2410, pero se modifica para denoising bidireccional: se entrenan adaptadores LoRA de rango 1024 sobre las proyecciones query y value, lo que permite que la atención opere en modo bidireccional sobre la secuencia de respuesta enmascarada. El modelo predice simultáneamente todas las posiciones enmascaradas y refina la salida de forma iterativa, con control de confianza (`confidence_guided`), desenmascaramiento permanente (`permanent_unmask`) y bloqueo de longitud (`block_length`). El token de máscara empleado es `<?>`.

El entrenamiento registra un máximo de 25 000 actualizaciones del optimizador en el experimento `ministral-8b-mask`; el archivo `resolved_config.json` del repositorio contiene la configuración exacta. No se detalla en la información disponible el volumen de tokens, la composición del dataset ni si hubo RLHF o DPO posteriores; al derivar de un modelo instruct, hereda el ajuste conversacional del base. La innovación principal es el propio método BYOD: convertir un modelo autorregresivo en DLM con un coste de adaptación acotado y con posibilidad de fusionar el adaptador, manteniendo el recuento de parámetros original.

## Capacidades

- Generación de texto conversacional mediante denoising iterativo, no mediante decodificación causal token a token.
- Generación paralela de posiciones enmascaradas con refinamiento sucesivo, lo que permite controlar el número de pasos (por ejemplo, 64) frente a la longitud de salida.
- Control de la generación mediante parámetros de muestreo: `temperature`, `top_k`, `seed`, `noise_level` y `max_new_tokens`.
- Mecanismos de desenmascaramiento guiado por confianza y desenmascaramiento proporcional, orientados a mejorar la calidad del refinamiento.
- Soporte de system prompt para condicionar el estilo de respuesta.
- Capacidades heredadas del modelo base (razonamiento, código, matemáticas, multilingüismo) no verificadas ni documentadas en la model card para esta variante.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la información disponible.

## Casos de uso

- Investigación en modelos de difusión de lenguaje: permite experimentar con generación no autorregresiva partiendo de pesos ya entrenados, sin coste de preentrenamiento, usando el código de `lad-generic`.
- Prototipado de decodificación paralela: útil para medir el compromiso entre número de pasos de denoising (por ejemplo, 64) y calidad de la respuesta en tareas de pregunta-respuesta corta.
- Evaluación comparativa AR frente a DLM: sirve como punto de partida para estudiar cómo se comporta un mismo modelo base bajo dos paradigmas de generación distintos.
- Generación de respuestas con control de confianza: el desenmascaramiento guiado por confianza permite analizar qué posiciones se resuelven antes y cómo afecta a la coherencia del texto.
- Docencia y divulgación: la demo en ZeroGPU facilita demostrar el funcionamiento de la difusión discreta sin infraestructura propia.
- Reproducción de experimentos: el checkpoint `best` y `resolved_config.json` permiten replicar el experimento `ministral-8b-mask` en entornos de investigación con GPU.
- Exploración de eficiencia en latencia: al predecir varias posiciones por paso, es un banco de pruebas para estudiar si la denoising reduce el número de pasos efectivos frente a la decodificación autorregresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint sin cuantizar ocupa 2,0 GB como adaptador LoRA, pero requiere cargar el modelo base Ministral-8B; en precisión completa se estiman del orden de 16 GB o más solo para pesos, más memoria para activaciones y el proceso iterativo de denoising (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: A100 o H100 para ejecución cómoda en precisión completa; la demo oficial funciona en ZeroGPU de Hugging Face.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU de consumo; la API de carga admite `quantization="none"` y otras opciones no detalladas, lo que podría facilitar el despliegue en menos VRAM.
- Opciones de despliegue: el método `generate()` causal estándar no es el sampler previsto; debe usarse la API de inferencia bidireccional de `lad-generic` (`load_hub_adapter_session` y `denoise`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; dependen del número de pasos de denoising, la longitud de bloque y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BYOD-Ministral-8B | 8B aprox. | no disponible | Difusion discreta (denoising) | mrl-0.1 | Hugging Face, demo ZeroGPU |
| mistralai/Ministral-8B-Instruct-2410 | 8B aprox. | no disponible | Autorregresivo causal | Mistral Research License | Hugging Face |
| Otros DLM de difusion discreta (p. ej. variantes de LLaDA o Diffusion-LM) | variable | no disponible | Difusion discreta | variable | Hugging Face / repositorios de investigacion |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada; los modelos DLM comparables no se detallan en la model card.

## Limitaciones y advertencias

- Modelo de investigación: el autor advierte explícitamente de que puede generar texto inexacto, repetitivo, sesgado o inseguro, y no debe usarse para decisiones de alto riesgo sin verificación independiente.
- Hereda los sesgos y limitaciones del modelo base Ministral-8B-Instruct-2410 y de sus datasets de entrenamiento.
- Riesgo de alucinación no cuantificado; no hay evaluaciones publicadas en la información disponible.
- El método `generate()` causal estándar no es el sampler previsto; usarlo produce resultados no representativos del modelo.
- Licencia mrl-0.1 (Mistral Research License), con restricciones para uso comercial; además, el adaptador queda sujeto a los términos del modelo base, cuyo acceso puede requerir aceptar licencia y usar un token de Hugging Face.
- Idiomas soportados y longitud de contexto no declarados para esta variante.
- Sin soporte documentado de tool calling ni de flujos agénticos.
- El repositorio contiene solo el adaptador LoRA (2,0 GB), no el modelo completo fusionado; es necesario descargar el base para ejecutarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ruurd/BYOD-Ministral-8B
- Paper BYOD: https://arxiv.org/abs/2610.41574
- Modelo base: https://huggingface.co/mistralai/Ministral-8B-Instruct-2410
- Demo ZeroGPU: https://huggingface.co/spaces/Ruurd/byod-ministral-8b
- Codigo de inferencia (lad-generic): https://github.com/RuurdKuiper/lad-generic
- Licencia MRL-0.1: https://mistral.ai/licenses/MRL-0.1.md
