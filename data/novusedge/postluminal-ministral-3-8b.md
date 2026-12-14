# NovusEdge/postluminal-ministral-3-8b

## Resumen

Postluminal: Ministral 3 8B es un ajuste fino (finetune) del modelo Ministral-3-8B-Instruct-2512-BF16 de Mistral AI, desarrollado por NovusEdge para la White Circle Halo Competition. Su tarea es muy concreta: portar shaders de fragmentos GLSL de Shadertoy (de una sola pasada) a shaders `canvas_item` de Godot 4. El modelo se entrenó con Halo, el toolkit de post-entrenamiento de White Circle, y forma parte de un pipeline que renderiza el shader original y el port con Mesa llvmpipe para comparar píxeles y validar el resultado.

El modelo resuelve un problema de traducción de código entre dos lenguajes de shading con semánticas distintas, una tarea en la que los modelos generalistas fallan con frecuencia. Según la model card, el modelo base acierta al primer intento en el 27,3% de los ítems frescos (n=1.800), mientras que Postluminal alcanza el 99,9% al primer intento y el 100,0% en hasta tres intentos. En shaders reales (Set 3, n=21) pasa del 9,5% del base al 81,0% al primer intento.

Arquitectura transformer de 8.918.026.240 parámetros, licencia Apache 2.0, idioma inglés y formato safetensors (con una versión GGUF publicada aparte). Es un modelo de nicho, pensado para integrarse en un harness de evaluación con vLLM y tool calling, no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3), ajuste fino de Ministral-3-8B-Instruct-2512-BF16 |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configurado en el comando de servicio con `--max-model-len 16384`) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; existe una version GGUF para llama.cpp y Ollama |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en el repo NovusEdge/postluminal-ministral-3-8b-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer decoder-only de Mistral AI con 8.918.026.240 parámetros. El ajuste fino se realizó con Halo, el toolkit de post-entrenamiento de White Circle, sobre dos datasets propios: NovusEdge/postluminal-ports y NovusEdge/postluminal-evalsets. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible.

La innovación principal no está en la arquitectura, sino en el bucle de entrenamiento y evaluación: cada port generado se compila y renderiza con Mesa llvmpipe, se compara píxel a píxel con el render del shader original y los errores de compilación y render se realimentan al modelo (hasta tres intentos). El harness que ejecuta el modelo, inyecta los errores y juzga el resultado vive en el repositorio postluminal. El modelo está preparado para tool calling con el parser `mistral` de vLLM (`--enable-auto-tool-choice --tool-call-parser mistral`), lo que permite integrarlo en el bucle de corrección del harness.

## Capacidades

- Generación de código especializada en GLSL (fragment shaders de Shadertoy) y en el lenguaje de shaders de Godot 4 (`canvas_item`).
- Traducción single-pass de shaders entre ambos lenguajes, incluyendo la adaptación de uniforms, coordenadas y funciones integradas.
- Tool calling / function calling, con soporte del parser `mistral` en vLLM.
- Razonamiento multi-paso dentro del harness: recibe errores de compilación y render y corrige el port en intentos sucesivos (hasta tres).
- Capacidades de código generales heredadas del modelo base Ministral 3 8B Instruct.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Portado automatizado de shaders de Shadertoy a Godot 4: el modelo traduce el fragment shader original a un `canvas_item` de Godot y el harness valida el resultado renderizando ambos con llvmpipe y comparando píxeles. Es el caso de uso principal y para el que fue entrenado.
- Migración de catálogos de shaders existentes: un estudio con una biblioteca de shaders en GLSL puede procesarlos en lote con el harness y obtener ports validados, con una tasa de éxito del 99,9% al primer intento en ítems frescos.
- Integración en pipelines de CI/CD de arte: el modelo se puede servir con vLLM y llamar desde un job que compile y renderice cada port, bloqueando la fusión si la comparación de píxeles falla.
- Corrección de ports fallidos de un conversor basado en reglas: la model card muestra que aplicar Postluminal sobre los fallos del conversor eleva la tasa de éxito al 95,2% en shaders reales, por lo que encaja como segunda etapa de un pipeline híbrido.
- Herramienta de asistencia para artistas técnicos: dado un shader que no compila en Godot, el modelo propone un port y el harness devuelve los errores de compilación para que el modelo itere, reduciendo el trabajo manual de depuración.
- Evaluación comparativa de modelos de código en tareas de traducción entre lenguajes de shading: el harness y los evalsets publicados permiten reproducir la comparación entre el modelo base, Postluminal y modelos frontera con métricas pareadas.

## Benchmarks y rendimiento

Tasas de éxito (pass rate) con intervalo de Wilson al 95%, según la model card:

| Sistema | Items frescos (n=1.800) | Set 2, escritos por profesor (n=200) | Set 3, shaders reales dentro del presupuesto (n=21) |
|---|---|---|---|
| Conversor basado en reglas | 62,3% (60,1-64,5) | 89,5% (84,5-93,0) | 57,1% (36,5-75,5) |
| Modelo base, primer intento | 27,3% (25,3-29,4) | 31,5% (25,5-38,2) | 9,5% (2,6-28,9) |
| Modelo base, hasta 3 intentos | 45,6% (43,3-47,9) | 49,5% (42,6-56,4) | 19,0% (7,7-40,0) |
| Postluminal, primer intento | 99,9% (99,7-100,0) | 98,5% (95,7-99,5) | 81,0% (60,0-92,3) |
| Postluminal, hasta 3 intentos | 100,0% (99,8-100,0) | 98,5% (95,7-99,5) | 95,2% (77,3-99,2) |
| Conversor y luego Postluminal sobre sus fallos | 99,7% (99,3-99,9) | 98,0% (95,0-99,2) | 95,2% (77,3-99,2) |

Cambio pareado en los mismos ítems (pass_at_1, bootstrap pareado al 95%):

| Set | Items pareados | Base | Postluminal | Cambio (puntos) |
|---|---|---|---|---|
| fresh-s1 | 600 | 28,0% | 99,8% | +71,8 (+68,2 a +75,5) |
| fresh-s2 | 600 | 27,2% | 100,0% | +72,8 (+69,2 a +76,3) |
| fresh-s3 | 600 | 26,7% | 100,0% | +73,3 (+69,8 a +76,8) |
| set2 | 200 | 31,5% | 98,5% | +67,0 (+60,5 a +73,5) |
| set3 (dentro de presupuesto) | 21 | 9,5% | 81,0% | +71,4 (+47,6 a +90,5) |
| set4 | 525 | 59,6% | 95,8% | +36,2 (+32,2 a +40,4) |
| fresh (total) | 1.800 | 27,3% | 99,9% | +72,7 (+70,6 a +74,7) |

Referencia abierta: gpt-6.2-sol (OpenAI, 2026-12-06) obtuvo 100,0% (200/200) en los primeros 200 ítems de fresh-s1 y 100,0% (21/21) en Set 3 dentro de presupuesto, con 16.000 tokens de salida frente a los 4.096 del resto de modelos y un coste de 3,49 USD.

## Requisitos de hardware

- VRAM estimada: con pesos en BF16 (17,9 GB de repo) se necesitan aproximadamente 18-20 GB de VRAM para los pesos, más el espacio para caché KV con contexto de 16.384 tokens; con cuantización GGUF de 8 bits o 4 bits el requisito baja considerablemente, aunque la model card no publica cifras exactas.
- GPU recomendadas: la model card cita H100 y H200 para el harness de evaluación (imagen `hopper-1.3.0`), y el servicio con vLLM funciona en cualquier GPU con suficiente VRAM.
- Cabe en GPU de consumo: en BF16 es ajustado para una RTX 4090 de 24 GB (posible con contexto reducido); con la versión GGUF cuantizada es viable en GPUs de 12-16 GB.
- Opciones de despliegue: vLLM (comando documentado con `--max-model-len 16384 --enable-auto-tool-choice --tool-call-parser mistral`), llama.cpp y Ollama mediante el repo GGUF, y transformers como librería base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tasa de éxito (primer intento, ítems frescos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Postluminal: Ministral 3 8B | 8,9 B | 16.384 | 99,9% (n=1.800) | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8,9 B | no disponible en la información | 27,3% (n=1.800) | Apache 2.0 | Hugging Face |
| Conversor basado en reglas | no aplica | no aplica | 62,3% (n=1.800) | no disponible | Incluido en el harness de postluminal |
| gpt-6.2-sol (OpenAI) | no disponible | no disponible | 100,0% (n=200, fresh-s1) | propietaria | API de OpenAI |

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente para portar shaders GLSL de Shadertoy a Godot 4; su rendimiento en tareas generales de código o texto no está evaluado y probablemente sea inferior al del modelo base.
- Idioma: solo inglés según la model card; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Dependencia del harness: las métricas de éxito se obtienen con el bucle de renderizado y realimentación de errores; sin ese bucle, la tasa de éxito al primer intento en shaders reales es del 81,0% (n=21), con un intervalo de confianza amplio.
- Riesgo de alucinación: como todo modelo generativo de código, puede producir shaders sintácticamente válidos pero visualmente incorrectos; la validación por comparación de píxeles es imprescindible en producción.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero al entrenarse solo con datos de shaders podría degradarse en otros dominios.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Ministral 3 8B también es Apache 2.0 según los metadatos, por lo que no hay restricciones adicionales conocidas.
- Fecha de creación (2026-12-08) y solo 2 descargas: ecosistema muy reciente y poca validación externa; conviene tratar los resultados como preliminares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NovusEdge/postluminal-ministral-3-8b
- Versión GGUF: https://huggingface.co/NovusEdge/postluminal-ministral-3-8b-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio Halo (rama competition): https://github.com/whitecircle/halo/tree/competition
- Harness postluminal: https://github.com/NovusEdge/halo/tree/work/postluminal
- Dataset de ports: https://huggingface.co/datasets/NovusEdge/postluminal-ports
- Dataset de evaluación: https://huggingface.co/datasets/NovusEdge/postluminal-evalsets
