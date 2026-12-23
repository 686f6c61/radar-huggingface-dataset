# tysirai/TIAToolbox-ResNet50-PCam

## Resumen

TIAToolbox-ResNet50-PCam es un modelo de clasificación de imagen médica publicado por el usuario tysirai en Hugging Face, basado en una ResNet-50 entrenada por TIAToolbox para detectar tejido metastásico en parches de ganglios linfáticos del conjunto PatchCamelyon (PCam). El modelo resuelve una tarea de clasificación multiclase sobre imágenes histopatológicas de 96 x 96 píxeles a 1.0 mpp, con dos clases de salida: no tumor y tumor.

Con 23.565.250 parámetros y un tamaño de repositorio de 0,1 GB, es un modelo compacto de visión por computador orientado a un caso de uso muy concreto dentro de la patología digital. Su relevancia radica en que reproduce con fidelidad la pipeline original de TIAToolbox (diferencias de hasta 0.0e+00 en el conjunto de fidelidad) y se distribuye con licencia CC0-1.0 para los pesos, lo que facilita su reutilización en investigación.

El modelo se publica como "hosted" dentro del ecosistema tysirai, con una interfaz de carga y ejecución propia (`tysirai.load`) que expone logits, probabilidades y etiqueta predicha. Está etiquetado explícitamente como de uso exclusivo en investigación, no para diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional) |
| Parametros totales | 23.565.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de parche de 96 x 96 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | CC0-1.0 (pesos); Apache-2.0 (código); CC0-1.0 (datos de entrenamiento) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una ResNet-50, una red neuronal convolucional residual clásica, adaptada por TIAToolbox para clasificación binaria de parches histopatológicos. La entrada es un parche RGB de 96 x 96 píxeles escalado a [0, 1] mediante ToTensor, sin normalización, siguiendo el preprocesamiento predefinido de TIAToolbox; los parches de otro tamaño se redimensionan de forma bilineal y se recortan al centro a 96 píxeles.

Los pesos provienen de TIACentre/TIAToolbox_pretrained_weights (revisión eb2f3115) y el entrenamiento se realizó sobre el split de entrenamiento de tysirai/PatchCamelyon-Cls@v1, derivado de PatchCamelyon (Veeling et al., 2018). No se dispone de información sobre el número de tokens, composición del dataset, ni sobre si hubo ajuste fino con RLHF/DPO (no aplica a un modelo de clasificación de imagen). La fidelidad respecto a la pipeline original de TIAToolbox es prácticamente exacta: las probabilidades coinciden dentro de 0.0e+00 en el conjunto de fidelidad, y los logits tienen una tolerancia absoluta de 0.0001.

## Capacidades

- Clasificación multiclase de parches histopatológicos en dos categorías: no tumor y tumor.
- Detección de tejido metastásico en secciones de ganglio linfático (PatchCamelyon).
- Salida de logits (`cls:logits`), probabilidades (`cls:probs`, opcional) y etiqueta predicha (`cls:label`, opcional) para lotes de imágenes.
- Procesamiento por lotes: la entrada `images` y las salidas tienen dimensión de batch (B).
- Preprocesamiento integrado coherente con TIAToolbox (redimensionado bilineal y recorte central a 96 px).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo de razonamiento (thinking), visión generativa, audio ni generación de texto.

## Casos de uso

- Investigación en patología digital: clasificación automática de parches de ganglio linfático para estudios de detección de metástasis, aprovechando la fidelidad respecto a la pipeline original de TIAToolbox.
- Reproducción de experimentos de TIAToolbox: el modelo permite replicar resultados de la librería sin necesidad de reentrenar, gracias a la coincidencia de probabilidades dentro de 0.0e+00 en el conjunto de fidelidad.
- Construcción de pipelines de análisis de imagen histológica: integración como etapa de clasificación de parches dentro de un flujo mayor (segmentación, agregación de parches, etc.) mediante la interfaz `tysirai.load`.
- Evaluación comparativa en leaderboards de histopatología: el modelo está registrado en el board TysirAI histo-pcam (versión 2026.2, run 5425a17e6a140dad), lo que facilita su uso como baseline en comparaciones.
- Docencia y formación en visión por computador aplicada a medicina: modelo pequeño (23,5 M de parámetros, 0,1 GB) adecuado para demostrar flujos de clasificación de imagen médica en entornos con recursos limitados.
- Prototipado de herramientas de cribado asistido: como componente de investigación para priorizar parches sospechosos en revisión manual, siempre con supervisión humana y sin uso diagnóstico.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| PCam (tysirai/PatchCamelyon-Cls, split test, v1) | accuracy | 86.47 |
| PCam (tysirai/PatchCamelyon-Cls, split test, v1) | auroc | 94.2 |
| PCam (tysirai/PatchCamelyon-Cls, split test, v1) | balanced_accuracy | 86.47 |
| PCam (tysirai/PatchCamelyon-Cls, split test, v1) | f1_macro | 86.36 |
| histo/pcam@v1 average (board 2026.2) | accuracy, average | 86.47 |
| histo/pcam@v1 average (board 2026.2) | auroc, average | 94.2 |
| histo/pcam@v1 average (board 2026.2) | balanced_accuracy, average | 86.47 |
| histo/pcam@v1 average (board 2026.2) | f1_macro, average | 86.36 |

Fuente declarada: TysirAI histo-pcam board 2026.2, run 5425a17e6a140dad (https://huggingface.co/datasets/tysirai/Histopathology-PCam-Leaderboard-results/tree/2026.2). Todos los valores están marcados como `verified: false`.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 23,5 M de parámetros en safetensors (0,1 GB de repositorio), la inferencia en FP32 requiere aproximadamente 100 MB de pesos, más el overhead de activaciones para lotes de parches de 96 x 96.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100, H100 ni similar.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 3060, RTX 4090, etc.), e incluso en CPU para lotes pequeños.
- Opciones de despliegue: la model card documenta la carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/TIAToolbox-ResNet50-PCam@v2")`). No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de clasificación de imagen). El código original de TIAToolbox (GitHub) ofrece una vía alternativa de ejecución.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia contextual, el propio modelo se declara descendiente de los pesos preentrenados de TIAToolbox (TIACentre/TIAToolbox_pretrained_weights, revisión eb2f3115), que constituyen la alternativa directa, pero no se han proporcionado métricas de otros modelos para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento PCam | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/TIAToolbox-ResNet50-PCam | 23.565.250 | no aplica (visión, 96x96 px) | accuracy 86.47, AUROC 94.2 | CC0-1.0 (pesos) | Hugging Face (hosted) |
| TIACentre/TIAToolbox_pretrained_weights (resnet50-pcam) | no disponible | no aplica | no disponible | según datos de entrenamiento (ver documentación de TIAToolbox) | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivo en investigación: la model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse para diagnóstico clínico.
- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre PatchCamelyon (ganglios linfáticos) su dominio es muy estrecho y no generaliza a otras modalidades histológicas sin validación.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación (accuracy 86.47 implica un margen de error no despreciable).
- Limitaciones de contexto o idioma: el modelo solo procesa imágenes de 96 x 96 px a 1.0 mpp; parches de otra escala o resolución se redimensionan y recortan, lo que puede degradar el rendimiento. No tiene componente textual ni multilingüe.
- Restricciones de licencia: los pesos son CC0-1.0, el código Apache-2.0 y los datos de entrenamiento CC0-1.0. TIAToolbox señala que los pesos siguen la licencia de sus datos de entrenamiento (ver documentación de TIAToolbox), por lo que conviene revisar esa cadena de licencias antes de un uso comercial.
- Caveats para producción: los resultados de benchmarks están marcados como no verificados (`verified: false`); la interfaz depende de la librería `tysirai`, lo que introduce una dependencia de ecosistema; y la fidelidad declarada (0.0e+00) se refiere a un conjunto de fidelidad concreto, no a una garantía general.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/TIAToolbox-ResNet50-PCam
- Dataset de resultados del leaderboard: https://huggingface.co/datasets/tysirai/Histopathology-PCam-Leaderboard-results/tree/2026.2
- Paper de TIAToolbox (Pocock et al., Communications Medicine, 2022): no se proporciona URL directa en la información disponible
- Código original de TIAToolbox: https://github.com/TissueImageAnalytics/tiatoolbox
- Pesos originales: https://huggingface.co/TIACentre/TIAToolbox_pretrained_weights/resolve/eb2f3115704b53c8d96de18963d93d5bfc9545e6/resnet50-pcam.pth
- Documentación de licencias de pesos preentrenados de TIAToolbox: https://tia-toolbox.readthedocs.io/en/latest/pretrained.html
