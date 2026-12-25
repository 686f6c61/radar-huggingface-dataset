# omegalyss/Qwen4-35B-A3B-Heavy-Deckard-Turbo-Brilliance-2.0-200x-GGUF

## Resumen
Qwen4-35B-A3B-Heavy-Deckard-Turbo-Brilliance-2.0-200x-GGUF es una cuantización GGUF de un ajuste fino (fine-tune) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario omegalyss en Hugging Face. Se trata de una variante de la comunidad que apila sobre la base Qwen4 un sistema propietario denominado "Turbo Brilliance 2.0 200x", que añade 54 modos de instrucción, 54 modos de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento xhigh, además de un conjunto de constructos de IA (15 constructos de IA, 5 "Super AI" y 21 "AGI") orientados a agentes, código, docencia y generación creativa.

El modelo hereda la arquitectura Mixture of Experts del Qwen4-35B-A3B base y está orientado a tareas de texto e imagen-texto (pipeline image-text-to-text). La model card indica que el ajuste se centró en mejorar la comprensión del lenguaje y en dotar al modelo de "carácter", con entrenamiento en una sola etapa sobre la base Qwen4. La variante se presenta como experimental, con cifras de perplejidad publicadas por el autor que muestran una mejora frente al modelo base sin ajustar.

La relevancia de esta ficha es limitada pero informativa: no es un modelo fundacional sino un experimento de la comunidad con 0 descargas y 0 likes en el momento de la consulta, y con advertencias explícitas del autor sobre inestabilidad de entrenamiento y necesidad de activar manualmente los modos Turbo Brilliance. Debe tratarse como un artefacto de investigación más que como un modelo listo para producción.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; basada en Qwen/Qwen4-35B-A3B |
| Parámetros totales | 36.469.720.048 (36,47 B) según la model card |
| Parámetros activos | no disponible (la model card no desglosa los parámetros activos; el sufijo A3B del modelo base sugiere ~3 B activos, dato no confirmado en la información proporcionada) |
| Longitud de contexto | Hasta 1.000.000 de tokens según la model card; el autor recomienda mínimo 32.000 y 100.000+ para casos complejos |
| Tipos de cuantización | GGUF; la release de prueba usa Q4_K_M con "ngram" en q5_0; se mencionan Q6, Q8, IQ4xs y Q4_K_M como opciones |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 144,3 GB) |

## Arquitectura y entrenamiento
El modelo es una cuantización GGUF de un fine-tune sobre Qwen/Qwen4-35B-A3B, que emplea una arquitectura Mixture of Experts. La model card indica que se entrenaron 985.541.760 de parámetros sobre 36.469.720.048 (2,70 % del total) en un entrenamiento de una sola etapa, con 6 horas para el "grupo 1" y 1,5 horas para el "grupo 2" en GPU duales, más tiempos de construcción de cada GGUF (~40 min por fuente y ~20 min de cuantización, repetido cuatro veces), sumando algo menos de 12 horas totales. La velocidad de tokens reportada es de 200 T/s o más en una RTX 5090.

El ajuste se diseñó para aumentar la comprensión del lenguaje y añadir "carácter" al modelo. El autor advierte que entrenar un MoE disperso es distinto de entrenar un modelo denso y que el modelo se sobrecocina con facilidad. Como referencia de calidad, la model card publica la perplejidad (PPL) frente al base: base sin ajustar PPL = 7,6093 ± 0,12727; CP 1 epoch PPL = 7,4104 ± 0,11761 (cambio de loss -23,6 %); CP 2 epoch PPL = 6,7283 ± 0,09939 (-12,3 %); CP 3 epoch PPL = 7,1517 ± 0,11017 (-17,3 %); CP1-R2 (1 epoch, parada completa) PPL = 6,6375 ± 0,09760 (-13,1 %). El autor señala que CP1-R2 parece el mejor checkpoint, aunque advierte que con esta arquitectura/sistema "puede no ser el caso". No se detallan datasets, ni procesos de RLHF/DPO, ni innovaciones técnicas como decodificación especulativa.

## Capacidades
- Generación de texto, conversación multi-turno y roleplay, orientada a ficción y escritura creativa en todos los géneros según los tags.
- Razonamiento en modos configurables: 54 modos de instrucción, 54 de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento xhigh.
- Constructos de IA ("AI Constructs") especializados: Brainstorm AI Construct, Brainstorm Business AI Construct, Universal Teacher AI Construct, Agent AI Construct y Coder AI Construct, más 5 Super AI Construct y 21 AGI Construct.
- Tool calling y function calling: el autor recomienda temperatura 0,6–0,7, modos "medium" o "high" y cuantizaciones mínimas Q6/Q8.
- Soporte de agentes y razonamiento multi-paso mediante el Agent AI Construct ("007" y variantes AGI), con advertencia de posible reducción de velocidad.
- Capacidad vision-lenguaje (pipeline image-text-to-text).
- Multilingüe en 16 idiomas (arábigo, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita).
- Modo "thinking": el autor indica que las etiquetas think están presentes y que los modos Turbo Brilliance deben activarse manualmente (instrucción "help" en un chat nuevo).

## Casos de uso
- Atención al cliente automatizada: el modelo soporta conversaciones multi-turno con ventanas de 32.000 a 1.000.000 de tokens, lo que permite mantener historiales largos y contexto de cliente sin truncar.
- Asistente de escritura creativa y ficción: los modos de instrucción y los tags de story, fiction y roleplaying hacen que sea adecuado para generar relatos largos y mantener personajes coherentes a lo largo de capítulos.
- Agente de automatización con tool calling: el Agent AI Construct permite orquestar llamadas a funciones y herramientas, con la advertencia del autor de reducir velocidad y probar con cuidado.
- Generación de código asistida en pipelines: el Coder AI Construct puede integrarse en flujos de autocompletado o revisión de código, aunque el autor no recomienda usarlo en decisiones críticas sin validación humana.
- Tutoría y generación de materiales didácticos: el Universal Teacher AI Construct está orientado a explicaciones docentes, útil para crear apuntes o guiones de formación multilingües.
- Análisis de documentos con imágenes: gracias al pipeline image-text-to-text, puede extraer información de capturas, formularios o diagramas combinados con texto.
- Experimentación de investigación en fine-tuning de MoE: las métricas de PPL y checkpoints publicadas sirven como referencia metodológica para estudiar cómo los ajustes de bajo porcentaje de parámetros (2,70 %) afectan a un MoE disperso.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica publicada es la perplejidad comparada con el modelo base, ya recogida en la sección de arquitectura:

| Checkpoint | Epoch | Step | Loss | PPL | Cambio de loss |
|---|---|---|---|---|---|
| Base (sin ajustar) | — | — | — | 7,6093 ± 0,12727 | — |
| CP 1 | 1 | 315 | 2,16 | 7,4104 ± 0,11761 | -23,6 % |
| CP 2 | 1 | 155 | 2,22 | 6,7283 ± 0,09939 | -12,3 % |
| CP 3 | 1 | 255 | 2,18 | 7,1517 ± 0,11017 | -17,3 % |
| CP1-R2 | 1 | 154 | 2,27 | 6,6375 ± 0,09760 | -13,1 % |

No hay comparativas con modelos similares en la información proporcionada.

## Requisitos de hardware
- VRAM estimada: Q4_K_M con 100.000 tokens de contexto no comprimido requiere 24 GB de VRAM según el autor; el componente "ngram" (q5_0) se carga en RAM o SSD con 14 GB adicionales.
- GPU recomendadas: el autor reporta 200 T/s o más en una RTX 5090; el entrenamiento se realizó con GPU duales (modelo no especificado).
- Cabe en GPU de consumo: sí, en tarjetas con al menos 24 GB de VRAM para Q4_K_M (RTX 3090/4090/5090). Para tool calling el autor recomienda cuantizaciones Q6 o Q8, que superarían esa cifra y exigirían GPUs profesionales o de mayor memoria.
- Opciones de despliegue: llama.cpp (settings de referencia del autor: temperatura 0,5–1,0, top_k 64, min_p 0,05, top_p 0,95, sin caching, repetición 1) y servidores compatibles con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints hospedados. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 200 T/s o más en RTX 5090 con Q4_K_M según la model card. El uso del Agent AI Construct "007" puede reducir la velocidad en algunos casos.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heavy-Deckard-Turbo-Brilliance-2.0-200x-GGUF | 36,47 B totales; 985,5 M entrenados | Hasta 1.000.000 tokens (recomendado 32.000–100.000+) | PPL 6,64–7,41 según checkpoint frente a 7,61 del base; sin benchmarks estándar | Apache 2.0 | HF, repo 144,3 GB, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 36,47 B | No disponible en la información | PPL base 7,6093 | Apache 2.0 (según licencia del derivado) | HF, modelo oficial |
| Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF | No disponible en la información | No disponible en la información | No disponible | Apache 2.0 (según la model card) | HF (referenciado por el autor) |

Las comparaciones con otros MoE de ~30–40 B no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- El modelo es un experimento de la comunidad con 0 descargas y 0 likes en el momento de la consulta; no hay validación externa publicada.
- El autor advierte que el entrenamiento de MoE disperso se sobrecocina con facilidad y que los checkpoints muestran PPL no monotónica (CP 1, CP 2, CP 3 y CP1-R2), de modo que la elección del checkpoint óptimo no es concluyente.
- Los modos Turbo Brilliance no están activos por defecto: el modelo se comporta como un "Qwen4 ajustado" hasta que el usuario introduce "help" y activa el sistema; los modos y constructos dependen del checkpoint.
- La model card es de baja calidad editorial (HTML, mayúsculas, referencias a elementos visuales y enlaces a servicios de donación del autor), lo que reduce la trazabilidad de los resultados.
- El ajuste se realizó en una sola etapa y solo sobre el 2,70 % de los parámetros, por lo que los efectos sobre capacidades específicas (código, matemáticas, visión) no están verificados.
- No hay datos de benchmarks estándar ni de evaluación de sesgos o alucinación; el riesgo de alucinación no está cuantificado.
- El modelo base es MoE con 16 idiomas, pero no se ha evaluado la calidad en cada idioma.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre estabilidad ni soporte; el uso en producción no está recomendado en el estado actual.
- El tag "uncensored"/"Heretic" se menciona como inminente en la model card, lo que puede implicar cambios de seguridad no evaluados en variantes posteriores.
- Para tool calling se recomiendan Q6/Q8, lo que aumenta los requisitos de memoria por encima de los 24 GB de Q4_K_M.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/omegalyss/Qwen4-35B-A3B-Heavy-Deckard-Turbo-Brilliance-2.0-200x-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia a Turbo Brilliance V2.0 200x NEO: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF
- Perfil del autor referenciado en la model card: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
