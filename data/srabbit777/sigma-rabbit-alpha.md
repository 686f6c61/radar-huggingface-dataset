# SRABBIT777/SIGMA-RABBIT-ALPHA

## Resumen

SIGMA-RABBIT-ALPHA es una cuantización en formato GGUF del modelo MiniMax-M3.1-Flash, publicada por el usuario SRABBIT777 bajo el identificador `SRABBIT777/SIGMA-RABBIT-ALPHA`. Según la model card, el modelo base es MiniMax-M3.1-Flash, un modelo multimodal any-to-any de MiniMax con una ventana de contexto de 1 millón de tokens, capacidad de entrada de texto, imagen y vídeo, y soporte de tool calling. La model card describe el origen del modelo como un "stealth model" (Space Bunny Alpha) que apareció sin desarrollador identificado el 23 de septiembre de 2026 y fue reconocido por MiniMax como una versión temprana de M3.1 Flash el 19 de octubre de 2026.

La relevancia de esta ficha radica en que ofrece una distribución cuantizada (IQ2_XXS en cuatro partes, con proyector multimodal mmproj y un draft model DSpark para decodificación especulativa) que permite ejecutar un modelo de 426.186.370.176 parámetros en hardware de 192 GB de memoria unificada o en configuraciones híbridas de GPU y RAM. El repositorio ocupa 140,9 GB y acumula 1387 descargas con 1 like en el momento de la consulta.

La licencia es la MiniMax Community License (etiquetada como `other`), orientada a uso no comercial según la propia model card. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada; los únicos datos de evaluación proceden de la suite propietaria StealthMark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniMax-M3.1-Flash; la model card no detalla la arquitectura interna) |
| Parametros totales | 426.186.370.176 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (según la model card) |
| Tipos de cuantizacion | GGUF IQ2_XXS (4 partes); proyector multimodal en F16, Q8_0, Q6_K y Q4_K; draft DSpark en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | minimax-community-license (etiqueta `other`, uso no comercial según la model card) |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base MiniMax-M3.1-Flash: no se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de parámetros activos. El dato de parámetros totales (426.186.370.176) procede de los metadatos del Hub y corresponde al modelo completo, no a una variante cuantizada concreta. La model card menciona explícitamente la existencia de 60 capas de expertos (`--n-cpu-moe 60`), lo que indica que el modelo base emplea una arquitectura de mezcla de expertos (MoE), aunque no se publica el número de expertos activos por token.

En cuanto al entrenamiento, no se dispone de información sobre el número de tokens utilizados, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí documenta innovaciones de despliegue: la inclusión de un modelo draft DSpark (`dspark-MiniMax-M3.1-Flash-Q8_0.gguf`, 2,1 GB) que, según el autor, acelera la inferencia aproximadamente 1,5 veces en código y matemáticas mediante decodificación especulativa (`--spec-type draft-dspark`), y un proyector multimodal separado (`mmproj`) en cuatro precisiones para entrada de imagen y vídeo. También se menciona el uso de `imatrix` (matriz de importancia) para la cuantización IQ2_XXS.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de razonamiento (etiquetas think, según los tags `reasoning`).
- Capacidad multimodal any-to-any: entrada de texto, imagen y vídeo según la model card y el pipeline `any-to-any`.
- Soporte de tool calling / function calling (confirmado en la model card: "Tool calls: Yes").
- Ventana de contexto de 1 millón de tokens, adecuada para documentos extensos y conversaciones largas.
- Decodificación especulativa mediante draft model DSpark para acelerar tareas de código y matemáticas.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp, Ollama y servidores compatibles con la API de OpenAI.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Análisis de documentos extensos: el contexto de 1 millón de tokens permite procesar libros completos, expedientes legales o bases de código íntegras en una sola pasada, sin necesidad de fragmentación y recuperación externa.
- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con entrada de imagen (capturas de pantalla, fotos de productos) gracias al proyector mmproj incluido en el repositorio.
- Asistentes de código con tool calling: la combinación de razonamiento, tool calling y decodificación especulativa DSpark (aproximadamente 1,5 veces más rápida en código y matemáticas) lo hace adecuado para agentes de programación que invocan herramientas y ejecutan pasos múltiples.
- Análisis de vídeo para vigilancia o control de calidad: la entrada de vídeo documentada en la model card permite inspección automatizada de grabaciones, con la advertencia de que el rendimiento real no está validado por benchmarks públicos.
- Investigación sobre modelos "stealth" y trazabilidad: el repositorio documenta el caso Space Bunny Alpha y su identificación como versión temprana de MiniMax M3.1 Flash, lo que lo convierte en material de estudio para análisis de tokenizadores y atribución de modelos.
- Despliegue local en estaciones de trabajo de 192 GB: la cuantización IQ2_XXS en cuatro partes está pensada para máquinas de 192 GB de memoria unificada (por ejemplo, Mac con memoria unificada) o configuraciones de 32 GB de VRAM con 128 GB de RAM del sistema, lo que permite ejecutar un modelo de 426.000 millones de parámetros sin infraestructura de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente resultados de la suite propietaria StealthMark 1.8.10:

| Prueba (StealthMark 1.8.10) | Resultado |
|---|---|
| Puntuación global | 45,5 |
| General Intelligence | 35,7 |
| Visual Intelligence | 64,4 |
| Selfie | 78,9 |
| Raccoon | 74,3 |
| Beach | 67,8 |
| Mona Lisa | 49,9 |
| Ground Truth | 42,7 |
| Foresight | 35,8 |
| Latch | 34,4 |
| Newton's Mirror | 24,9 |

La model card también indica una velocidad de aproximadamente 300 tokens por segundo en las pruebas del autor, sin especificar el hardware utilizado. No hay comparación con modelos de referencia en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: la cuantización IQ2_XXS ocupa 135 GB repartidos en cuatro partes. La model card recomienda máquinas de 192 GB de memoria unificada o, alternativamente, una GPU de 32 GB de VRAM con 128 GB de RAM del sistema.
- Reparto de expertos: el parámetro `--n-cpu-moe 60` mantiene las 60 capas de expertos en RAM del sistema; el autor recomienda bajarlo hasta llenar la GPU. En un Mac de 192 GB se puede omitir.
- Proyector multimodal: entre 0,49 GB (Q4_K) y 1,7 GB (F16) adicionales según la precisión elegida.
- Draft model DSpark: 2,1 GB adicionales para decodificación especulativa.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por el tamaño, encaja en configuraciones de 32 GB de VRAM (por ejemplo, RTX 5090 o A6000) combinadas con 128 GB de RAM, o en estaciones con memoria unificada de 192 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/SRABBIT777/SIGMA-RABBIT-ALPHA:IQ2_XXS`) y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: aproximadamente 300 tokens por segundo según las pruebas del autor, sin hardware especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIGMA-RABBIT-ALPHA (esta ficha) | 426.186.370.176 (cuantizado IQ2_XXS) | 1.000.000 tokens | Texto, imagen, vídeo | minimax-community-license (no comercial) | GGUF en Hugging Face |
| MiniMax-M3.1-Flash (base) | no disponible | 1.000.000 tokens | Texto, imagen, vídeo | MiniMax Community License | Pesos originales en Hugging Face |
| Space Bunny Alpha (versión stealth) | no disponible | 1.000.000 tokens | Texto, imagen, vídeo | no disponible | Acceso stealth finalizado según la model card |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, contexto, modalidades y licencia.

## Limitaciones y advertencias

- Licencia: la MiniMax Community License se describe en la model card como de uso no comercial; cualquier uso comercial requiere verificación legal independiente.
- Benchmarks: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones estándar publicadas; los únicos datos son de la suite propietaria StealthMark, lo que dificulta la comparación objetiva con otros modelos.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- Arquitectura: no se publica el número de parámetros activos ni la arquitectura interna, lo que limita la estimación precisa de requisitos y latencia.
- Origen del modelo: la model card documenta que el modelo base proviene de un "stealth model" (Space Bunny Alpha) sin desarrollador identificado inicialmente; la atribución a MiniMax se basa en pruebas de tokenización del autor de la model card, no en documentación oficial de MiniMax.
- Cuantización agresiva: IQ2_XXS es una cuantización de muy baja precisión (2 bits por peso aproximadamente), lo que puede degradar la calidad respecto al modelo base; el autor la describe como "el tamaño más pequeño que recomendamos".
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad ni tasas de alucinación; el uso en producción debería incluir validación humana.
- Hardware: requiere al menos 192 GB de memoria total (unificada o GPU + RAM), lo que excluye su ejecución en GPUs de consumo convencionales sin memoria del sistema extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SRABBIT777/SIGMA-RABBIT-ALPHA
- Modelo base MiniMax-M3.1-Flash: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Licencia: https://huggingface.co/stealth-model/space-bunny-alpha/blob/main/LICENSE
- Guía del modelo (Space Bunny Alpha): https://spacebunnyalpha.com/
- Comparativa M3.1 Flash vs Space Bunny Alpha: https://stealthmodels.com/compare/minimax-m3.1-flash-vs-space-bunny-alpha
- Prueba de tokenizador: https://spacebunnyalpha.com/#tokenizer-comparison
- Leaderboard StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Sitio de Stealth Models: https://stealthmodels.com/
