# NoMusic/LSLM-1

## Resumen

LSLM 1 (Logical Small Language Model) es un modelo de lenguaje de 253 millones de parámetros desarrollado por NoMusic, entrenado desde cero con un objetivo poco habitual: no memorizar conocimiento factual en sus pesos. En lugar de almacenar el mundo en los parámetros, el modelo aprende únicamente lenguaje, lógica y uso de herramientas, y delega los hechos a "knowledge packs" externos: índices full-text SQLite que el modelo consulta mediante una herramienta de búsqueda y cuyas respuestas cita. La premisa es que un modelo pequeño puede resultar útil si se le libera de la carga de memorizar, y que su conocimiento puede actualizarse o sustituirse cambiando el pack en disco sin reentrenar.

Arquitectura decoder-only transformer con RMSNorm, RoPE, GQA (16 cabezas de atención, 8 de KV) y SwiGLU, con embeddings atados y un vocabulario propio de 32.000 tokens (SentencePiece BPE). El contexto declarado es de 2.048 tokens, aunque la aplicación del autor lo ejecuta a 3.072. La licencia es Apache 2.0 y los pesos están disponibles en safetensors y GGUF, lo que permite ejecución local con llama.cpp, Ollama y LM Studio.

Su relevancia actual reside en la separación limpia entre habilidades (en los pesos) y conocimiento (en los packs): el modelo responde 0% en modo cerrado —es decir, sin hechos memorizados— pero alcanza un 70% dentro de su entorno con packs, superando a un baseline de 600M y quedando por debajo de un modelo de 1.7B. Es un experimento sobre honestidad por diseño y sobre cómo reducir requisitos de memoria/VRAM manteniendo utilidad práctica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer con RMSNorm, RoPE, GQA (16 heads / 8 KV heads) y SwiGLU |
| Parametros totales | 253.010.944 (252.968.960 según model card, con embeddings atados) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (la aplicación lo ejecuta a 3.072) |
| Tipos de cuantizacion | GGUF disponible (niveles concretos no especificados); pesos safetensors en precisión original |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 253M de parámetros con embeddings atados, normalización RMSNorm, codificación posicional rotatoria (RoPE), atención con query grouping (GQA) de 16 cabezas de consulta y 8 de clave/valor, y activación SwiGLU. El vocabulario es un SentencePiece BPE propio de 32.000 tokens. No se trata de un modelo MoE ni híbrido SSM: es un transformer clásico optimizado para tamaño reducido.

El entrenamiento se realizó desde cero (la versión previa, `LSLM-beta`, era un fine-tune de Granite 4.2 3B). El objetivo de entrenamiento está orientado a la tarea: el modelo debe buscar primero en el pack, responder solo a partir de los pasajes recuperados y citar la fuente; si el pack no contiene la respuesta, debe indicar que no la encuentra. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; esos datos no están disponibles en la información proporcionada. La innovación destacable no es arquitectónica sino de diseño: el conocimiento se externaliza en índices SQLite full-text intercambiables, y el modelo se entrena para que el pack prevalezca sobre la memoria paramétrica.

## Capacidades

- Generación de texto conversacional en inglés con soporte multi-turno dentro de su ventana de contexto.
- Búsqueda y recuperación sobre knowledge packs locales (índices full-text SQLite) con citación de la fuente.
- Tool calling / function calling: el modelo invoca la herramienta de búsqueda como parte de su flujo de respuesta.
- Razonamiento multi-paso orientado a la tarea: formular la consulta, recuperar pasajes, sintetizar y citar.
- Respuesta honesta ante ausencia de información: ante un sujeto inventado, responde "not found" el 87% de las veces en las pruebas del autor.
- Priorización de la evidencia recuperada sobre el conocimiento memorizado (90% en el test de override).
- Capacidad multilingüe: no disponible (solo inglés declarado).
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Atención al cliente con base de conocimiento actualizable: el modelo consulta un pack con políticas, FAQ y documentación de producto; al cambiar una política basta con regenerar el pack, sin reentrenar, y las respuestas citan la fuente.
- Asistente interno sobre documentación privada: indexar manuales, runbooks o notas del equipo en un pack y desplegar el modelo en local con llama.cpp u Ollama, manteniendo los datos fuera de servicios externos.
- Base de conocimiento normativa o legal: un pack con la versión vigente de una normativa permite responder con citas y sustituir el pack cuando cambie la regulación, algo crítico en entornos donde la información caduca rápido.
- Enciclopedia o referencia de dominio intercambiable: el mismo juego de pesos puede convertirse en referencia médica, técnica o de cualquier área simplemente cambiando el pack en disco.
- Asistente de consulta con requisito de trazabilidad: en flujos donde es obligatorio indicar la fuente de cada afirmación, el diseño de citación del modelo reduce el riesgo de respuestas sin respaldo.
- Despliegue en hardware modesto: con 253M de parámetros y pesos GGUF, el modelo cabe en equipos de consumo y en servidores sin GPU dedicada, lo que lo hace viable para prototipos y entornos con VRAM limitada.
- Evaluación de pipelines RAG: por su comportamiento de "responder solo desde el pack", sirve como componente controlado para probar la calidad de la recuperación sin que la memoria del modelo enmascare fallos del índice.

## Benchmarks y rendimiento

Evaluación del autor sobre 298 preguntas en siete conjuntos, en tres modos: cerrado (sin packs ni herramientas), entorno (prompt del sistema, herramienta de búsqueda y packs) y web (entorno más búsqueda web en vivo).

| Modelo | Cerrado | Entorno | Web |
|---|---|---|---|
| lfm3-1.7b (1.7B) | 48% | 94% | 97% |
| LSLM 1 (253M) | 0% | 70% | 53% |
| baguettotron (321M) | 34% | 56% | 100% |
| Baguettotron-600M (600M) | 38% | 1% | 0% |

Resultados por conjunto de LSLM 1 en modo entorno:

| Conjunto | Acierto |
|---|---|
| Hechos de artículos no vistos | 92% |
| El valor del pack prevalece sobre la memoria | 90% |
| Sujeto inventado, respuesta "not found" | 87% |
| Hechos conocidos | 79% |
| Dos packs en conflicto, reportar ambos | 6% |
| Aritmética | 0% |

Datos de throughput declarados por el autor: aproximadamente 360 tokens/s en la aplicación, unas 4 veces más rápido que un baseline de 1.7B. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 253M de parámetros, en FP16 ocupa aproximadamente 0,5 GB de pesos; en cuantizaciones GGUF de 4 bits, alrededor de 0,15-0,2 GB, más el overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior ofrece margen holgado. Para despliegue en servidor, A100 o H100 no son necesarias y resultan sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: transformers (safetensors), llama.cpp, Ollama y LM Studio con los pesos GGUF; también es compatible con endpoints de inferencia según los tags del repositorio.
- Latencia y throughput: el autor reporta unos 360 tokens/s en su aplicación; no se dispone de cifras independientes de latencia por token ni de throughput en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modo entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LSLM 1 | 253M | 2.048 (3.072 en app) | 70% | Apache 2.0 | HF (safetensors y GGUF) |
| baguettotron | 321M | no disponible | 56% | no disponible | no disponible |
| Baguettotron-600M | 600M | no disponible | 1% | no disponible | no disponible |
| lfm3-1.7b | 1.7B | no disponible | 94% | no disponible | no disponible |

La comparación relevante es de diseño: LSLM 1 con packs (70%) supera a lfm3-1.7b sin packs (48%) pese a ser 6,7 veces más pequeño, mientras que el modelo grande depende en mayor medida de su memoria paramétrica. Los datos de contexto y licencia de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Aritmética prácticamente nula (0% en las pruebas): no lee fórmulas de los packs ni sustituye valores; el autor lo señala como debilidad conocida y trabajo futuro.
- Manejo pobre de conflictos entre packs: reportar ambas versiones cuando dos packs discrepan acierta solo el 6%.
- Dependencia total del pack para hechos: sin packs responde 0% en modo cerrado; fuera de su entorno la utilidad factual es mínima.
- Búsqueda web limitada: 53% en modo web, por debajo del modo entorno (70%).
- Solo inglés: no hay soporte declarado de otros idiomas, lo que limita su uso en castellano sin trabajo adicional.
- Contexto corto (2.048 tokens, 3.072 en la aplicación): insuficiente para documentos largos sin trocear y recuperar.
- Riesgo de alucinación reducido por diseño pero no eliminado: el 87% en "not found" ante sujetos inventados implica que aún hay margen de error.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los knowledge packs que se utilicen, que son responsabilidad del usuario.
- Madurez: primera release del modelo propio del autor, con debilidades reconocidas y sin benchmarks estándar publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoMusic/LSLM-1
- Paper (PDF en el repositorio): https://huggingface.co/NoMusic/LSLM-1/blob/main/paper.pdf
- Referencias arXiv citadas en los tags: arxiv:2504.18225 y arxiv:2607.12831
- Repositorio de la aplicación completa (UI web local, búsqueda de knowledge packs, instalador para macOS/Windows/Linux): el enlace figura truncado en la model card ("on Git..."), no disponible completo en la información proporcionada.
