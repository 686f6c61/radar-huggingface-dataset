# random17/inkling-looped-lens-p2-public

## Resumen

Inkling-2-Mini Soft-Prompt Coda Patchscope Weights (Team Tokenless) es un conjunto de pesos adaptadores en FP16 publicados bajo licencia MIT por el usuario random17 en Hugging Face. No se trata de un modelo base completo, sino de un adaptador (soft-prompt y pesos de patchscope) entrenado para la Fase 2 del NDIF Looped Lens Challenge sobre el modelo base `thinkingmachines/Inkling-2-Mini`.

El repositorio no contiene pesos del modelo base ni una model card técnica detallada: el tamaño del repo es de 0,0 GB y no se especifican arquitectura, parámetros, contexto ni idiomas. La información disponible se limita a la licencia (MIT), la metodología de entrenamiento (datos públicos de train-split de COCO, TextVQA, DocumentVQA, Flickr8k, Wikipedia, GSM8K, SciQ y prompts sintéticos multi-paso) y el propósito declarado (participación en el desafío mencionado).

Su relevancia es limitada fuera del contexto del reto: al ser un adaptador sin documentación técnica ni métricas publicadas, no es evaluable como modelo autónomo y su uso en producción requeriría el modelo base `thinkingmachines/Inkling-2-Mini`, cuyas especificaciones no se detallan aquí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del adaptador ni del modelo base `thinkingmachines/Inkling-2-Mini`. La model card indica únicamente que se trata de pesos adaptadores en FP16 que combinan un soft-prompt con una "coda" de patchscope, entrenados para la Fase 2 del NDIF Looped Lens Challenge.

El entrenamiento se realizó exclusivamente con datos públicos de train-split: COCO train, TextVQA train, DocumentVQA train, Flickr8k train, Wikipedia, GSM8K train, SciQ train, y prompts sintéticos multi-paso. No se documentan hiperparámetros, número de tokens, método de optimización ni si hubo fases de ajuste fino adicionales.

## Capacidades

- No se documentan capacidades específicas del adaptador en la información disponible.
- Por el tipo de datos de entrenamiento (VQA, DocumentVQA, GSM8K, SciQ), el adaptador está orientado a tareas de razonamiento visual, comprensión de documentos y razonamiento matemático de varios pasos, aunque no se aportan resultados que lo confirmen.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (los prompts sintéticos multi-paso sugieren entrenamiento en esa dirección, sin métricas).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en interpretabilidad: el adaptador está pensado para el NDIF Looped Lens Challenge, por lo que su uso natural es reproducir o ampliar experimentos de patchscope y análisis de lentes en modelos de lenguaje.
- Evaluación de técnicas de soft-prompt: sirve como artefacto de referencia para comparar métodos de prompting aprendido frente a prompting manual en tareas VQA y DocumentVQA.
- Experimentos académicos sobre razonamiento multi-paso: los datos de GSM8K y SciQ incluidos en el entrenamiento permiten usarlo como base para estudiar adaptaciones en tareas matemáticas y científicas.
- Reproducibilidad de resultados del desafío: al ser MIT y de acceso público, permite replicar los experimentos de la Fase 2 del reto.
- Prototipado en entornos de investigación con el modelo base `thinkingmachines/Inkling-2-Mini`: el adaptador se aplicaría sobre dicho modelo, siempre que se disponga de él y de su tokenizador.
- Docencia y formación: puede usarse como ejemplo de adaptador FP16 ligero para explicar conceptos de soft-prompt y patchscope en cursos de interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyas especificaciones no se detallan).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; al ser un adaptador, requeriría cargarse junto al modelo base mediante el framework correspondiente (no especificado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: no se conocen adaptadores comparables en la información proporcionada, ni se dispone de especificaciones del modelo base para establecer una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio no contiene el modelo base, solo pesos adaptadores; no es un modelo autónomo.
- Ausencia total de métricas, benchmarks y documentación técnica: no es posible evaluar su rendimiento real.
- Tamaño del repositorio de 0,0 GB, lo que sugiere que los pesos pueden no estar efectivamente subidos o son de tamaño despreciable; conviene verificar antes de su uso.
- Licencia MIT permite uso comercial del adaptador, pero el uso del modelo base `thinkingmachines/Inkling-2-Mini` queda sujeto a la licencia de dicho modelo, no indicada aquí.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- Sin información sobre idiomas soportados ni longitud de contexto.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/random17/inkling-looped-lens-p2-public
- Modelo base referenciado en la model card: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- NDIF Looped Lens Challenge: no disponible (no se proporciona URL en la información).
