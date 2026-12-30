# sabrewing-engine/Kintsugi2-35B-A3B-sabrewing-int8

## Resumen

Kintsugi2-35B-A3B-sabrewing-int8 es una conversión cuantizada a INT8 de grupo 64 del modelo Kintsugi2-35B-A3B de Schneewolf Labs, publicada por sabrewing-engine. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con atención lineal basada en Gated DeltaNet y un índice QSA, empaquetado en el formato de contenedor por capas del motor Sabrewing (`c/qwen4`). El resultado reduce los 105 GB en BF16 originales a 38,9 GB de pesos residentes en GPU, más una tabla PLE de n-gramas de 41,0 GB transmitida desde disco bajo demanda.

La relevancia de esta conversión es doble: por un lado, reduce el peso del modelo hasta hacerlo caber en una única GPU de 48 GB (como una RTX A6000) con aproximadamente 13 GB de VRAM libre para contexto largo; por otro lado, la cuantización se ha calibrado específicamente para cargas de trabajo agénticas con uso de herramientas, alcanzando una pérdida prácticamente nula frente a BF16 (+0,0003 de perplejidad, +0,01 %) sobre 39.215 tokens evaluados en 171 sesiones multi-turno held-out. Solo incluye la torre de texto: los tensores de visión han sido omitidos.

El modelo base declara la familia Qwen4 en sus etiquetas y una ventana de contexto de 65.536 tokens en la configuración de servidor del autor. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales de copyleft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion lineal Gated DeltaNet, atencion completa, indexador QSA, mezcladores HC y experto compartido (formato `c/qwen4`) |
| Parametros totales | 35B nominales (designacion A3B: ~3B activos) |
| Parametros activos | ~3B (designacion A3B) |
| Longitud de contexto | 65.536 tokens (1,45 GB de KV + estado recurrente DeltaNet a 65.536 ctx) |
| Tipos de cuantizacion | Expertos enrutados: INT8 simetrico grupo 64 con escalas BF16 por grupo; densos: BF16 en disco, cuantizados a Q8_0 (grupo 32) en carga; normas, routers y sesgos: FP32; tabla PLE: BF16 transmitida desde NVMe |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors por capas; tabla PLE `out-ple-L001.safetensors` (41,0 GB) |
| Tamano del repo | 79,9 GB |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creacion | 2026-12-29 |
| Modelo base | schneewolflabs/Kintsugi2-35B-A3B |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE que combina atención lineal Gated DeltaNet con unas pocas capas de atención completa, más un indexador QSA y mezcladores HC. Los expertos enrutados se distribuyen en 40 capas × 256 expertos, cada uno con proyecciones `gate_up_proj` y `down_proj`. La conversión mantiene estos expertos en INT8 con tamaño de grupo 64 y escalas BF16 por grupo, mientras que los pesos densos (Gated DeltaNet, atención completa, indexador QSA, mezcladores HC, experto compartido y `lm_head`) se guardan en BF16 y se cuantizan automáticamente a Q8_0 (grupo 32) al cargar, salvo que se use `Q4_Q8=0` para conservar BF16.

La calibración de las escalas de los expertos se realizó mediante MSE con ponderación por activaciones y refino por mínimos cuadrados en forma cerrada (`convert_qwen4_int4.py --xbits 8 --group-size 64 --calib ...`), sobre 335.260 tokens procedentes de 96 sesiones de uso de herramientas agénticas multi-turno del split `egirl` de entrenamiento, sin solapamiento con el conjunto de evaluación. La tabla de embeddings PLE de la capa 1 (41,0 GB) se almacena en BF16 y se transmite bajo demanda desde NVMe mediante `pread` y `fadvise` por lotes, a 4 KB por token y sin ocupar VRAM. No se dispone de información sobre el número total de tokens de preentrenamiento, la composición del dataset original ni si se utilizó RLHF o DPO.

## Capacidades

- Generación de texto en conversaciones multi-turno.
- Razonamiento en el bucle agéntico: el autor evalúa el modelo con `reasoning_effort=off`, lo que implica soporte de un modo de razonamiento configurable.
- Uso de herramientas y ejecución de llamadas a funciones: la evaluación held-out de 171 turnos mide acción, herramienta principal y detección de herramientas mal formadas o desconocidas.
- Razonamiento multi-paso y flujos de agente con estado persistente, gracias al estado recurrente de DeltaNet más 65.536 tokens de contexto.
- Capacidad de prefill rápido: 4.125 tok/s a 16k con INT8-g64 y WMMA de Ampere.
- Capacidad multilingüe: no disponible (el autor no declara los idiomas soportados).
- Sin visión: la torre visual ha sido eliminada de esta conversión.

## Casos de uso

- Agente de atención al cliente con herramientas: el modelo puede gestionar conversaciones largas con 65.536 tokens de ventana y ejecutar acciones estructuradas (búsquedas, creación de tickets) gracias a su soporte de uso de herramientas y su estado recurrente DeltaNet, que evita degradar la memoria de conversación.
- Despliegue local en una sola RTX A6000: al caber en 35,85 GB de VRAM con margen para ~13 GB de contexto y estado recurrente, sirve como backend para entornos de desarrollo sin cluster.
- Automatización de tareas de ingeniería asistida: el bucle agéntico de múltiples pasos con detección de herramientas desconocidas o mal formadas permite integrarlo en pipelines que requieren ejecutar comandos y validar resultados antes de continuar.
- Evaluación de fiabilidad agéntica: con solo 1 herramienta mal formada y 0 bucles en la evaluación de 171 turnos, es útil como referencia para comparar cuantizaciones o estrategias de prompts en sistemas de agentes.
- Servidor compatible con OpenAI: el autor incluye `c/openai_server.py` para exponer el modelo por HTTP en el puerto 8080 con 65.536 de contexto, lo que permite conectarlo a clientes existentes sin adaptadores.
- Generación de código en producción: el modelo base de tipo MoE (~3B activos) ofrece un rendimiento de 119,1 tok/s en decodificación a 16k, adecuado para autocompletado y generación de funciones en editores o scripts de CI/CD.
- Prototipado de sistemas multi-agente con herramientas: la combinación de contexto largo, prefijo PLE transmitido desde disco y bajo consumo de VRAM permite ejecutar varias instancias o sesiones simultáneas en una misma máquina.

## Benchmarks y rendimiento

Evaluación del autor en NVIDIA RTX A6000 de 48 GB con Sabrewing `c/qwen4`. La perplejidad se mide sobre 171 turnos held-out (39.215 tokens de asistente evaluados):

| Variante | Expertos | Densos | VRAM | Prefill 16k | Decode 16k | NLL held-out | PPL held-out | Top-1 Acc |
|---|---|---|---|---|---|---|---|---|
| `kintsugi2_qwen4_i4` (RTN por fila) | int4 (fila) | Q8_0 | 18,87 GB | 4.265 tok/s | 129,1 tok/s | 1,22957 | 3,4198 | 71,131 % |
| `kintsugi2_qwen4_egirl_q4g32` | int4-g32 (imatrix) | Q8_0 | 20,76 GB | 4.166 tok/s | 126,8 tok/s | 1,21710 | 3,3774 | 71,315 % |
| `Kintsugi2-35B-A3B-sabrewing-int8` (este repo) | int8-g64 (imatrix) | Q8_0 | 35,85 GB | 4.125 tok/s | 119,1 tok/s | 1,21172 | 3,3592 | 71,401 % |
| Referencia (`Q4_Q8=0`) | int8-g64 (imatrix) | BF16 | 37,86 GB | — | — | 1,21162 | 3,3589 | 71,355 % |

Evaluación de uso de herramientas en 171 turnos held-out (`temp=0`, `reasoning_effort=off`):

| Modelo | Action Match | Primary Tool Match | Has-Tool Match | Herramienta mal formada | Herramienta desconocida | Bucles |
|---|---|---|---|---|---|---|
| `llama.cpp Q4_K_M` | 84/171 | 74/171 | 130/171 | 4 | — | 1 |
| `kintsugi2_qwen4_i4` (RTN por fila) | 82/171 | 77/171 | 134/171 | 3 | 0 | 0 |
| Kintsugi2-35B-A3B-sabrewing-int8 | 82/171 | 77/171 | 135/171 | 1 | 0 | 0 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 35,85 GB en GPU con expertos INT8-g64 y densos Q8_0; 37,86 GB si se mantienen los densos en BF16 (`Q4_Q8=0`). A 65.536 tokens de contexto se añaden 1,45 GB de KV más estado recurrente DeltaNet.
- Almacenamiento: 79,9 GB de repositorio; la tabla PLE de 41,0 GB se transmite desde NVMe en tiempo de ejecución a 4 KB por token, por lo que se recomienda un SSD NVMe.
- GPU recomendadas: NVIDIA RTX A6000 de 48 GB (configuración validada por el autor, con ~13 GB libres a 65k de contexto); cualquier GPU Ampere o superior con al menos 40 GB de VRAM.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) con esta cuantización; haría falta una variante int4 (18,87-20,76 GB), que no es este repositorio.
- Despliegue: motor Sabrewing `c/qwen4` (compilado con CUDA y >= commit `b474081f`), con CLI y servidor HTTP compatible con OpenAI (`c/openai_server.py`). No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 4.125 tok/s de prefill y 119,1 tok/s de decodificación a 16k de contexto en RTX A6000; la variante int4 alcanza 4.265 tok/s y 129,1 tok/s.
- El runtime de GPU para expertos utiliza INT8-g64 con WMMA BF16 de Ampere y decodificación S=1 fusionada; los densos se autocuantizan a Q8_0 (grupo 32) al cargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kintsugi2-35B-A3B-sabrewing-int8 | 35B MoE (~3B activos) | 65.536 | PPL 3,3592; 82/171 acción; 35,85 GB VRAM | Apache 2.0 | Hugging Face, motor Sabrewing |
| Kintsugi2-35B-A3B base (`schneewolflabs`) | 35B MoE | no disponible | Referencia BF16 (105 GB) | no disponible en esta ficha | Hugging Face |
| `kintsugi2_qwen4_egirl_q4g32` | 35B MoE | no disponible | PPL 3,3774; 20,76 GB VRAM | no disponible en esta ficha | Hugging Face |
| `kintsugi2_qwen4_i4` (RTN por fila) | 35B MoE | no disponible | PPL 3,4198; 18,87 GB VRAM | no disponible en esta ficha | Hugging Face |
| `llama.cpp Q4_K_M` del modelo base | 35B MoE | no disponible | 84/171 acción; 4 herramientas mal formadas; 1 bucle | no disponible en esta ficha | Conversión de terceros |

No se dispone de comparativa frente a modelos de otros autores con la misma arquitectura o tamaño en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de visión ha sido omitida, por lo que el modelo no puede procesar imágenes aunque el modelo base sí pudiera.
- La cuantización INT8-g64 de los expertos es prácticamente sin pérdida en perplejidad (+0,0003), pero la evaluación de uso de herramientas muestra 82/171 aciertos de acción frente a 84/171 de `llama.cpp Q4_K_M`; el margen en tareas agénticas depende del conjunto y no está garantizado.
- La tabla PLE de 41,0 GB se lee desde NVMe bajo demanda: una unidad lenta o saturada penalizará la latencia de generación.
- El formato de pesos es específico del motor Sabrewing `c/qwen4` (>= commit `b474081f`); no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI sin conversión adicional, no documentada en la información disponible.
- Licencia Apache 2.0: no hay restricciones de copyleft, pero se debe conservar el aviso de copyright y la atribución al autor original de Schneewolf Labs.
- Los idiomas soportados no están declarados; no hay garantía de calidad multilingüe en castellano.
- No hay datos publicados de sesgos, riesgo de alucinación ni evaluaciones de seguridad.
- En la evaluación de herramientas se aprecian 77/171 de acierto en herramienta principal y 135/171 en detección de herramienta, lo que implica un margen de error considerable en agentes autónomos sin validación humana.
- El modelo base es de diciembre de 2026 y no se dispone de información independiente sobre su entrenamiento, composición del dataset ni técnicas de alineación.

## Enlaces

- [Hugging Face: sabrewing-engine/Kintsugi2-35B-A3B-sabrewing-int8](https://huggingface.co/sabrewing-engine/Kintsugi2-35B-A3B-sabrewing-int8)
- [Modelo base: schneewolflabs/Kintsugi2-35B-A3B](https://huggingface.co/schneewolflabs/Kintsugi2-35B-A3B)
- [Repositorio Sabrewing](https://github.com/Schneewolf-Labs/sabrewing)
- [Commit b474081f de Sabrewing](https://github.com/Schneewolf-Labs/sabrewing/commit/b474081f)
