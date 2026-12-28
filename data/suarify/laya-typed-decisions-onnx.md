# Suarify/laya-typed-decisions-onnx

## Resumen

Laya typed-decisions ONNX es una exportación a formato ONNX del modelo `convaiinnovations/laya-typed-decisions`, un modelo de decisión tipada orientado a seleccionar una opción entre un conjunto de alternativas a partir de una pregunta y un estado de conversación. Lo publica el usuario Suarify como conversión optimizada para ejecución en navegador mediante ONNX Runtime, con variantes para CPU/WASM (cuantización INT8 por bloques) y para WebGPU (grafos transformados para dividir tensores gather grandes).

El modelo tiene un grafo de batch fijo igual a 1, longitud de secuencia dinámica y número de opciones dinámico, por lo que cada pregunta debe ejecutarse como una llamada de inferencia independiente. El repositorio ocupa 3,9 GB e incluye los pesos ONNX estándar, variantes para navegador, ficheros de manifiesto con revisiones y checksums, y scripts de validación de fidelidad de la conversión.

Su relevancia radica en que permite desplegar un modelo de decisión sobre opciones directamente en el navegador sin servidor, algo útil para agentes conversacionales y sistemas de enrutamiento lógico en cliente. No obstante, la card advierte explícitamente de que la ejecución en WebGPU y en WASM de navegador no ha sido validada, y que las cifras publicadas miden fidelidad de conversión frente al framework original, no precisión de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red transformer con cabecera de decisión (encoder + decision head); grafo ONNX con batch fijo 1, longitud de secuencia dinámica y número de opciones dinámico |
| Parametros totales | No disponible (el repo pesa 3,9 GB; la variante INT8 con pesos externos ocupa 561,28 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 estándar; FP32 transformado para WebGPU; INT8 simétrico weight-only con bloques de 64 en las MatMul del encoder (activaciones FP32), almacenamiento FP16 para pesos de embedding/head exactamente representables con cómputo FP32; FP16 de cómputo no disponible |
| Idiomas soportados | No disponibles (los casos de validación incluyen texto multilingüe, pero la card no lista idiomas soportados) |
| Licencia | Apache 2.0 (sin garantía, provisión AS IS) |
| Formato de pesos | ONNX (con datos externos en algunas variantes); librería `onnxruntime` |

## Arquitectura y entrenamiento

El modelo subyacente es `convaiinnovations/laya-typed-decisions`, un modelo de decisión tipada que, dada una pregunta y un estado, puntúa un conjunto variable de opciones y devuelve una distribución sobre ellas. El grafo exportado usa batch fijo de 1 y permite variar tanto la longitud de la secuencia como el número de opciones en cada llamada; la card especifica que varias preguntas deben procesarse como llamadas separadas.

La variante cuantizada para CPU/WASM aplica cuantización simétrica INT8 solo a los pesos de las MatMul del encoder, con tamaño de bloque 64: 96 MatMul cuantizadas y 2 capas del encoder en los extremos retenidas a mayor precisión. Las activaciones y el cálculo de la cabecera de decisión permanecen en FP32. Las conversiones FP16 de cómputo puro no están disponibles porque produjeron un grafo inválido. La receta de cuantización está influida por el proyecto `laya-web` y los detalles exactos de capas retenidas se documentan en `quantization.json`.

En cuanto a entrenamiento, no se dispone de información en la card sobre número de tokens, composición del dataset, fases de RLHF/DPO ni calibración de temperatura más allá de la mención de que la probabilidad se reporta tras la calibración de temperatura del checkpoint original.

## Capacidades

- Selección de una opción entre un conjunto variable de alternativas (decisión tipada) a partir de una pregunta y un estado de conversación.
- Manejo de cardinalidades variables de opciones dentro de un mismo grafo, con batch fijo de 1.
- Soporte de estado vacío y truncación de entrada, según los casos de validación.
- Procesamiento de texto multilingüe (los fixtures de validación incluyen casos multilingües, aunque no se detalla la lista de idiomas).
- Ejecución en navegador mediante ONNX Runtime, orientada a WASM/CPU y, experimentalmente, a WebGPU.
- Salida con probabilidades calibradas por temperatura y argmax sobre opciones.
- Modo thinking: no disponible.
- Vision, audio, tool calling y planificación multi-paso: no disponibles.

## Casos de uso

- Enrutamiento de conversaciones en clientes web: el modelo permite elegir entre intenciones prefijadas (por ejemplo, cambiar de tema, pedir aclaración, cerrar conversación) directamente en el navegador, aprovechando la ejecución WASM sin llamadas a servidor.
- Agentes conversacionales desplegados en front-end: se puede integrar la selección de la siguiente acción del diálogo o de la siguiente pregunta de desambiguación sin exponer el estado del usuario a un backend externo.
- Formularios y asistentes guiados: selección de la pregunta siguiente entre un conjunto predefinido, variando el número de opciones dinámicamente en cada paso del flujo.
- Sistemas de clasificación ligera con etiquetas dinámicas: útil cuando el conjunto de etiquetas cambia por petición (por ejemplo, categorías por dominio) y no conviene reentrenar una cabecera fija.
- Aplicaciones de privacidad en cliente: la inferencia local en navegador evita enviar transcripciones o mensajes al servidor para tareas de selección de opción.
- Prototipado rápido de flujos de decisión: el formato ONNX con `manifest.json` y scripts de paridad (`evaluate.py`) facilita comparar salidas con el modelo original antes de embarcar el cambio en producción.
- Validación en pipelines de CI: el script `evaluate.py` sale con código distinto de cero si falla una puerta de paridad, lo que permite comprobar que una nueva exportación mantiene el comportamiento respecto al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible. La card contiene únicamente métricas de fidelidad de conversión frente al framework original sobre 34 casos sintéticos, sin etiquetas de verdad:

| Pesos | Backend probado | Casos de referencia | Resultado |
|---|---|---:|---|
| FP32 estándar | ONNX Runtime CPU | 34 | Paridad de logits (atol/rtol 0,001); 100,0 % de acuerdo de argmax; deriva máxima de probabilidad 7,79176e-06 |
| FP32 transformado WebGPU | Solo ONNX Runtime CPU | 3 | Paridad de logits (atol/rtol 0,001); navegador no probado |
| INT8 weight-only mixto / almacenamiento FP16, cómputo FP32 | ONNX Runtime CPU | 34 | 100,0 % de acuerdo de argmax; deriva máxima de probabilidad 0,016499; KL media 5,62498e-05 |

Advertencias sobre estas cifras: el acuerdo de argmax mide reproducción del framework original, no acierto frente a etiquetas humanas; los casos son sintéticos y no tienen verdad de referencia; la selección de la variante de precisión se hizo sobre ese mismo conjunto, por lo que no constituyen precisión ni calibración en datos retenidos. La ejecución en navegador (WASM y WebGPU) no ha sido validada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de tamaño, el repositorio completo ocupa 3,9 GB; la variante INT8 con datos externos suma 561,28 MB (grafo más pesos).
- Backend de referencia validado: ONNX Runtime 1.30.0 sobre CPU. La variante INT8 está pensada para CPU/WASM y no debe usarse en WebGPU.
- WebGPU: los grafos transformados están bajo `onnxruntime/webgpu/` con tensores gather grandes divididos, pero la ejecución en navegador no ha sido validada.
- GPU recomendadas: no disponibles; no se ofrecen datos de VRAM ni de rendimiento en A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no confirmado; la card no reporta mediciones en GPU de consumo.
- Opciones de despliegue: ONNX Runtime (CPU y, experimentalmente, navegador vía WASM/WebGPU). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos de reproducción: Python 3.12, `numpy==2.5.3` y `onnxruntime==1.30.0`, y cargar el fichero de datos externo junto al grafo.

## Comparativa con modelos similares

No hay modelos comparables identificados en la información disponible. La comparativa mostrada abajo contrasta únicamente variantes del propio modelo.

| Variante | Tamaño | Backend | Estado de validación | Licencia |
|---|---|---|---|---|
| FP32 estándar (`onnx/`) | No disponible (repo total 3,9 GB) | ONNX Runtime CPU | Paridad de logits y 100 % argmax en 34 casos | Apache 2.0 |
| FP32 transformado WebGPU | No disponible | ONNX Runtime CPU | Solo 3 casos; navegador no validado | Apache 2.0 |
| INT8 block-64, almacenamiento FP16, cómputo FP32 | 561,28 MB (grafo + pesos externos) | ONNX Runtime CPU | 100 % argmax; deriva de probabilidad 0,016499 en 34 casos | Apache 2.0 |
| FP16 de cómputo puro | No disponible | — | No disponible (grafo inválido) | Apache 2.0 |

## Limitaciones y advertencias

- La ejecución en navegador no está validada: ni WASM ni WebGPU han sido probados en navegador; los grafos WebGPU solo pasaron paridad en CPU (y con 3 casos).
- Batch fijo a 1: no admite procesamiento por lotes; varias preguntas requieren llamadas separadas, lo que limita el throughput en servidor.
- No existe variante FP16 de cómputo puro: el intento produjo un grafo inválido.
- Las métricas publicadas son fidelidad de conversión, no precisión en tarea: no hay etiquetas de verdad ni evaluación en datos retenidos.
- La selección de la variante de precisión se hizo sobre el mismo conjunto de validación, por lo que puede haber sobreajuste en la elección.
- No se detallan idiomas soportados ni sesgos conocidos.
- No hay resultados de benchmarks de tarea ni mediciones de latencia o throughput.
- Licencia Apache 2.0 con descargo explícito: el modelo y sus salidas se ofrecen AS IS, sin garantía alguna, y Suarify no ofrece cobertura de responsabilidad por ningún uso.
- La variante INT8 está dirigida a CPU/WASM y explícitamente no debe usarse en WebGPU; requiere ONNX Runtime 1.30.0 y carga del fichero de datos externo junto al grafo.
- El modelo base (`convaiinnovations/laya-typed-decisions`) no tiene información de entrenamiento, datos, idiomas ni licencia distinta de la indicada en la conversión; conviene revisar su card original antes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/laya-typed-decisions-onnx
- Modelo base: https://huggingface.co/convaiinnovations/laya-typed-decisions
- Repositorio laya-web (receta de cuantización): https://github.com/nvkudva/laya-web
- Repositorio laya-webgpu: https://github.com/ti3x/laya-webgpu
- Script de evaluación: `onnxruntime/wasm/int8-block-64/evaluate.py` (en el repositorio del modelo)
- Referencias de validación: `onnxruntime/wasm/int8-block-64/reference.json`, `validation.json`, `quantization.json`, `attempts.json` (en el repositorio del modelo)
- Manifiesto: `manifest.json` (en el repositorio del modelo)
