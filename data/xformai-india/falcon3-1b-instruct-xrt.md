# XformAI-india/Falcon3-1B-Instruct-xrt

## Resumen

Falcon3-1B-Instruct-xrt es una conversión del modelo tiiuae/Falcon3-1B-Instruct al formato `.xrt`, el formato de pesos del runtime de inferencia on-device de XformAI, empaquetado por XformAI-india. Cada fichero `.xrt` contiene el modelo completo junto con su tokenizador y su plantilla de chat, de modo que puede ejecutarse en dispositivos sin depender de la librería `transformers`. No se ha reentrenado ni modificado el modelo original: los pesos son los publicados por TII y solo cambia el número de bits por peso entre variantes.

El modelo base es un transformer de 1.000 millones de parámetros orientado a instrucciones, pensado para despliegue en entornos con recursos limitados como teléfonos móviles, portátiles o dispositivos embebidos. La conversión ofrece seis anchuras de cuantización (16, 8, 6, 5, 4 y 3 bits por peso), con tamaños que van de 3345 MB a 890 MB, lo que permite elegir el equilibrio entre calidad y consumo de memoria. El autor reporta una coincidencia de 70 de 70 tokens frente a `transformers` con los pesos en 16 bits, y velocidades de entre 4,7 y 13 tokens por segundo en un MediaTek Dimensity 1200.

Su relevancia actual reside en la combinación de un modelo instructivo de 1B con un runtime propio que soporta ejecución en CPU y GPU (Mali-G77) de forma unificada, y en el hecho de que la licencia Falcon-LLM permite uso comercial bajo los términos de TII.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Falcon3-1B-Instruct) |
| Parametros totales | 1,0 mil millones (1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso (formato .xrt) |
| Idiomas soportados | No disponible |
| Licencia | TII Falcon-LLM License 2.0 (licencia "other", falcon-llm-license) |
| Formato de pesos | .xrt (packs de un solo fichero con tokenizador y plantilla de chat) |

Variantes disponibles:

| Fichero | Bits por peso | Tamano | Velocidad en telefono |
|---|---|---|---|
| Falcon3-1B-Instruct-q16.xrt | 16 | 3345 MB | 4,7 tokens/s |
| Falcon3-1B-Instruct-q8.xrt | 8 | 1676 MB | 9 tokens/s |
| Falcon3-1B-Instruct-q6.xrt | 6 | 1464 MB | 9 tokens/s |
| Falcon3-1B-Instruct-q5.xrt | 5 | 1255 MB | 9 tokens/s |
| Falcon3-1B-Instruct-q4.xrt | 4 | 1047 MB | 13 tokens/s |
| Falcon3-1B-Instruct-q3.xrt | 3 | 890 MB | 13 tokens/s |

Las velocidades se midieron en línea de comandos sobre un MediaTek Dimensity 1200, con cuatro hilos en CPU. El fichero de 3 bits se redondea con calibración.

## Arquitectura y entrenamiento

El modelo subyacente es Falcon3-1B-Instruct de TII (Technology Innovation Institute), un transformer decoder-only de 1.000 millones de parámetros ajustado para seguir instrucciones. La conversión a `.xrt` no implica reentrenamiento ni fine-tuning: los pesos se convierten directamente desde el checkpoint publicado y solo se reduce la precisión por peso en las variantes cuantizadas. La variante de 3 bits aplica redondeo con calibración para limitar la pérdida de calidad.

El autor reporta que, frente a `transformers` con los pesos publicados, el pack de 16 bits elige el mismo token en 70 de 70 posiciones y que el tokenizador y la plantilla de chat producen el mismo texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en modalidad texto a texto (el modelo base no incluye vision ni audio).
- Seguimiento de instrucciones y conversacion mediante plantilla de chat incluida en el pack.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base Falcon3-1B-Instruct.
- Ejecucion on-device en CPU y en GPU (Mali-G77, flag `--gpu`), con lectura de prompt y escritura a velocidad similar en GPU.
- Multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- **Asistente conversacional en telefono sin conexion**: el pack `.xrt` incluye tokenizador y plantilla de chat, por lo que puede cargarse en un runtime local y responder a conversaciones multi-turno sin enviar datos a la nube. Las variantes de 4 y 3 bits (1047 MB y 890 MB) alcanzan 13 tokens/s en el Dimensity 1200, suficiente para respuestas breves interactivas.
- **Autocompletado y redaccion en portatil**: con la variante de 8 o 6 bits (1676 MB y 1464 MB) el modelo cabe en memoria de un portatil convencional y genera frases de forma local; el autor verifica que todas las anchuras escriben dos frases coherentes sobre el rio Ganga.
- **Clasificacion y extraccion de datos en dispositivos embebidos**: para tareas de etiquetado, resumen corto o extraccion de campos, la variante de 3 bits (890 MB) cabe en dispositivos con memoria muy limitada y mantiene respuestas correctas en preguntas factuales simples ("The capital of France is Paris").
- **Prototipado de aplicaciones moviles con inferencia local**: al ser un unico fichero por variante, se simplifica el empaquetado en apps Android o iOS y se evita la dependencia de `transformers`; el runtime permite alternar entre CPU y GPU con un flag.
- **Asistencia en escenarios de privacidad estricta**: al ejecutarse completamente on-device, el modelo permite procesar texto sensible (notas medicas, documentos personales) sin salida a red, siempre que se acepte la calidad de un modelo de 1B.
- **Evaluacion comparativa de cuantizaciones**: el conjunto de seis anchuras permite medir en el propio dispositivo el compromiso entre tamano, velocidad y calidad, y elegir la variante adecuada antes de integrarla en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta datos de fidelidad de la conversion (70 de 70 tokens coincidentes con `transformers` en 16 bits) y de velocidad en dispositivo:

| Metrica | Valor |
|---|---|
| Coincidencia de tokens vs. transformers (16 bits) | 70/70 |
| Velocidad q16 en Dimensity 1200 (CPU, 4 hilos) | 4,7 tokens/s |
| Velocidad q8, q6, q5 en Dimensity 1200 (CPU, 4 hilos) | 9 tokens/s |
| Velocidad q4, q3 en Dimensity 1200 (CPU, 4 hilos) | 13 tokens/s |
| Velocidad q16 en GPU Mali-G77 | Menos de 1 token/s tras leer el prompt |

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia**: entre 890 MB (q3) y 3345 MB (q16) de pesos, mas el overhead del runtime y del contexto.
- **GPU recomendadas**: no se especifican GPU de servidor; el autor valida ejecucion en la GPU integrada Mali-G77 de un MediaTek Dimensity 1200 mediante el flag `--gpu`.
- **Cabe en GPU de consumo**: si, en tarjetas con al menos 4 GB de VRAM para las variantes de 4 a 8 bits; la variante de 16 bits requiere aproximadamente 3,3 GB solo de pesos.
- **Opciones de despliegue**: runtime XRT de XformAI (formato `.xrt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- **Latencia y throughput**: 4,7 tokens/s (q16), 9 tokens/s (q8, q6, q5) y 13 tokens/s (q4, q3) en CPU de Dimensity 1200 con cuatro hilos; en GPU Mali-G77 la lectura de prompt es similar pero q16 baja de 1 token/s en escritura, por lo que el autor recomienda anchuras menores en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Falcon3-1B-Instruct-xrt (este) | 1B | No disponible | .xrt (16 a 3 bits) | TII Falcon-LLM License 2.0 | Hugging Face, runtime XRT |
| tiiuae/Falcon3-1B-Instruct (base) | 1B | No disponible | safetensors | TII Falcon-LLM License 2.0 | Hugging Face, transformers |
| Otras conversiones on-device de modelos 1B | No disponible | No disponible | GGUF, .xrt u otros | Variable | No disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el modelo base sin cuantizar.

## Limitaciones y advertencias

- **Riesgo de alucinacion**: al tratarse de un modelo de 1B parametros, la probabilidad de generar contenido incorrecto o inventado es alta en tareas que requieren conocimiento factual extenso o razonamiento complejo.
- **Sesgos conocidos**: no se documentan sesgos especificos en la informacion proporcionada; deben asumirse los del modelo base Falcon3-1B-Instruct.
- **Limitaciones de contexto e idioma**: la longitud de contexto y los idiomas soportados no estan disponibles; no debe asumirse soporte multilingue sin verificacion.
- **Restricciones de licencia**: la licencia TII Falcon-LLM License 2.0 condiciona el uso comercial a los terminos publicados en https://falconllm.tii.ae/falcon-terms-and-conditions.html; es necesario revisarlos antes de desplegar en produccion.
- **Dependencia del runtime XRT**: los ficheros `.xrt` solo son utilizables con el runtime de XformAI; no son compatibles con `transformers`, llama.cpp ni vLLM.
- **Rendimiento en GPU con q16**: la variante de 16 bits escribe menos de 1 token/s en la GPU Mali-G77 tras leer el prompt, por lo que no es adecuada para ese modo de ejecucion.
- **Madurez del repositorio**: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado benchmarks independientes; conviene validar la calidad de cada anchura en el caso de uso concreto.
- **Cuantizacion de 3 bits**: aunque se aplica redondeo con calibracion, la perdida de calidad frente a 16 bits no esta cuantificada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/Falcon3-1B-Instruct-xrt
- Modelo base: https://huggingface.co/tiiuae/Falcon3-1B-Instruct
- Licencia Falcon-LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
