# OpenLLM-France/Luciole-1B-Base

## Resumen

Luciole-1B-Base es un modelo de lenguaje causal de tipo decoder-only con aproximadamente 1.319 millones de parámetros, desarrollado por LINAGORA y el consorcio OpenLLM-France en el marco del proyecto OpenLLM France, financiado por BPI France a través del programa France 2030. Se entrenó en el supercomputador Jean Zay de GENCI, gestionado por IDRIS. El modelo se distribuye con licencia Apache 2.0 y está pensado como base fundacional, no como modelo listo para uso final.

Su rasgo diferencial es el fuerte sesgo multilingüe hacia el francés y las lenguas regionales de Francia, un ámbito tradicionalmente infrarrepresentado en los corpus web abiertos. El entrenamiento abarcó unos 5 billones de tokens (5.053.616.226.304 según la model card) con una ventana de contexto declarada de 131.072 tokens, lo que lo sitúa por encima de muchas alternativas de su tamaño en longitud de contexto.

Es relevante ahora porque ofrece una base abierta, con licencia permisiva y con datos de entrenamiento publicados (Luciole-Training-Dataset), para quien necesite ajustar modelos pequeños en francés, lenguas regionales o escenarios multilingües europeos sin depender de pesos con licencias restrictivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (etiqueta de arquitectura en Hugging Face: nemotron) |
| Parametros totales | 1.319.309.312 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (según training_progress de la model card) |
| Tipos de cuantizacion | no disponible de forma explícita; la model card muestra carga con `load_in_4bit=True` vía transformers/bitsandbytes |
| Idiomas soportados | fr, en, it, de, es, pt, nl, ar, más lenguas regionales francesas y criollos (euskera, bretón, catalán, corso, franco-provenzal, occitano, picardo, tahitiano, valón, criollos de Guadalupe, Guayana, Reunión, Santa Lucía, Seychelles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,6 GB |
| Tokens de entrenamiento | 5.053.616.226.304 (~5 billones) |
| Pasos de entrenamiento | 1.204.876 |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de tipo decoder-only, etiquetado en Hugging Face con la arquitectura "nemotron", lo que sugiere una configuración inspirada en la familia Nemotron (variantes de Llama/Mistral adaptadas). La model card no detalla el número de capas, dimensión oculta ni número de cabezas de atención, por lo que esos datos figuran como no disponibles.

El corpus de preentrenamiento suma unos 5 billones de tokens con la siguiente composición: inglés 41,9 %, francés 30,4 %, alemán 3,8 %, español 3,5 %, italiano 1,9 %, portugués 1,3 %, neerlandés 1,0 %, árabe 0,5 %, lenguas regionales francesas y criollos 0,4 %, datos paralelos 1,7 %, lenguajes de programación 9,2 % y matemáticas en inglés 3,5 %. Las lenguas regionales y los criollos se seleccionaron de FineWeb 2. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna fase de alineación: se trata de un modelo estrictamente preentrenado con objetivo de predicción del siguiente token. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva y completado de secuencias en ocho idiomas principales más lenguas regionales.
- Modelo base de preentrenamiento: no incorpora instrucciones ni formato de chat; requiere ajuste fino para tareas concretas.
- Capacidad multilingüe amplia, con especial cobertura del francés y de lenguas minoritarias de Francia.
- Exposición a código (9,2 % del corpus) y a matemáticas en inglés (3,5 %), aunque la model card advierte que no está optimizado para generación de código.
- Soporte de tool calling / function calling: no disponible (no es un modelo ajustado para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Ajuste fino para clasificación y etiquetado de texto en francés: al haber visto 30,4 % de datos en francés, sirve como inicialización para tareas de NLP francés (análisis de sentimiento, NER, moderación) con menos datos anotados.
- Modelos de completado para lenguas regionales: base para fine-tuning en bretón, occitano, catalán o criollo, donde escasean los modelos abiertos con cobertura previa.
- Generación aumentada por recuperación (RAG) en dominios franceses: su ventana de 131.072 tokens permite insertar documentos largos como contexto en pipelines de búsqueda y respuesta.
- Preentrenamiento continuo de dominio: punto de partida para adaptar a jerga legal, médica o administrativa francesa mediante entrenamiento adicional sobre corpus especializados.
- Investigación en multilingüismo y equidad lingüística: al publicarse el dataset de entrenamiento, permite estudiar el efecto de la composición del corpus en el rendimiento por idioma.
- Destilación y generación de datos sintéticos: un modelo de 1,3 B parámetros es barato de ejecutar y puede emplearse para producir corpus sintéticos multilingües que alimenten modelos mayores.
- Prototipado de asistentes conversacionales en francés: tras un ajuste por instrucciones (SFT/DPO), puede desplegarse en entornos con presupuesto de cómputo reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una sección de evaluación y un technical report "coming soon", pero no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multilingües en el material proporcionado.

## Requisitos de hardware

- Inferencia en fp16/bf16: aproximadamente 2,6 GB de pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 6-8 GB de VRAM.
- Inferencia en 4 bits: en torno a 1 GB de pesos; cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- GPU recomendadas: cualquier GPU con 8 GB o más para fp16 (RTX 3070/4070, A10, L4); A100/H100 no son necesarias salvo para entrenamiento o lotes grandes.
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas con 6 GB o más usando cuantización.
- Despliegue: transformers (con bitsandbytes para cuantización), vLLM, TGI y llama.cpp/Ollama si se generan pesos GGUF (no se confirma su disponibilidad en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada; a 1,3 B parámetros se espera un throughput alto en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Luciole-1B-Base | 1,32 B | 131.072 | 8 + regionales | Apache 2.0 | Foco en francés y lenguas minoritarias; dataset publicado |
| TinyLlama-1.1B | 1,1 B | 2.048 | en (mayoritario) | Apache 2.0 | Cobertura multilingüe muy limitada |
| Qwen2.5-1.5B | 1,54 B | 32.768 | multilingüe amplio | Apache 2.0 (mayoría de variantes) | Mejor soporte de código y matemáticas, menor foco en lenguas regionales |
| SmolLM2-1.7B | 1,71 B | 8.192 | en (mayoritario) | Apache 2.0 | Optimizado para inglés; sin cobertura de lenguas regionales francesas |

Los datos de los modelos comparados provienen de conocimiento general y no de la información proporcionada en esta búsqueda; conviene verificarlos en sus respectivas model cards. No se dispone de comparaciones de rendimiento cuantitativas entre Luciole-1B-Base y estas alternativas.

## Limitaciones y advertencias

- Modelo estrictamente preentrenado: no debe usarse directamente en producción sin ajuste fino por instrucciones y, preferiblemente, alineación con preferencias (DPO/RLHF).
- Riesgo de generar contenido tóxico u ofensivo: parte del corpus francés proviene de obras de dominio público antiguas con sesgos de otras épocas; el filtrado del dataset sigue en curso.
- Riesgo de alucinación inherente a un modelo base de 1,3 B parámetros, especialmente en tareas de conocimiento factual.
- Rendimiento desigual entre idiomas: fuera del francés e inglés la cobertura cae drásticamente (neerlandés 1,0 %, árabe 0,5 %), por lo que la calidad en esos idiomas será inferior.
- No optimizado para generación de código pese a incluir un 9,2 % de datos de programación.
- La longitud de contexto de 131.072 tokens figura en los metadatos de entrenamiento, pero no se documenta una evaluación específica de recuperación en contextos largos; conviene validarla empíricamente.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero no exime del cumplimiento normativo (RGPD, AI Act) en aplicaciones reales.
- No se documentan datos de arquitectura detallados (capas, dimensiones), lo que dificulta estimar con precisión requisitos de memoria en contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-1B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenLLM-France/Luciole-Training-Dataset
- Repositorio de entrenamiento: https://github.com/OpenLLM-France/Luciole-Training
- Consorcio OpenLLM-France: https://openllm-france.fr/
- LINAGORA Labs: https://labs.linagora.com/
- FineWeb 2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Programa France 2030: https://www.info.gouv.fr/grand-dossier/france-2030
- GENCI: https://www.genci.fr/
- IDRIS: http://www.idris.fr/docs/idris/missions
- BPI France: https://www.bpifrance.fr/
