# webbrain-one/d1-browser-decision-fp16

## Resumen

d1-browser-decision-fp16 es un modelo de decisión derivado de LiquidAI/d1-omni-600M (revision 02b55d7), publicado por webbrain-one como parte del agente de navegador de código abierto WebBrain. No es un modelo generativo: recibe un estado en texto o JSON y, opcionalmente, capturas de pantalla, y puntúa opciones con nombre para preguntas de tipo `choice`, `noul` y `score` ordinal. Es decir, su salida no es texto libre sino una puntuación o probabilidad de finalización sobre opciones predefinidas.

La relevancia de esta variante FP16 es puramente de despliegue: reduce el paquete descargable de 1.900.356.386 bytes a 950.872.204 bytes y el mayor búfer individual (la tabla de embeddings) de 256 MiB a 128 MiB, manteniendo activaciones, atención, softmax y acumulación en FP32. El modelo se distribuye como tres grafos ONNX pensados para ejecutarse en el navegador mediante WebGPU, con paridad funcional verificada frente a la versión FP32.

Se trata de un modelo experimental, sin benchmark independiente en sitios reales, con licencia LFM Open License v1.0 y orientado exclusivamente a la toma de decisiones dentro del pipeline del agente WebBrain (por ejemplo, decidir si una tarea de navegación se ha completado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivado de LiquidAI/d1-omni-600M (arquitectura del modelo base; no detallada en la informacion disponible), exportado a tres grafos ONNX con atención completa densa en el codificador |
| Parametros totales | No disponible (el modelo base se denomina 600M, pero no se confirma el recuento exacto en la informacion proporcionada) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Limitado por el tensor de atención: filas de solo texto limitadas a 2.048 tokens en WebGPU, truncando como la fuente en su limite de contexto |
| Tipos de cuantizacion | Pesos FP16 (tensores de al menos 4.096 elementos) con casteo a FP32 en uso; activaciones, atencion, softmax y acumulacion en FP32; existe version FP32 del mismo modelo |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0), con clausulas de umbral de ingresos anuales para uso comercial |
| Formato de pesos | ONNX (grafos con datos externos); tamano del repo 1,0 GB |

## Arquitectura y entrenamiento

El modelo es una derivacion del modelo omni d1-omni-600M de Liquid AI, sin audio, exportado a ONNX. Esta version FP16 no implica reentrenamiento, fusion, seleccion ni reexportacion desde PyTorch: los grafos son los publicados en FP32 con los pesos redondeados una sola vez mediante el script `provenance/convert_fp16.py`. Cada tensor FP32 de al menos 4.096 elementos en los tres grafos ONNX se almacena en FP16 y se castea de nuevo a FP32 donde se utiliza; la tabla de embeddings se recolecta en FP16 y solo las filas recolectadas se castean. El tokenizador, las temperaturas de calibracion, el preprocesado y la semantica de respuesta son identicos a la version FP32.

El codificador mantiene capas de atencion completa densas: cada una materializa un tensor de puntuaciones FP32 de 16 × longitud × longitud por fila. WebBrain acota los lotes por ese tensor (256 MiB y nunca por encima del limite de enlace de almacenamiento del adaptador). ONNX Runtime pliega en constantes el resto de casteos de pesos al crear las sesiones, por lo que la memoria GPU de esos pesos se mantiene cercana a la del paquete FP32. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Puntuacion de opciones con nombre para preguntas de tipo `choice`, `noul` y `score` ordinal.
- Entrada multimodal: estado en texto o JSON y capturas de pantalla opcionales.
- No genera texto ni tokens; su salida son puntuaciones o probabilidades sobre opciones.
- Evaluacion de finalizacion de tareas de navegacion (deteccion de si una tarea se ha completado).
- Ejecucion en el navegador mediante ONNX Runtime y WebGPU, con soporte de CPU/WASM para operadores de control y forma.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling, agentes generativos, vision general, audio o modo thinking: no disponible en la informacion proporcionada (el modelo es un componente de decision, no un generador).

## Casos de uso

- Proveedor de decision en el navegador: la extension WebBrain descarga este paquete para su proveedor de decision en dispositivo; el modelo puntua opciones de accion sobre el estado de la pagina y las capturas, sin enviar datos a un servidor.
- Deteccion de finalizacion de tareas de navegacion: dado un estado y una captura, el modelo responde a preguntas de finalizacion, lo que permite al agente decidir si debe seguir actuando o detenerse.
- Clasificacion de estados de interfaz: con preguntas de tipo `choice` sobre opciones predefinidas, se puede seleccionar la accion o el elemento correcto a partir del DOM serializado y una captura.
- Puntuacion ordinal de calidad o progreso: las preguntas de tipo `score` permiten ordenar estados intermedios y priorizar el siguiente paso del agente.
- Despliegue local con privacidad: al ejecutarse en WebGPU o CPU/WASM dentro del navegador, es adecuado para flujos donde no se pueden enviar capturas de pantalla a servicios externos.
- Prototipado de agentes web de bajo coste: el paquete de 950 MB y la inferencia de 0,75 s de mediana en una RTX 5090 permiten iterar en local sin infraestructura de servidor.
- Integracion en extensiones de navegador: el runtime `runtime/d1-runtime.js` y la ubicacion preferente de salida en GPU entre grafos facilitan encadenar vision y proyector sin copias a CPU.

## Benchmarks y rendimiento

Los datos disponibles son de paridad y calidad sobre el conjunto sintetico balanced-V3 (72 capturas, 144 preguntas), no un benchmark publico independiente.

| Comparacion | Acuerdo de decision | Diferencia maxima de probabilidad | Diferencia maxima de puntuacion esperada |
|---|---:|---:|---:|
| CPU (onnxruntime-node), FP32 vs FP16 | 144/144 | 0,0102 (mediana 5,6e-7; p95 0,0020) | 0,0178 |
| Chrome WebGPU via extension WebBrain, RTX 5090, FP32 vs FP16 | 144/144 | 0,0101 | 0,0176 |

| Paquete | Categorica | Finalizacion detectada | Finalizaciones falsas | MAE de puntuacion |
|---|---:|---:|---:|---:|
| FP32, CPU | 92/126 | 22/24 | 1/48 | 0,5742 |
| FP16, CPU | 92/126 | 22/24 | 1/48 | 0,5728 |
| FP32, Chrome WebGPU (RTX 5090) | 92/126 | 22/24 | 1/48 | 0,5742 |
| FP16, Chrome WebGPU (RTX 5090) | 92/126 | 22/24 | 1/48 | 0,5728 |

En la RTX 5090, la extension descargo y cargo el paquete en 85 s y respondio a una peticion (una captura, dos preguntas) en 0,75 s de mediana y 0,88 s en el percentil 95. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; los pesos ocupan cerca de la mitad en descarga (950 MB frente a 1,9 GB), pero ONNX Runtime pliega los casteos y la memoria GPU de los pesos se mantiene cercana a la del paquete FP32.
- Memoria adicional: el codificador materializa tensores de atencion de 16 × longitud × longitud FP32 por fila; WebBrain acota los lotes a 256 MiB por ese tensor.
- GPU recomendadas: se ha validado en RTX 5090 con Chrome WebGPU; no se documentan otras GPU en la informacion proporcionada.
- GPU de consumo: el modelo esta disenado para ejecutarse en el navegador con WebGPU, por lo que cabe en GPU de consumo compatibles con WebGPU, aunque no se detallan modelos ni requisitos minimos.
- Opciones de despliegue: ONNX Runtime (onnxruntime-node en CPU y WebGPU en el navegador) mediante la extension WebBrain; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,75 s de mediana y 0,88 s en p95 por peticion (una captura, dos preguntas) en RTX 5090; tiempo de descarga y carga de 85 s.
- Limitacion de lote: filas de solo texto limitadas a 2.048 tokens en WebGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| webbrain-one/d1-browser-decision-fp16 | No disponible (base 600M) | 2.048 tokens en filas de solo texto (WebGPU) | ONNX FP16 | LFM Open License v1.0 | Version de este paquete; paridad con FP32 |
| webbrain-one/d1-browser-decision-fp32 | No disponible (base 600M) | Igual que FP16 | ONNX FP32 | LFM Open License v1.0 | Paquete de referencia, 1,9 GB |
| LiquidAI/d1-omni-600M | 600M (segun nombre) | No disponible | No disponible | No disponible | Modelo base omni, incluye audio; este derivado elimina audio |

No se dispone de datos de rendimiento comparables con otros modelos de decision en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: no es un benchmark independiente en sitios reales; la evaluacion se hizo sobre pantallas sinteticas etiquetadas por IA.
- En la suite antigua de pruebas, todas las etapas fallaron los siete ejemplos positivos de finalizacion, segun la model card del FP32.
- No genera texto ni tokens; solo puntua opciones predefinidas, por lo que no sirve como modelo conversacional.
- Calidad limitada en el conjunto balanced-V3: 92/126 aciertos categoricos, 22/24 finalizaciones detectadas, 1/48 finalizaciones falsas y MAE de 0,5728.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero puede producir finalizaciones falsas (1 de 48 en el conjunto de prueba).
- Limitacion de contexto: truncado a 2.048 tokens en filas de solo texto en WebGPU.
- Idiomas soportados: no disponibles; puede limitar su uso fuera del ingles.
- Licencia LFM Open License v1.0, no Apache ni MIT: incluye clausulas de umbral de ingresos anuales; es necesario determinar la elegibilidad y obtener una licencia separada antes de un despliegue comercial. La model card no constituye aprobacion legal ni respaldo de Liquid AI.
- La memoria GPU de los pesos puede mantenerse cercana a la FP32 pese a la reduccion de descarga; no es una afirmacion de GPU pura, ya que operadores de control y forma corren en CPU/WASM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/d1-browser-decision-fp16
- Modelo base FP32: https://huggingface.co/webbrain-one/d1-browser-decision-fp32
- Modelo upstream LiquidAI/d1-omni-600M: https://huggingface.co/LiquidAI/d1-omni-600M/tree/02b55d7076f15129e59ab3f94783f32c4b088674
- Repositorio WebBrain: https://github.com/webbrain-one/webbrain
- Sitio web de WebBrain: https://webbrain.one/
- Script de conversion: provenance/convert_fp16.py (dentro del repositorio del modelo)
- Runtime: runtime/d1-runtime.js (dentro del repositorio del modelo)
- Licencia: LICENSE (dentro del repositorio del modelo)
- Aviso: NOTICE (dentro del repositorio del modelo)
