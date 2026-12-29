# ryugyosoft/Inkling-2-Mini-onw

## Resumen

Inkling 2 Mini onw es una conversión del modelo Inkling 2 Mini de Thinking Machines, redistribuida por el usuario ryugyosoft para ejecutarse en el motor onw sobre las NPU integradas de Intel. El modelo original es un MoE (mixture of experts) de 26.000 millones de parámetros totales con 128 expertos, de los que se activan 8 por token, y una estructura de bucle en la que 12 capas intermedias se repiten tres veces, de modo que cada token atraviesa el equivalente a 48 capas de cálculo.

El paquete está orientado a inferencia local en PC con NPU: los expertos se almacenan en INT4 y se ejecutan en la NPU, mientras que la atención, el enrutado del MoE y el control del bucle permanecen en CPU. Requiere onw 3.7.0 o superior y expone una API compatible con OpenAI. Resulta relevante porque lleva a hardware consumer Intel (Meteor Lake, Arrow Lake, Lunar Lake y posteriores) un MoE de 26B con una ventana de contexto de 65.536 tokens, algo que en CPU pura o en GPU consumer sería difícil de sostener por memoria y ancho de banda.

La ficha cubre el artefacto publicado en Hugging Face (14,5 GB de repositorio), su procedencia desde el GGUF UD-Q4_K_M de Unsloth, el esquema de cuantización usado y las cifras de rendimiento declaradas por el autor en una plataforma concreta (Core Ultra 9 285HX con NPU 3720). Buena parte de las especificaciones del modelo base no aparecen en la información disponible y se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con estructura de bucle (12 capas intermedias repetidas 3 veces; 48 capas de cálculo por token) |
| Parametros totales | 26B |
| Parametros activos | 8 de 128 expertos por token |
| Longitud de contexto | 65.536 tokens (máximo declarado en onw) |
| Tipos de cuantizacion | Expertos en INT4 (escala y mínimo por fila, tras rotación Hadamard de 128 dimensiones); proyecciones de atención en Q8 (GGUF) ejecutadas en CPU; variante alternativa NF4 para Lunar Lake y posteriores |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propio de onw (`experts.bin`, `cpu.bin`, `dflash.bin`, JSON de configuración y `tokenizer.json`); no es safetensors ni GGUF ejecutable directamente |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, es un MoE de 26B parámetros totales con 128 expertos y activación de 8 expertos por token. La particularidad estructural es un bloque central de 12 capas que se ejecuta tres veces por token, lo que da un coste efectivo de 48 capas. La redistribución de ryugyosoft no altera esa estructura: mantiene el enrutado y el control de bucle en CPU y descarga el cálculo pesado de los expertos seleccionados en la NPU, en una sola ejecución por token.

En cuanto a los pesos, el origen es el GGUF UD-Q4_K_M de Unsloth. Los expertos, originalmente en NVFP4 con escalas fp8 cada 16 elementos, se rotan con Hadamard en bloques de 128 dimensiones y se convierten a INT4 con escala y mínimo por fila, que es el formato que la NPU de Intel lee con mayor rendimiento. El autor declara una divergencia KL respecto al GGUF original de 0,020 con un prompt de 600 tokens y de aproximadamente 0,004 en generación. Las proyecciones de atención se mantienen en Q8 en CPU sin cuantización adicional. Se incluye un modelo borrador de decodificación especulativa, incoai/Inkling-2-Mini-DFlash2, convertido a INT4, que predice los 7 tokens siguientes y permite verificar bloques de 4 u 8. Los detalles de datos de entrenamiento, número de tokens, composición del dataset y uso de RLHF o DPO del modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Razonamiento y matemáticas, con modo de pensamiento configurable entre los niveles none y high.
- Generación de código, con rendimiento declarado superior al de la conversación en el dispositivo de referencia.
- Soporte de llamadas a herramientas (tool calling).
- Ejecución con ventana de contexto de hasta 65.536 tokens.
- Inferencia local sobre NPU de Intel con streaming de expertos desde SSD cuando no hay memoria suficiente.
- Decodificación especulativa mediante el modelo borrador DFlash 2 y, como alternativa, verificación por coincidencia de secuencias dentro de la conversación.
- Servidor con API compatible con OpenAI para integrarse desde otras aplicaciones.
- No soporta entrada de imágenes.

## Casos de uso

- Asistente de programación local sin GPU: el modelo genera código y matemáticas a 13-16 tokens por segundo en una NPU 3720, con tool calling para ejecutar o consultar herramientas desde el editor, sin enviar código a la nube.
- Chat conversacional en portátil con 16 GB de RAM: con la ventana configurada entre 8K y 16K tokens, los expertos caben en memoria y el modelo responde a unas 8-10 tokens por segundo, suficiente para un asistente de escritura o correo.
- Atención al cliente en japonés e inglés: la ventana de 65.536 tokens permite mantener conversaciones multi-turno con histórico e instrucciones extensas sin truncar, y la API compatible con OpenAI simplifica la integración con backends existentes.
- Procesamiento de documentos largos en local: resúmenes, extracción de datos y respuesta a preguntas sobre contratos o informes en japonés o inglés, con el texto completo dentro del contexto y sin salida de datos del equipo.
- Automatización de tareas de agente en escritorio: el soporte de tool calling y de razonamiento por pasos permite encadenar consultas a sistemas locales (calendario, ficheros, APIs internas) en un flujo multi-paso.
- Evaluación e investigación de cuantización en NPU: la publicación del esquema INT4 con rotación Hadamard, las métricas KL frente al GGUF original y el formato de ficheros sirven de referencia para reproducir o comparar pipelines de cuantización para NPU.
- Despliegue en entornos con política de datos estrictos: al ejecutarse íntegramente en el PC, cumple requisitos de confidencialidad donde no se permite el uso de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K y similares) en la información disponible. Las únicas métricas aportadas por el autor son de velocidad y de fidelidad de la cuantización, medidas en un Core Ultra 9 285HX (Arrow Lake, NPU 3720, Windows) con onw 3.20.0:

| Metrica | Valor declarado |
|---|---|
| Generación de código y matemáticas | 13-16 tok/s |
| Generación conversacional y redacción | 8 tok/s |
| Velocidad en Lunar Lake de 16 GB | 10 tok/s |
| Carga de prompt de 600 tokens | 15 s |
| Memoria con todos los expertos en RAM | 15 GB |
| Tamaño de descarga | 14.5 GB |
| Divergencia KL frente al GGUF de origen | 0.020 (prompt de 600 tokens), 0.004 (generación) |
| Aceleración con DFlash 2 en código y matemáticas | 1.4-1.9x |

## Requisitos de hardware

- Procesador con NPU Intel: Meteor Lake y Arrow Lake (NPU 3720) o posterior; Lunar Lake y posteriores admiten además la variante NF4.
- RAM: 15 GB con todos los expertos en memoria; por debajo de eso, el sistema descarga expertos desde SSD con impacto en latencia. En equipos de 16 GB se recomienda fijar el contexto entre 8K y 16K.
- Almacenamiento: 14,5 GB para el modelo, más espacio para el borrador DFlash 2 y la caché.
- VRAM: no aplica, el modelo no está pensado para GPU.
- No entra en GPUs consumer (RTX 4090, etc.); está diseñado exclusivamente para NPU de Intel mediante onw.
- Despliegue: aplicación onw 3.7.0 o superior (3.20.0 para decodificación especulativa con DFlash 2), con servidor OpenAI compatible. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Para mayor precisión en Lunar Lake y posteriores existe la variante NF4, de velocidad similar.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-onw | 26B | 8 de 128 expertos | 65.536 | NPU Intel con onw | Apache-2.0 | Hugging Face, 14,5 GB |
| thinkingmachines/Inkling-2-Mini | 26B | 8 de 128 expertos | no disponible en la información | multi-GPU o CUDA/CPU | no disponible en la información | Hugging Face |
| unsloth/Inkling-2-Mini-GGUF | 26B | 8 de 128 expertos | no disponible en la información | CPU/GPU con llama.cpp, vLLM y similares | no disponible en la información | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 | modelo borrador de decodificación especulativa | no disponible | no disponible | NPU Intel (en esta integración) | Apache-2.0 | Hugging Face |

No se dispone de otros modelos comparables de 26B MoE con NPU Intel en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento es muy específico del dispositivo: las cifras de 13-16 tok/s se refieren a un Core Ultra 9 285HX y no son extrapolables a otros procesadores.
- Con menos de 15 GB de RAM, el streaming desde SSD reduce la velocidad; el propio autor recomienda limitar el contexto en equipos de 16 GB.
- El modelo está pensado exclusivamente para onw e Intel NPU; no es compatible con vLLM, llama.cpp, Ollama ni TGI tal cual se distribuye.
- No tiene capacidades de visión.
- Sólo se declaran japonés e inglés; el comportamiento en castellano no está documentado.
- La cuantización INT4 introduce divergencia respecto al original (KL de 0,020 con prompt de 600 tokens); la variante NF4 es más fiel si el hardware lo permite.
- El modo de pensamiento y el tool calling provienen del modelo base; los benchmarks de calidad en esos modos no están publicados.
- Licencia Apache-2.0, igual que el modelo original; las modificaciones se documentan en `NOTICE`. Cualquier redistribución debe conservar los avisos.
- Riesgo de alucinación inherente a un MoE de este tamaño, sin evaluaciones públicas que lo acoten.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la base de usuarios y el mantenimiento del artefacto son limitados.

## Enlaces

- https://huggingface.co/ryugyosoft/Inkling-2-Mini-onw
- https://huggingface.co/thinkingmachines/Inkling-2-Mini
- https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- https://huggingface.co/ryugyosoft/onw
- https://huggingface.co/ryugyosoft/Inkling-2-Mini-nf4-onw
- https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
