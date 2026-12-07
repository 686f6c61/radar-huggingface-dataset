# unlimitedpipe/decide-0.5b-GGUF

## Resumen

unlimitedpipe/decide-0.5b es un modelo de decisión de 0,5 mil millones de parámetros derivado de Qwen2.5-0.5B-Instruct mediante LoRA. No genera respuestas: recibe una pregunta junto con fuentes numeradas y devuelve únicamente los índices de las fuentes que la responden (por ejemplo, `USE 2 5`) o la etiqueta `NONE`. Está pensado como componente interno del pipeline RAG de UnlimitedPipe, donde un código posterior redacta la respuesta a partir de los títulos, fechas y resúmenes de las fuentes seleccionadas, de modo que el texto final no contiene palabras ni cifras ajenas a las fuentes.

El modelo resuelve un problema concreto: separar la selección de evidencia de la generación de texto. Al delegar la decisión en un modelo pequeño y determinista, el sistema puede citar con precisión y usar la probabilidad del primer token como medida de confianza. La versión publicada es la build 8, que añade 22.821 ejemplos sobre eventos históricos (huracanes desde 1851, tifones desde 1951, tormentas solares, resultados empresariales, registros gubernamentales de Reino Unido, Canadá y la UE, contratos federales de EE. UU. y eventos de mercado cripto).

La relevancia práctica está en su coste: funciona en CPU (unos 5 segundos de mediana en 2 núcleos) y se distribuye en GGUF para Ollama, lo que permite integrarlo en entornos sin GPU. La licencia Apache 2.0 y el tamaño reducido lo hacen apto para producción, aunque su alcance es muy estrecho: conoce un único prompt y no es un modelo conversacional general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste LoRA (r=16 en todas las capas lineales) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones no detalladas en la información disponible) |
| Idiomas soportados | Inglés (en), tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,1 GB; el modelo base se distribuye en safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso, y se ajusta con LoRA de rango 16 aplicado a todas las capas lineales. El entrenamiento consiste en una única pasada sobre 70.609 ejemplos de decisión: 47.788 de la build 7 y 22.821 nuevos sobre historia añadidos para la build 8. Los datos proceden exclusivamente de fuentes públicas y con licencia abierta: obras del gobierno federal de EE. UU., registros gubernamentales de Reino Unido, Canadá y la UE bajo sus licencias abiertas, y frases propias de UnlimitedPipe generadas a partir de datos abiertos. Aproximadamente el 30 % de los ejemplos corresponden a la clase "not covered" (ninguna fuente responde).

El ajuste se completó en unas 6 horas sobre una única GPU T4. No se menciona RLHF ni DPO; el entrenamiento es supervisado sobre pares pregunta-fuentes-decisión. La innovación principal no es arquitectónica sino de diseño del sistema: el modelo solo emite índices de fuentes, y la respuesta final la compone código determinista a partir de los metadatos de esas fuentes. Las builds anteriores están disponibles en las ramas `build-7`, `build-6` y `build-5`.

## Capacidades

- Selección de fuentes en RAG: dada una pregunta y un conjunto de fuentes numeradas, devuelve los índices de las que la responden (`USE 2 5`) o `NONE`.
- Abstención explícita: emite `NONE` cuando ninguna fuente responde, lo que permite al sistema mostrar los elementos más cercanos sin fabricar una respuesta.
- Preguntas sobre el pasado: maneja consultas con año o mes explícito ("earthquakes in japan in 2024", "cpi march 2021") gracias a los datos históricos de las builds 7 y 8.
- Calibración de confianza: la probabilidad del primer token indica la seguridad de la decisión; con confianza del 95 % o superior acertó 210 de 233 veces en la evaluación de la build 8.
- Salida restringida: no genera prosa, solo la etiqueta de decisión, lo que elimina el riesgo de alucinación en esta etapa del pipeline.
- Multilingüe limitado: inglés y tailandés.
- No soporta tool calling, function calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Atención al cliente con base documental: el modelo selecciona qué artículos de la base de conocimiento responden a la consulta del usuario; el sistema compone la respuesta citando esos artículos, lo que garantiza trazabilidad y evita afirmaciones no respaldadas.
- Búsqueda con citas verificables: en un motor de búsqueda interno, decide qué documentos del índice responden a la consulta y el frontend muestra solo esos resultados con su cita, reduciendo el ruido de coincidencias léxicas.
- Preguntas sobre series históricas: consultas como "huracanes en 2005" o "resultados trimestrales de 2021" se resuelven contra el catálogo de registros públicos, un escenario para el que la build 8 fue entrenada explícitamente.
- Despliegue en entornos sin GPU: al ejecutarse en CPU en unos 5 segundos de mediana, es adecuado para servidores modestos, dispositivos edge o contenedores sin acelerador.
- Filtrado previo en pipelines grandes: como etapa barata antes de un modelo generador mayor, descarta fuentes irrelevantes y reduce el contexto que se envía al modelo de redacción, bajando coste y latencia.
- Detección de cobertura documental: la salida `NONE` permite monitorizar qué preguntas de los usuarios no cubre la base de conocimiento, alimentando la planificación editorial o la ampliación del corpus.
- Asistente de investigación con corpus cerrado: en un archivo de prensa o de documentos oficiales, el modelo indica qué piezas responden a una consulta y el sistema presenta un resumen con enlaces a las fuentes originales.

## Benchmarks y rendimiento

Los resultados provienen de la evaluación del autor sobre preguntas escritas como las teclea la gente, pasadas por la búsqueda de `ask` y etiquetadas a mano. Cada decisión se puntúa estrictamente según la respuesta que genera el código a partir de ella.

| Modelo | Blind (40) | Blind 2 (42) | Blind 3, pasado (43) | Real (70) | Más inglés (45) | Tiempo mediano en 2 CPU |
|---|---|---|---|---|---|---|
| decide-0.5b build 8 (este modelo) | 37 (92 %) | 28 (67 %) | 37 (86 %) | 67 (96 %) | 44 (97 %) | unos 5 s |
| decide-0.5b build 7 | 36 (90 %) | 27 (64 %) | 37 (86 %) | 67 (96 %) | 44 (97 %) | unos 4,5 s |
| decide-0.5b build 6 | 36 (90 %) | 28 (67 %) | 26 (60 %) | 66 (94 %) | 44 (97 %) | 3 a 5 s |
| decide-0.5b build 5 | 35 (87 %) | 29 (69 %) | no disponible | 65 (93 %) | 45 (100 %) | 3 a 5 s |
| ask-0.5b build 4 (redacta sus respuestas) | 35 (87 %) | no disponible | no disponible | 67 (95 %) | 45 (100 %) | unos 13 s |
| Qwen3.5 2B (redacta sus respuestas) | 35 (87 %) | no disponible | no disponible | 45 (64 %) | 29 (64 %) | no disponible |
| Phi-4 mini (redacta sus respuestas) | 34 (85 %) | no disponible | no disponible | 42 (60 %) | 34 (75 %) | no disponible |
| Qwen3.5 4B (redacta sus respuestas) | 31 (77 %) | no disponible | no disponible | 56 (80 %) | 39 (86 %) | no disponible |

Advertencias del autor sobre la evaluación: las columnas blind usan preguntas escritas antes del entrenamiento y nunca empleadas para construirlo. En blind 3, tres preguntas aparecen literalmente entre las preguntas de entrenamiento generadas para la build 7, por lo que se puntúa sobre las otras 43; además, los fallos de la build 6 en ese conjunto motivaron la build 7, lo que favorece a las builds 7 y 8. Los conjuntos "Real" y "Más inglés" también influyeron en el entrenamiento. En la build 8, con confianza del 95 % o superior (233 de 240 respuestas), acertó 210 veces; por debajo de ese umbral, 3 de 7.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 494 millones de parámetros, la inferencia en FP16 requiere alrededor de 1 GB de pesos, y las cuantizaciones GGUF reducen esa cifra por debajo de 1 GB.
- GPU recomendadas: el autor no especifica ninguna; el modelo está diseñado para funcionar en CPU. Cualquier GPU consumer reciente (RTX 3060 o superior) puede ejecutarlo con holgura.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de memoria, e incluso en CPU.
- Opciones de despliegue: Ollama mediante `ollama pull hf.co/unlimitedpipe/decide-0.5b-GGUF`; llama.cpp y otros runners compatibles con GGUF; el pipeline UnlimitedPipe lo instala con `unlimited setup`. Compatible con endpoints.
- Latencia y throughput: unos 5 segundos de mediana por decisión en 2 núcleos de CPU (build 8); no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unlimitedpipe/decide-0.5b | 494 M | no disponible | Selección de fuentes en RAG, salida restringida | Apache 2.0 | Hugging Face (GGUF), Ollama |
| Qwen3.5 2B | 2 B (aprox.) | no disponible | Generación de respuestas con RAG | no disponible | no disponible |
| Phi-4 mini | no disponible | no disponible | Generación de respuestas con RAG | no disponible | no disponible |
| Qwen3.5 4B | 4 B (aprox.) | no disponible | Generación de respuestas con RAG | no disponible | no disponible |

La comparación del autor no es de igualdad de tareas: decide-0.5b solo selecciona fuentes, mientras que los modelos Qwen3.5 y Phi-4 mini redactan la respuesta completa. En esa comparación, decide-0.5b obtiene mejores puntuaciones de exactitud de respuesta (96 % en el conjunto Real frente al 64-80 % de los generadores) y es entre 2 y 3 veces más rápido en CPU, a costa de no producir texto libre.

## Limitaciones y advertencias

- Algunas preguntas actuales reciben "not covered" cuando una fuente sí responde (por ejemplo, "crude oil price"); en ese caso `ask` muestra los elementos más cercanos, pero la respuesta directa se pierde.
- Algunas preguntas que ninguna fuente responde reciben una respuesta a partir de las fuentes más próximas; cada respuesta cita sus fuentes, por lo que conviene verificarlas.
- En algunos listados selecciona las cinco fuentes que se le permiten, incluidas algunas que no responden.
- Las respuestas se leen como listas de titulares; para explicarlas hace falta un modelo mayor.
- Conoce un único prompt, `unlimitedpipe.decide.PROMPT`; no es un modelo de propósito general ni conversacional.
- Idiomas limitados a inglés y tailandés; el castellano no está entre los soportados.
- Los valores de índices bursátiles (S&P 500, Dow, Nasdaq, Nikkei, VIX) se excluyeron del entrenamiento por restricciones de republicación de sus propietarios, por lo que esas consultas no están cubiertas.
- La evaluación procede del propio autor, con conjuntos pequeños (40-70 preguntas) y solapamientos documentados entre preguntas de test y de entrenamiento en algunos casos; los resultados deben interpretarse con cautela.
- Licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, igual que el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unlimitedpipe/decide-0.5b-GGUF
- Repositorio UnlimitedPipe: https://github.com/Fuyuki0/unlimitedpipe
- Directorio de investigación de `ask`: https://github.com/Fuyuki0/unlimitedpipe/tree/main/research/ask
- Dataset de entrenamiento: https://huggingface.co/datasets/unlimitedpipe/decide-sft-public
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
