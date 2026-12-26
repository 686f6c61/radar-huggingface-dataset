# SZLHOLDINGS/SZL-Nemotron-Mini-4B-Doctrine-v1

## Resumen

SZL-Nemotron-Mini-4B-Doctrine-v1 (nombre visible en la model card: Illapa Mini-4B-Doctrine-v1) es un adaptador LoRA de PEFT publicado por SZLHOLDINGS sobre el modelo base nvidia/Nemotron-Mini-4B-Instruct. No es un modelo completo, sino un conjunto de pesos de ajuste fino en formato safetensors que debe cargarse junto al modelo base para realizar generación de texto. El repositorio fue creado el 2026-11-26 y actualizado el 2026-12-21.

El adaptador se describe como un resultado de "estate training volume harvest" (ola w33, reanudación con rango 16) y no incluye afirmaciones de calidad: la propia model card indica explícitamente que no existen claims de rendimiento y que la evolución de la función de pérdida fue mínima (loss_last/loss_first = 0.96). La única evidencia cuantitativa publicada es el recibo `model_receipt.json`, con 200 pasos, loss inicial de 14.65 y loss final de 14.12, en 202.6 segundos sobre GPU 0.

Es relevante ahora únicamente como artefacto de investigación y trazabilidad interna de SZLHOLDINGS: su valor práctico para terceros es muy limitado, dado que no hay benchmarks, no hay documentación de datos de entrenamiento y la licencia heredada (NVIDIA Open Model License) impone condiciones específicas. El etiquetado indica soporte exclusivo de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Nemotron-Mini-4B-Instruct; arquitectura del adaptador no disponible en detalle (rango 16 segun la model card) |
| Parametros totales | No disponible. El nombre del repo sugiere 4B para el modelo base, pero el autor indica que el recuento no esta verificado y que no debe inferirse el tamaño de pesos |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no documentada en esta ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | nvidia-open-model-license (otra) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 que se aplica sobre nvidia/Nemotron-Mini-4B-Instruct, un transformer de generación de texto. La model card no documenta la arquitectura interna del modelo base ni detalles del adaptador más allá de la librería (`peft`) y el formato (`safetensors`).

El entrenamiento se realizó en una "estate training volume" local (ruta local de SZLHOLDINGS, no un ID de Hugging Face), con 200 pasos registrados, una duración de 202.6 segundos y una función de pérdida que pasó de 14.654662132263184 en el primer paso a 14.120321655273438 en el último, con un mínimo de 14.065412902832032. La ratio loss_last/loss_first es 0.96, lo que indica que la loss apenas descendió durante el run. No se documentan datasets, composición de datos, número de tokens ni técnicas de RLHF/DPO.

## Capacidades

- Generación de texto en inglés, siempre y cuando se ejecute el adaptador junto al modelo base nvidia/Nemotron-Mini-4B-Instruct.
- No se documentan capacidades específicas adicionales del adaptador (código, matemáticas, tool calling, agentes, razonamiento multi-paso) en la información disponible.
- Capacidad multilingüe: no disponible; el campo de idiomas del repo declara únicamente inglés.
- Cualquier capacidad heredada del modelo base (Nemotron-Mini-4B-Instruct) no se detalla en esta ficha por no figurar en la información proporcionada.

## Casos de uso

- Investigación interna de trazabilidad: uso del recibo `model_receipt.json` y del adaptador como ejemplo reproducible de un pipeline de ajuste LoRA en un entorno SZL, para auditar pasos, duración y evolución de la loss.
- Evaluación de adaptadores LoRA sobre Nemotron-Mini-4B-Instruct: carga del adaptador con `peft` para estudiar cómo afecta un ajuste de 200 pasos al modelo base en tareas de generación de texto en inglés.
- Experimentación académica con adaptadores de bajo rango: el repositorio sirve como caso de estudio de un modelo con loss casi estacionaria para analizar fallos de ajuste.
- Reproducción de infraestructura: los datos del recibo (202.6 s, GPU 0, 200 pasos) permiten calibrar y validar scripts de entrenamiento LoRA sobre el mismo modelo base.
- Pruebas de integración de PEFT con el modelo base: verificar la compatibilidad de un adaptador r16 con el `nvidia/Nemotron-Mini-4B-Instruct` en un pipeline de generación.
- Auditoría de licencias: análisis de las implicaciones de la NVIDIA Open Model License sobre un adaptador derivado, como caso práctico para equipos legales y de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica publicada es la curva de pérdida del entrenamiento (200 pasos, loss_first=14.65, loss_min=14.07, loss_last=14.12, ratio 0.96), que no constituye una evaluación de calidad.

## Requisitos de hardware

- VRAM para el adaptador LoRA aislado: muy baja (el repositorio tiene 0.0 GB de tamaño declarado), pero no es ejecutable sin el modelo base.
- VRAM para el conjunto completo (base + adaptador): no disponible en la información proporcionada; el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir del recuento de parámetros.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible; depende del modelo base, no documentado aquí.
- Opciones de despliegue: carga mediante `peft` sobre el modelo base; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles; el único dato de tiempo es el del entrenamiento (202.6 s para 200 pasos en GPU 0), no de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Idiomas | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|---|
| SZL-Nemotron-Mini-4B-Doctrine-v1 | Adaptador LoRA | nvidia/Nemotron-Mini-4B-Instruct | en | nvidia-open-model-license | Sin benchmarks | HF (63 descargas) |
| nvidia/Nemotron-Mini-4B-Instruct | Modelo completo | n/a | no disponible en esta ficha | nvidia-open-model-license (heredada) | No disponible en esta ficha | HF |
| Otros adaptadores LoRA sobre Nemotron-Mini-4B-Instruct | Adaptador | nvidia/Nemotron-Mini-4B-Instruct | no disponible | no disponible | no disponible | no disponible |

No se dispone de información de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no se puede usar de forma autónoma: requiere el modelo base nvidia/Nemotron-Mini-4B-Instruct.
- La model card indica explícitamente que no se realizan afirmaciones de calidad y que la loss apenas descendió (ratio 0.96) durante 200 pasos; el ajuste no demuestra eficacia.
- No se documentan los datos de entrenamiento ni su procedencia más allá de una ruta local del volumen de SZLHOLDINGS.
- El campo de idiomas declara solo inglés; no hay evidencia de capacidades multilingües.
- El recuento de parámetros no está verificado y el autor pide no inferir tamaño de pesos ni VRAM a partir de él.
- La licencia es la NVIDIA Open Model License, que impone condiciones específicas; conviene revisar el texto completo antes de cualquier uso comercial.
- Repositorio con muy baja tracción (63 descargas, 0 likes al momento de la consulta) y estado de publicación marcado como UNKNOWN en la propia model card.
- No hay benchmarks, evaluaciones ni demos publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Doctrine-v1
- Modelo base: https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Doctrine-v1/blob/c4c9250214a662df3474cbdfd350c90390aace98/model_receipt.json
