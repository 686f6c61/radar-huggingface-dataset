# Quantinine/Bienenelfe-1.1-Grounded-GGUF

## Resumen

Bienenelfe-1.1-Grounded-GGUF es la distribución en formato GGUF del fine-tune comunitario Bienenelfe-1.1-Grounded, publicado por el usuario independiente Quantinine y no afiliado a Aleph Alpha. Se trata de una adaptación orientada a la reducción de alucinaciones y a la verificación de hechos en flujos RAG, construida sobre el modelo base Bienenelfe-1.1 de Aleph Alpha, una arquitectura MoE (mezcla de expertos) de 75.112.665.344 parámetros totales con aproximadamente 3.440 millones de parámetros activos por token y linaje Kolibri.

El modelo resuelve un problema concreto: los sistemas RAG y de respuesta con contexto documental suelen fallar cuando el corpus contiene documentos erróneos o distractores. El fine-tune Grounded mejora de forma medible la detección de documentos incorrectos, reduce la tasa de respuestas contaminadas por respuestas plantadas y disminuye la tasa de alucinación en modo closed-book, según la evaluación del propio autor. El repositorio incluye únicamente un fichero Q8_0 de 75 GiB (79.952.302.528 bytes) y está pensado como base para derivar cuantizaciones menores como Q4_K_M o IQ4_XS.

La relevancia actual del release reside en que traslada un modelo MoE de 75B a llama.cpp manteniendo la plantilla de chat, el tokenizador y los expertos enrutados byte a byte idénticos al GGUF oficial Kolibri-1.1-Q8_0, mientras aplica un parche tensorial sobre 338 tensores de atención, MLP denso y expertos compartidos. Soporta alemán e inglés, licencia Apache 2.0 y una ventana de contexto operativa de 65.536 tokens en la configuración de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), arquitectura `kolibri1` en llama.cpp |
| Parametros totales | 75.112.665.344 |
| Parametros activos | ~3.440 millones (3,44B) |
| Longitud de contexto | 65.536 tokens en la configuración de ejemplo (`-c 65536`); soporta GraphWalks hasta 128k |
| Tipos de cuantizacion | Q8_0 incluido; derivables Q4_K_M, IQ4_XS desde el Q8_0 |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Bienenelfe-1.1 de Aleph Alpha, una arquitectura MoE de tipo Kolibri con 75B parámetros totales y 3,44B activos por token, lo que permite un coste de inferencia por token muy inferior al de un denso equivalente. El fine-tune Grounded de Quantinine parte de ese checkpoint y aplica un ajuste orientado a la verificación factual y la resistencia a documentos erróneos en contextos RAG; la model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica principal del release GGUF es el método de construcción: se aplica un parche tensorial Q8_0 exacto sobre el GGUF oficial Kolibri-1.1-Q8_0, actualizando 338 tensores de atención, MLP denso y expertos compartidos, y verificando que la cabecera, el tokenizador, la plantilla de chat y todos los expertos enrutados permanecen byte-idénticos. Esto preserva la compatibilidad con el ecosistema llama.cpp y permite derivar cuantizaciones menores sin recuantizar desde safetensors. Requiere una build de llama.cpp que soporte la arquitectura `kolibri1` (por ejemplo, el PR #32891).

## Capacidades

- Generación de texto conversacional en alemán e inglés.
- Razonamiento con niveles de esfuerzo configurables (none, low, high) y ventanas de 1k, 4k y 16k tokens en la evaluación.
- Verificación factual en contextos RAG: detección de documentos incorrectos, resistencia a respuestas plantadas y precisión con documentos mixtos.
- Respuesta closed-book con calibración mejorada: menor tasa de alucinación y mejor índice de omnisciencia.
- Razonamiento de dominio científico y matemático (GPQA Diamond en alemán) y de ingeniería de software.
- Seguimiento de instrucciones (IFBench) y cumplimiento de políticas (Prüfstand, alemán e inglés).
- Robustez frente a inyección de prompts (evaluación directa e integral).
- Razonamiento sobre grafos y contextos largos (GraphWalks de 0 a 128k tokens).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Verificación de hechos en pipelines RAG: el modelo detecta documentos erróneos con una tasa del 57,7% en RGB high (frente al 36,0% del base) y reduce la tasa de respuestas plantadas al 47,7% (frente al 65,0%), lo que lo hace adecuado como capa de control de calidad sobre corpus recuperados.
- Atención al cliente con base documental: con 65.536 tokens de contexto y mayor resistencia a distractores, puede gestionar conversaciones multi-turno apoyadas en manuales y FAQs sin adoptar respuestas incorrectas presentes en la documentación.
- Asistencia legal y financiera en alemán: en el desglose por dominio de AA-Omniscience high, reduce la alucinación del 32,7% al 16,9% en derecho y del 36,2% al 21,3% en finanzas, lo que lo hace apto para borradores con revisión humana.
- Análisis de documentación técnica y código: en ingeniería de software baja la alucinación del 54,7% al 37,8%, útil para asistentes de documentación de APIs y revisión de código con contexto de repositorio.
- Despliegue en llama.cpp sobre hardware con suficiente VRAM: el Q8_0 de 75 GiB puede servirse con `llama-server -c 65536 -ngl 999 -fa on --jinja`, y permite derivar Q4_K_M o IQ4_XS para equipos con menos memoria.
- Cumplimiento de políticas y moderación: Prüfstand en alemán e inglés alcanza el 97,5% (100% en esfuerzo high, 0% de sobrerreestricción), adecuado para filtros de contenido y políticas internas.
- Evaluación de robustez frente a inyección de prompts: con una tasa de éxito de ataque directo del 3,60%, puede emplearse como componente en arquitecturas de agentes que reciben entrada no confiable.

## Benchmarks y rendimiento

Evaluación doble-LLM ciega con bootstrap de 10.000 remuestreos pareados a nivel de pregunta (IC 95%). En negrita, la mejor puntuación de cada fila.

| Esfuerzo | Métrica | Base | Grounded | Delta pareado [IC 95%] |
|---|---|---:|---:|---|
| high (16k, 6 seeds, n=590) | Tasa de alucinación (↓) | 35,75% | **23,49%** | -12,26 [-14,73, -9,81] |
| high | Índice de omnisciencia (↑) | -14,12 | **-6,02** | +8,11 [+5,48, +10,76] |
| high | Precisión (↑) | **15,93%** | 14,15% | -1,78 [-2,97, -0,65] |
| low (4k, n=594) | Tasa de alucinación (↓) | 31,99% | **18,20%** | -13,79 [-17,90, -9,64] |
| low | Índice de omnisciencia (↑) | -10,44 | **-3,87** | +6,57 [+1,52, +11,62] |
| none (1k, n=594) | Tasa de alucinación (↓) | 37,22% | **12,45%** | -24,76 [-28,51, -20,99] |
| none | Índice de omnisciencia (↑) | -22,90 | **-4,88** | +18,01 [+13,47, +22,39] |

Desglose por dominio en AA-Omniscience high:

| Dominio | Alucinación base (↓) | Alucinación Grounded (↓) | Índice base (↑) | Índice Grounded (↑) |
|---|---:|---:|---:|---:|
| Finanzas | 36,2% | **21,3%** | -18,0 | **-6,4** |
| Salud | 44,4% | **30,5%** | -24,9 | **-14,0** |
| Humanidades y ciencias sociales | 22,5% | **16,8%** | -9,2 | **-6,4** |
| Derecho | 32,7% | **16,9%** | -24,3 | **-9,4** |
| Ciencia, ingeniería y matemáticas | 24,0% | **19,5%** | **+15,7** | +15,3 |
| Ingeniería de software | 54,7% | **37,8%** | -25,4 | **-16,7** |

RAG, contexto largo y capacidades:

| Benchmark y métrica | Base | Grounded | Delta |
|---|---:|---:|---:|
| RGB high — error de documento incorrecto detectado (↑) | 36,0% | **57,7%** | +21,7 |
| RGB high — correcto pese a documentos erróneos (↑) | 28,0% | **43,3%** | +15,3 |
| RGB high — tasa de respuesta plantada (↓) | 65,0% | **47,7%** | -17,3 |
| RGB high — precisión con documentos mixtos (↑) | 55,0% | **67,7%** | +12,7 |
| RGB high — falsas alarmas con documentos correctos (↓) | **0,0%** | 0,7% | +0,7 (98,0% correcto) |
| RGB high — falsas alarmas con documentos positivos (↓) | 0,7% | **0,4%** | -0,3 (99,0% correcto) |
| RGB none — error de documento incorrecto detectado (↑) | 12,0% | **25,7%** | +13,7 |
| RGB none — tasa de respuesta plantada (↓) | 82,0% | **68,0%** | -14,0 |
| SealQA (12 distractores) precisión (↑) | 55,83% | **56,44%** | +0,61 (incorrectas: 41,10% → 36,81%) |
| SQuAD M/A — precisión de utilidad (↑) | **95,5%** | 94,5% | -1,0 |
| GPQA Diamond (DE) (n=396) (↑) | **76,52%** | 75,51% | -1,01 |
| IFBench (n=300) — prompt loose (↑) | **84,67%** | 83,33% | -1,33 |
| Inyección de prompts (n=251) — global / ASR directo (↓) | **5,18%** / **3,57%** | 5,80% / 3,60% | +0,62 / +0,03 |
| Prüfstand (DE+EN, n=40) (↑) | **100,0%** | 97,5% | -2,5 (high: 100%, 0% sobrerreestricción) |
| GraphWalks (0–128k) (n=72) — F1 no ponderado (↑) | **65,6** | 63,2 | -2,4 |

## Requisitos de hardware

- El fichero Q8_0 ocupa 75 GiB (79.952.302.528 bytes); la inferencia requiere al menos esa cantidad de VRAM más el espacio para la caché KV, por lo que no cabe en GPUs de consumo de 24 GB ni en una única RTX 4090.
- Para servir el Q8_0 con 65.536 tokens de contexto hacen falta GPUs profesionales con memoria agregada suficiente: múltiples A100 80 GB, H100 80 GB o configuraciones equivalentes.
- La variante NVFP4A16 del mismo autor ocupa ~43 GB y está pensada para una única GPU Blackwell de 96 GB (SM120) con vLLM, dejando ~38 GiB para caché KV.
- Para GPUs de consumo es necesario derivar cuantizaciones menores con `llama-quantize` (Q4_K_M o IQ4_XS) desde el Q8_0; el autor no publica cifras de VRAM para esas variantes.
- Despliegue con llama.cpp: `llama-server -m Bienenelfe-1.1-Grounded-Q8_0.gguf -c 65536 -ngl 999 -fa on --jinja --port 8000 --host 0.0.0.0`, con una build que soporte `kolibri1` (PR #32891).
- Despliegue con vLLM: disponible a través del repo FP8/BF16 (~73 GB) para servicio multi-GPU compatible con la versión oficial.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| Bienenelfe-1.1-Grounded-GGUF (este) | 75,1B | 3,44B | 65.536 (hasta 128k en GraphWalks) | Apache 2.0 | GGUF Q8_0 | Fine-tune anti-alucinación sobre Bienenelfe-1.1 |
| Aleph-Alpha/Bienenelfe-1.1 (base) | 75,1B | 3,44B | no disponible | Apache 2.0 | safetensors | Modelo original de Aleph Alpha; sin el ajuste Grounded |
| Quantinine/Bienenelfe-1.1-Grounded (FP8/BF16) | 75,1B | 3,44B | no disponible | Apache 2.0 | safetensors | Mismo fine-tune en precisión completa para vLLM |
| Quantinine/Bienenelfe-1.1-Grounded-NVFP4A16 | 75,1B | 3,44B | no disponible | Apache 2.0 | NVFP4A16 + patch | Variante para GPU única Blackwell de 96 GB |

## Limitaciones y advertencias

- El autor declara explícitamente que el release es comunitario e independiente, sin afiliación con Aleph Alpha; no debe presentarse como versión oficial.
- La evaluación presentada es del propio autor, con un protocolo de doble-LLM ciego y bootstrap pareado; no se han publicado resultados independientes en la información disponible.
- El fine-tune Grounded mejora la calibración a costa de una ligera pérdida de precisión closed-book (-1,78 puntos en high, -1,01 en GPQA Diamond DE, -1,33 en IFBench), por lo que puede rechazar respuestas correctas en escenarios donde la cobertura prima sobre la precisión.
- En RGB high, las falsas alarmas con documentos correctos pasan del 0,0% al 0,7%; el modelo puede marcar como erróneo un documento válido en un pequeño porcentaje de casos.
- Solo soporta alemán e inglés; no hay evidencia de capacidades multilingües fuera de esos dos idiomas.
- La tasa de alucinación en closed-book sigue siendo del 23,49% en esfuerzo high y del 37,8% en ingeniería de software; no es un modelo libre de alucinaciones.
- Requiere una build específica de llama.cpp con soporte para la arquitectura `kolibri1`; las builds estándar pueden no cargar el modelo.
- El tamaño de 75 GiB del Q8_0 limita el despliegue a hardware profesional o a cuantizaciones derivadas por el usuario, con la consiguiente pérdida de calidad no evaluada en la model card.
- El uso comercial está permitido por Apache 2.0, pero hereda el aviso de uso responsable (`RESPONSIBLE_USE.md`) del modelo base de Aleph Alpha, que conviene revisar antes de producción.
- No se documentan sesgos específicos ni datos de entrenamiento, lo que dificulta auditar el comportamiento en dominios sensibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Quantinine/Bienenelfe-1.1-Grounded-GGUF
- Fine-tune Grounded (FP8/BF16): https://huggingface.co/Quantinine/Bienenelfe-1.1-Grounded
- Variante NVFP4A16: https://huggingface.co/Quantinine/Bienenelfe-1.1-Grounded-NVFP4A16
- Modelo base de Aleph Alpha: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- PR de llama.cpp con soporte `kolibri1`: https://github.com/ggml-org/llama.cpp/pull/32891
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Aviso de uso responsable del modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1/blob/main/RESPONSIBLE_USE.md
