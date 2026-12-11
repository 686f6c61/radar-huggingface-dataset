# TheCleaners/texteller-int8-onnx

## Resumen

TexTeller int8 ONNX es una conversión cuantizada del modelo TexTeller 3 (OleehyO/TexTeller), un sistema de image-to-text especializado en reconocimiento de fórmulas matemáticas manuscritas y su transcripción a LaTeX. Lo publica TheCleaners como componente del motor de InkTeX, un método de entrada que convierte escritura matemática a mano en código LaTeX. El modelo resuelve el problema de digitalizar ecuaciones manuscritas manteniendo la estructura semántica de la fórmula, algo crítico para investigadores y docentes que trabajan con notación matemática.

La relevancia de esta variante concreta reside en la optimización para despliegue local: los pesos de las capas MatMul y Gemm se han cuantizado a int8 mediante cuantización dinámica de ONNX Runtime, mientras que el encoder se ofrece también en fp16 para ejecución en GPU. Esto reduce el coste computacional hasta un 45 % en CPU (250 ms frente a 450 ms por fórmula corta) y permite latencias de unos 125 ms combinando encoder fp16 en GPU con decoder int8 en CPU.

El repositorio ocupa 0,5 GB y se distribuye bajo licencia Apache-2.0, heredada del modelo original. No se especifican parámetros totales ni longitud de contexto en la información disponible, ya que la model card se centra en los detalles de conversión y rendimiento más que en la arquitectura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (image-to-text); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantización dinámica ONNX Runtime en MatMul/Gemm), fp16 (encoder) |
| Idiomas soportados | no disponible (orientado a notación matemática/LaTeX) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (con datos externos `*.onnx.data`), tokenizer.json |
| Modelo base | OleehyO/TexTeller (revision 7b96df06b9d81cdb129c3bef68b7250bc3e2b0ea) |
| Tamano del repo | 0,5 GB |
| Libreria | ONNX |

## Arquitectura y entrenamiento

La información disponible describe únicamente el proceso de conversión, no los detalles de entrenamiento del modelo original TexTeller 3. Se trata de un modelo image-to-text con pipeline de reconocimiento de imágenes, presumiblemente un transformer encoder-decoder que procesa una imagen de una fórmula manuscrita y genera la secuencia LaTeX correspondiente. El autor de la conversión no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica de esta variante es la cuantización: se aplica cuantización dinámica de ONNX Runtime a los pesos de los nodos MatMul y Gemm (las activaciones permanecen en float), almacenando los pesos como datos externos junto a cada grafo. Adicionalmente, se ofrece un encoder en fp16 con entradas y salidas float32 para ejecución en GPU. El script de conversión es `tools/quantize-model.py` de InkTeX, y el tokenizer se mantiene sin cambios respecto al original.

## Capacidades

- Reconocimiento de fórmulas matemáticas manuscritas y conversión a LaTeX.
- Procesamiento de imágenes como entrada (pipeline image-to-text).
- Generación de notación LaTeX estructurada a partir de trazos manuscritos.
- Ejecución en CPU (encoder y decoder int8) o en GPU (encoder fp16) con decoder en CPU.
- Integración como componente de un método de entrada (InkTeX).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Digitalización de apuntes matemáticos: el modelo convierte fórmulas escritas a mano en LaTeX editable, permitiendo a estudiantes y docentes trasladar cuadernos a documentos digitales sin retipear.
- Método de entrada para investigadores: integrado en InkTeX, permite escribir ecuaciones a mano y obtener LaTeX directamente en el editor, agilizando la redacción de papers con notación compleja.
- Generación de material docente: conversión de ejercicios manuscritos a LaTeX para su inclusión en guiones de prácticas, exámenes o libros con tipografía consistente.
- Accesibilidad: usuarios con dificultades para el manejo de teclado o con preferencia por la escritura manual pueden introducir matemáticas sin necesidad de dominar la sintaxis LaTeX.
- Despliegue en hardware modesto: la variante int8 en CPU (250 ms por fórmula) permite ejecutar el modelo en portátiles sin GPU dedicada, adecuado para aplicaciones de escritorio.
- Procesamiento por lotes de documentos escaneados: extracción de fórmulas de PDFs o imágenes de exámenes para construir bases de datos de problemas matemáticos en LaTeX.
- Aplicaciones interactivas de baja latencia: con encoder fp16 en GPU y decoder int8 en CPU (125 ms), es viable en interfaces de escritura en tiempo real donde el usuario espera respuesta inmediata.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta medidas de latencia:

| Escenario | Tiempo por formula corta |
|---|---|
| 8 hilos de CPU, encoder + decoder int8 | ~250 ms |
| 8 hilos de CPU, modelo original fp32 | ~450 ms |
| Encoder fp16 en GPU (WebGPU) + decoder int8 en CPU | ~125 ms |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el encoder fp16 requiere memoria GPU reducida, pero no se documenta la cifra exacta.
- CPU: funciona íntegramente en CPU con 8 hilos (encoder y decoder int8), con latencia de ~250 ms por fórmula.
- GPU: el encoder fp16 está pensado para GPU de gama media mediante el proveedor WebGPU de ONNX Runtime; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repo (0,5 GB) y el uso de fp16 en el encoder, aunque no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime (CPU y WebGPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~250 ms (CPU int8) y ~125 ms (encoder GPU fp16 + decoder CPU int8) por fórmula corta.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TexTeller int8 ONNX (este) | no disponible | no disponible | Apache-2.0 | ONNX int8/fp16 | Optimizado para CPU/GPU ligera, ~125-250 ms por fórmula |
| OleehyO/TexTeller (original) | no disponible | no disponible | Apache-2.0 | safetensors (presumible) | Modelo fp32 de referencia, ~450 ms en CPU |
| Otros modelos de reconocimiento de fórmulas | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni de la conversión.
- Riesgo de alucinación: no evaluado en la información disponible; la generación de LaTeX puede producir símbolos incorrectos en fórmulas ambiguas o mal escritas.
- La cuantización int8 puede degradar ligeramente la precisión respecto al modelo fp32 original; no se reportan métricas de exactitud comparativas.
- No se especifican los idiomas soportados; el modelo está orientado a notación matemática, no a texto natural multilingüe.
- No se documentan limitaciones de longitud de contexto ni de tamaño de imagen de entrada.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el LICENSE incluido y las condiciones del modelo base.
- Dependencia de ONNX Runtime y del proveedor WebGPU para el encoder fp16; la compatibilidad puede variar según plataforma.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheCleaners/texteller-int8-onnx
- Modelo base: https://huggingface.co/OleehyO/TexTeller
- Repositorio InkTeX: https://github.com/TheCleaners/inktex
