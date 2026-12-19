# XformAI-india/DeepSeek-R1-Distill-Qwen-1.5B-xrt

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-xrt es una conversión del modelo DeepSeek-R1-Distill-Qwen-1.5B de DeepSeek AI al formato propietario `.xrt`, diseñado para el runtime de inferencia on-device XRT de XformAI. El modelo base es un transformer denso de 1.500 millones de parámetros derivado de Qwen2.5, destilado a partir de DeepSeek-R1 para tareas de razonamiento. Esta versión no reentrena los pesos: únicamente los convierte a distintos anchos de bit (de 16 a 3 bits por peso) en paquetes de archivo único que incluyen tokenizador y plantilla de chat.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue en dispositivos móviles y hardware de consumo, con archivos que van desde 3.558 MB (16 bits) hasta 951 MB (3 bits), y velocidades medidas de hasta 23,5 tokens/s en un MediaTek Dimensity 1200. La licencia MIT facilita su uso comercial, aunque el formato `.xrt` es específico del runtime XRT y no es compatible con ecosistemas estándar como llama.cpp, vLLM u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5, destilado de DeepSeek-R1) |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso (formato .xrt); el archivo de 3 bits usa calibracion |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | .xrt (paquete de archivo único con tokenizador y plantilla de chat) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 1.500 millones de parámetros derivado de la familia Qwen2.5 y destilado a partir de DeepSeek-R1. La conversión a `.xrt` no implica reentrenamiento: los pesos son los publicados originalmente por DeepSeek AI, y la única diferencia entre los archivos es el número de bits retenidos por peso. El archivo de 3 bits se redondea con calibración.

La model card reporta validaciones de fidelidad de la conversión: frente a la librería `transformers` con los pesos originales, el paquete de 16 bits elige el mismo token en 96 de 96 posiciones (diferencia máxima en la primera puntuación de 0,0000), y el tokenizador y la plantilla de chat producen los mismos tokens en 40 de 40 textos de prueba. En 400 tokens de razonamiento greedy, el paquete de 16 bits y la librería generan el mismo texto palabra por palabra. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento: el modelo abre cada respuesta con etiquetas think, lo que indica un modo de razonamiento explícito.
- Razonamiento matemático y de sentido común: la model card menciona pruebas con preguntas como la capital de Francia, con respuestas correctas bajo muestreo.
- Generación de código: capacidad heredada del modelo base Qwen2.5, aunque no se detalla en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modo de razonamiento con etiquetas think sugiere capacidad de cadena de pensamiento, pero no se documenta soporte de agentes.
- Capacidades multilingües: no disponible.
- Capacidades especiales: decodificación con muestreo recomendada (temperatura 0,6); el decodificado greedy (temperatura 0) en 16 y 8 bits en un portátil produce respuestas incorrectas ("Toulouse" en lugar de "Paris"), comportamiento que también ocurre con los pesos originales.

## Casos de uso

- Inferencia en dispositivos móviles: el modelo está optimizado para el runtime XRT en teléfonos, con archivos de 951 MB a 3.558 MB y velocidades de hasta 23,5 tokens/s en un MediaTek Dimensity 1200 con cuatro hilos en CPU. Es adecuado para aplicaciones de chat o asistencia sin conexión.
- Asistentes de razonamiento en el borde: el modo de razonamiento con etiquetas think permite resolver problemas de lógica o matemáticas en dispositivos con recursos limitados, usando muestreo con temperatura 0,6.
- Prototipado de aplicaciones de IA generativa en hardware de consumo: los archivos de 3 y 4 bits (951 MB y 1.115 MB) caben en GPUs de consumo y permiten experimentar con un modelo de razonamiento sin infraestructura de servidor.
- Educación y demostraciones: la licencia MIT y el tamaño reducido facilitan su uso en entornos académicos para ilustrar modelos de razonamiento destilados.
- Integración en pipelines de CI/CD para pruebas de regresión de inferencia: el paquete de 16 bits reproduce fielmente la salida de `transformers` (96 de 96 tokens idénticos), lo que permite validar conversiones y cuantizaciones.
- Aplicaciones de privacidad local: al ejecutarse en el dispositivo con el runtime XRT, los datos no salen del terminal, lo que es adecuado para escenarios con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card incluye datos de rendimiento de inferencia medidos en un MediaTek Dimensity 1200 (cuatro hilos, CPU):

| Archivo | Bits por peso | Tamano | Velocidad en telefono |
|---|---|---|---|
| q16.xrt | 16 | 3.558 MB | No medida en telefono |
| q8.xrt | 8 | 1.785 MB | 17,6 tokens/s |
| q6.xrt | 6 | 1.559 MB | 17,9 tokens/s |
| q5.xrt | 5 | 1.337 MB | 17,9 tokens/s |
| q4.xrt | 4 | 1.115 MB | 23,5 tokens/s |
| q3.xrt | 3 | 951 MB | 23,5 tokens/s |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 951 MB (3 bits) y 3.558 MB (16 bits) de almacenamiento, según el archivo `.xrt` elegido.
- GPU recomendadas: no se especifican GPU de escritorio; la model card menciona ejecución en CPU de un MediaTek Dimensity 1200 y en un portátil con GPU Mali-G77 (con la variable `XRT_GPU_CHAT_MOST=2000`).
- Cabe en GPU de consumo: sí, los archivos de 3 a 8 bits (951 MB a 1.785 MB) caben en GPUs de consumo; el archivo de 16 bits (3.558 MB) también es viable en GPUs con al menos 4 GB de VRAM.
- Opciones de despliegue: exclusivamente el runtime XRT de XformAI; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.xrt` es propietario.
- Latencia y throughput estimados: 17,6 a 23,5 tokens/s en CPU de MediaTek Dimensity 1200 con cuatro hilos; en el portátil con Mali-G77 el modelo escribe 400 tokens palabra por palabra respecto al procesador en todos los anchos de bit probados. El archivo de 16 bits no se ejecutó en el teléfono por falta de almacenamiento libre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B-xrt | 1,5B | No disponible | MIT | .xrt | Hugging Face (XformAI-india) |
| DeepSeek-R1-Distill-Qwen-1.5B (original) | 1,5B | No disponible | MIT | safetensors | Hugging Face (deepseek-ai) |
| Qwen2.5-1.5B | 1,5B | No disponible | No disponible | safetensors | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La diferencia principal entre la versión `.xrt` y el original es el formato de pesos y el runtime de ejecución: el original usa safetensors y es compatible con `transformers`, mientras que la versión `.xrt` requiere el runtime XRT y está orientada a dispositivos móviles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el decodificado greedy (temperatura 0) en 16 y 8 bits produce respuestas incorrectas en pruebas de sentido común ("Toulouse" en lugar de "Paris"), comportamiento que también ocurre con los pesos originales; se recomienda usar muestreo con temperatura 0,6.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones significativas.
- Caveats para producción: el formato `.xrt` es propietario del runtime XRT de XformAI, lo que limita la portabilidad a otros ecosistemas de inferencia. El archivo de 16 bits no cabe en el almacenamiento libre de algunos teléfonos. La model card advierte que el modelo abre cada respuesta con etiquetas think, lo que debe tenerse en cuenta al parsear salidas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/DeepSeek-R1-Distill-Qwen-1.5B-xrt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
