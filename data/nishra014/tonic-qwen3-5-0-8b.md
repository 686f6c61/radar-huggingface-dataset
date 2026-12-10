# Nishra014/tonic-qwen3.5-0.8b

## Resumen

Tonic AI es un ajuste fino mediante LoRA del modelo Qwen3.5-0.8B, desarrollado por el usuario Nishra014, especializado en la generación y modificación de canciones en Tonic, un lenguaje de dominio específico para música con una sintaxis similar a Python. El modelo resuelve un problema muy concreto: traducir instrucciones en lenguaje natural (cambiar instrumentos, melodías, tempo, secciones, mezclas, ragas y taals) a código Tonic ejecutable, y lo hace íntegramente en el navegador gracias a su empaquetado en ONNX de 4 bits para transformers.js.

La relevancia de este modelo radica en su enfoque de despliegue en el cliente: los pesos se distribuyen en dos variantes ONNX (490 MB para WebGPU y 550 MB para WebAssembly), de modo que ni los prompts ni el código generado abandonan la página web. Con tan solo 0,8 mil millones de parámetros, el modelo demuestra que un ajuste fino bien dirigido sobre un dataset sintético verificado puede superar a modelos más grandes en una tarea vertical específica.

El entrenamiento se realizó sobre 3.000 ejemplos generados por código y validados automáticamente por el propio intérprete de Tonic, sin datos raspados de internet ni generados por otras IA. El resultado es un modelo pequeño, con licencia Apache 2.0, orientado exclusivamente a la generación de código Tonic y no a propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), con capas de atención lineal y atención completa; ajuste LoRA |
| Parametros totales | 0,8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX q4f16 (WebGPU) y q4 (WebAssembly); adaptador LoRA en precisión completa para fusión en PyTorch |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_q4f16.onnx, model_q4.onnx) y safetensors para el adaptador LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5 que combina capas de atención completa con capas de atención lineal, lo que reduce el coste computacional en secuencias largas. Sobre esta base se aplicó un ajuste fino con LoRA de rango 16 y alpha 32 sobre todas las proyecciones de atención, atención lineal y MLP. El entrenamiento consistió en una época sobre 2.400 ejemplos (de un total de 3.000 generados), con la función de pérdida calculada únicamente sobre la respuesta, ejecutado en una única GPU RTX 3060 Laptop. La pérdida de validación descendió de 0,080 a 0,0056.

Los datos de entrenamiento fueron generados íntegramente por código mediante el script `tools/ai_train/make_data.py` del repositorio de Tonic. Cada ejemplo consiste en una instrucción en lenguaje natural y una respuesta en código Tonic que fue ejecutada y validada por el propio intérprete de Tonic antes de incorporarse al dataset. Los ejemplos cubren modificaciones sobre una canción de partida (instrumentos, melodías, tempo, grooves, kits de batería, mezcla, secciones, raga y taal, incluyendo dos cambios simultáneos) y la creación de canciones nuevas a partir de descripciones y escenas. No se utilizaron datos raspados ni generados por otros modelos de IA.

Tras el ajuste, el adaptador LoRA se fusionó y se volcó a los grafos ONNX de 4 bits de `onnx-community/Qwen3.5-0.8B-Text-ONNX`, manteniendo el mismo grafo y tamaño que el modelo base cuantizado.

## Capacidades

- Generación de código Tonic a partir de instrucciones en lenguaje natural: creación de canciones nuevas y modificación de canciones existentes.
- Modificación de parámetros musicales: instrumentos, melodías, tempo, grooves, kits de batería, mezcla, secciones, raga y taal.
- Aplicación de dos cambios simultáneos en una misma petición.
- Ejecución en navegador mediante transformers.js con WebGPU o WebAssembly, sin envío de datos a servidores.
- Modo de decodificación greedy (do_sample: false) con hasta 3 reintentos utilizando el mensaje de error de Tonic como realimentación.
- Soporte de etiquetas think desactivado por defecto en la configuración de ejemplo (enable_thinking: false).
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Composición asistida en el navegador: el modelo traduce descripciones textuales de una escena o idea musical a código Tonic ejecutable, permitiendo al usuario escuchar el resultado directamente en la playground sin instalar nada ni enviar datos a un servidor.
- Modificación iterativa de canciones: un usuario puede pedir cambios concretos sobre una canción de partida (por ejemplo, cambiar el instrumento principal o ajustar el tempo) y el modelo genera el código Tonic correspondiente, que se valida automáticamente antes de aplicarse.
- Educación musical y experimentación con raga y taal: el modelo cubre modificaciones de raga y taal en el dataset de entrenamiento, lo que lo hace útil para explorar músicas modales y rítmicas de la tradición india dentro de un entorno de código reproducible.
- Prototipado rápido de arreglos: gracias a la capacidad de aplicar dos cambios simultáneos en una sola petición, sirve para generar variaciones de arreglos (instrumentación más sección, o groove más mezcla) de forma ágil en flujos de producción musical.
- Integración en herramientas educativas de programación musical: al generar código Tonic legible y ejecutable, el modelo puede emplearse en talleres o cursos para mostrar cómo una instrucción en lenguaje natural se transforma en código estructurado y verificable.
- Despliegue en aplicaciones web con privacidad estricta: su empaquetado ONNX de 490 MB para WebGPU permite incorporar generación musical asistida en aplicaciones estáticas o sitios sin backend, cumpliendo requisitos de privacidad al no salir los datos del cliente.
- Generación de canciones nuevas a partir de palabras y escenas: el modelo puede crear una canción completa desde cero a partir de una descripción breve, lo que resulta útil para lluvias de ideas o para generar material de partida que luego se refine manualmente.

## Benchmarks y rendimiento

Los resultados publicados en la model card se basan en 40 peticiones con comprobaciones automáticas: 20 peticiones del conjunto inicial y 20 peticiones "no vistas" redactadas en lenguaje cotidiano antes de generar ningún dato de entrenamiento y excluidas del mismo. Se considera "served" cuando la canción final que recibe el visitante hace lo que se pidió (Tonic conserva la canción de partida cuando una respuesta es rechazada). La decodificación fue greedy, con hasta 3 intentos utilizando el mensaje de error de Tonic.

| Modelo | Descarga | Servidas, primeras 20 | Servidas, no vistas 20 | Respuestas ejecutables |
|---|---|---|---|---|
| Lector por palabras clave (sin IA) | - | 9 | 8 | - |
| Qwen3.5-0.8B | 490 MB | 13 | 12 | 32/40 |
| Qwen2.5-Coder-1.5B-Instruct | 1,3 GB | 15 | 13 | 30/40 |
| **Este modelo** | 490 MB | **17** | **17** | **40/40** |

El autor advierte que cada conjunto tiene solo 20 peticiones, por lo que una diferencia de uno o dos casos es ruido estadístico. El dato más destacable es que este modelo logra 40/40 respuestas ejecutables, frente a 32/40 del modelo base y 30/40 del Coder de 1,5B.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 490 MB para la variante WebGPU (q4f16) y 550 MB para la variante WebAssembly (q4), según los tamaños de archivo indicados en la model card.
- GPU recomendadas: cualquier GPU integrada o dedicada compatible con WebGPU en el navegador; el modelo está diseñado para ejecutarse en el cliente, no en servidores con A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna con soporte WebGPU; también en CPU mediante WebAssembly.
- Opciones de despliegue: transformers.js con `dtype: "q4f16"` y `device: "webgpu"`, o `dtype: "q4"` para WebAssembly; el adaptador LoRA puede fusionarse en PyTorch para otros entornos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Tonic AI (este modelo) | 0,8B | No disponible | Apache 2.0 | ONNX + LoRA | Generación de código Tonic, ejecución en navegador |
| Qwen3.5-0.8B | 0,8B | No disponible | Apache 2.0 | Safetensors, ONNX | Propósito general, modelo base |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | No disponible | Apache 2.0 | Safetensors, GGUF | Generación de código general |

La comparativa se limita a los modelos incluidos en la tabla de resultados de la model card. No se dispone de datos de benchmarks de propósito general (MMLU, HumanEval, GSM8K) para este modelo, por lo que la comparación se centra en la tarea específica de generación de código Tonic. Frente al modelo base, este ajuste mejora las peticiones servidas de 13 a 17 (primeras 20) y de 12 a 17 (no vistas), y eleva las respuestas ejecutables de 32/40 a 40/40. Frente a Qwen2.5-Coder-1.5B-Instruct, que triplica el tamaño de descarga (1,3 GB frente a 490 MB), este modelo obtiene mejores resultados en la tarea vertical.

## Limitaciones y advertencias

- El modelo escribe exclusivamente código Tonic; no es un modelo de propósito general y no debe emplearse para otras tareas de generación de texto o código.
- Se conocen fallos concretos: en dos canciones nuevas omitió un instrumento que ya estaba presente en la canción de partida.
- Rara vez utiliza características que apenas aparecen en los datos de entrenamiento, como rampas de tempo, strumming o swing.
- Es un modelo pequeño (0,8B), por lo que el autor recomienda ejecutar siempre sus respuestas a través de la comprobación de Tonic, tal como hace la playground.
- El idioma soportado es únicamente el inglés, según la model card.
- No se han publicado datos sobre sesgos conocidos ni sobre riesgo de alucinación más allá de los fallos específicos mencionados.
- La licencia Apache 2.0 permite uso comercial, pero al derivar del modelo base Qwen3.5-0.8B conviene verificar las condiciones de dicho modelo base.
- Los resultados de benchmarks se basan en conjuntos de solo 20 peticiones, por lo que las diferencias de uno o dos casos no son estadísticamente significativas.
- No se dispone de información sobre la longitud de contexto soportada, lo que limita la planificación de casos de uso con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nishra014/tonic-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo ONNX de referencia: https://huggingface.co/onnx-community/Qwen3.5-0.8B-Text-ONNX
- Repositorio de Tonic: https://github.com/nishra123/tonic-music
- Playground de Tonic: https://nishra123.github.io/tonic-music/playground/
- Paquete de Python tonicmusic: https://pypi.org/project/tonicmusic/ (referenciado como `pip install tonicmusic`)
