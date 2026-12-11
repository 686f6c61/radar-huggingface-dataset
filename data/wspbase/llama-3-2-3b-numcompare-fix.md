# wspbase/llama-3.2-3b-numcompare-fix

## Resumen

`wspbase/llama-3.2-3b-numcompare-fix` es un parche de pesos (weight-space patch) publicado por el usuario wspbase que corrige un fallo concreto de comparación numérica en Llama-3.2-3B-Instruct. No es un modelo entrenado desde cero ni un fine-tuning convencional: es un espejo "lossless" del checkpoint `ndileep/Llama-3.2-3B-Instruct-Astra-Weight-Edit` de Nandana Dileep, empaquetado en formato `wspflow` `.safetensors` de 1,51 MB en lugar de los 6,4 GB del checkpoint completo.

La intervención modifica 396.288 pesos repartidos en dos tensores: 128 columnas (2304:2432) de la proyección de salida de atención de la capa 13 (`model.layers.13.self_attn.o_proj.weight`, matriz de 3.072 x 128) y la fila del token `97124` del embedding de tokens (compartido con `lm_head`), que corresponde al token `EQUAL`. El objetivo es que el modelo responda correctamente a peticiones de comparación mayor/menor, una tarea aritmética trivial en la que el modelo base fallaba sistemáticamente.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de edición de pesos en espacio de pesos (weight-space programming) aplicada a un modelo pequeño; por otro, sirve como ejemplo de distribución de parches quirúrgicos de bajo coste en lugar de checkpoints completos. El modelo base es Llama-3.2-3B-Instruct, un transformer denso de 3.000 millones de parámetros de Meta con licencia Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), parche de pesos sobre el modelo base |
| Parametros totales | 3.000 millones (heredados de Llama-3.2-3B-Instruct); el parche modifica 396.288 pesos |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible; el parche se distribuye en `safetensors` float16 |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | `safetensors` (parche `wspflow`, 1,51 MB); el modelo base en `bfloat16` |

## Arquitectura y entrenamiento

El parche no implica entrenamiento: se trata de una edición directa de pesos sobre un checkpoint ya entrenado. El modelo base es un transformer decoder-only denso de Llama 3.2 con 3.000 millones de parámetros. La edición afecta a dos localizaciones: la proyección de salida de atención de la capa 13 (columnas 2304:2432, es decir, 128 columnas de 3.072 filas) y la fila del token `97124` (`EQUAL`) en el embedding de tokens, que está atado (tied) con `lm_head.weight`.

La verificación técnica reportada por el autor es relevante para evaluar la fidelidad del parche: fuera de las columnas editadas `2304:2432`, el archivo `editing/edited_weight.safetensors` coincide bit a bit con `base.to(float16)` al 100%. Al aplicar el parche se reproducen `new_o` y `new_eq_row` de forma bit-exacta en `float16` (`torch.equal == True`). Nótese que el checkpoint original se guardó en `float16` mientras que el modelo base está en `bfloat16`, lo que introduce una conversión de precisión en el proceso. No se documenta en la información disponible ningún proceso de RLHF, DPO ni dataset de entrenamiento adicional, porque no lo hay: es una edición de pesos dirigida.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Llama-3.2-3B-Instruct.
- Comparación numérica mayor/menor corregida: la intervención eleva la precisión en un test held-out de 128 peticiones del 46,1% al 97,7%.
- Razonamiento básico y respuesta a instrucciones (capacidad del modelo base, no evaluada específicamente en el parche).
- Soporte de tool calling y function calling: no documentado en la información disponible para este parche; el modelo base Llama-3.2-3B-Instruct lo soporta.
- Capacidades multilingües: limitadas al inglés según la model card (`language: en`).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación de técnicas de edición de pesos: el parche sirve como caso de estudio reproducible para investigadores que quieran validar que una edición localizada en dos tensores produce el efecto esperado sin degradar el resto del modelo, gracias a la verificación bit-exacta reportada.
- Distribución eficiente de correcciones: en lugar de redistribuir 6,4 GB, un pipeline de despliegue puede descargar 1,51 MB y aplicar el parche con `wspflow.apply_to_hf_model` sobre el modelo base cacheado, reduciendo ancho de banda y almacenamiento.
- Corrección de sesgos aritméticos en asistentes: un asistente que responda preguntas del tipo "¿es 7 mayor que 3?" puede beneficiarse de la corrección del fallo de comparación numérica, que en el modelo base afectaba a más de la mitad de las peticiones del test.
- Control de calidad de modelos pequeños: útil en entornos donde se despliega Llama-3.2-3B-Instruct y se detectan fallos sistemáticos en tareas de comparación, como validación de formularios o parsing de condiciones numéricas.
- Investigación en weight-space programming: el formato `wspflow` y el espejo de 1,51 MB permiten estudiar cómo cambios en una sola cabeza de atención y una fila de embedding alteran el comportamiento de salida.
- Reproducibilidad de experimentos: al ser un espejo con permiso del autor y con verificación bit a bit, permite replicar el experimento original de Nandana Dileep sin depender de la disponibilidad del checkpoint completo.

## Benchmarks y rendimiento

Datos reportados en la model card (release original):

| Metrica | Original | Editado |
|---|---:|---:|
| Fresh greater/less test (128 peticiones) | 59/128 (46,1%) | 125/128 (97,7%) |
| Regresiones en 308 peticiones | - | 4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El parche en sí ocupa 1,51 MB y no requiere GPU para almacenarse; la inferencia requiere cargar el modelo base completo.
- VRAM estimada para el modelo base en `bfloat16`: aproximadamente 6 GB de pesos más overhead de activaciones y KV cache; en cuantización de 4 bits, del orden de 2-3 GB (estimación, no confirmada en la información disponible).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base en precisión reducida; A100/H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, el modelo base de 3B cabe en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, especialmente con cuantización.
- Opciones de despliegue: `wspflow` para aplicar el parche; para la inferencia del modelo resultante, vLLM, llama.cpp, Ollama o TGI (no documentado específicamente para este parche).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `wspbase/llama-3.2-3b-numcompare-fix` | 3B (parche de 396.288 pesos) | no disponible | llama3.2 | Parche quirúrgico de comparación numérica |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | no disponible | llama3.2 | Modelo base sin la corrección; 46,1% en el test de comparación |
| `ndileep/Llama-3.2-3B-Instruct-Astra-Weight-Edit` | 3B | no disponible | llama3.2 | Checkpoint original completo (6,4 GB) del que deriva este parche |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El parche corrige únicamente la comparación numérica mayor/menor; no mejora otras capacidades del modelo base.
- Se reportan 4 regresiones en 308 peticiones tras la edición, lo que indica que la intervención no es completamente libre de efectos colaterales.
- El modelo solo declara soporte de inglés (`language: en`); el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente al modelo base Llama-3.2-3B-Instruct, no mitigado por el parche.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribución; debe revisarse `LICENSE.txt`, `NOTICE.txt` y `USE_POLICY.md` antes de producción.
- El parche se guardó en `float16` mientras el modelo base está en `bfloat16`, lo que implica una conversión de precisión; la verificación bit-exacta se reporta solo en `float16`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.
- El modelo fue creado y actualizado el 2026-12-10, fecha que conviene contrastar con el estado real del repositorio antes de usarlo.

## Enlaces

- Hugging Face (parche): https://huggingface.co/wspbase/llama-3.2-3b-numcompare-fix
- Checkpoint original: https://huggingface.co/ndileep/Llama-3.2-3B-Instruct-Astra-Weight-Edit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Perfil del autor del espejo: https://huggingface.co/wspbase
