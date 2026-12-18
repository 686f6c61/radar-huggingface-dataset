# rao-studios/emerson-thread

## Resumen

Emerson Thread es un modelo de especialización literaria desarrollado por Rao Studios dentro del ecosistema Braid. No es un modelo autónomo: funciona como un "Thread" acoplado a un modelo base denominado commons, `rao-studios/braid-commons-mamba3-1.5b-bf16`, una arquitectura Mamba-3 (state-space model) de 1.5B parámetros. El Thread aporta los bloques 0 a 11 entrenados sobre el corpus de Ralph Waldo Emerson (124 obras: ensayos, discursos, cartas y conferencias) y un índice de 980.122 tokens que permite citar cada token generado a la pasada exacta del corpus de la que proviene.

Su relevancia radica en el mecanismo de procedencia (provenance): cada token generado se reparte entre dos "strands" (el commons y el Thread), y cuando el Thread domina la generación, el token se cita a un documento, parte y offset concretos del corpus. Esto lo convierte en una herramienta orientada a escritura asistida con trazabilidad de fuentes, no a un asistente conversacional.

El repositorio ocupa 10,5 GB y se distribuye bajo licencia Apache 2.0, con soporte exclusivo para inglés y dependencia estricta del commons en el cut 12 (pack `04e49e933e89`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-3 (state-space model, SSM); el Thread aporta bloques 0-11 y comparte el tail (bloques 12-23, embedding y final norm) con el commons |
| Parametros totales | 1.5B (heredados del commons Mamba-3 1.5B; el Thread en sí pesa 2.47 GB en bloques) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16; el repositorio no documenta cuantizaciones GGUF ni otras) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (bloques e índice), más ficheros JSON/JSONL de metadatos y `shared-ngrams.bin` |
| Tokenizer | Llama 3.1 (Meta), no incluido en el repositorio; se distribuye con el commons |
| Librería | `braid` |
| Pipeline | `text-generation` |
| Modelo base | `rao-studios/braid-commons-mamba3-1.5b-bf16` (cut 12, pack `04e49e933e89`) |
| Tamaño del repositorio | 10.5 GB |
| Corpus de entrenamiento | 124 obras de Ralph Waldo Emerson, 980.122 tokens indexados, 1.963 particiones |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mamba-3 (SSM) dividida en dos mitades: el commons proporciona los bloques 12 a 23, el embedding y la normalización final, mientras que el Thread entrena y aporta los bloques 0 a 11 sobre el corpus de Emerson. Esta división permite que el Thread ocupe solo 2,47 GB en lugar de un modelo completo. El índice asociado (8,06 GB) almacena cada uno de los 980.122 tokens del corpus indexado por su residual tras el bloque 12, de modo que en inferencia cada token generado se busca en el índice y, si coincide, se devuelve la cita correspondiente (documento, parte y offset).

El entrenamiento se realizó contra un pack concreto del commons (hash SHA-256 `04e49e933e8918a6c59d90425dc19d8c69aafe28b721f07ddaca71f566f2a7ce`), y Braid verifica al cargar los hashes del pack, del seam en el cut 12, del vocabulario y del tokenizer. El repositorio incluye `training-steps.jsonl` y `training-evals.jsonl` con la pérdida por paso y la evaluación final, aunque los valores numéricos no se detallan en la información disponible. No se documenta el uso de RLHF, DPO ni datos adicionales fuera del corpus de Emerson, ni innovaciones como decodificación especulativa o atención lineal más allá del propio SSM. Los checkpoints de entrenamiento (36 GB) se excluyen del repositorio y solo los lee la comprobación de replay de Braid.

## Capacidades

- Generación de texto en continuación libre: el modelo escribe a partir de un texto dado, sin modo chat ni instrucciones.
- Especialización en registro literario: reproduce el estilo de Ralph Waldo Emerson (ensayos, discursos, cartas) cuando el contexto "se inclina" hacia su prosa.
- Procedencia con citas: cada token generado puede citarse a un documento, parte y offset del corpus; el panel Ghost de Craft muestra la cuota de cada strand (commons y Thread) por token.
- Reparto de "royalties": la contribución de cada strand se cuantifica por token (por ejemplo, 0,69 para Emerson y el resto para el commons en el ejemplo de la model card).
- Búsqueda por n-gramas compartidos: `shared-ngrams.bin` contiene los trigramas de tokens compartidos por dos o más documentos del corpus.
- Multilingüe: no; solo inglés.
- Tool calling / function calling: no disponible; la model card indica explícitamente que no es un modelo de chat ni está ajustado a instrucciones.
- Agentes y razonamiento multi-paso: no soportado de forma nativa.
- Capacidades especiales: modo de citación y trazabilidad de procedencia integrado en el ecosistema Braid/Craft.

## Casos de uso

- Escritura asistida con trazabilidad de fuentes: en Craft (modo Write con Ghost activado), el autor escribe un fragmento y el braid continúa desde donde se detuvo; cada token generado se cita a la pasada de Emerson que lo originó, lo que permite auditar de dónde sale cada frase sugerida.
- Estudio académico de estilo y autoría: investigadores pueden analizar la contribución relativa del commons frente al Thread (cuotas por token) para estudiar cómo un modelo base "conoce" fragmentos célebres frente a los que solo el corpus especializado aporta.
- Generación de prosa en registro emersoniano: redacción de ensayos, discursos o cartas con el estilo del autor del siglo XIX, útil para ejercicios creativos, imitación estilística controlada o material didáctico de literatura.
- Sistemas de atribución y detección de citas: el índice de 980.122 tokens y las citas por offset permiten construir herramientas que verifiquen si un texto generado coincide con pasajes concretos del corpus (con la advertencia de que la cita no es una comprobación de cita literal).
- Demostraciones de provenance en IA generativa: el mecanismo de dos strands con reparto de contribución sirve como caso de estudio para diseñar sistemas de atribución y compensación en modelos especializados.
- Evaluación de arquitecturas SSM en tareas de especialización: el par commons + Thread permite medir cuánto aporta un fine-tuning de bloques iniciales sobre un Mamba-3 de 1,5B en un dominio concreto, comparando pérdidas en `training-evals.jsonl`.
- Integración en pipelines de Braid: mediante `braid import` del commons en el cut 12 y descarga del Thread a `~/.rao/braid/threads/emerson`, se puede desplegar localmente para experimentos de continuación de texto con citas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye `training-evals.jsonl` con la evaluación de cierre, pero sus valores no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el commons Mamba-3 1.5B en BF16 requiere aproximadamente 3-4 GB de VRAM para los pesos; el Thread añade 2,47 GB de bloques y el índice 8,06 GB, por lo que el despliegue completo con índice en memoria ronda los 13-15 GB. Sin cargar el índice, la inferencia se acerca a un modelo de 1,5B estándar.
- GPU recomendadas: no disponible en la documentación; por tamaño, cabría en GPUs consumer de gama alta (RTX 4090 de 24 GB) con el índice cargado, y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en consumer GPU: sí, previsiblemente en RTX 4090 (24 GB) y posiblemente en GPUs de 16 GB si el índice se carga bajo demanda o en disco; no se documenta soporte para GPUs de 8 GB con índice completo.
- Opciones de despliegue: exclusivamente mediante la librería `braid` y la aplicación Craft (Settings › Braid › Thread models › Emerson Thread › Download). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emerson Thread (rao-studios) | 1.5B (commons Mamba-3) | No disponible | Prosa de Emerson con citas de procedencia | Apache 2.0 | Hugging Face + Braid/Craft |
| Emerson Thread 444m (rao-studios) | 444M (commons Mamba-3) | No disponible | Mismo corpus, commons más pequeño | No disponible | Hugging Face |
| Generative Media Security Thread (rao-studios) | No disponible | No disponible | Artículos académicos de seguridad de medios generativos | No disponible | Hugging Face |
| Commons Mamba-3 1.5B BF16 (rao-studios) | 1.5B | No disponible | Modelo base de inglés sin especialización | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de chat ni está ajustado a instrucciones: solo continúa texto; no debe usarse como asistente conversacional.
- La cita indica dónde está el match del token en el corpus, no es una comprobación de cita literal; un token sin cita puede aun así evocar a Emerson.
- El corpus proviene de un escritor del siglo XIX y refleja las visiones de su época; pueden aparecer sesgos históricos en la generación.
- Solo inglés; no hay soporte multilingüe documentado.
- Dependencia estricta del commons en el cut 12: el Thread no carga sin el pack `04e49e933e89` y falla si los hashes de pack, seam, vocabulario o tokenizer no coinciden.
- El tokenizer de Llama 3.1 no está en el repositorio y debe obtenerse del commons; la mención "Built with Llama" implica revisar los términos de la licencia de Llama 3.1 además de la Apache 2.0 del repositorio.
- El índice de 8,06 GB eleva mucho los requisitos de memoria y almacenamiento (10,5 GB totales) frente a un modelo de 1,5B convencional.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ) ni soporte en motores de inferencia estándar, lo que limita su despliegue fuera del ecosistema Braid.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de continuación sin RLHF documentado, la fidelidad factual no está garantizada.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la dependencia del tokenizer de Llama 3.1 puede introducir restricciones adicionales que deben verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/rao-studios/emerson-thread
- Commons base: https://huggingface.co/rao-studios/braid-commons-mamba3-1.5b-bf16
- Variante 444m: https://huggingface.co/rao-studios/emerson-thread-444m
- Thread académico de seguridad de medios generativos: https://huggingface.co/rao-studios/generative-media-security-thread
- Repositorio Braid: https://github.com/rao-studios/Braid
