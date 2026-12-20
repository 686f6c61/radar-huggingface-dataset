# XformAI-india/glm-edge-1.5b-chat-xrt

## Resumen

GLM-Edge 1.5B chat para el runtime XRT es una conversión del modelo `zai-org/glm-edge-1.5b-chat` (originalmente `THUDM/glm-edge-1.5b-chat`) al formato propietario `.xrt` de XformAI, un runtime de inferencia orientado a dispositivos (on-device). El paquete lo publica el usuario `XformAI-india` y contiene el modelo completo en un único fichero, incluyendo tokenizador y plantilla de chat. No se ha reentrenado nada: los pesos son los publicados por el autor original y solo cambia el número de bits por peso entre variantes.

El interés práctico de esta ficha reside en que ofrece seis niveles de cuantización (de 16 a 3 bits) del mismo modelo base de 1.5B parámetros, con medidas de velocidad reales sobre un MediaTek Dimensity 1200 (CPU, cuatro hilos). Con 922 MB en la variante q4 y 25,4 tokens/s en ese móvil, es un ejemplo de despliegue de un LLM de chat en hardware de consumo sin GPU dedicada. La licencia es la GLM-4 Model License del checkpoint original, etiquetada como `other` en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base GLM-Edge 1.5B chat, transformer decoder-only según el checkpoint original) |
| Parametros totales | 1.5B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso (formato `.xrt`); la variante de 3 bits usa calibración |
| Idiomas soportados | No disponible |
| Licencia | Other (GLM-4 Model License del checkpoint original) |
| Formato de pesos | `.xrt` (single-file pack con tokenizador y plantilla de chat incluidos) |

Tamaños y rendimiento declarados por variante:

| Fichero | Bits por peso | Tamano | Velocidad en movil (Dimensity 1200, CPU, 4 hilos) |
|---|---|---|---|
| `glm-edge-1.5b-chat-q16.xrt` | 16 | 2946 MB | 6,7 tokens/s |
| `glm-edge-1.5b-chat-q8.xrt` | 8 | 1476 MB | 18,8 tokens/s |
| `glm-edge-1.5b-chat-q6.xrt` | 6 | 1290 MB | 18,9 tokens/s |
| `glm-edge-1.5b-chat-q5.xrt` | 5 | 1106 MB | 18,9 tokens/s |
| `glm-edge-1.5b-chat-q4.xrt` | 4 | 922 MB | 25,4 tokens/s |
| `glm-edge-1.5b-chat-q3.xrt` | 3 | 753 MB | 26,2 tokens/s |

## Arquitectura y entrenamiento

No se ha realizado entrenamiento ni ajuste fino: la model card indica explícitamente que los pesos se convierten directamente desde el checkpoint `THUDM/glm-edge-1.5b-chat` y que "nothing was retrained". La única diferencia entre ficheros es el número de bits retenidos por peso. La variante de 3 bits aplica calibración en el redondeo. El paquete incluye en un solo fichero el modelo, el tokenizador y la plantilla de chat.

Como validación de la conversión, la model card reporta dos comprobaciones frente a la librería `transformers` sobre los pesos publicados: la variante de 16 bits elige el mismo token en 80 de 80 posiciones (diferencia máxima en la primera puntuación de 0,0000) y el tokenizador y la plantilla de chat producen los mismos tokens en 40 de 40 textos de prueba. No se detalla la arquitectura interna del modelo base (número de capas, dimensiones, mecanismo de atención ni datos de entrenamiento) en la información proporcionada.

## Capacidades

- Generación de texto en modo chat (entrada de texto, salida de texto) mediante la plantilla de chat incluida en el paquete.
- Conversación multi-turno, según el formato de chat del modelo base.
- Inferencia en dispositivo (on-device) en CPUs de móvil mediante el runtime XRT.
- Selección entre seis niveles de cuantización para ajustar tamaño y velocidad.
- No se documentan en la información disponible capacidades de visión, audio, tool calling, razonamiento extendido ni modo de pensamiento.

## Casos de uso

- Asistente de chat local en aplicaciones móviles: el paquete q4 ocupa 922 MB y produce 25,4 tokens/s en un Dimensity 1200 (CPU, cuatro hilos), lo que permite respuestas interactivas sin conexión a la nube.
- Dictado y resumen de notas en el dispositivo: la variante q3 (753 MB, 26,2 tokens/s) es adecuada para resumir textos cortos o transcribir-corregir en móviles con poca memoria disponible.
- Clasificación y etiquetado de texto en el borde: con el paquete q8 (1476 MB, 18,8 tokens/s) se puede ejecutar un modelo de chat en un servidor de borde o un PC sin GPU para tareas de extracción de etiquetas y respuestas cortas.
- Prototipado y evaluación de modelos cuantizados: la serie q16-q3 permite medir el impacto de la cuantización en calidad y velocidad sobre un mismo checkpoint, con la q16 como referencia fiel a los pesos originales.
- Integración en aplicaciones de privacidad estricta: al ejecutarse localmente, los datos del usuario no salen del dispositivo, lo que encaja en escenarios sanitarios, legales o corporativos con requisitos de confidencialidad.
- Pruebas de integración del runtime XRT: el paquete sirve como caso de referencia para validar la carga de modelos, tokenizador y plantilla de chat en el runtime de XformAI antes de desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento son las velocidades de generación medidas por el autor en un MediaTek Dimensity 1200 (CPU, cuatro hilos), recogidas en la tabla de especificaciones. La model card no incluye MMLU, HumanEval, GSM8K ni comparaciones de calidad frente a los pesos originales más allá de la comprobación de coincidencia de tokens (80/80 posiciones en q16, 40/40 textos en tokenizador).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 753 MB (q3) y 2946 MB (q16) de pesos; hay que sumar la memoria del runtime y del contexto, no cuantificada en la información disponible.
- GPU recomendadas: no aplica; el runtime XRT está orientado a CPU de dispositivo. No se documenta soporte de GPU.
- Cabe en GPU de consumo: no hay datos de despliegue en GPU; por tamaño, la variante q4 (922 MB) cabría en cualquier GPU con más de 2 GB de VRAM, pero no está confirmado para XRT.
- Opciones de despliegue: runtime XRT de XformAI (formato `.xrt`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,7 tokens/s (q16), 18,8 (q8), 18,9 (q6 y q5), 25,4 (q4) y 26,2 (q3) en MediaTek Dimensity 1200, cuatro hilos, CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GLM-Edge 1.5B chat XRT (este) | 1,5B | No disponible | `.xrt` (16-3 bits) | Other (GLM-4 Model License) | Optimizado para CPU de móvil; 25,4 tokens/s en q4 |
| `THUDM/glm-edge-1.5b-chat` (original) | 1,5B | No disponible | Safetensors (según checkpoint) | GLM-4 Model License | Pesos de referencia; sin cuantización específica para móvil |
| Otros modelos de 1,5B en formato GGUF | 1,5B | Variable | GGUF (2-8 bits) | Variable | No disponible en la información proporcionada |

No se dispone de datos de benchmarks ni de comparativas de calidad frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia `other`: se aplica la GLM-4 Model License del checkpoint original; es necesario revisar sus términos antes de cualquier uso comercial.
- El formato `.xrt` es propietario de XformAI y requiere su runtime; no es portable a otras herramientas de inferencia.
- La cuantización a 3 bits usa calibración y puede degradar la calidad respecto a q16; la model card solo valida la fidelidad de la variante de 16 bits.
- No hay datos sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto del modelo base en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un paquete recién publicado y sin validación comunitaria.
- Las velocidades reportadas corresponden a un único dispositivo (MediaTek Dimensity 1200, CPU, cuatro hilos) y no garantizan el rendimiento en otros hardware.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso; no asumir estas capacidades en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/glm-edge-1.5b-chat-xrt
- Modelo base (referenciado en la model card): https://huggingface.co/THUDM/glm-edge-1.5b-chat
- Modelo base alternativo (tag `base_model`): https://huggingface.co/zai-org/glm-edge-1.5b-chat
