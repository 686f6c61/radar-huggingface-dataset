# Younicorn/laya-typed-decisions-ONNX

## Resumen

`laya-typed-decisions-ONNX` es la distribucion en formato ONNX del modelo `convaiinnovations/laya-typed-decisions`, un clasificador de texto basado en ModernBERT orientado a "decisiones tipadas" (typed decisions) para observabilidad de agentes, procesamiento de facturas, incidentes de seguridad y atencion al cliente. El repositorio lo publica el usuario Younicorn y agrupa en un unico espacio todas las precisiones cuantizadas del modelo base, con grafo y pesos externos separados (`*.onnx` y `*.onnx_data`).

El aporte principal no es un modelo nuevo, sino un empaquetado listo para produccion: cuatro variantes (fp16, q8f16 y dos cuantizaciones dinamicas propietarias "Youni Dynamic" de 5,3 y 4,5 bits en promedio) que reducen el peso desde 847 MB hasta 302 MB manteniendo una fidelidad de salida frente al grafo float32 de referencia entre 1,000 y 0,919 en similitud coseno. Esto permite ejecutar el clasificador tanto en GPU como en CPU, WebGPU y WASM, lo que lo hace util para despliegues en navegador y en entornos sin acelerador dedicado.

El modelo base pertenece a la familia de "system-one" con calibracion RLCD (Reinforcement Learning from Calibrated Decisions), pensada para emitir decisiones clasificatorias calibradas y tipadas en lugar de texto libre. La licencia Apache 2.0 y la compatibilidad con Text Embeddings Inference y endpoints estandar facilitan su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16 (8 bits, computo fp16), yd-q4xf16 (5,3 bits promedio), yd-q4sf16 (4,5 bits promedio) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 3,3 GB |
| Tarea (pipeline) | `text-classification` |
| Modelo base | `convaiinnovations/laya-typed-decisions` |

## Arquitectura y entrenamiento

La arquitectura subyacente es ModernBERT, un encoder transformer con atencion de contexto largo y mejoras de eficiencia respecto a BERT clasico. El modelo se exporta a grafos ONNX por componente, de modo que cada programa de ONNX Runtime carga solo el grafo y los pesos que necesita (un decoder fusionado o su par separado, no ambos). Las variantes cuantizadas se generan a partir de un grafo float32 de referencia que no se publica; las que perdian calidad o no aportaban ganancia fueron descartadas segun la model card.

El modelo base se presenta como "system-one" con "calibrated decisions" y RLCD, lo que sugiere un ajuste orientado a producir decisiones de clasificacion calibradas y tipadas (typed decisions) en lugar de generacion libre. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases especificas de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa ni atencion lineal propiamente dicha.

## Capacidades

- Clasificacion de texto con salidas tipadas y calibradas (typed decisions).
- Observabilidad de agentes: categorizacion de trazas y eventos de agentes.
- Procesamiento de facturas: clasificacion de documentos y campos de facturacion.
- Gestion de incidentes de seguridad: triaje y clasificacion de alertas.
- Atencion al cliente: clasificacion de intenciones y tickets.
- Ejecucion en multiples entornos: GPU (CUDA), CPU, WebGPU y WASM mediante ONNX Runtime.
- Compatibilidad con `onnxruntime-web` 1.30 o superior para WebGPU; WASM funciona desde cualquiera de las dos importaciones.
- Compatibilidad con Text Embeddings Inference y endpoints estandar.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio ni tool calling: es un modelo exclusivamente de clasificacion.

## Casos de uso

- Triaje de tickets de atencion al cliente: el modelo clasifica cada mensaje entrante en categorias tipadas y calibradas, lo que permite enrutar automaticamente a colas o agentes humanos segun la confianza de la decision.
- Procesamiento de facturas: clasificacion de documentos y campos de facturacion dentro de un pipeline de extraccion, usando la variante `q8f16` (506 MB) para mantener fidelidad 1,000 frente a float32 en servidores con GPU modesta.
- Observabilidad de agentes: categorizacion de trazas y eventos generados por agentes autonomos para detectar patrones de fallo o comportamientos anomalos en produccion.
- Gestion de incidentes de seguridad: clasificacion de alertas y eventos de seguridad en tiempo real, aprovechando el rendimiento de ~49 ejecuciones por segundo en GPU (RTX 4070 Ti) para procesar volumenes altos.
- Clasificacion en navegador: despliegue con WebGPU o WASM usando `onnxruntime-web` 1.30+, util para aplicaciones cliente que necesitan clasificar texto sin enviar datos a un servidor.
- Clasificacion en entornos sin GPU: la variante `yd-q4sf16` (302 MB, 4,5 bits promedio) permite ejecutar el modelo en CPU con una fidelidad de 0,919 respecto a float32, adecuada para servidores ligeros o edge.
- Filtrado y moderacion de contenido en pipelines de ingestion: uso de la variante `fp16` o `q8f16` como etapa de clasificacion previa a modelos generativos mayores.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad, velocidad y memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = identico). Una ejecucion ("run") es una llamada de todos los componentes sobre entradas grabadas.

| Precision | Tamano | Ejecuta en | Fidelidad (vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 847 MB | GPU, CPU, WebGPU, WASM | 1,000 | 50,4 runs/s (GPU) | 1.081 MB |
| `q8f16` | 506 MB | GPU, CPU, WebGPU, WASM | 1,000 | 49,1 runs/s (GPU) | 791 MB |
| `yd-q4xf16` | 343 MB | GPU, CPU, WebGPU, WASM | 0,951 | 49,3 runs/s (GPU) | 629 MB |
| `yd-q4sf16` | 302 MB | GPU, CPU, WebGPU, WASM | 0,919 | 48,5 runs/s (GPU) | 559 MB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 559 MB y 1.081 MB de memoria de proceso en carga ligera, segun la precision (medido en RTX 4070 Ti). Un batch mayor o el pool de memoria por defecto de ONNX Runtime consume mas.
- GPU recomendadas: el modelo cabe con holgura en cualquier GPU consumer moderna; las mediciones se hicieron en una RTX 4070 Ti (12 GB). Tambien es viable en GPUs de gama media y baja, e incluso en CPU.
- Cabe en GPU consumer: si, en todas las variantes; la mas ligera (`yd-q4sf16`, 302 MB) es apta para GPUs con poca VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30+ para WebGPU y WASM, Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput: ~48,5 a 50,4 ejecuciones por segundo en GPU (RTX 4070 Ti) segun la precision; no se reportan cifras de CPU ni de WebGPU/WASM.
- Advertencia de compatibilidad: la importacion `onnxruntime-web/webgpu` (1.30+) es necesaria para las capas de 8 bits y para evitar salidas incorrectas en algunos grafos `fp16`; la importacion `onnxruntime-web` clasica mantiene el proveedor WebGPU antiguo y no carga `q8f16`, `yd-q4xf16` ni `yd-q4sf16`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas ni de especificaciones detalladas del modelo base (`convaiinnovations/laya-typed-decisions`) en la informacion proporcionada, por lo que no es posible comparar con alternativas de la misma categoria sin inventar cifras. Los unicos datos comparables son las cuatro precisiones del propio repositorio, resumidas en la tabla de benchmarks anterior. Comparativa con modelos externos: no disponible.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta ingles (`en`); no se garantiza rendimiento en castellano ni en otros idiomas.
- Tarea restringida: es un clasificador de texto, no un modelo generativo; no sirve para generacion, codigo, matematicas ni razonamiento abierto.
- Alucinacion: como clasificador, el riesgo se manifiesta como etiquetas erroneas o mal calibradas, no como texto inventado; no se documentan tasas de error por tarea.
- Fidelidad reducida en cuantizacion: `yd-q4xf16` (0,951) y `yd-q4sf16` (0,919) degradan la salida frente a float32; para aplicaciones sensibles a la calibracion conviene usar `fp16` o `q8f16` (fidelidad 1,000).
- Grafo float32 no publicado: la referencia de maxima precision no esta disponible en el repositorio, lo que limita la reproducibilidad exacta de las mediciones de fidelidad.
- Compatibilidad WebGPU: requiere `onnxruntime-web` 1.30 o superior; versiones anteriores pueden cargar mal las capas de 8 bits o producir salidas incorrectas en `fp16`.
- Memoria: las cifras de memoria son en carga ligera; batches mayores o el pool por defecto de ONNX Runtime incrementan el consumo.
- Licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- No se documentan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/laya-typed-decisions-ONNX
- Modelo base: https://huggingface.co/convaiinnovations/laya-typed-decisions
- ONNX Runtime Web (WebGPU/WASM): no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
