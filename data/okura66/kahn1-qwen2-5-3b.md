# Okura66/Kahn1-Qwen2.5-3B

## Resumen

Kahn1-Qwen2.5-3B es un modelo de clasificación y decisión derivado de Qwen/Qwen2.5-3B-Instruct mediante un ajuste fino con LoRA y posterior fusión en un checkpoint independiente. Lo desarrolla Okura66 y se inspira en la obra de Daniel Kahneman *Thinking, Fast and Slow*: en lugar de generar texto autoregresivamente y parsear JSON, el modelo lee directamente los logits de tokens candidatos (`A`–`Z`, `yes`/`no`) para emitir una respuesta tipada. Esto elimina por construcción los errores de esquema (0,0 % declarado) y reduce la latencia a decenas de milisegundos.

El modelo expone tres primitivas tipadas: Choice (selección entre hasta 26 opciones con fallback), Score (clasificación ordinal con expectativa continua) y Noul (verificación binaria de afirmaciones). Está pensado para tareas de clasificación zero-shot, detección de intención, análisis de sentimiento ordinal y entailment, no para generación de texto libre. La versión v3 añade FEVER como fuente de entrenamiento para Noul y selecciona el checkpoint por exactitud equilibrada entre primitivas.

Con 3.085.938.688 parámetros y una ventana de contexto heredada de Qwen2.5-3B-Instruct, el modelo se posiciona como un motor de decisión ligero y calibrado para pipelines de producción donde importan la latencia y la fiabilidad estructural del output. Su licencia es qwen-research, lo que restringe el uso comercial sin autorización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con LoRA fusionado; salida por lectura de logits de tokens candidatos |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct; la model card no la explicita) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en, fr |
| Licencia | qwen-research (license: other) |
| Formato de pesos | safetensors |
| Tamano del repo | 18,5 GB |
| Capas | 28 |
| Precision de entrenamiento | bfloat16 |
| Libreria | transformers |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 28 capas en bfloat16, y se ajusta con LoRA (r=32, α=64, dropout 0,05) sobre las proyecciones q/k/v/o/gate/up/down. La pérdida es entropía cruzada sobre el token de respuesta único, con el prompt completamente enmascarado. El optimizador es Adafactor con lr 1e-4, schedule coseno y batch efectivo de 64. El checkpoint final (paso 900) se selecciona por exactitud equilibrada entre las tres primitivas sobre un conjunto de validación estratificado, no por NLL.

Los datos de entrenamiento son una mezcla estratificada de un tercio Choice, un tercio Score y un tercio Noul, compuesta por datasets públicos: NLI (incluido FEVER), clasificación de tópicos e intenciones y escalas de sentimiento. La aumentación incluye permutación y submuestreo de opciones (2–25), distractores entre datasets, exposición a fallback independiente, plantillas bilingües, inversión de escalas ordinales y plantillas de inversión de polaridad para Noul. La calibración de temperatura se reajusta sobre un split disjunto del entrenamiento (`calibration.json`); se descartó una etapa isotónica porque elevaba el ECE en la ablación.

La innovación clave es el reemplazo de la generación autoregresiva por lectura directa de logits sobre tokens de opción, combinada con debiasing de orden de opciones (k=3) y calibración de temperatura. Esto convierte al modelo en un motor de decisión "System 1" con latencia de milisegundos y errores de esquema imposibles por construcción.

## Capacidades

- Clasificación Choice: selección entre hasta 26 opciones (A–Z) más una opción de fallback, con probabilidades calibradas.
- Clasificación Score: niveles ordinales con expectativa continua, útil para sentimiento en escalas (por ejemplo, 5 niveles o 5 estrellas).
- Noul: verificación binaria de si un texto soporta una afirmación (entailment, fact-checking).
- Zero-shot: no requiere ejemplos por tarea; funciona con plantillas de prompt.
- Bilingüe inglés/francés en las plantillas de prompt.
- Salida tipada sin generación de tokens: 0,0 % de errores de esquema o tipado declarados.
- Soporte de vLLM con prefix caching para latencia de milisegundos.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo thinking: es un clasificador, no un generador.

## Casos de uso

- Detección de intención en atención al cliente: con Choice sobre las intenciones de un dominio (por ejemplo, 77 de Banking77), el modelo clasifica la consulta del usuario en milisegundos y devuelve una probabilidad calibrada que permite enrutar a un agente humano cuando la confianza es baja.
- Análisis de sentimiento en reseñas: con Score sobre 5 niveles, obtiene exactitud exacta del 52,35 % en SST-5 y un 95,16 % off-by-one, adecuado para dashboards de satisfacción donde el error de un nivel es tolerable.
- Moderación y verificación de afirmaciones: con Noul se comprueba si un texto soporta una afirmación (RTE 82,67 %, SciTail 65,00 %), útil como filtro previo en pipelines de fact-checking.
- Clasificación de tickets de soporte: Choice sobre categorías de producto o tipo de incidencia, con fallback para casos fuera de distribución; la calibración permite fijar umbrales de derivación.
- Enrutamiento de consultas en buscadores internos: Score o Choice para decidir la categoría de la consulta antes de recuperar documentos, aprovechando la latencia p50 de 36,4 ms en vLLM.
- Etiquetado automático de datasets: clasificación zero-shot de grandes volúmenes de texto (por ejemplo, reseñas de app stores) para preetiquetar y revisar después, con throughput de 21,7 q/s en una RTX 5070 Ti.
- Evaluación de respuestas en pipelines RAG: Noul para verificar si el contexto recuperado soporta la respuesta generada por otro modelo, como etapa de control de calidad.

## Benchmarks y rendimiento

Resultados sobre 14.663 instancias held-out, zero-shot, con checkpoint fusionado, debiasing de orden de opciones (k=3) y calibración de temperatura:

| Primitiva | Instancias | Exactitud | ECE | Brier |
|---|---:|---:|---:|---:|
| Choice | 6.050 | 90,94 % | 0,017 | 0,138 |
| Score | 6.210 | 51,45 % exacta | 0,097 | 0,604 |
| Noul | 2.403 | 67,04 % | 0,232 | 0,525 |

| Fuente | Tarea | Exactitud |
|---|---|---:|
| Banking77 (77 intenciones) | Choice | 91,09 % |
| MASSIVE (60 intenciones) | Choice | 90,79 % |
| SST-5 (5 niveles) | Score | 52,35 % exacta · 95,16 % off-by-one · Spearman ρ 0,834 · MAE 0,559 |
| Reseñas de app (5 estrellas) | Score | 50,95 % exacta · 86,45 % off-by-one · Spearman ρ 0,787 |
| RTE (entailment binario) | Noul | 82,67 % |
| SciTail (entailment científico) | Noul | 65,00 % |

Global: 70,30 % de exactitud, NLL 0,753, ECE 0,082, latencia p50 36,4 ms / p95 82,6 ms, 21,7 q/s en una RTX 5070 Ti con vLLM, k=3 y prefijo KV compartido por estado.

Comparativa con JEV (TypeSafe) sobre los mismos ítems:

| Benchmark | Kahn1 3B | JEV 1.13.0 |
|---|---:|---:|
| Held-out Kahn1, 14.663 ítems (JEV vía API) | 70,30 % | 73,20 % |
| · Choice / Score / Noul | 90,94 / 51,45 / 67,04 % | 94,46 / 52,01 / 74,45 % |
| Choice sobre todas las intenciones (77/60 opciones), 1.184 ítems | 68,4 % | 79,1 % |
| JevBench público, 231 ítems | 67,53 % | 86,58 % |
| · tier difícil (111 ítems) | 42,34 % | 72,97 % |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada; con 3.085.938.688 parámetros, en bfloat16 requiere aproximadamente 6,2 GB solo para pesos, más overhead de KV-cache y activaciones.
- GPU recomendadas: la model card reporta mediciones en una RTX 5070 Ti; por tamaño, cabe en GPU de consumo con 8–12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090), así como en A100/H100 para mayor throughput.
- Cabe en GPU de consumo: sí, según el tamaño del modelo y las mediciones reportadas en RTX 5070 Ti.
- Opciones de despliegue: vLLM (recomendado, con prefix caching), servidor propio `sysone serve` del repositorio de GitHub, y transformers. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: p50 36,4 ms, p95 82,6 ms y 21,7 q/s en una RTX 5070 Ti con vLLM, k=3 y prefijo KV compartido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kahn1-Qwen2.5-3B | 3,09 B | no disponible | 70,30 % global (held-out propio) | qwen-research | Hugging Face |
| JEV 1.13.0 (TypeSafe) | no disponible | no disponible | 73,20 % en el mismo held-out; 86,58 % en JevBench | no disponible | API |
| Kahn1-Qwen3.5-4B | no disponible | no disponible | JevBench 83,1 %, tier difícil 70,3 % | no disponible | Hugging Face |

No se dispone de datos de otros clasificadores comparables en la información proporcionada. La comparación con JEV es la única con ítems idénticos y muestra que JEV supera a Kahn1 en las tres primitivas.

## Limitaciones y advertencias

- Noul es la primitiva más débil: 67,04 % global y sobreconfianza en SciTail (ECE 0,25).
- La calibración se ajustó sobre la distribución de entrenamiento; hay que recalibrar en el dominio propio (`sysone calibrate`) antes de confiar en umbrales.
- SST-5 exacta (52,35 %) está cerca del techo de acuerdo humano (~55–60 %), por lo que mejoras adicionales en esa tarea son marginales.
- Idiomas limitados a inglés y francés en las plantillas; no hay soporte declarado de castellano.
- Licencia qwen-research: restricciones para uso comercial; revisar los términos antes de desplegar en producción.
- Riesgo de alucinación estructural bajo (no genera texto), pero las probabilidades pueden estar mal calibradas fuera de distribución.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; al heredar de Qwen2.5-3B-Instruct, puede arrastrar sesgos del corpus base.
- No apto para generación de texto, tool calling ni razonamiento multi-paso.
- Los números globales de v3 no son comparables con la release anterior porque el holdout cambió (14.663 ítems frente a 10.663).

## Enlaces

- Hugging Face: https://huggingface.co/Okura66/Kahn1-Qwen2.5-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo más reciente: https://huggingface.co/Okura66/Kahn1-Qwen3.5-4B
- Web y playground: https://kahn1.com
- Guía de inicio: https://kahn1.com/get-started/
- Benchmarks y método: https://kahn1.com/benchmarks/
- Repositorio (motor, servidor, entrenamiento y evaluación): https://github.com/Okura66/kahn1
- Licencia: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
