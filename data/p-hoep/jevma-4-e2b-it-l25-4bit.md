# p-hoep/jevma-4-E2B-it-L25-4bit

## Resumen

Jevma-4-E2B-it-L25-4bit es un modelo de decisión probabilística de un solo paso ("System 1") derivado de Google Gemma 4 E2B-it, podado a un decodificador de texto puro (Gemma4TextModel) y equipado con una cabeza de decisión MLP de dos capas en float32. Lo desarrolla el usuario independiente p-hoep y resuelve un problema muy concreto: elegir entre 2 y 10 opciones discretas dado un contexto textual, con latencia muy baja y salida calibrada, en lugar de generar texto libre.

La variante aquí descrita es la cuantización NF4 de 4 bits con bitsandbytes sobre el modelo completo de 25 capas (L25), manteniendo la cabeza de decisión sin cuantizar. El resultado es un artefacto de 4,8 GB en disco (frente a 6,19 GB en bf16) que conserva las métricas del modelo original según la model card: 100 % de acierto en tareas `easy` de JevBench y 80,56 % en `original`, con una latencia p50 de 18,1 ms en una RTX 5090 para la versión bf16.

Es relevante porque propone una arquitectura alternativa a los LLM generativos para toma de decisiones automatizada: un clasificador calibrado con enmascaramiento dinámico de logits, entrenado sobre un corpus de destilación y evaluado contra un benchmark público de 231 tareas. La licencia Apache 2.0 facilita su uso comercial, aunque el ecosistema y la documentación son todavía muy incipientes (1 descarga, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma4TextModel) podado a 25 capas + cabeza MLP de decisión (1536 → 512 → 10) en float32 |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 de 4 bits con bitsandbytes (CUDA); cabeza de decisión preservada en float32 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); cabeza en `decision_head.safetensors` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` (Apache 2.0), del que se conserva únicamente el decodificador de texto, podado de 35 a 25 capas en esta variante L25 (la familia original L35 usa una porción de 150k del corpus). Sobre la representación del decodificador se añade una cabeza MLP de dos capas (1536 → 512 → 10) en float32 que produce logits sobre un máximo de 10 opciones, con enmascaramiento dinámico de logits para soportar entre 2 y 10 alternativas por consulta. La inferencia es de un solo paso, sin generación autoregresiva, lo que explica la baja latencia declarada.

El entrenamiento se realizó sobre el dataset `SargeDev/jev-distill-corpus-v3` (corpus de destilación). La model card no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO; tampoco especifica la innovación de decodificación especulativa ni attention linear. La metodología de cabeza de decisión MLP de un solo paso se atribuye como inspirada en `AnkitNayak-dev/QJev-1.5B`. La cuantización NF4 se aplica solo al decodificador, dejando la cabeza en precisión completa para no degradar la calibración.

## Capacidades

- Clasificación y decisión entre 2 y 10 opciones discretas dado un contexto textual, con salida de logits y probabilidades calibradas.
- Razonamiento probabilístico de un solo paso (System 1), sin cadena de pensamiento ni generación de texto libre.
- Enmascaramiento dinámico de logits para adaptar el número de opciones por consulta.
- Salida con validez estricta de esquema (100 % en las 231 tareas de JevBench según la model card).
- Soporte de despliegue como microservicio FastAPI con endpoint nativo `/v1/systemone`.
- Capacidades multilingües: solo inglés.
- No soporta tool calling, function calling, agentes multi-paso, visión ni audio según la información disponible.

## Casos de uso

- Triaje de incidentes en producción: dado un contexto de alerta (por ejemplo, CPU al 100 % y pool de conexiones agotado), el modelo elige entre acciones como failover automático, reinicio del demonio o silenciar alertas, con latencia de milisegundos.
- Enrutamiento de tickets de soporte: clasificar cada ticket en una de hasta 10 categorías o colas con probabilidades calibradas, lo que permite umbrales de confianza y derivación a revisión humana cuando la probabilidad es baja.
- Moderación de contenido con decisiones discretas: elegir entre permitir, revisar, ocultar o bloquear, usando la calibración (ECE bajo en `easy`) para fijar políticas de escalado.
- Automatización de decisiones en pipelines CI/CD: seleccionar entre reintentar, revertir, escalar o ignorar ante fallos de build, integrándolo como paso de decisión de baja latencia.
- Decisión en sistemas de recomendación o asignación: elegir entre un conjunto acotado de acciones (por ejemplo, variantes de oferta o rutas) con puntuaciones probabilísticas comparables.
- Despliegue en el navegador o en portátiles: la variante ONNX Q4 de la familia (1,96 GB) permite ejecutar decisiones en WebGPU, y la variante MLX 4 bits (1,76 GB) en Apple Silicon, útil para asistentes locales sin conexión.
- Servicio de decisión de alto rendimiento: con 18,1 ms p50 en RTX 5090 (bf16) y un modelo de 4,8 GB en 4 bits, puede atender cargas con muchos QPS en una sola GPU consumer de gama alta.

## Benchmarks y rendimiento

Resultados oficiales de JevBench (231 tareas: `easy` 48, `original` 72, `hard` 111; 0 fallos de esquema) según la model card:

| Variante / hardware | Disco GB | easy Acc | easy ECE | original Acc | original ECE | original Paraphrase | hard Acc | hard Brier | original p50 ms |
|---|---|---|---|---|---|---|---|---|---|
| L25 bf16 (RTX 5090) | 6,19 | 100,00 % | 0,0221 | 80,56 % | 0,0428 | — | 44,14 % | — | 18,1 |
| L25-MLX-4bit (Apple M2) | 1,76 | 100,00 % | 0,0423 | 80,56 % | 0,0723 | 88,9 % | 44,14 % | 0,6905 | 301,7 |
| L25-ONNX-Q4 (WebGPU/ORT) | 1,96 | 100,00 % | 0,0413 | 79,17 % | 0,0463 | 86,1 % | 42,34 % | 0,7108 | 209,0 (CUDA) |
| L25-MLX-6bit (Apple M2) | 2,53 | 100,00 % | 0,0220 | 80,56 % | 0,0596 | 83,3 % | 41,44 % | 0,7670 | 320,5 |
| L25-MLX-8bit (Apple M2) | 3,30 | 100,00 % | 0,0224 | 80,56 % | 0,0444 | 83,3 % | 41,44 % | 0,7861 | 453,1 |
| L25-MLX-3bit (Apple M2) | 1,38 | 97,92 % | 0,1598 | 72,22 % | 0,1888 | 77,8 % | 36,04 % | 0,6868 | 284,5 |

La model card no publica métricas específicas de esta variante 4 bits CUDA; los datos de la tabla corresponden a la familia L25. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 4,8 GB en disco en NF4; se recomienda al menos 6-8 GB de VRAM para cargar pesos y activaciones en CUDA.
- GPU recomendadas: RTX 5090 (referencia de latencia de la familia), A100, H100; cualquier GPU CUDA con soporte de bitsandbytes NF4.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090). La variante MLX 4 bits (1,76 GB) cabe en Apple Silicon con 8 GB unificados.
- Opciones de despliegue: cargador propio `jevmma.py`, microservicio `serve.py` (FastAPI con `/v1/systemone`), y variantes ONNX para WebGPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 18,1 ms p50 en RTX 5090 para la variante bf16 (referencia de familia); no se publica latencia específica de esta variante NF4 CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jevma-4-E2B-it-L25-4bit | 3,30 B | no disponible | Decisión entre 2-10 opciones, un paso | Apache 2.0 | Hugging Face |
| Jevma-4-E2B-it (L35) | no disponible | no disponible | Misma familia, 35 capas, corpus de 150k | Apache 2.0 | Hugging Face |
| QJev-1.5B (AnkitNayak-dev) | 1,5 B (aprox.) | no disponible | Cabeza MLP de decisión, metodología inspiradora | no disponible | GitHub |
| google/gemma-4-E2B-it | no disponible | no disponible | LLM generativo base, texto | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en decisión discreta: no genera texto libre ni mantiene conversaciones; usarlo como LLM produciría resultados incorrectos.
- Solo inglés; no hay soporte multilingüe declarado.
- Entrenado sobre un corpus de destilación concreto (`SargeDev/jev-distill-corpus-v3`); puede generalizar mal fuera de la distribución de ese corpus.
- El rendimiento cae notablemente en tareas `hard` (44,14 % de acierto), por lo que no es adecuado para decisiones de alta complejidad sin supervisión.
- Riesgo de alucinación y sobreconfianza fuera de distribución; la calibración medida (ECE 0,0428 en `original`) aplica al benchmark, no a dominios nuevos.
- La cuantización NF4 puede degradar ligeramente la calibración; la model card no publica métricas específicas de esta variante.
- Requiere el cargador propio (`jevmma.py`); el `pipeline("text-classification")` genérico de transformers no es compatible.
- Ecosistema muy incipiente: 1 descarga y 0 likes en el momento de la consulta, sin validación independiente conocida.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la atribución a Gemma 4 y a la metodología de QJev-1.5B.

## Enlaces

- Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-4bit
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25
- Modelo original Gemma 4: https://huggingface.co/google/gemma-4-E2B-it
- Variante MLX 4 bits: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-4bit
- Variante ONNX Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-ONNX-Q4
- Dataset de entrenamiento: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Benchmark JevBench: https://github.com/fstandhartinger/jevbench
- Repositorio GitHub: https://github.com/P-Hoep/Jevmma-2b
- Metodología inspiradora (QJev-1.5B): https://github.com/AnkitNayak-dev/QJev-1.5B
- Demo en HF Space: https://huggingface.co/spaces/p-hoep/jevma-playground
- Demo en Cloudflare: https://jevma-playground.pages.dev
- Todos los modelos Jevma: https://huggingface.co/p-hoep
