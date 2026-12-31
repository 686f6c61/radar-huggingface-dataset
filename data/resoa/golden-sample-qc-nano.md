# resoa/golden-sample-qc-nano

## Resumen
`resoa/golden-sample-qc-nano` es un modelo de visión por computador en formato ONNX desarrollado por el usuario `resoa`, diseñado para control de calidad (QC) en la industria textil y de confección. Su enfoque es un detector siamés (Siamese network) que compara un parche de la línea de producción (`test_line_patch`) con un parche de muestra aprobada de referencia (`golden_approved_sample`), resolviendo el problema de ambigüedad de parche único en tejidos estampados (lunares, tartán, rayas, jacquard).

Con tan solo 98.197 parámetros y un archivo ONNX de 390,3 KB, el modelo se ejecuta en 0,88 ms por par en CPU, lo que lo hace adecuado para inspección en tiempo real en líneas de fábrica sin hardware acelerador. El modelo reporta un macro-AP de 0,9494 y ROC-AUC de 0,9759 en una evaluación con texturas no vistas de `tanganke/dtd`, frente a un 0,4788 de un enfoque de comparación single-patch.

La relevancia actual radica en su eficiencia extrema y su enfoque guiado por referencia: tolera jitter de alineación de ±3 px y variaciones de iluminación de ±8 %, lo que lo hace práctico para cámaras industriales reales donde la alineación perfecta es inviable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red siamesa (Siamese network) con comparación de parches de referencia |
| Parametros totales | 98.197 (~390,3 KB en ONNX) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no aplica directo) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
El modelo es una red siamesa (Siamese) que compara dos parches de imagen: el parche de test de la línea de producción y el parche de muestra de referencia aprobada ("golden sample"). Esta arquitectura de comparación por pares resuelve el problema de ambigüedad de parche único en tejidos estampados, donde un solo parche puede parecer un defecto o un patrón normal según el contexto. El modelo tolera jitter de alineación de ±3 px y variaciones de iluminación de ±8 %, lo que lo hace robusto para condiciones reales de fábrica.

El entrenamiento se realizó con superposiciones sintéticas de defectos sobre texturas estampadas reales, según indica la model card. No se dispone de detalles sobre el número de tokens (no aplica), la composición del dataset, ni si se empleó RLHF/DPO (no aplica a un modelo de visión). La evaluación se realizó sobre un conjunto de 960 pares provenientes de 240 texturas estampadas no vistas de `tanganke/dtd`, con partición disjunta por imagen.

## Capacidades
- Detección de defectos en tejidos y prendas de confección mediante comparación con muestra de referencia.
- Resolución de ambigüedad de parche único en tejidos estampados (lunares, tartán, rayas, jacquard).
- Tolerancia a jitter de alineación de ±3 px y variaciones de iluminación de ±8 %.
- Clasificación de múltiples tipos de defectos: `hole_tear`, `oil_stain`, `pulled_thread_snag`, `color_lot_drift`, `seam_pucker`.
- Inferencia en CPU a 0,88 ms por par con paridad ONNX de 2,38e-06.
- Ejecución en formato ONNX, desplegable en entornos de fábrica sin aceleración GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión).

## Casos de uso
- **Inspección en línea de producción textil**: el modelo compara en tiempo real cada parche de tejido con la muestra de referencia, detectando defectos como agujeros, manchas de aceite o hilos tirados en 0,88 ms por par en CPU, lo que permite rechazo automatizado sin frenar la línea.
- **Control de calidad en tejidos estampados complejos**: en telas con lunares, tartán o rayas, la comparación con muestra de referencia elimina la ambigüedad de parche único, permitiendo distinguir un patrón normal de un defecto real con un macro-AP de 0,9494.
- **Monitorización de deriva de lote de color**: el modelo detecta `color_lot_drift` con AP de 0,9992, útil para alertar sobre variaciones de color entre lotes en cámaras de fábrica con tolerancia de ±8 % de iluminación.
- **Inspección de costuras**: el modelo detecta `seam_pucker` con AP de 0,9546, aplicable a estaciones de revisión de costuras en prendas confeccionadas.
- **Integración en sistemas embebidos de fábrica**: con 98.197 parámetros y 390,3 KB en ONNX, el modelo puede desplegarse en dispositivos de borde con CPU, sin GPU dedicada, en líneas de producción con recursos limitados.
- **Precribado antes de inspección humana**: el modelo puede actuar como primer filtro, priorizando los parches con mayor probabilidad de defecto para revisión humana, reduciendo la carga de operarios.

## Benchmarks y rendimiento
Evaluación con partición disjunta por imagen (960 pares de 240 texturas estampadas no vistas de `tanganke/dtd`):

| Metrica | Siamese | Baseline pixel-diff |
|---|---:|---:|
| Macro-AP | 0,9494 | 0,4276 |
| Macro ROC-AUC | 0,9759 | no disponible |

| Defecto | Siamese AP | ROC-AUC | F1 @ 0,5 | Pixel-diff AP |
|---|---:|---:|---:|---:|
| `hole_tear` | 0,9878 | 0,9962 | 0,9418 | 0,4249 |
| `oil_stain` | 0,9430 | 0,9737 | 0,8763 | 0,2519 |
| `pulled_thread_snag` | 0,8625 | 0,9199 | 0,8086 | 0,2770 |
| `color_lot_drift` | 0,9992 | 0,9998 | 0,9918 | 0,9486 |
| `seam_pucker` | 0,9546 | 0,9898 | 0,9384 | 0,2355 |

## Requisitos de hardware
- **VRAM estimada**: no aplica; el modelo corre en CPU (390,3 KB en ONNX, 98.197 parámetros).
- **GPU recomendadas**: no requiere GPU; puede ejecutarse en CPU.
- **Consumer GPU**: cabe en cualquier GPU consumer e incluso en CPU sin aceleración.
- **Opciones de despliegue**: runtime ONNX (ONNX Runtime) en CPU; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión ONNX).
- **Latencia y throughput**: 0,88 ms por par en CPU según la model card; throughput no disponible.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. El baseline más cercano mencionado es un enfoque de comparación pixel-diff (AP 0,4276), pero no es un modelo entrenado sino una línea base sencilla. Se indica "no disponible" para modelos alternativos de la misma categoría.

## Limitaciones y advertencias
- Requiere un parche de referencia de muestra aprobada ("golden sample") o un parche adyacente limpio del mismo rollo, con escala de cámara consistente.
- Requiere alineación aproximada de ±3 px; desviaciones mayores pueden degradar la detección.
- Entrenado con superposiciones sintéticas de defectos sobre texturas estampadas reales; se recomienda calibrar los umbrales con muestras reales de la cámara de la línea de fábrica antes de activar el rechazo automático.
- Riesgo de falsos positivos/negativos no cuantificado fuera del conjunto de evaluación `tanganke/dtd`.
- No es un modelo de texto ni multilingüe; no aplica a tareas de NLP.
- Licencia MIT permite uso comercial, pero se recomienda validar el rendimiento en el dominio específico de fábrica antes de producción.
- El modelo no ha sido evaluado en condiciones de iluminación fuera de la tolerancia de ±8 % ni con variaciones de escala no indicadas.

## Enlaces
- Hugging Face: https://huggingface.co/resoa/golden-sample-qc-nano
- Dataset de evaluación mencionado: `tanganke/dtd` (no se proporciona URL directa en la información disponible)
