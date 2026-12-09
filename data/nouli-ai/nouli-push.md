# nouli-ai/nouli-push

## Resumen

Nouli Push es una política de control robótico basada en keypoints para el simulador PushT, desarrollada por Nouli AI. El modelo predice secuencias de acciones (action forecasts) mediante un transformer decoder-only (DOT) afinado, y un controlador causal combina las predicciones pasadas para producir acciones XY legales en la cuadrícula del simulador. El objetivo es resolver la tarea de empujar un bloque con forma de T hasta su región objetivo a partir de observaciones estructuradas de keypoints, no de píxeles.

El modelo es extremadamente compacto: 2,12 millones de parámetros, lo que lo sitúa en la categoría de políticas ligeras ejecutables en CPU. Se trata de un fine-tuning de `IliaLarchenko/dot_pusht_keypoints_best` sobre el dataset `lerobot/pusht_keypoints` (206 demostraciones, 25.650 fotogramas), con anclaje a la política original durante el ajuste. La relevancia actual reside en su carácter reproducible y de bajo coste: inference local sin API, licencia Apache-2.0 y un pipeline de decisión completo empaquetado con la CLI de Nouli.

Conviene subrayar que el propio autor advierte de que la mejora frente al modelo base es incierta: el DOT original sin modificar rindió de forma similar bajo el mismo controlador en el episodio comparativo registrado. Por tanto, el valor del artefacto está tanto en la política como en el envoltorio de inferencia y evaluación reproducible que lo acompaña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (DOT) con controlador causal |
| Parametros totales | 2,12 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (historial causal de 11 estados en el ejemplo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control numérico, no lingüístico) |
| Licencia | Apache-2.0, con avisos upstream y atribución del dataset |
| Formato de pesos | no disponible (repo de 0.0 GB; se descarga vía HF CLI con revisión v1.0.0) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only (DOT) que recibe keypoints estructurados y un historial de estado causal, y emite una previsión de acciones. Sobre esa previsión actúa un controlador causal que combina los forecasts pasados para seleccionar la siguiente acción XY dentro de una cuadrícula discreta (en el ejemplo, las elecciones "14" y "36" corresponden a X = 56, Y = 144). El modelo base es `IliaLarchenko/dot_pusht_keypoints_best`, afinado por Nouli AI.

El entrenamiento utiliza el dataset `lerobot/pusht_keypoints` con 206 demostraciones y 25.650 fotogramas. El ajuste se realizó a partir de las acciones de demostración con un ancla a la política original (original-policy anchor), lo que busca preservar el comportamiento del modelo base mientras se adapta. La evaluación emplea inicializaciones frescas del simulador, no las del conjunto de entrenamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Predicción de acciones de control XY en el simulador PushT a partir de keypoints numéricos.
- Procesamiento de historial de estado causal (el ejemplo incluye 11 estados) para producir forecasts multi-paso.
- Selección de acciones discretas sobre una cuadrícula (salida en forma de elecciones x e y).
- Inferencia local en CPU en macOS y Linux ARM64, sin clave de API ni servicio alojado.
- Integración con la CLI de Nouli (versión 0.4.2) mediante workflows de decisión JSON.
- No soporta tool calling, function calling, agentes generales, visión por cámara ni capacidades multilingües: es un modelo de control numérico especializado.

## Casos de uso

- Investigación en aprendizaje por imitación para manipulación robótica: sirve como referencia reproducible de política keypoint-based sobre PushT para comparar algoritmos de control.
- Evaluación de controladores causales: el envoltorio permite probar cómo distintos esquemas de combinación de forecasts afectan la tasa de éxito en la tarea de empuje.
- Prototipado rápido en CPU: al ejecutarse en CPU en macOS y Linux ARM64, permite iterar sobre el pipeline sin GPU ni infraestructura cloud.
- Reproducción de experimentos: el repo incluye `eval/results.json`, `eval/protocol.json` y `provenance.json`, lo que facilita replicar la comparación registrada frente a Jev 1.14.0.
- Docencia y formación en robótica: la tarea PushT con keypoints y un modelo de 2,12 M de parámetros es un caso de estudio manejable para explicar políticas transformer en robótica.
- Integración en pipelines de simulación: el servidor Python (`serve.py`) y el workflow de Nouli permiten conectar la política a un bucle de simulador que aplique acciones y proporcione el siguiente estado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una comparación registrada frente a Jev 1.14.0 (31 de octubre de 2026) en la que Nouli completa la colocación y Jev alcanza el límite de tiempo, pero el propio autor señala que es un único episodio seleccionado tras puntuación y no un ranking general. El DOT original sin modificar rindió de forma similar bajo el mismo controlador.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia estándar; el modelo está validado en CPU (macOS y Linux ARM64).
- GPU recomendadas: no disponibles; el runtime probado es CPU.
- Cabe en cualquier GPU consumer e incluso en CPU; con 2,12 M de parámetros el coste de memoria es mínimo.
- Opciones de despliegue: servidor Python propio (`serve.py --device cpu`) más la CLI de Nouli 0.4.2; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nouli Push | 2,12 M | no disponible | Control PushT por keypoints | Apache-2.0 | Hugging Face (23 descargas) |
| IliaLarchenko/dot_pusht_keypoints_best | no disponible | no disponible | Control PushT por keypoints (base) | no disponible | Hugging Face |
| Jev 1.14.0 | no disponible | no disponible | Control PushT (comparado en la model card) | no disponible | no disponible |

No se dispone de datos suficientes para una comparación cuantitativa de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Validado únicamente para control con keypoints numéricos en PushT; la entrada por cámara y la transferencia al mundo real no se han probado.
- Es obligatorio usar la normalización de estado, el historial y la interfaz de cuadrícula de acciones suministrados; otros formatos de entrada no están soportados.
- La ventaja del fine-tuning frente al modelo base es incierta según el propio autor.
- El ejemplo comparativo es un único episodio seleccionado tras puntuación, no una evaluación estadística.
- No hay información sobre sesgos, alucinación o comportamiento fuera de distribución más allá de las advertencias de la model card.
- Licencia Apache-2.0 con avisos upstream y atribución del dataset que deben conservarse; conviene revisar las condiciones del modelo base y del dataset `lerobot/pusht_keypoints` para uso comercial.
- El repo tiene 0.0 GB y 23 descargas: ecosistema muy reducido, sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nouli-ai/nouli-push
- Modelo base: https://huggingface.co/IliaLarchenko/dot_pusht_keypoints_best/tree/d31e0a1bb5b9d3183e546d0a80c8ec6e4d12b2d2
- Dataset: https://huggingface.co/datasets/lerobot/pusht_keypoints/tree/ace8c161a68bc025c21a5f29f85b86a9a2c5e64b
- Nouli AI: https://nouli.ai
- CLI de Nouli 0.4.2: https://github.com/standing-desks/nouli/releases/tag/v0.4.2
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Evaluación registrada: https://huggingface.co/nouli-ai/nouli-push/blob/main/eval/results.json
- Protocolo y limitaciones: https://huggingface.co/nouli-ai/nouli-push/blob/main/eval/protocol.json
- Procedencia: https://huggingface.co/nouli-ai/nouli-push/blob/main/provenance.json
- Vídeo comparativo: https://huggingface.co/nouli-ai/nouli-push/resolve/v1.0.0/assets/comparison.mp4
- Modelos relacionados: https://huggingface.co/nouli-ai/nouli-guard, https://huggingface.co/nouli-ai/nouli-route, https://huggingface.co/nouli-ai/nouli-clause, https://huggingface.co/nouli-ai/nouli-doom
