# Zeolit/lettuce-eidos-1024d-v6-pro

## Resumen

Eidos 2 Pro (`lettuce-eidos-1024d-v6-pro`) es un modelo de embeddings multilingüe de alta capacidad desarrollado por Zeolit, diseñado específicamente para recuperación de memoria conversacional, anclaje de resúmenes (summary grounding) y deduplicación semántica en más de 15 idiomas. Se construye sobre el backbone `microsoft/harrier-oss-v1-0.6b` (Qwen3-0.6B, 28 capas, hidden size 1024) y emplea una arquitectura de doble rama que comparte las 20 capas inferiores y se bifurca en dos cabezas especializadas de 8 capas.

La innovación principal reside en resolver el conflicto entre dos tareas que tensan un espacio de embeddings compartido en direcciones opuestas: la recuperación premia emparejar consultas conversacionales amplias con memorias almacenadas, mientras que la deduplicación exige separar memorias casi idénticas que difieren en un solo hecho. Eidos 2 Pro produce en un único forward pass tanto un embedding de recuperación de 1024 dimensiones (Matryoshka hasta 128d) como un embedding dedicado de deduplicación de 256 dimensiones.

Es la variante opcional de alta precisión de LettuceAI para escritorio y GPU, complementando el modelo por defecto para móvil `Zeolit/lettuce-eidos-768d-v6` (125,6 MB). El modelo se distribuye principalmente como ONNX cuantizado INT8 (726,5 MB) y como checkpoint PyTorch BF16 (1.377,5 MB), bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dual-branch Qwen3 decoder encoder: 20 capas compartidas + rama de recuperación de 8 capas + rama de deduplicación de 8 capas |
| Parámetros totales | no disponible (backbone base Qwen3-0.6B de 28 capas, hidden size 1024) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | W8A32 INT8 híbrido (pesos INT8, activaciones FP32); BF16 en el checkpoint PyTorch |
| Idiomas soportados | ar, de, en, es, fr, hi, it, ja, ko, nl, pl, pt, ru, tr, zh (15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 726,5 MB) y PyTorch (`pytorch_model.pt`, 1.377,5 MB BF16) |

## Arquitectura y entrenamiento

Eidos 2 Pro parte del backbone `microsoft/harrier-oss-v1-0.6b`, un Qwen3-0.6B con 28 capas y hidden size 1024. Sobre él se implementa una arquitectura de doble rama dentro de un único grafo ONNX: las 20 capas inferiores son compartidas y la red se bifurca en dos cabezas especializadas de 8 capas cada una. La rama de recuperación genera un embedding de 1024 dimensiones con soporte Matryoshka (1024 / 768 / 512 / 384 / 256 / 128), mientras que la rama de deduplicación genera un embedding de 256 dimensiones. Ambos se producen en un solo forward pass.

El pooling es de último token no padding, con normalización L2 fusionada dentro del grafo ONNX, y es compatible con padding tanto a izquierda como a derecha. El vocabulario es de 151.669 tokens. La cuantización ONNX emplea W8A32 híbrido: INT8 simétrico por filas para la tabla de embeddings de tokens, INT8 simétrico por canal para pesos de capas lineales/MatMul y activaciones FP32 en todo el recorrido. El modelo usa prompts asimétricos para recuperación (prefijo `"Instruct: Retrieve the passage or memory referred to in the conversation.\nQuery: "` solo en consultas) y simétricos para deduplicación (sin prefijo en ningún lado). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de embeddings de recuperación de 1024 dimensiones con truncamiento Matryoshka a 1024 / 768 / 512 / 384 / 256 / 128 dimensiones.
- Generación simultánea de un embedding de deduplicación de 256 dimensiones en el mismo forward pass.
- Recuperación asimétrica de memorias conversacionales: emparejamiento de consultas conversacionales con pasajes o memorias almacenadas.
- Deduplicación semántica simétrica: detección de memorias casi idénticas que difieren en un único hecho, mediante umbral configurable (`dedup_threshold`).
- Soporte multilingüe en 15 idiomas: árabe, alemán, inglés, español, francés, hindi, italiano, japonés, coreano, neerlandés, polaco, portugués, ruso, turco y chino.
- Anclaje de resúmenes a sus fuentes (summary-to-source grounding).
- Inferencia en CPU mediante ONNX Runtime con el grafo cuantizado INT8.
- Casos de uso orientados a memoria de rol (roleplay) y sistemas de memoria conversacional.

## Casos de uso

- Recuperación de memoria conversacional en asistentes: el modelo indexa turnos de chat, eventos y notas como documentos sin prefijo y responde a consultas del usuario con el prefijo asimétrico de recuperación, aprovechando los 8.192 tokens de contexto para memorias largas.
- Memoria de rol (roleplay): almacenamiento y recuperación de eventos narrativos (por ejemplo, dónde se escondió un objeto) mediante el embedding de recuperación, manteniendo coherencia a largo plazo en sesiones multi-turno.
- Deduplicación de memorias en producción: antes de insertar una nueva memoria en el almacén vectorial, se compara su `dedup_embedding` de 256d contra las existentes y se descarta si supera el umbral configurado, evitando redundancia que degrada la recuperación.
- Anclaje de resúmenes a fuentes: verificación de que un resumen generado se corresponde con los pasajes originales mediante similitud en el espacio de recuperación, útil en pipelines de generación aumentada.
- Búsqueda semántica multilingüe: un único índice que cubre 15 idiomas permite consultas en un idioma contra documentos en otro, adecuado para bases de conocimiento multilingües.
- Despliegue en escritorio y GPU: el grafo ONNX INT8 de 726,5 MB se ejecuta con ONNX Runtime en CPU o GPU, integrándose en aplicaciones de escritorio que requieran recuperación de alta precisión sin depender de servicios en la nube.
- Filtrado de duplicados en ingesta de datos: uso del embedding de deduplicación para limpiar corpus de notas o registros antes de indexarlos.

## Benchmarks y rendimiento

La model card incluye métricas de paridad entre la cuantización INT8 ONNX y el checkpoint PyTorch (similitud coseno), así como una sección de evaluación que aparece truncada en la información disponible.

| Salida | Coseno mínimo vs PyTorch (longitudes 20 / 128 / 256) |
|---|---|
| `embedding` (1024d) | 0,9985 – 0,9997 |
| `dedup_embedding` (256d) | 0,9922 – 0,9943 |

No se han publicado resultados de benchmarks de recuperación (tipo MTEB, MMLU, HumanEval o GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo ONNX INT8 ocupa 726,5 MB en disco; el checkpoint BF16 ocupa 1.377,5 MB. La inferencia INT8 con activaciones FP32 requiere memoria adicional para activaciones y lote.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con al menos 2 GB de memoria libre debería alojar el grafo INT8.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (inferior a 1 GB en INT8), aunque el fabricante no detalla modelos concretos.
- Opciones de despliegue: ONNX Runtime (recomendado, con `CPUExecutionProvider` u otros proveedores); el checkpoint PyTorch BF16 permite otros runtimes, no detallados.
- Latencia y throughput: no disponibles en la información proporcionada.
- El propio autor recomienda el modelo menor `Zeolit/lettuce-eidos-768d-v6` (125,6 MB) para móvil o dispositivos con recursos limitados.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eidos 2 Pro (`lettuce-eidos-1024d-v6-pro`) | Backbone Qwen3-0.6B; 726,5 MB INT8 / 1.377,5 MB BF16 | 8.192 tokens | 1024d recuperación (Matryoshka) + 256d dedup | Apache 2.0 | Hugging Face |
| Eidos 2 (`Zeolit/lettuce-eidos-768d-v6`) | 125,6 MB | no disponible | 768d (según nombre) | no disponible | Hugging Face |
| `microsoft/harrier-oss-v1-0.6b` (modelo base) | Qwen3-0.6B, 28 capas, hidden 1024 | no disponible | embedding estándar | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para recuperación y deduplicación de memorias conversacionales; no es un modelo generativo y no produce texto.
- El uso correcto exige respetar los prefijos asimétricos de recuperación (solo en consultas) y la ausencia de prefijos en deduplicación; un uso incorrecto de los prompts degrada la calidad de los embeddings.
- La deduplicación depende de un umbral (`dedup_threshold`) definido en `embedding_config.json`; un umbral mal calibrado produce falsos positivos o negativos.
- El truncamiento Matryoshka a dimensiones menores reduce la precisión; la información disponible no cuantifica la pérdida por dimensión.
- La cuantización INT8 introduce una desviación respecto a PyTorch (coseno mínimo 0,9922 en el embedding de deduplicación), relevante en umbrales de deduplicación ajustados.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni evaluación de robustez en la información disponible.
- El contexto está limitado a 8.192 tokens; memorias o documentos más largos requieren truncamiento.
- Aunque la licencia es Apache 2.0 (permite uso comercial), no se especifican restricciones adicionales del modelo base en la información disponible.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria aún inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/Zeolit/lettuce-eidos-1024d-v6-pro
- Modelo por defecto para móvil: https://huggingface.co/Zeolit/lettuce-eidos-768d-v6
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- LettuceAI: https://lettuceai.app
