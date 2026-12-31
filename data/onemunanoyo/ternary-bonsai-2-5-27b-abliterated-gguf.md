# onemunanoyo/Ternary-Bonsai-2.5-27B-Abliterated-GGUF

## Resumen

Ternary-Bonsai-2.5-27B-Abliterated-GGUF es una redistribución en formato GGUF de pesos ternarios (`{-1, 0, +1}`) derivada de `prism-ml/Ternary-Bonsai-2.5-27B-GGUF`, que a su vez parte del modelo base denso `Qwen/Qwen3.8-27B` (26.895.998.464 parámetros, aproximadamente 26,9 B) y de su versión «abliterated» publicada por huihui-ai. El autor, `onemunanoyo`, aplica únicamente una edición de pesos sobre 70 tensores de las capas `blk.17..51`, sin entrenamiento, ajuste fino ni destilación, y mantiene intactos los escalados fp16 originales, las cabeceras GGUF, el resto del backbone y los 15 tensores de la cabeza MTP de decodificación especulativa.

El resultado son dos artefactos de cuantización `Q2_0`: uno estándar de 7,67 GB y otro con cabeza MTP de 7,91 GB, más un proyector multimodal `mmproj` en `Q8_0` de 0,63 GB que habilita la entrada de imágenes. La combinación de pesos ternarios con atención híbrida comprime un modelo de ~27 B a menos de 8 GB de archivo, lo que permite ejecutarlo en GPU de consumo de 8 GB o en CPU mediante `llama.cpp` (mainline b11556 o superior, sin fork propio).

Su relevancia actual reside en dos factores: por un lado, demuestra que un modelo de casi 27 B puede desplegarse íntegramente en hardware de gama media manteniendo modo de razonamiento y decodificación especulativa; por otro, la edición «abliterated» elimina las direcciones de rechazo del modelo base, algo útil para investigación sobre alineamiento y seguridad, pero con implicaciones legales y de uso en producción que deben evaluarse antes de adoptarlo. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida y cabeza MTP opcional (derivado de Qwen3.8-27B) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria estricta `Q2_0` (pesos en `{-1, 0, +1}`); proyector multimodal en `Q8_0` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (variantes `Q2_0` y `Q2_0-mtp`), mas `mmproj` GGUF para vision |

## Arquitectura y entrenamiento

El modelo es un transformer denso de ~26,9 B de parámetros con atención híbrida, según las etiquetas del repositorio (`hybrid-attention`, `ternary`, `bonsai`). No es un modelo Mixture of Experts: no hay parámetros activos incrementales ni enrutadores. La cuantización ternaria `Q2_0` restringe los pesos editados a valores `{-1, 0, +1}` y conserva los escalados de bloque en fp16, lo que reduce el peso del archivo a 7,67 GB (7,15 GiB) para la variante estándar y 7,91 GB (7,37 GiB) para la variante con cabeza MTP.

La cabeza MTP (multi-token prediction) ocupa los 15 tensores de `blk.64.*` y habilita decodificación especulativa en `llama.cpp`; el autor verifica que estos tensores son idénticos bit a bit al GGUF original. El proyector de visión `Ternary-Bonsai-2.5-27B-mmproj-Q8_0.gguf` (0,63 GB) es el oficial de Prism ML, sin modificar, y es necesario para cualquier entrada de imagen.

No hubo entrenamiento, ajuste fino ni destilación en esta versión: la única intervención es una edición de pesos sobre 70 tensores de las capas `blk.17..51` para producir el efecto «abliterated». El autor no registra los nombres de los tensores ni los pesos aplicados («Not recorded»), por lo que la magnitud y dirección exactas de la edición no son reproducibles a partir de la documentación publicada. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en pipeline `text-generation`, con soporte de plantilla de chat (`conversational`).
- Modo de razonamiento (etiquetas think) activado por defecto, con niveles de esfuerzo `xhigh` (por defecto), `medium` y soporte declarado de `low` como no disponible.
- Decodificación especulativa mediante cabeza MTP en la variante `Q2_0-mtp`.
- Entrada multimodal de imágenes si se carga el proyector `mmproj` en `Q8_0` junto al modelo principal.
- Razonamiento multi-paso y cadenas de pensamiento largas derivadas del modelo base Qwen3.8-27B.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del Hub).
- Soporte de `llama.cpp` mainline sin fork: no se requieren parches para cargar los pesos.

## Casos de uso

- **Despliegue en estación de trabajo con GPU de 8 GB**: cargar la variante `Q2_0` (7,67 GB) y omitir `-ngl` para que `--fit on` reparta automáticamente las capas entre VRAM y RAM. Es el escenario para el que el autor documenta instrucciones explícitas.
- **Asistente conversacional con razonamiento largo**: usar el modo thinking por defecto (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`) para tareas de análisis que requieren cadenas de razonamiento extensas, aceptando mayor latencia a cambio de profundidad.
- **Inferencia en CPU sin GPU dedicada**: los archivos de 7,67 GB y 7,91 GB caben en RAM convencional de 16 GB y pueden ejecutarse con `llama.cpp` en CPU, útil para prototipado y pruebas en máquinas sin acelerador.
- **Aceleración de la generación con decodificación especulativa**: emplear `Q2_0-mtp` en place de `Q2_0` cuando la latencia por token sea prioritaria, aprovechando la cabeza MTP preservada para reducir el número de pasos de decodificación.
- **Investigación sobre alineamiento y seguridad**: la versión «abliterated» permite estudiar el comportamiento del modelo sin direcciones de rechazo, comparando respuestas frente al base `Qwen/Qwen3.8-27B` en experimentos controlados sobre taxonomías de daño.
- **Aplicaciones multimodales ligeras**: alimentar el modelo con imágenes junto con `mmproj-mmproj-Q8_0.gguf` para tareas de descripción, extracción de información o preguntas sobre documentos visuales en entornos sin acceso a modelos propietarios.
- **Evaluación de cuantización ternaria**: servir como referencia práctica para comparar la pérdida de calidad de `Q2_0` ternario frente a cuantizaciones estándar como `Q4_K_M` o `Q8_0` sobre la misma arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `EVALUATION.md` dentro del repositorio, pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K u otras) en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada**: el archivo `Q2_0` ocupa 7,67 GB (7,15 GiB); el `Q2_0-mtp`, 7,91 GB (7,37 GiB). El autor advierte explícitamente que los tamaños de archivo no equivalen a requisitos de RAM o VRAM, que serán algo superiores por el KV cache y los buffers de cómputo. Añadir el proyector `mmproj` suma 0,63 GB.
- **GPU recomendadas**: el caso de uso documentado es GPU de 8 GB de VRAM, en las que el autor indica omitir `-ngl` para que `--fit on` ajuste las capas automáticamente. Con 12-24 GB de VRAM se pueden mantener más capas en relación a la RAM. No se documentan recomendaciones para A100, H100 o RTX 4090.
- **GPU de consumo compatibles**: sí cabe en GPU de 8 GB (requisito mínimo declarado en la model card) y en cualquier GPU de 12 GB o superior en igualdad de condiciones; el resto se descarga en RAM.
- **Opciones de despliegue**: `llama.cpp` mainline b11556 o superior, sin fork personalizado. La librería declarada en el Hub es `llama.cpp`, y el modelo está marcado como `endpoints_compatible`. No se confirma compatibilidad con vLLM, Ollama o TGI.
- **Latencia y throughput**: no disponibles. Para evitar bucles de repetición conviene respetar los ajustes de muestreo: thinking con `temperature=1.0` y `min_p=0.0` explícito (`llama.cpp` usa `0.05` por defecto), e instruct con `temperature=0.7`, `top_p=0.80`, `presence_penalty=1.5`.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-Abliterated-GGUF | ~26,9 B | Ternaria `Q2_0`; 7,67 / 7,91 GB | No disponible | Apache-2.0 | Hugging Face, llama.cpp |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (upstream) | ~26,9 B | Ternaria `Q2_0`; tamano no disponible | No disponible | No disponible | Hugging Face |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | ~27 B | BF16 (tamano sin confirmar) | No disponible | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B (base BF16) | ~27 B | BF16 | No disponible | No disponible | Hugging Face |

La edición se sitúa entre el GGUF upstream de Prism ML, con el que comparte arquitectura y cuantización, y las versiones BF16 de Qwen3.8-27B y su variante abliterated. Frente a ellas, su ventaja es el tamaño de archivo (menos de 8 GB frente a decenas de GB en BF16) y el requisito de hardware consiguiente; su desventaja es la probable pérdida de calidad asociada a una cuantización ternaria y el hecho de haberse editado sin registro del detalle de los tensores.

## Limitaciones y advertencias

- **Abliteración sin trazabilidad**: el autor no documenta los nombres de los tensores ni los pesos de la edición de `blk.17..51`, por lo que no es posible reproducir ni auditar exactamente qué comportamientos se han modificado. El modelo ha eliminado direcciones de rechazo y no debe usarse como modelo con garantías de seguridad alineada.
- **Riesgo de alucinación incrementado por la cuantización**: los pesos ternarios `{-1, 0, +1}` implican una drástica pérdida de precisión respecto a BF16; no hay benchmarks publicados que cuantifiquen la degradación, por lo que conviene evaluar el modelo en la tarea concreta antes de producción.
- **Bucles de repetición por configuración de muestreo**: la model card advierte que usar `temperature=0.7` en modo thinking o omitir `presence_penalty` en modo instruct puede desencadenar repeticiones. Hay que pasar `--min-p 0.0` explícitamente y respetar los parámetros documentados.
- **Contexto no documentado**: no se indica longitud de contexto ni límites prácticos; hay que verificarlos empíricamente o remitirse a la ficha de Qwen3.8-27B.
- **Idiomas no confirmados**: el campo de idiomas del Hub está vacío; no se garantiza un rendimiento multilingüe específico, incluido el castellano.
- **Licencia**: Apache-2.0 permite uso comercial según los términos de la licencia, pero el propio modelo deriva de Qwen3.8-27B y de una versión abliterated cuyas licencias y condiciones no se detallan en la información disponible; conviene verificar la cadena completa antes de uso comercial.
- **Visión híbrida empaquetada de forma independiente**: el proyector `mmproj` es una cuantización `Q8_0` distinta del modelo ternario; si no se carga, no hay entrada de imagen.
- **Soporte declarado de `low` en thinking**: el nivel de esfuerzo `low` no está soportado en esta build; solo `medium` y `xhigh`.
- **Reputación y actividad del repositorio**: 5.215 descargas y 1 like; el repositorio pesa 45,5 GB por los múltiples artefactos, y el autor pide financiación en Ko-fi para mantener el cómputo de futuros experimentos. No es un lanzamiento de un laboratorio establecido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Ternary-Bonsai-2.5-27B-Abliterated-GGUF
- Archivo `Q2_0-mtp`: https://huggingface.co/onemunanoyo/Ternary-Bonsai-2.5-27B-Abliterated-GGUF/blob/main/Ternary-Bonsai-2.5-27B-Abliterated-Q2_0-mtp.gguf
- Archivo `Q2_0`: https://huggingface.co/onemunanoyo/Ternary-Bonsai-2.5-27B-Abliterated-GGUF/blob/main/Ternary-Bonsai-2.5-27B-Abliterated-Q2_0.gguf
- Proyector multimodal: https://huggingface.co/onemunanoyo/Ternary-Bonsai-2.5-27B-Abliterated-GGUF/blob/main/Ternary-Bonsai-2.5-27B-mmproj-Q8_0.gguf
- Modelo original: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Modelo base BF16: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente abliterated BF16: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Donaciones (Ko-fi): https://ko-fi.com/onemunanoyo
- Documentos internos referenciados: `USAGE.md`, `SHA256SUMS`, `MANIFEST.json`, `EVALUATION.md`, `NOTICE.txt` y `LICENSE` en el propio repositorio.
