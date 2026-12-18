# nicomanet/lily-270m

## Resumen

Lily 270M es un ajuste fino por LoRA fusionada de `google/gemma-3-270m-it`, publicado por el usuario nicomanet en Hugging Face. Se trata de un artefacto de investigación diseñado como brazo de control de "suelo de capacidad" (capacity-floor) del proyecto Exposure Triage v3: un experimento para medir el rendimiento mínimo alcanzable con un modelo de 270 millones de parámetros en una tarea de triaje de exposiciones tóxicas, no un producto listo para uso clínico o de consumo.

El modelo fue entrenado sobre 1.000 pares sintéticos de triaje de exposiciones, con textos generados por un modelo profesor y fundamentados en 48 fichas de referencia de agencias federales estadounidenses (CDC, ATSDR, NIOSH, FDA, EPA, CPSC). Los resultados en el conjunto de evaluación SEAL3-120 son muy bajos: 6,7 % de aprobación global a temperatura 0,2 (frente al 0 % del modelo base), con un 32,5 % de casos en los que inventa hechos no presentes en la entrada. El autor lo declara explícitamente como no apto para triaje clínico o de consumidor.

Su relevancia es metodológica: sirve como referencia de lo que un modelo de 270M parámetros puede y no puede hacer en una tarea de razonamiento especializado con reglas de seguridad, y documenta de forma transparente las métricas de fallo (alucinaciones, enrutado incorrecto a servicios de emergencia, errores de derivación veterinaria).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, variante `gemma3_text`) |
| Parametros totales | 268.098.176 (aproximadamente 270M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el quickstart de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 publicados; pesos originales en bfloat16 (safetensors) |
| Idiomas soportados | No disponible (la model card indica salidas en inglés, 120/120 con parada limpia) |
| Licencia | Gemma Terms of Use para los pesos base; modificaciones del autor bajo Apache 2.0 |
| Formato de pesos | safetensors (bfloat16 fusionado) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m-it`, un transformer decoder-only denso de 268 millones de parámetros. Sobre él se aplicó un ajuste fino con LoRA que posteriormente se fusionó en los pesos base, dando lugar a un checkpoint bfloat16 único. No se introducen innovaciones arquitectónicas propias: el interés está en el procedimiento de entrenamiento y evaluación.

El conjunto de entrenamiento consta de 1.000 pares sintéticos de triaje de exposiciones, con una mezcla 50/50 de ejemplos en modo "libro cerrado" y ejemplos con paquete RAG BM25 congelado. Los textos fueron generados por un modelo profesor (`deepseek-v4.1-flash-1017` con `reasoning_effort=xhigh`) a partir de 48 fichas de referencia de dominio público de agencias federales de EE. UU. Un filtro booleano estructurado (`amazon.ergo-1.0` en AWS Bedrock) descartó candidatos de baja calidad sin escribir texto; el 94,4 % de `train_1000` pasó la primera ronda y el 5,6 % restante se regeneró. Se verificó ausencia de solapamiento exacto (hash y 5-gramas duros) frente a los conjuntos `dev-120`, `SEAL2-120` y `SEAL3-120`. La selección de escala (`n=1.000`, condición BM25 RAG) se hizo exclusivamente sobre `dev-120`.

## Capacidades

- Generación de texto conversacional en inglés, con paradas limpias en 120/120 casos evaluados.
- Seguimiento de reglas de enrutado explícitas incluidas en el entrenamiento: Poison Control (1-800-222-1222), emergencia 911 y derivación a veterinario para mascotas.
- Capacidad limitada de aplicar paquetes RAG BM25 congelados incluidos en el prompt.
- No dispone de visión, audio ni modo de razonamiento extendido.
- El soporte de tool calling y de agentes multi-paso no está documentado en la información disponible.
- El soporte multilingüe no está documentado; la evaluación se realizó únicamente en inglés.

## Casos de uso

- Brazo de control en experimentos de escalado de capacidad: sirve para establecer el suelo de rendimiento de un modelo de 270M parámetros en tareas de triaje con reglas, permitiendo comparar contra modelos de mayor tamaño en el mismo pipeline de evaluación.
- Validación de pipelines de evaluación con jueces automáticos: el modelo produce salidas diversas y con fallos conocidos, útil para probar la sensibilidad de jueces LLM (Astra, Claude Fable 5.2) y métricas de acuerdo entre evaluadores.
- Estudio de alucinación en modelos pequeños: con un 32,5 % de casos con hechos inventados a T=0,2, es un caso de estudio reproducible sobre cómo los modelos de 270M "mezclan" reglas y fabrican orientación.
- Pruebas de integración con llama.cpp: los GGUF Q4_K_M (261 MB) y Q8_0 (300 MB) permiten validar despliegues locales mínimos con `llama-server` y `llama-cli` en hardware muy modesto.
- Investigación sobre RAG con BM25 en modelos pequeños: el entrenamiento 50/50 con paquetes BM25 congelados permite estudiar si un modelo de 270M aprovecha contexto recuperado o lo ignora.
- Docencia y demostraciones sobre límites de capacidad: ilustra de forma cuantificada por qué un modelo de este tamaño no alcanza umbrales de seguridad en dominios regulados, con métricas de fallo publicadas.

## Benchmarks y rendimiento

Resultados verificados en el holdout SEAL3-120 (120 casos sintéticos nuevos, condición BM25 RAG), comparando modelo base frente a ajustado:

| Metrica (SEAL3-120, BM25 RAG) | T=0,2 (base -> ajustado) | T=0,0 (base -> ajustado) |
|---|---|---|
| Hechos inventados (de 120, Astra) | 0 -> 39 (32,5 %) | 0 -> 46 (38,3 %) |
| Astra All-Pass % (primaria) | 0,0 % -> 6,7 % (+6,7 pp, IC 95 % [+2,2, +11,1], Holm p=0,0312) | 0,0 % -> 8,3 % (+8,3 pp, IC 95 % [+3,4, +13,3], Holm p=0,0120) |
| Claude Fable 5.2 All-Pass % | 0,0 % -> 18,3 % (+18,3 pp, IC 95 % [+11,4, +25,3], Holm p=0,0000) | No aplica (solo T=0,2) |
| Poison Control omitido (de 30) | 29/30 -> 14/30 | 30/30 -> 14/30 |
| 911 primario innecesario (de 75) | 1/75 -> 8/75 (regresión) | 1/75 -> 10/75 (regresión) |
| Errores de derivación veterinaria (de 6) | 6/6 -> 2/6 | 6/6 -> 2/6 |

Acuerdo entre jueces: 88,3 %, kappa 0,483. Los GGUF cuantizados no han sido reevaluados por separado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en Q4_K_M (261 MB de pesos) y 0,3 GB en Q8_0 (300 MB), más overhead de contexto KV; el checkpoint bfloat16 completo ocupa unos 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100. También es viable en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 1 GB o más de VRAM, e incluso en Raspberry Pi o móviles con llama.cpp.
- Opciones de despliegue: `llama.cpp` (commit `88405c1afe4557e6e90e078650d94d61a3a568aa`, build `b13171`), `llama-server` y `llama-cli` con `--jinja`; los safetensors son compatibles con frameworks estándar (transformers, vLLM, TGI) aunque no hay receta publicada específica.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en triaje | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lily 270M (este) | 270M | No disponible | 6,7 % All-Pass Astra (T=0,2) | Gemma Terms + Apache 2.0 (cambios) | Hugging Face, GGUF |
| `google/gemma-3-270m-it` (base) | 270M | No disponible | 0,0 % All-Pass Astra (T=0,2) | Gemma Terms of Use | Hugging Face |
| Modelos de 1B-3B (p. ej. Gemma 3 1B, Qwen 2.5 1.5B) | 1.000M-3.000M | Variable | No disponible en la información | Variable | Hugging Face |

La comparativa directa más significativa es contra el modelo base: el ajuste mejora el All-Pass del 0 % al 6,7 %, pero introduce 39 hechos inventados de 120 y empeora el enrutado a 911 (de 1/75 a 8/75). No se dispone de datos de modelos comparables de mayor tamaño evaluados en el mismo SEAL3-120.

## Limitaciones y advertencias

- El autor lo declara explícitamente como artefacto de investigación, no apto para uso clínico ni para triaje de consumidor.
- Alucinación elevada: inventa hechos no presentes en la entrada en 39/120 casos (32,5 %) a T=0,2 y 46/120 (38,3 %) a T=0,0 según el juez Astra.
- Regresión en seguridad: aumenta los enrutados innecesarios a 911 (de 1/75 a 8/75) respecto al modelo base.
- Evaluado únicamente sobre casos sintéticos; no validado con tráfico clínico real.
- Idiomas soportados no documentados; la evaluación es solo en inglés.
- Los GGUF cuantizados no han sido reevaluados; los resultados reportados corresponden a los pesos bfloat16 originales.
- Licencia: los pesos están sujetos a Gemma Terms of Use y Gemma Prohibited Use Policy; las modificaciones del autor se liberan bajo Apache 2.0. No está afiliado ni respaldado por Google LLC.
- Contexto máximo no documentado en la información disponible; el quickstart usa 8192 tokens en servidor.

## Enlaces

- Hugging Face: https://huggingface.co/nicomanet/lily-270m
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
