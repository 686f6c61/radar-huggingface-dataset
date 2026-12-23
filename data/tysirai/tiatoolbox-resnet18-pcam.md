# tysirai/TIAToolbox-ResNet18-PCam

## Resumen

TIAToolbox-ResNet18-PCam es un clasificador de imágenes histopatológicas publicado por el usuario tysirai en Hugging Face, que empaqueta los pesos preentrenados de ResNet18 de TIAToolbox (Pocock et al., 2022) para la tarea de detección de tejido metastásico en parches de PatchCamelyon (PCam). El modelo recibe parches RGB de 96 x 96 píxeles a 1.0 mpp y devuelve logits, probabilidades y etiqueta para dos clases: no tumor y tumor.

Se trata de un modelo de visión por computador convolutional (ResNet18) con 11.187.138 parámetros, distribuido en formato safetensors bajo una interfaz propia de la librería `tysirai` que expone los tensores `cls:logits`, `cls:probs` y `cls:label`. Su relevancia radica en que ofrece una reproducción verificada del pipeline original de TIAToolbox (fidelidad de 0.0e+00 en el conjunto de fidelidad) con licencia CC0-1.0 en los pesos, lo que facilita su reutilización en investigación.

No es un modelo de lenguaje ni un modelo multimodal generativo: es un clasificador binario de parches histopatológicos, orientado exclusivamente a uso de investigación y no a diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (red neuronal convolucional) |
| Parametros totales | 11.187.138 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 96 x 96 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | CC0-1.0 (pesos); Apache-2.0 (código); CC0-1.0 (datos de entrenamiento) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una ResNet18 convolucional estándar, con 11,19 millones de parámetros, entrenada por TIAToolbox para clasificar parches de PatchCamelyon (Veeling et al., 2018) en dos clases: no tumor y tumor. La entrada esperada es un parche RGB de 96 x 96 píxeles a 1.0 mpp, escalado a [0, 1] mediante ToTensor sin normalización, siguiendo el preprocesamiento predefinido de TIAToolbox; los parches de otro tamaño se redimensionan (bilineal) y se recortan al centro a 96 píxeles.

Los pesos provienen de TIACentre/TIAToolbox_pretrained_weights (revisión eb2f3115) y el entrenamiento se realizó sobre tysirai/PatchCamelyon-Cls@v1 (split train). La model card indica que TIAToolbox declara que los pesos siguen la licencia de sus datos de entrenamiento. No se dispone de información sobre número de tokens, composición del dataset, ni si hubo RLHF o DPO (no aplica en un clasificador de visión). La innovación destacable es la fidelidad de la reproducción: las probabilidades coinciden con el pipeline original dentro de 0.0e+00 en el conjunto de fidelidad, con tolerancias de 0.0001 para logits y 1e-05 para probabilidades.

## Capacidades

- Clasificación binaria de parches histopatológicos en dos clases: no tumor y tumor.
- Salida de logits (`cls:logits`), probabilidades (`cls:probs`, opcional) y etiqueta (`cls:label`, opcional) con forma Tensor(B, C), Tensor(B, C) y Tensor(B) int64 respectivamente.
- Entrada de imagen RGB de 96 x 96 píxeles a 1.0 mpp, con redimensionado bilineal y recorte central para otros tamaños.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (es un modelo de visión sin componente lingüístico).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Investigación en patología computacional: el modelo permite clasificar parches de ganglios linfáticos en busca de tejido metastásico como paso previo en pipelines de análisis de imágenes histológicas, gracias a su fidelidad verificada respecto al pipeline original de TIAToolbox.
- Reproducción de experimentos: al coincidir las probabilidades con el pipeline original dentro de 0.0e+00, se puede usar para reproducir resultados publicados con TIAToolbox sin reentrenar.
- Benchmarking de clasificadores histopatológicos: sirve como línea base en el conjunto PCam (accuracy 85,66 %, AUROC 94,2 %) para comparar nuevos modelos en la misma tarea.
- Prototipado de sistemas de cribado asistido: en entornos de investigación, puede integrarse en flujos que prioricen parches sospechosos para revisión humana, siempre con la advertencia de que no es apto para diagnóstico.
- Docencia y formación: su tamaño reducido (11,19 M de parámetros) y su licencia CC0-1.0 lo hacen adecuado para enseñar conceptos de clasificación de imágenes médicas y despliegue de modelos ligeros.
- Integración en pipelines de análisis de tejidos: mediante la librería `tysirai` se carga con `tysirai.load("hf://tysirai/TIAToolbox-ResNet18-PCam@v2")` y se aplica sobre lotes de imágenes, facilitando su incorporación a flujos de procesamiento por lotes.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Split | Accuracy | AUROC | Balanced accuracy | F1 macro |
|---|---|---|---|---|---|
| PCam (tysirai/PatchCamelyon-Cls, v1) | test | 85,66 | 94,2 | 85,65 | 85,5 |
| histo/pcam@v1 average (revisión 2026.2) | no disponible | 85,66 | 94,2 | 85,65 | 85,5 |

Fuente declarada: TysirAI histo-pcam board 2026.2, run 7b336b1dbf32a8b7. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 11,19 M de parámetros en safetensors, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente, aunque no se especifican modelos concretos.
- Cabe en GPU consumer: sí, por el reducido número de parámetros (11,19 M), aunque no se detallan modelos concretos.
- Opciones de despliegue: la model card solo documenta la librería `tysirai` (`tysirai.load("hf://tysirai/TIAToolbox-ResNet18-PCam@v2")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. Como referencia de la misma tarea, el propio autor cita el pipeline original de TIAToolbox (Pocock et al., 2022), del que este modelo es una reproducción fiel (fidelidad de 0.0e+00 en probabilidades), pero no se ofrecen métricas comparativas adicionales.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/TIAToolbox-ResNet18-PCam | 11.187.138 | no aplica (imagen 96 x 96) | accuracy 85,66; AUROC 94,2 en PCam | CC0-1.0 (pesos) | Hugging Face |
| TIAToolbox ResNet18-PCam original | no disponible | no aplica | fidelidad 0.0e+00 respecto a este modelo | según datos de entrenamiento (TIAToolbox) | TIACentre/TIAToolbox_pretrained_weights |
| Otros clasificadores PCam | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse para diagnóstico clínico.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación (accuracy 85,66 %, balanced accuracy 85,65 %), lo que implica una tasa de error no despreciable.
- Limitaciones de contexto o idioma: no aplica; el modelo solo procesa imágenes de 96 x 96 píxeles a 1.0 mpp y no tiene capacidades lingüísticas.
- Restricciones de licencia: los pesos son CC0-1.0, el código Apache-2.0 y los datos de entrenamiento CC0-1.0; la model card advierte de que TIAToolbox declara que los pesos siguen la licencia de sus datos de entrenamiento, por lo que conviene revisar esa declaración antes de un uso comercial.
- Caveat para producción: el modelo está empaquetado para la librería `tysirai` (kind: hosted) y no se documentan opciones de despliegue alternativas; además, los resultados de benchmarks están marcados como no verificados (`verified: false`).
- El preprocesamiento es específico (escalado a [0, 1] sin normalización, redimensionado bilineal y recorte central a 96 píxeles); desviarse de él puede degradar la fidelidad respecto al pipeline original.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/TIAToolbox-ResNet18-PCam
- Paper: Pocock et al., TIAToolbox as an end-to-end library for advanced tissue image analytics, Communications Medicine, 2022
- Código original: https://github.com/TissueImageAnalytics/tiatoolbox
- Pesos originales: https://huggingface.co/TIACentre/TIAToolbox_pretrained_weights/resolve/eb2f3115704b53c8d96de18963d93d5bfc9545e6/resnet18-pcam.pth
- Documentación de licencias de pesos de TIAToolbox: https://tia-toolbox.readthedocs.io/en/latest/pretrained.html
- Dataset de resultados del leaderboard: https://huggingface.co/datasets/tysirai/Histopathology-PCam-Leaderboard-results/tree/2026.2
