# nguyenldavid/medevi-screen-lite-flagship-full

## Resumen

Medevi-Screen Lite-Flagship Full es un sistema de clasificación binaria diseñado específicamente para el cribado de títulos y resúmenes en revisiones sistemáticas biomédicas (title-abstract screening). Lo desarrolla el autor independiente nguyenldavid y combina dos codificadores transformer destilados —BioLinkBERT-base configurado a 512 tokens y ELECTRA-small a 256 tokens— fusionados mediante una Soft-OR estandarizada sobre holdout. El resultado se distribuye como dos grafos ONNX cuantizados a INT8 con un peso total de 116,87 MiB.

El modelo resuelve un problema muy concreto del flujo de trabajo de síntesis de evidencia: filtrar miles de citas recuperadas de bases de datos para identificar los estudios potencialmente elegibles, una tarea que tradicionalmente consume cientos de horas de revisores humanos. Su propuesta diferencial es ejecutarse íntegramente en CPU estándar sin PyTorch, sin transformers y sin GPU, manteniendo una sensibilidad muy alta (99,57% en el punto de operación `val_lcb_tau99`) para no descartar estudios elegibles raros.

Es relevante ahora porque ofrece una alternativa de código abierto (Apache 2.0) y bajo coste computacional a los cribadores propietarios y a los LLM de gran tamano, con métricas publicadas sobre 3.635 revisiones sistemáticas no vistas (428.596 registros). No es un modelo generativo: es un clasificador de relevancia por pares (cita, criterios) que devuelve una puntuación de elegibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos codificadores transformer (BioLinkBERT-base 12L@512 + ELECTRA-small 12L@256) con fusión Soft-OR z-estandarizada |
| Parametros totales | no disponible (repo de 0,1 GB; pesos INT8 de 116,87 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (BioLinkBERT) y 256 tokens (ELECTRA) |
| Tipos de cuantizacion | INT8 dinámica (ONNX) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

El sistema es un ensemble de dos clasificadores de texto. El componente principal es BioLinkBERT-base, un transformer de 12 capas derivado de BERT y preentrenado sobre literatura biomédica con enlaces de citas, configurado aquí con ventana de 512 tokens y cuantizado a INT8 (103,45 MiB). El segundo componente es ELECTRA-small (12 capas, discriminador), configurado a 256 tokens y cuantizado a INT8 (13,42 MiB). Las salidas de ambos se estandarizan con estadísticos calculados sobre holdout y se combinan mediante una Soft-OR con pesos [0,20, 0,80] y beta = 1,0, que actúa como una disyunción suave orientada a seguridad: si cualquiera de los dos codificadores detecta elegibilidad, la puntuación fusionada se eleva, protegiendo estudios elegibles poco frecuentes.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO (no aplica a un clasificador de este tipo). El pipeline incluye tokenización, las dos pasadas forward y la fusión Soft-OR. La innovación técnica destacable es la fusión Soft-OR estandarizada y el empaquetado ONNX INT8 sin dependencias de PyTorch ni de la librería transformers, lo que permite despliegue offline en CPU institucional.

## Capacidades

- Clasificación binaria de elegibilidad de citas biomédicas a partir de título, resumen, objetivo de la revisión y criterios de inclusión.
- Puntuación de relevancia por par (cita, criterios) con puntos de operación predefinidos (`val_lcb_tau99` conservador con sensibilidad ≥99%, `val_eq_tau99`).
- Ejecución offline en CPU sin GPU, sin PyTorch y sin transformers (solo onnxruntime, tokenizers, numpy y huggingface_hub).
- Procesamiento por lotes mediante API Python (`MedeviLite.screen`) y CLI (`medevi_lite.py`) con entrada/salida JSONL.
- Paralelización multihilo (4 a 16 hilos) para aumentar el throughput.
- Capacidades multilingües: limitadas al inglés.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Cribado inicial en revisiones sistemáticas: el modelo filtra miles de citas recuperadas de PubMed, Embase o Cochrane para priorizar las potencialmente elegibles, usando el punto `val_lcb_tau99` para minimizar falsos negativos antes de la revisión humana.
- Triaje en revisiones rápidas de evidencia: con 7,30 minutos por cada 10.000 citas en 16 hilos de CPU, permite producir un conjunto reducido de candidatos en horas en lugar de semanas.
- Actualización de revisiones vivas: al ejecutarse offline en CPU institucional, se puede reejecutar periódicamente sobre nuevas cosechas bibliográficas sin coste de GPU ni dependencia de servicios en la nube.
- Validación de criterios de elegibilidad: la API acepta objetivo y lista de criterios, de modo que el equipo puede probar distintas formulaciones de criterios y comparar puntuaciones antes de fijar el protocolo.
- Despliegue en entornos con restricciones de datos: al no requerir GPU ni servicios externos, encaja en hospitales o bibliotecas con políticas que impiden enviar datos a la nube.
- Precribado para modelos mayores: sirve como primera etapa barata que reduce el volumen antes de pasar candidatos a Medevi-4.5B Trust o Medevi-26B Flagship, que tienen mayor ROC-AUC pero requieren GPU.
- Docencia y metodología de síntesis de evidencia: permite ilustrar el flujo de cribado con un modelo reproducible y de bajo coste en cursos de revisiones sistemáticas.

## Benchmarks y rendimiento

Resultados verificados bajo protocolo ciego sin ajuste de umbral sobre conjuntos no vistos:

| Split | ROC-AUC por revisión | Oracle Spec@99 | WSS@95 | Global Spec@95 | Global Spec@99 | Sens/Spec ciego `val_lcb_tau99` |
|---|---:|---:|---:|---:|---:|---|
| `titan_test` (3.635 revisiones / 428.596 registros) | 0,8736 | 0,6732 | 0,4758 | 0,5772 | 0,3524 | 99,57% / 28,21% |
| `internal_test` (1.001 revisiones) | no disponible (truncado en la información) | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparativa dentro de la familia Medevi-Screen:

| Modelo | Huella | ROC-AUC externo (`titan_test`) | Sens/Spec ciego `val_lcb_tau99` | Tiempo por 10.000 citas |
|---|---|---:|---|---|
| Lite-Edge | 13,4 MB INT8 | 0,8278 | 99,37% / 23,98% | 2,26 min (4t) / 1,09 min (16t) |
| **Lite-Flagship Full** | 116,9 MB INT8 | **0,8736** | **99,57% / 28,21%** | 20,96 min (4t) / 7,30 min (16t) |
| Medevi-4.5B Trust | 4,5B BF16 (adaptador 465 MB) | 0,8840 | 99,61% / 30,62% | 12,54 min (1× L40S) |
| Medevi-26B Flagship | 26,1B BF16 (adaptador 1,66 GB) | 0,8926 | 99,76% / 28,34% | 50,20 min (2× L40S) |

Rendimiento de inferencia medido en Intel Xeon Gold 6448Y (CPU) y NVIDIA L40S (GPU):

| Configuración | Latencia | Throughput | 10.000 citas | Memoria pico |
|---|---:|---:|---:|---|
| CPU 4 hilos, ONNX Runtime INT8 | 125,78 ms | 7,95 citas/s | 20,96 min | <1,0 GB RAM |
| CPU 16 hilos (4×4), ONNX Runtime INT8 | 43,81 ms | 22,8 citas/s | 7,30 min | <2,5 GB RAM |
| 1× L40S, BF16, batch 64 | 2,37 ms | 421,7 citas/s | 0,40 min | 1,13 GB VRAM |

## Requisitos de hardware

- Inferencia en CPU: menos de 1,0 GB de RAM con 4 hilos y menos de 2,5 GB con 16 hilos; no requiere GPU.
- GPU opcional: 1,13 GB de VRAM en una L40S con BF16 y batch 64 (referencia de velocidad).
- Cabe en cualquier GPU consumer, pero el diseño objetivo es CPU; no se aportan cifras específicas para RTX 4090 ni similares.
- Despliegue: onnxruntime (INT8), tokenizers, numpy y huggingface_hub; API Python y CLI incluidas en el repo.
- No requiere PyTorch, transformers ni vLLM/TGI/llama.cpp/Ollama.
- Latencia y throughput: 43,81 ms/cita y 22,8 citas/s en CPU de 16 hilos; 2,37 ms/cita y 421,7 citas/s en L40S.

## Comparativa con modelos similares

| Modelo | Parametros / huella | Contexto | ROC-AUC externo | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Medevi-Screen Lite-Flagship Full | 116,9 MB INT8 ONNX | 512 / 256 tokens | 0,8736 | Apache 2.0 | Hugging Face, CPU |
| Medevi-Screen Lite-Edge | 13,4 MB INT8 ONNX | no disponible | 0,8278 | no disponible en la información | Hugging Face, CPU |
| Medevi-4.5B Trust | 4,5B BF16 (adaptador 465 MB) | no disponible | 0,8840 | no disponible en la información | Hugging Face, GPU ≥16 GB |
| Medevi-26B Flagship | 26,1B BF16 (adaptador 1,66 GB) | no disponible | 0,8926 | no disponible en la información | Hugging Face, 1×80 GB o 2×48 GB |

No se dispone de datos de comparación con cribadores propietarios ni con codificadores biomédicos genéricos (por ejemplo, PubMedBERT o BioLinkBERT sin ajuste) en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; las citas en otros idiomas no están cubiertas.
- Es un clasificador de relevancia, no un generador: no redacta justificaciones ni razona sobre los criterios.
- Riesgo de falsos negativos: aunque el punto `val_lcb_tau99` busca sensibilidad ≥99%, la especificidad es baja (28,21%), por lo que el volumen de candidatos sigue siendo alto y requiere revisión humana.
- Los umbrales y pesos de fusión se calibraron sobre holdout; su comportamiento en dominios muy distintos (por ejemplo, revisiones no biomédicas) no está documentado.
- Los resultados de `internal_test` aparecen truncados en la información disponible; no se puede verificar el rendimiento completo en ese split.
- Licencia Apache 2.0 para el modelo, pero los codificadores base (BioLinkBERT-base y ELECTRA-small) también son Apache 2.0 según la model card; conviene verificar las condiciones de los datos de preentrenamiento para uso comercial.
- No se documentan sesgos específicos ni auditorías de equidad.
- El repo es de 0,1 GB y tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nguyenldavid/medevi-screen-lite-flagship-full
- Modelo Lite-Edge: https://huggingface.co/nguyenldavid/medevi-screen-lite-edge
- Modelo Medevi-4.5B Trust: https://huggingface.co/nguyenldavid/medevi-screen-4.5b-trust
- Modelo Medevi-26B Flagship: https://huggingface.co/nguyenldavid/medevi-screen-26b-flagship
- Codificador base BioLinkBERT: https://huggingface.co/michiyasunaga/BioLinkBERT-base
- Codificador base ELECTRA-small: https://huggingface.co/google/electra-small-discriminator
