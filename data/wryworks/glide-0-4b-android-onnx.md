# wryworks/GLiDE-0.4B-Android-ONNX

## Resumen

GLiDE-0.4B-Android-ONNX es una conversion a ONNX cuantizada a 4 bits del modelo fastino/GLiDE-0.4B, realizada por WryWorks Labs. No se trata de un lanzamiento oficial de Fastino. El modelo original es un decision model de tipo "system-one": no genera texto libre, sino que responde a una pregunta de opcion multiple en una sola pasada y devuelve una probabilidad para cada opcion. La arquitectura subyacente es ModernBERT (encoder de 400 millones de parametros, segun la model card del modelo base), orientado a clasificacion de texto.

La relevancia de esta version radica en su despliegue en dispositivo: pesa 292 MB (mas 2 MB de tokenizador), usa solo operadores de la version CPU de ONNX Runtime y ha sido probada en Android y Windows, con resultados reportados de 0,68 s por pregunta en un Samsung Galaxy S10 5G (Snapdragon 855, 4 hilos) y 528 MB de memoria en ejecucion. Esta pensada para telefonos, Raspberry Pi, navegadores y equipos de escritorio con CPU, sin GPU.

El idioma soportado es unicamente ingles. La licencia es la Fastino Community License, con restricciones para uso comercial en produccion por parte de organizaciones con ingresos anuales superiores a 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), segun la model card del modelo base; la model card de esta conversion indica que los pesos originales se cargaron en el modelo estandar ModernBERT |
| Parametros totales | 0.4B (aproximadamente 400 millones, segun el nombre y la referencia a Ettin-encoder-400m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la mediana de pregunta en las pruebas fue de 185 tokens |
| Tipos de cuantizacion | 4-bit GPTQ simetrico en bloques de 32; capas QKV de atencion en 8 bits; embeddings de tokens en 4 bits; readout final en precision completa |
| Idiomas soportados | Ingles (en) |
| Licencia | Fastino Community License (license: other) |
| Formato de pesos | ONNX (int4, 292 MB) |

## Arquitectura y entrenamiento

El modelo base GLiDE-0.4B esta construido sobre ModernBERT, un encoder transformer derivado de Ettin-encoder-400m (Johns Hopkins University CLSP, licencia MIT). No es un modelo generativo: funciona como un clasificador de opciones multiples que, dado un prompt con una pregunta y un conjunto de opciones, produce logits que, tras softmax, se interpretan como una probabilidad por opcion. El modelo original se entreno como "decision model" de tipo system-one, es decir, una unica pasada sin razonamiento iterativo. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

Esta version concreta no ha sido reentrenada: WryWorks Labs cargo los pesos originales en ModernBERT (con una diferencia maxima de 0,0044 frente a las probabilidades publicadas por Fastino), los exporto a ONNX y los cuantizo con GPTQ usando 320 prompts de calibracion ajenos al conjunto de test. La asignacion de 8 bits a las capas QKV y 4 bits al resto de capas lineales responde a que es el layout para el que ONNX Runtime tiene kernels mas rapidos en chips Arm. Segun la model card, GPTQ y los QKV de 8 bits cierran parte de la brecha frente al modelo original: en simulacion sobre 969 prompts, la coincidencia de respuesta principal con fp32 pasa de 94,7% (4 bits plano) a 96,0% (GPTQ 4 bits) y 97,3% (GPTQ 4 bits con QKV 8 bits).

## Capacidades

- Clasificacion de texto en formato de opcion multiple: devuelve un logit y una probabilidad por opcion (hasta 255 logits de salida; solo se usan los primeros, uno por opcion).
- Decision en una sola pasada (system-one), sin generacion de texto ni cadena de razonamiento.
- Inferencia en CPU via ONNX Runtime, con paquetes para Android, Windows, Node.js, navegadores (WebAssembly), Linux, Raspberry Pi, macOS y iOS.
- Entrada de un prompt cada vez, sin padding, usando exactamente la plantilla de prompt incluida en `decide.py`.
- No dispone de tool calling, function calling, capacidades de agente ni vision.
- Soporte multilingue limitado al ingles.
- Capacidades especiales: ninguna fuera de la clasificacion de opciones; no tiene modo thinking ni etiquetas think.

## Casos de uso

- Toma de decisiones en dispositivo en aplicaciones Android: integrar el modelo con `onnxruntime-android` para elegir entre opciones (por ejemplo, prioridades en una lista de tareas) sin conexion y sin enviar datos a la nube; el modelo tarda aproximadamente 0,68 s por pregunta en un telefono de 2019.
- Clasificacion ligera de intenciones en asistentes locales: usar el modelo como selector entre un conjunto cerrado de intenciones (por ejemplo, "high", "medium", "low") devolviendo probabilidades calibradas que permiten tratar casos dudosos con umbral.
- Sistemas de recomendacion de opciones en editores de menu o planificadores: escoger la accion mas probable entre alternativas dadas en prompt, con la advertencia de que la model card indica que la presencia de un objetivo explicito en el prompt es determinante (57/60 aciertos con objetivo frente a 8/60 sin el).
- Juguetes de decision en videojuegos: la model card muestra el ejemplo de elegir entre cartas ("Pommel Strike", "Shrug It Off", "Carnage") con probabilidades, lo que sirve como bot de decisiones sencillo en local.
- Procesamiento por lotes en escritorio con Python: ejecutar el modelo con `onnxruntime` en Windows, Linux o macOS para clasificar respuestas de encuestas o encuestas de opcion multiple sin GPU.
- Despliegue web en navegador con `onnxruntime-web`: clasificacion del lado del cliente sin backend; la model card advierte que en WebAssembly tarda varios segundos por pregunta.
- Prototipos en Raspberry Pi 5: el autor la considera apta por el tipo de nucleos Arm Cortex-A76 del dispositivo, aunque no esta probada oficialmente.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Coincidencia con la respuesta principal original (fp32) | 97,1% de 969 prompts | PC |
| Coincidencia con la respuesta principal original (fp32) | 98,8% de 160 prompts | Samsung Galaxy S10 5G |
| Precision del modelo original | 78,3% | 969 prompts en ingles elaborados con herramientas de IA |
| Precision de esta version | 78,8% | mismos 969 prompts |
| Aciertos con objetivo en el prompt | 57 de 60 | 10 elecciones de juegos de cartas, 6 ordenes de opciones |
| Aciertos sin objetivo en el prompt | 8 de 60 | mismas 10 elecciones, 6 ordenes de opciones |
| Latencia | 0,68 s por pregunta (mediana de 185 tokens) | Galaxy S10 5G, ONNX Runtime 1.32.0, 4 hilos |
| Tiempo de carga y memoria | 1,2 s de carga; 528 MB en ejecucion; 771 MB pico | Galaxy S10 5G |
| Fidelidad de cuantizacion (simulacion) | 94,7% / 96,0% / 97,3% | 4 bits plano / GPTQ 4 bits / GPTQ 4 bits con QKV 8 bits |

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU.
- Memoria de sistema: aproximadamente 528 MB en ejecucion y 771 MB de pico en telefono Android, segun la model card.
- CPUs probadas: Samsung Galaxy S10 5G con Snapdragon 855 (Android 12) y equipos Windows con Python.
- CPUs no probadas pero respaldadas por operadores: Raspberry Pi 5 (64 bits, Cortex-A76), Linux 64 bits, macOS Apple silicon, iOS.
- Tamaño en disco: 292 MB de modelo ONNX mas 2 MB de tokenizador.
- No requiere GPU dedicada; no se ha probado con A100, H100 ni RTX 4090 porque el modelo esta orientado exclusivamente a CPU.
- Opciones de despliegue: `onnxruntime-android`, `onnxruntime` (Python), `onnxruntime-node`, `onnxruntime-web`, `onnxruntime-c` y `onnxruntime-objc`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible; solo se reporta la latencia mediana de 0,68 s por pregunta en el telefono indicado. El autor advierte que en `onnxruntime-web` (WebAssembly) tarda varios segundos por pregunta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GLiDE-0.4B-Android-ONNX (esta version) | 0.4B, cuantizado a 4 bits | No disponible | Fastino Community | ONNX int4, 292 MB, CPU/edge |
| fastino/GLiDE-0.4B (original) | 0.4B | No disponible | Fastino Community | fp32, mismo modelo sin cuantizar; precision 78,3% frente a 78,8% en el benchmark del autor |
| Ettin-encoder-400m | 400M | No disponible | MIT | Modelo base sobre el que se construye GLiDE; no es un decision model |
| Alternativa de clasificacion de opciones multiples de tamaño similar | No disponible | No disponible | No disponible | No se han identificado comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo funciona en ingles; no hay soporte multilingue.
- No es un modelo generativo: responde exclusivamente a decisiones entre opciones y devuelve hasta 255 logits; no se puede usar como chatbot ni para resumen o traduccion.
- Es sensible a la plantilla de prompt: la model card indica que debe usarse exactamente la plantilla de `decide.py`, y que el objetivo en el prompt es determinante (57/60 frente a 8/60 sin objetivo).
- Riesgo de alucinacion: no aplica en el sentido generativo clasico, pero puede elegir la opcion equivocada en preguntas ambiguas; la model card advierte de que, cuando la diferencia entre la mejor y la segunda opcion es pequena, la respuesta debe tratarse como empate.
- Sesgo y calidad del test: el benchmark de 969 prompts fue redactado por el autor con herramientas de IA, no es un benchmark publico independiente.
- Restricciones de licencia: la Fastino Community License exige un acuerdo propio con Fastino para uso comercial en produccion si la organizacion supera los 10M USD de ingresos anuales, y los productos comerciales deben mostrar "Built with Fastino GLiDE".
- Esta conversion no es oficial de Fastino: es un trabajo de WryWorks Labs y el soporte de plataformas no probadas (Raspberry Pi, macOS, iOS, Linux) es una expectativa basada en los operadores, no una garantia.
- Telemetria: el paquete Android de ONNX Runtime envia telemetria a Microsoft por defecto; debe desactivarse con `ORT_DISABLE_TELEMETRY=1` y eliminando el proveedor `ai.onnxruntime.TelemetryInitializer` del manifiesto.
- No apto para decisiones medicas, legales, financieras ni de seguridad, segun la model card.
- Solo se procesa una pregunta cada vez, sin padding.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wryworks/GLiDE-0.4B-Android-ONNX
- Modelo base: https://huggingface.co/fastino/GLiDE-0.4B
- Ejemplo de inferencia en Python: https://huggingface.co/wryworks/GLiDE-0.4B-Android-ONNX/blob/main/decide.py
- Licencia: https://huggingface.co/wryworks/GLiDE-0.4B-Android-ONNX/blob/main/LICENSE
- Licencia del modelo base Ettin-encoder-400m: https://huggingface.co/wryworks/GLiDE-0.4B-Android-ONNX/blob/main/licenses/Ettin-encoder-400m-LICENSE
- Articulo de GLiDE: https://arxiv.org/abs/2611.26509
- Operadores soportados por ONNX Runtime CPU: https://github.com/microsoft/onnxruntime/blob/main/docs/OperatorKernels.md
