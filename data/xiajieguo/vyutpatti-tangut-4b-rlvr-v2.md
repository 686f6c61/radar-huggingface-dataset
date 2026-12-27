# XiajieGuo/vyutpatti-tangut-4b-rlvr-v2

## Resumen

Vyutpatti-Tangut-4B v2.0 (`vyutpatti-tangut-4b-rlvr-v2`) es un modelo de lenguaje especializado en tangut, la lengua muerta de la dinastía Xia Occidental (siglos XI-XIV), desarrollado por XiajieGuo. Deriva de `Qwen/Qwen3-4B` con una expansión de vocabulario de 6.176 caracteres Unicode tangut atómicos, alcanzando 4.574B parámetros bajo licencia Apache-2.0.

El modelo resuelve un problema muy concreto de la lingüística histórica: la producción de glosas interlineales en el estándar Leipzig adaptado al tangut, el análisis fonológico según Wenhai, el análisis sintáctico en CoNLL-U, la restauración de manuscritos dañados (`□`) y la morfología verbal documentada en el Verbinator. Su entrenamiento combina un SFT multitarea de 19.356 ejemplos (12 tareas) y una etapa de RLVR con GRPO y seis verificadores filológicos.

La relevancia actual reside en que es una de las pocas propuestas abiertas, verificables y reproducibles para el procesamiento de una lengua histórica con escritura logográfica, con evaluación sin fuga de datos y limpieza de estilo (0,00 % de etiquetas heredadas de la versión V3 en la evaluación Held-Out V4 Leilin).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 con vocabulario extendido con 6.176 caracteres Unicode tangut |
| Parametros totales | 4.574B (4.441.898.496 pesos reportados en metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se indica bfloat16 en el ejemplo de uso) |
| Idiomas soportados | Tangut (`txg`), chino (`zh`), inglés (`en`), tibetano (`bo`), sánscrito (`sa`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 8,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `XiajieGuo/vyutpatti-tangut-4b-sft`, una versión pre-drift del Qwen3-4B con el vocabulario tangut ya integrado, y lo entrena en dos etapas. La etapa 1 es un SFT multitarea unificado con 19.356 ejemplos Open-Safe repartidos en 12 tareas, con pérdida de entrenamiento de 0,3066 y de evaluación de 0,3076. La etapa 2 aplica GRPO/RLVR con seis verificadores filológicos sobre 240 prompts balanceados y 4 rollouts por prompt, cubriendo `v4_leipzig_gloss`, `phonology_wenhai`, `ud_parse`, `cloze_restore`, `verb_morphology` y `buddhist_lexicon`.

Los recursos de apoyo declarados son el Tangut Verbinator v3.2 (829 verbos, plantilla verbal de 14 ranuras, 474 pares de prefijos direccionales, 67 alternancias de raíz A/B, marcos de valencia y paralelos tibetanos), el Tangut Buddhist Lexicon v2.2 (1.791 términos budistas, 1.282 equivalentes tibetanos y 591 sánscritos) y Tangut-dictionary v1.0.0 (19.221 entradas limpiadas). La adopción del estándar Leipzig adaptado al rgvalrongico distingue `-` para afijos verbales de palabra, `=` para enclíticos de borde de frase o cláusula (`=OBJ`, `=LOC`, `=INE`, `=TOP`, `=SFP`, `=NMLZ`, `=PL`) y `~` para reduplicación de raíz, con tangut Unicode puro en la línea `\gla`.

## Capacidades

- Generación de texto en tangut y traducción bidireccional tangut-chino/inglés.
- Glosado interlineal según el estándar Leipzig V4 adaptado (morfema a morfema con anotaciones gramaticales).
- Análisis fonológico según Wenhai con referencias a `GX2024.11`.
- Análisis sintáctico en formato CoNLL-U.
- Restauración de texto manuscrito con lagunas marcadas con `□` (tarea `cloze_restore`).
- Morfología verbal: prefijos direccionales `DIR1`/`DIR2`, alternancias de raíz A/B, valencia y volitividad.
- Terminología budista con equivalencias tibetanas y sánscritas.
- Conversación multiturno en los idiomas admitidos.
- Restricción de estilo: se reporta 0 % de texto repetitivo y 0 % de prosa pseudo-arcaica en la evaluación Held-Out V4 Leilin.
- No se declara soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Glosado filológico asistido: el modelo genera directamente líneas `\gla` en tangut Unicode con etiquetas Leipzig V4 (`=OBJ`, `=LOC`, `=SFP`) y traducción `\ft` en chino moderno, lo que acelera la preparación de ediciones interlineales de manuscritos.
- Restauración de manuscritos dañados: con `cloze_restore`, puede proponer hipótesis para lagunas marcadas con `□` en textos de los siglos XI-XIV, útiles como punto de partida para el editor.
- Análisis sintáctico para corpus históricos: produce CoNLL-U que puede integrarse en pipelines de anotación y en repositorios como `UD_Tangut-MiCA`, manteniendo el formato estándar de árboles de dependencias.
- Estudio de morfología verbal: con el Verbinator como referencia, el modelo descompone formas verbales en la plantilla de 14 ranuras, lo que sirve para revisar prefijos direccionales y alternancias de raíz A/B en nuevos textos.
- Lexicografía budista comparada: consulta y generación de equivalencias entre equivalente tangut, tibetano y sánscrito usando el Buddhist Lexicon v2.2, aplicable a la traducción de textos canónicos.
- Sistema de consulta para investigadores: búsqueda conversacional en tangut o chino sobre terminología, fonología Wenhai y glosas de lemas del diccionario de 19.221 entradas.
- Docencia y divulgación: generación de ejemplos glosados consistentes en el estándar Leipzig V4 para materiales didácticos, con control de estilo y sin prosa pseudo-arcaica.

## Benchmarks y rendimiento

| Benchmark / metrica | v1.4 (ZH moderno) | sft-v2 (SFT unificado) | rlvr-v2 (SFT + GRPO) | Delta vs v1.4 |
|---|---:|---:|---:|---:|
| Tangut-Bench media macro de 5 tareas (150 items) | 42,36 % | 42,84 % | **43,73 %** | +1,37 pts |
| `phonology_wenhai` (GX2024.11 y Wenhai, sin fuga) | 72,00 % | **80,67 %** | **80,67 %** | +8,67 pts |
| `translation` (tangut a chino/inglés) | 54,54 % | 55,40 % | **55,49 %** | +0,95 pts |
| `ud_parse` (CoNLL-U) | 23,24 % | 22,36 % | **23,55 %** | +0,31 pts |
| `cloze_restore` (manuscrito con `□`) | 18,67 % | 15,50 % | **18,67 %** | +0,00 pts |
| Held-Out V4 Leilin (30 items): tasa de etiquetas heredadas V3 (menor es mejor) | 46,67 % | **0,00 %** | **0,00 %** | -46,67 pts |
| Held-Out V4 Leilin: tasa estricta V4 limpia | 53,33 % | **96,67 %** | **96,67 %** | +43,34 pts |
| Held-Out V4 Leilin: cumplimiento medio V4 | 80,67 % | **97,50 %** | **97,50 %** | +16,83 pts |
| Held-Out V4 Leilin: puntuación media RLVR V4 | 75,43 % | **92,21 %** | 89,43 % | +14,00 pts |
| Held-Out V4 Leilin: texto repetitivo / estilo arcaico / conservación de caracteres | 0 % / 0 % / 100 % | **0 % / 0 % / 100 %** | **0 % / 0 % / 100 %** | — |
| Held-Out morfología verbal (40 verbos) | 41,92 % | 57,11 % | **58,53 %** | +16,61 pts |
| Held-Out léxico budista (60 términos) | 48,40 % | 52,15 % | **52,65 %** | +4,25 pts |
| Macro verbal + budista (100 items) | 45,16 % | 54,63 % | **55,59 %** | +10,43 pts |

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 9,2 GB solo de pesos (8,9 GB de repo más sobrecarga de tokenizador y runtime), por lo que se recomienda una GPU con 16 GB o más para secuencias largas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia cómoda en bf16; RTX 4080/4070 Ti (12-16 GB) con secuencias cortas.
- Cabe en GPU de consumo: la RTX 4090 (24 GB) y la RTX 3090 (24 GB) con holgura; una RTX 4060 Ti de 16 GB puede alojar los pesos en bf16 pero con poco margen para el KV-cache.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`, `trust_remote_code=True`), además de las integraciones estándar compatibles con `text-generation-inference` y `endpoints_compatible` indicadas en los metadatos.
- vLLM, llama.cpp, Ollama y TGI no están documentados explícitamente en la model card; su uso depende de que la expansión de vocabulario tangut esté soportada en el tokenizador del backend elegido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vyutpatti-Tangut-4B v2.0 (`rlvr-v2`) | 4,574B | No disponible | Tangut nativo, glosado Leipzig V4, RLVR filológico | Apache-2.0 | Hugging Face (transformers) |
| Vyutpatti-Tangut-4B SFT (`sft-v2`) | 4,574B | No disponible | Mismo base y vocabulario, sin etapa GRPO | Apache-2.0 | Hugging Face |
| Qwen3-4B (base generalista) | 4B | No disponible | Multilingüe general, sin caracteres tangut en vocabulario | Apache-2.0 | Hugging Face |
| Otros modelos especializados en tangut | No disponible | No disponible | No se han documentado alternativas abiertas comparables | No disponible | No disponible |

## Limitaciones y advertencias

- El rendimiento en `ud_parse` (23,55 %) y `cloze_restore` (18,67 %) es bajo: el análisis sintáctico en CoNLL-U y la restauración de lagunas no son fiables sin revisión humana.
- La puntuación media en la tarea de traducción Tangut-Bench es de 55,49 %, por debajo de la mitad de los items: conviene evitar generar traducciones publicables sin validación.
- La media macro general en Tangut-Bench es de 43,73 %, con la fonología Wenhai como única tarea de alto rendimiento (80,67 %).
- Existe una ligera regresión en la puntuación media RLVR de Held-Out V4 Leilin al pasar de `sft-v2` (92,21 %) a `rlvr-v2` (89,43 %), pese a las mejoras en morfología verbal y léxico budista.
- Los idiomas son lenguas históricas o especializadas salvo el chino y el inglés; el soporte de tibetano y sánscrito es esencialmente léxico.
- El modelo no declara longitudes de contexto, cuantizaciones ni licencia de los datos de entrenamiento individuales; la etiqueta Apache-2.0 cubre los pesos, pero los recursos de apoyo `FlagRain/Tangut-dictionary`, Tangut Verbinator v3.2 y Tangut Buddhist Lexicon v2.2 están publicados con CC BY-SA 4.0, por lo que su reutilización requiere cumplir con atribución y compartición igual.
- El modelo está diseñado para tangut y filología; la generación de texto generalista en chino o inglés puede verse degradada respecto a Qwen3-4B.
- Riesgo de alucinación en etimologías, equivalencias tibetanas y restauraciones de lagunas: no hay verificador automático fuera de las tareas declaradas.
- El check de estilo ("0 % de prosa pseudo-arcaica") se reporta solo en el conjunto Held-Out V4 Leilin de 30 items, no en aplicaciones generales.
- No se ha publicado evaluación de sesgo ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-rlvr-v2
- Modelo base (SFT): https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft
- Repositorio de código, dataset builder e informes de evaluación: https://github.com/LeonieGUO/vyutpatti-tangut
- Qwen3-4B (base arquitectónica): https://huggingface.co/Qwen/Qwen3-4B
- Recursos referenciados: `UD_Tangut-MiCA`, `semakosa/tangut-pronunciation-db`, `FlagRain/Tangut-dictionary` (CC BY-SA 4.0)
