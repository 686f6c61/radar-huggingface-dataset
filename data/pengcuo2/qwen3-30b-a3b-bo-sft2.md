# Pengcuo2/Qwen3-30B-A3B-bo-sft2

## Resumen

Qwen3-30B-A3B-bo-sft2 es un ajuste fino del modelo base Qwen3-30B-A3B-Base (arquitectura MoE, 30.564 millones de parámetros totales y aproximadamente 3B activos por token) orientado a la lengua tibetana escrita. Lo desarrolla el usuario Pengcuo2 y su propósito principal es la traducción bidireccional tibetano-chino, además de respuestas bilingües en ambos idiomas. El checkpoint actual es la ronda 6 de investigación (sft6), aunque el repositorio conserva el sufijo "sft2" en la URL.

La relevancia del modelo radica en su tratamiento específico del tibetano: se amplió el vocabulario del tokenizador con 8.192 tokens BPE tibetanos y se modificó la regex de pre-tokenización para preservar las marcas combinantes Unicode, reduciendo el consumo de 5,7 a 1,2 tokens por sílaba. Sobre esa base se realizaron dos fases de preentrenamiento continuado (0,7B y 0,6B tokens) y un SFT de una época sobre 6,83M de muestras (409M tokens).

El resultado es un modelo especializado en traducción tibetano-chino con un rendimiento claramente superior a NLLB-200-3.3B y MADLAD-400-7B-mt en las pruebas publicadas por el autor, aunque con capacidad conversacional libre más débil que la traducción. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | 30.564.628.480 |
| Parametros activos | Aproximadamente 3B (MoE 30B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors bfloat16; compatible con vLLM como checkpoint Qwen3-MoE estándar) |
| Idiomas soportados | Tibetano (bo), chino (zh); replay de inglés durante el entrenamiento |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-30B-A3B-Base, un transformer con mezcla de expertos (MoE) de 30.564 millones de parámetros totales y unos 3B activos por token. Sobre esa arquitectura se aplicaron tres etapas: extensión del tokenizador, preentrenamiento continuado en dos fases y ajuste supervisado.

La extensión del tokenizador añadió 8.192 tokens BPE tibetanos al vocabulario de Qwen3 (159.872 filas) y cambió la regex de pre-tokenización para que las marcas combinantes Unicode (`\p{M}`) permanezcan unidas a las letras; la tokenización de chino e inglés no se modificó. El preentrenamiento continuado tuvo dos etapas: la primera (0,7B tokens) con 70% tibetano (crawl web MC² y Wikipedia tibetana), 15% chino y 15% inglés de replay; la segunda (0,6B tokens) con 30% texto alineado tibetano-chino intercalado, 18% diálogo tibetano, 25% MC² más Wikipedia, 13% chino y 13% inglés de replay.

El SFT se ejecutó durante una época sobre 6,83M de muestras (409M tokens) partiendo de los pesos de la etapa 2. Incluyó 3,74M de pares humanos tibetano-chino de dos corpus del NBSDC (noticias, gobierno, texto legal y frases cotidianas), 0,2M de frases tibetanas formales de MC² con traducciones al chino automáticas, muestras de respuesta bilingüe y traducción turno a turno construidas a partir de diálogos chinos (LCCC) traducidos automáticamente al tibetano, frases de Tatoeba, QA cotidiano sintético generado con Qwen3-30B-A3B-Instruct-2507 y filtrado con LaBSE, un diccionario de términos modernos, QA de comprensión lectora tibetana (TiconvQA) y un subconjunto de datos de sft2. El entrenamiento se realizó con Megatron-Bridge sobre 8×GB200.

## Capacidades

- Traducción bidireccional tibetano-chino con instrucción explícita ("请把下面这段话翻译成藏文。" / "请把下面这段话翻译成中文。").
- Respuesta bilingüe por defecto: primero en tibetano y después en chino, con un borrador corto en chino dentro de etiquetas think.
- Respuesta en un solo idioma mediante instrucciones como "只用藏文回答。" o "只用中文回答。".
- Traducción turno a turno en conversaciones multi-turno.
- Comprensión lectora y QA en tibetano (entrenado con TiconvQA).
- Manejo de vocabulario moderno mediante diccionario de términos.
- Capacidad de chino conservada: CMMLU 85,5 y C-Eval 86,5 en evaluación 5-shot con option-logit scoring.
- Cumplimiento del formato bilingüe del 94,4% en 500 prompts retenidos.
- Compatible con vLLM como checkpoint Qwen3-MoE estándar.

## Casos de uso

- Traducción de documentación oficial y textos legales: el modelo se entrenó con corpus del NBSDC de noticias, gobierno y texto legal, por lo que es adecuado para traducir comunicados, normativa y documentos administrativos entre tibetano y chino con instrucción explícita de traducción.
- Localización de contenido web y enciclopédico: al haber incluido MC² y Wikipedia tibetana en el preentrenamiento, puede traducir artículos y páginas informativas, aunque el rendimiento en texto de origen externo es más limitado (ver limitaciones).
- Atención al cliente bilingüe en comunidades tibetano-parlantes: el modelo responde por defecto en tibetano y chino, lo que permite atender consultas en ambos idiomas en un mismo hilo conversacional.
- Traducción de frases cotidianas y diálogos: el SFT incluyó frases cortas de uso diario y diálogos traducidos, lo que lo hace útil para aplicaciones de mensajería o asistentes de conversación.
- Herramienta de apoyo a traductores: la salida bilingüe con borrador en chino dentro de etiquetas think permite revisar y comparar ambas versiones antes de publicar.
- Procesamiento de corpus tibetanos para investigación lingüística: la reducción de 5,7 a 1,2 tokens por sílaba abarata el procesamiento de grandes volúmenes de texto tibetano en pipelines de NLP.
- Enseñanza de lenguas: la posibilidad de solicitar respuesta solo en tibetano o solo en chino facilita materiales de aprendizaje y ejercicios de traducción.

## Benchmarks y rendimiento

Métrica: chrF++ calculado tras dividir el texto objetivo en unidades (un carácter por token en chino, una sílaba por token en tibetano). Los números no son comparables con el chrF++ plano de la versión anterior (sft2) de la model card. Todos los sistemas se ejecutaron con decodificación greedy sobre las mismas frases.

Pares humanos retenidos (conjuntos muestreados de los dos corpus del NBSDC y excluidos del entrenamiento):

| Sistema | bo→zh formal / cotidiano / NWMU | zh→bo formal / cotidiano / NWMU |
|---|---|---|
| NLLB-200-3.3B | 16,8 / 17,4 / 13,5 | 28,1 / 28,7 / 24,6 |
| Qwen3.8-27B | 36,2 / 27,5 / 24,2 | – |
| Qwen3.5-397B-A17B (FP8) | 45,7 / 33,6 / 30,9 | – |
| Este modelo | 56,2 / 42,5 / 41,1 | 64,9 / 56,7 / 52,1 |

FLORES-200 devtest (1012 frases, texto enciclopédico de origen inglés con abundantes nombres extranjeros):

| Sistema | bo→zh | zh→bo |
|---|---|---|
| NLLB-200-3.3B | 17,1 | 27,3 |
| MADLAD-400-7B-mt | 19,6 | 23,2 |
| Qwen3.8-27B | 20,5 | 26,3 |
| Qwen3.5-397B-A17B (FP8) | 26,0 | 35,1 |
| Este modelo | 21,7 | 36,6 |

Capacidad de chino (5-shot, option-logit scoring): CMMLU 85,5 y C-Eval 86,5, frente a 86,9 y 88,3 del modelo Base original. Cumplimiento del formato bilingüe: 94,4% en 500 prompts retenidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 30.564 millones de parámetros en bfloat16, los pesos ocupan aproximadamente 61 GB, por lo que se requiere al menos una GPU de 80 GB o varias GPUs.
- GPU recomendadas: el entrenamiento se realizó con 8×GB200; para inferencia en bfloat16 se necesitan A100 80GB, H100 80GB o configuraciones multi-GPU equivalentes.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) en bfloat16 sin cuantización; no se han publicado pesos cuantizados ni estimaciones de VRAM para cuantizaciones de 4 u 8 bits.
- Opciones de despliegue: compatible con vLLM como checkpoint Qwen3-MoE estándar (incluye tokenizer.json personalizado); también se puede cargar con transformers (AutoModelForCausalLM). Los conversores a GGUF que recalculan la regex de pre-tokenización a partir del tipo de modelo tokenizarán mal el tibetano.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | bo→zh (FLORES-200) | zh→bo (FLORES-200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Qwen3-30B-A3B-bo-sft2) | 30,56B totales / ~3B activos | No disponible | 21,7 | 36,6 | Apache 2.0 | Hugging Face |
| NLLB-200-3.3B | 3,3B | No disponible | 17,1 | 27,3 | No disponible | No disponible |
| MADLAD-400-7B-mt | 7B | No disponible | 19,6 | 23,2 | No disponible | No disponible |
| Qwen3.5-397B-A17B (FP8) | 397B totales / 17B activos | No disponible | 26,0 | 35,1 | No disponible | No disponible |

En los pares humanos retenidos, este modelo supera a NLLB-200-3.3B, Qwen3.8-27B y Qwen3.5-397B-A17B (FP8) en todas las combinaciones y conjuntos medidos. En FLORES-200 es superado por Qwen3.5-397B-A17B en bo→zh (21,7 frente a 26,0), pero lidera en zh→bo (36,6 frente a 35,1).

## Limitaciones y advertencias

- La traducción tibetano→chino en texto de origen externo sigue siendo débil; el propio autor lo señala en la model card (texto truncado en la información disponible).
- Las respuestas libres como asistente son más débiles que la traducción, según indica el autor.
- Los conjuntos de evaluación de pares humanos son in-source: proceden de los mismos corpus que el entrenamiento, aunque se eliminaron los pares retenidos y las filas de entrenamiento que contenían frases retenidas; los casi duplicados que difieren en una o dos palabras no se eliminaron, por lo que las métricas pueden estar infladas.
- Los números de chrF++ no son comparables con los de la versión anterior (sft2) de la model card.
- La tokenización del tibetano depende de una regex de pre-tokenización modificada; los cargadores que la recalculan a partir del tipo de modelo (algunos conversores a GGUF) tokenizan mal el tibetano.
- Para obtener una traducción es obligatorio usar la instrucción explícita; una frase suelta se trata como turno de chat y genera una respuesta, no una traducción.
- No se han publicado datos sobre sesgos, riesgo de alucinación ni longitud de contexto.
- Licencia Apache 2.0: permite uso comercial, pero no se han publicado garantías ni evaluaciones de seguridad para producción.

## Enlaces

- Hugging Face: https://huggingface.co/Pengcuo2/Qwen3-30B-A3B-bo-sft2 (redirige al repositorio canónico Pengcuo2/Qwen3-30B-A3B-bo-sft)
- Repositorio canónico: https://huggingface.co/Pengcuo2/Qwen3-30B-A3B-bo-sft
- Revisión de los pesos sft2 anteriores: revisión `a9d43f130287aec34e9670a4ce35aec3bc152aa5` del repositorio canónico
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
