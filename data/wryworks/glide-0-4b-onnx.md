# wryworks/GLiDE-0.4B-ONNX

## Resumen

GLiDE-0.4B-ONNX es la conversión a ONNX y cuantización a 4 bits del modelo GLiDE-0.4B de Fastino, realizada por WryWorks Labs (no es un lanzamiento oficial de Fastino). Es un modelo de decisión de tipo "system-one" orientado a clasificación de texto: recibe una pregunta de opción múltiple junto con sus opciones y devuelve, en una sola pasada, una distribución de probabilidad sobre cada opción.

El modelo deriva de una arquitectura ModernBERT de aproximadamente 0,4 mil millones de parámetros (base Ettin-encoder-400m) y se distribuye como un único archivo de 292 MB más un tokenizador de 2 MB. Su relevancia radica en que permite ejecutar decisiones de opción múltiple completamente en CPU, sin GPU ni conexión a internet tras la descarga, en plataformas como Android, Windows, Node.js, navegadores (vía WebAssembly), Linux y Raspberry Pi.

La cuantización combina GPTQ en capas lineales a 4 bits (símetra, bloques de 32) con 8 bits en las capas QKV de atención y precisión completa en el readout final, lo que conserva el 97,1% de coincidencia con la respuesta principal del modelo original en fp32 sobre 969 prompts de prueba.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (ModernBERT, base Ettin-encoder-400m) |
| Parámetros totales | ~0,4B (400 millones, modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits GPTQ (lineales, simétrica, bloques de 32); 8 bits en QKV de atención; readout final en precisión completa; tabla de palabras en 4 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | Fastino Community License (licencia "other", nombre `fastino-community`) |
| Formato de pesos | ONNX (archivo único de 292 MB + tokenizador de 2 MB) |

## Arquitectura y entrenamiento

El modelo original GLiDE-0.4B está construido sobre ModernBERT (derivado de Ettin-encoder-400m, de Johns Hopkins University CLSP bajo licencia MIT) y se presenta como un "decision model" con paradigma "system-one": evalúa todas las opciones de una pregunta en una única pasada hacia adelante y produce una puntuación (score) por opción, a la que se aplica softmax para obtener probabilidades.

Esta versión ONNX no ha sido reentrenada. El proceso de conversión consistió en: (1) cargar los pesos originales en el modelo ModernBERT estándar y verificar las probabilidades frente a la tarjeta de Fastino (diferencia máxima de 0,0044); (2) exportar a ONNX; (3) cuantizar con GPTQ usando 320 prompts de ajuste fuera del conjunto de test, a 4 bits en las capas lineales (bloques de 32, simétrico) y 8 bits en QKV de atención, manteniendo el readout final a precisión completa. Según la simulación del autor sobre los 969 prompts de prueba, la cuantización a 4 bits plana alcanza un 94,7% de coincidencia con fp32, GPTQ a 4 bits un 96,0% y GPTQ a 4 bits con QKV a 8 bits un 97,3%. No hay información sobre datos de entrenamiento (número de tokens, composición, RLHF/DPO) del modelo original.

## Capacidades

- Clasificación de texto de opción múltiple: responde una pregunta seleccionando entre opciones dadas y devuelve una probabilidad por opción (salida de 255 scores; se usan los primeros según el número de opciones).
- Decisión en una sola pasada (paradigma "system-one"): no genera texto libre, sino puntuaciones sobre opciones.
- Ejecución en CPU y dispositivos de borde sin GPU: compatible con ONNX Runtime en Android, Windows, Node.js, navegadores (WebAssembly), Linux, Raspberry Pi, macOS (Apple silicon) e iOS, aunque varios de estos aún no han sido probados por el autor.
- Soporte multilingüe: no, únicamente inglés.
- Tool calling, agentes, razonamiento multi-paso, visión o audio: no contemplados en la documentación.
- Importancia del objetivo en el prompt: según el autor, con un objetivo explícito en el prompt eligió la opción correcta en 57 de 60 intentos; sin objetivo, en 8 de 60 (10 elecciones de juego de cartas, cada una con las opciones en 6 órdenes diferentes).

## Casos de uso

- Clasificación de tareas y prioridades en asistentes offline: el modelo puede decidir entre opciones ("high", "medium", "low") sobre una pregunta en inglés, ejecutándose localmente en el dispositivo sin enviar datos a la nube.
- Toma de decisiones en aplicaciones móviles de juegos o recomendadores locales: como muestra el ejemplo del autor con opciones de un juego de cartas ("Pommel Strike", "Shrug It Off", "Carnage"), permite puntuar acciones candidatas en una sola pasada en un teléfono Android con ~0,68 s por pregunta.
- Selección de reglas de planificación y gestión de tareas en aplicaciones de productividad: preguntas del tipo "qué acción realizar a continuación" entre opciones predefinidas, con soporte en CPU y sin conexión.
- Automatización en dispositivos de borde (Raspberry Pi, mini-PC Linux) para clasificar eventos o menús de configuración: el archivo único de 292 MB y el uso de solo operadores CPU de ONNX Runtime facilitan el despliegue en hardware de bajo consumo.
- Aplicaciones de navegador con `onnxruntime-web`: clasificación de opciones en el cliente vía WebAssembly, aunque con un coste de varios segundos por pregunta según el autor.
- Evaluación de alternativas con puntuación probabilística: al devolver una probabilidad por opción, permite detectar empates técnicos (cuando la ventaja sobre la segunda opción es pequeña) y derivar decisiones más conservadoras.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Coincidencia de la respuesta principal con el original (fp32) | 97,1% de 969 prompts en PC; 98,8% de 160 en teléfono |
| Precisión frente a respuestas de referencia (969 prompts en inglés) | 78,8% esta versión; 78,3% el original |
| Velocidad en teléfono de 2019 | 0,68 s por pregunta (mediana: 185 tokens) |
| Tiempo de carga y memoria en ese teléfono | 1,2 s; 528 MB en ejecución; 771 MB pico |
| Tamaño | 292 MB + tokenizador de 2 MB |

Teléfono de referencia: Samsung Galaxy S10 5G (Snapdragon 855, Android 12), ONNX Runtime 1.32.0, 4 hilos. Los 969 prompts de prueba fueron redactados por una IA (listas de tareas, reglas de planificación, menús y elecciones cotidianas, en inglés). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; en CPU la memoria medida en ejecución es de 528 MB, con pico de 771 MB en el teléfono probado.
- GPU recomendadas: no aplica; el modelo está optimizado para CPU con ONNX Runtime.
- Dispositivos probados: Android de 64 bits (`onnxruntime-android`) y Windows con Python (`onnxruntime`), además de Node.js en Windows (`onnxruntime-node`). Navegadores vía `onnxruntime-web` (WebAssembly, varios segundos por pregunta).
- Plataformas no probadas todavía: Linux y Raspberry Pi 5 de 64 bits, macOS Apple silicon e iOS, aunque el uso solo de operadores CPU listados por ONNX Runtime sugiere compatibilidad.
- Despliegue: ONNX Runtime en sus distintos paquetes (Python, Android, Node.js, Web, C/ObjC); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,68 s por pregunta en un Snapdragon 855 con 4 hilos; no hay datos de throughput para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLiDE-0.4B-ONNX (esta versión) | ~0,4B | No disponible | Fastino Community | ONNX en HF, CPU/edge | 4-bit GPTQ, 97,1% coincidencia con fp32 |
| GLiDE-0.4B (original, fp32) | ~0,4B | No disponible | Fastino Community | Fastino/HF | Modelo de referencia; precisiones 78,3% vs 78,8% en el mismo test |
| Ettin-encoder-400m | ~0,4B | No disponible | MIT | HF | Arquitectura base del encoder; no es un modelo de decisión |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no admite otros idiomas.
- Riesgo de alucinación y errores: la precisión del 78,8% frente a las respuestas de referencia indica errores frecuentes; además, las respuestas de referencia fueron generadas por una IA, no validadas por humanos.
- Sensibilidad al prompt: el ajuste del prompt wrapper de `decide.py` debe usarse exactamente como está escrito; no se debe añadir padding.
- Necesidad de objetivo explícito: sin un objetivo en el prompt, la tasa de acierto cayó a 8 de 60 en las pruebas del autor.
- Empates: cuando la diferencia entre la primera y la segunda opción es pequeña, el autor recomienda tratar la respuesta como dudosa.
- No apto para decisiones médicas, legales, financieras o de seguridad, según indica el propio autor.
- Licencia: Fastino Community License; las organizaciones con ingresos anuales superiores a 10 millones de dólares necesitan un acuerdo propio con Fastino para uso comercial en producción, y los productos comerciales deben mostrar "Built with Fastino GLiDE".
- Telemetría: el paquete Android de ONNX Runtime informa a Microsoft por defecto; se puede desactivar con `ORT_DISABLE_TELEMETRY=1` y eliminando el proveedor `ai.onnxruntime.TelemetryInitializer` del manifiesto.
- Plataformas sin probar: Linux, Raspberry Pi, macOS Apple silicon e iOS no han sido verificadas por el autor.
- Limitaciones de renderizado: no se especifican restricciones sobre el número de opciones ni sobre la longitud máxima de entrada más allá de la ausencia de padding.

## Enlaces

- Hugging Face: https://huggingface.co/wryworks/GLiDE-0.4B-ONNX
- Modelo base: https://huggingface.co/fastino/GLiDE-0.4B
- Artículo original (arXiv): https://arxiv.org/abs/2611.26509
- Ejemplo de uso (`decide.py`): https://huggingface.co/wryworks/GLiDE-0.4B-ONNX/blob/main/decide.py
- Licencia: https://huggingface.co/wryworks/GLiDE-0.4B-ONNX/blob/main/LICENSE
- Licencia del encoder base (Ettin-encoder-400m, MIT): https://huggingface.co/wryworks/GLiDE-0.4B-ONNX/blob/main/licenses/Ettin-encoder-400m-LICENSE
- Operadores CPU de ONNX Runtime: https://github.com/microsoft/onnxruntime/blob/main/docs/OperatorKernels.md
