# XformAI-india/EXAONE-4.0-1.2B-xrt

## Resumen

EXAONE-4.0-1.2B-xrt es una conversión del modelo de texto LGAI-EXAONE/EXAONE-4.0-1.2B al formato .xrt, un empaquetado de fichero único para XRT, el runtime de inferencia on-device de XformAI. Lo publica el usuario XformAI-india y no implica reentrenamiento: los pesos son los publicados por LG AI Research, convertidos directamente desde el checkpoint, y lo único que cambia entre ficheros es el número de bits por peso.

El interés práctico está en la cuantización extrema y la portabilidad: ofrece seis anchos (16, 8, 6, 5, 4 y 3 bits por peso) con tamaños de entre 669 MB y 2561 MB, cada uno con el tokenizador y la plantilla de chat embebidos. Según el autor, el pack de 16 bits elige el mismo token que la librería transformers en 90 de 90 posiciones y el tokenizador y la plantilla generan los mismos tokens en 40 de 40 textos de prueba.

El modelo base es un transformer de 1.2B parámetros orientado a texto (entrada y salida de texto) con longitudes de contexto cortas-medidas, pensado para despliegue en dispositivos con pocos recursos. La relevancia ahora es que demuestra inferencia de un LLM de 1.2B en un teléfono de gama media con velocidades de 21 a 30 tokens/s en cuantizaciones de 3 a 8 bits, aunque con una licencia de investigación y uso no comercial que limita su adopción en producto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (texto a texto), convertido a formato .xrt |
| Parámetros totales | 1.2B (modelo base LGAI-EXAONE/EXAONE-4.0-1.2B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 16, 8, 6, 5, 4 y 3 bits por peso; el pack de 3 bits usa redondeo con calibración |
| Idiomas soportados | no disponibles (la model card indica coreano e inglés en el modelo base, aunque esta ficha no aporta datos propios) |
| Licencia | EXAONE AI Model License (investigación, no comercial) |
| Formato de pesos | .xrt (fichero único con pesos, tokenizador y plantilla de chat) |

## Arquitectura y entrenamiento

El modelo base es un transformer autoregresivo de 1.2B parámetros del proyecto EXAONE 4.0 de LG AI Research, con entrada y salida exclusivamente de texto. Esta publicación no entrena nada: convierte el checkpoint original a ficheros .xrt, un formato de paquete único que incluye pesos, tokenizador y plantilla de chat, para ejecutarse en el runtime XRT de XformAI.

La única variable entre los seis ficheros es la precisión de los pesos. El autor reporta fidelidad del pack de 16 bits frente a transformers (90 de 90 posiciones con el mismo token; 40 de 40 coincidencias de tokenización y plantilla). El pack de 3 bits aplica redondeo con calibración. No se documentan datos de preentrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto a partir de texto, en el modelo base de 1.2B.
- Inferencia on-device: ejecución en CPU de teléfono, en GPU Mali-G77 del dispositivo (matrices grandes una a una; la CPU es la opción por defecto) y en portátil.
- Tokenizador y plantilla de chat integrados en el mismo fichero .xrt, sin dependencias externas para la conversación.
- Cuantización configurable de 3 a 16 bits para equilibrar tamaño, velocidad y fidelidad de hechos.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de texto embebido en un teléfono Android: el pack de 8 bits (1284 MB) o 6 bits (1122 MB) se ejecuta a 21 tokens/s en CPU de un Dimensity 1200, suficiente para respuestas cortas sin red.
- Autocompletado y resumen local en aplicaciones de notas: el pack de 4 bits (802 MB) a 28 tokens/s permite generar resúmenes de párrafos mientras el usuario escribe, sin enviar datos a la nube.
- Clasificación y etiquetado de texto en el dispositivo: generar categorías o etiquetas breves con un pack de 3 bits (669 MB, 30 tokens/s) para tareas donde la precisión factual no es crítica.
- Pruebas de concepto de inferencia híbrida CPU/GPU: el autor valida el mismo modelo en CPU, en Mali-G77 y en portátil, útil para prototipar la ruta GPU en dispositivos con memoria limitada.
- Evaluación de runtimes alternativos en investigación: comparar el paquete .xrt frente a transformers o llama.cpp para medir fidelidad del token generado y sobrecarga de la plantilla de chat.
- Generación de datos sintéticos a pequeña escala en investigación: por la licencia de investigación, puede usarse para generar pares pregunta-respuesta en entornos de laboratorio, no en producto comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor sí aporta medidas de fidelidad y velocidad del propio empaquetado:

| Pack | Bits por peso | Tamaño | Velocidad en teléfono (MediaTek Dimensity 1200, CPU, 4 hilos) |
|---|---|---|---|
| EXAONE-4.0-1.2B-q16.xrt | 16 | 2561 MB | 7.7 tokens/s |
| EXAONE-4.0-1.2B-q8.xrt | 8 | 1284 MB | 21 tokens/s |
| EXAONE-4.0-1.2B-q6.xrt | 6 | 1122 MB | 21 tokens/s |
| EXAONE-4.0-1.2B-q5.xrt | 5 | 962 MB | 21 tokens/s |
| EXAONE-4.0-1.2B-q4.xrt | 4 | 802 MB | 28 tokens/s |
| EXAONE-4.0-1.2B-q3.xrt | 3 | 669 MB | 30 tokens/s |

Fidelidad reportada: el pack de 16 bits elige el mismo token que transformers en 90 de 90 posiciones; 40 de 40 coincidencias de tokenización y plantilla de chat.

## Requisitos de hardware

- VRAM/RAM: entre aproximadamente 0.7 GB (3 bits, 669 MB) y 2.6 GB (16 bits, 2561 MB) de pesos en memoria; hay que sumar el margen del runtime y la caché de contexto, no documentado.
- GPU recomendadas: no disponible; el autor no lista GPU específicas, solo la Mali-G77 del dispositivo de prueba y portátil sin especificar.
- ¿Cabe en GPU de consumo? Sí: cualquier GPU con 4 GB o más puede cargar el pack de 16 bits; las cuantizaciones de 8 bits o menos caben en 2 GB.
- Opciones de despliegue: runtime XRT de XformAI (formato .xrt). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 7.7 tokens/s (16 bits), 21 tokens/s (8, 6 y 5 bits), 28 tokens/s (4 bits) y 30 tokens/s (3 bits) en CPU de Dimensity 1200 con 4 hilos. El autor recomienda 8 bits o menos en teléfono por el tamaño y la velocidad del pack de 16 bits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXAONE-4.0-1.2B-xrt | 1.2B | no disponible | .xrt (3 a 16 bits) | EXAONE, investigación no comercial | Hugging Face, repo de 7.4 GB, 0 descargas |
| LGAI-EXAONE/EXAONE-4.0-1.2B (original) | 1.2B | no disponible | safetensors (checkpoint de transformers) | EXAONE, investigación no comercial | Hugging Face, modelo oficial de LG AI Research |
| Otras cuantizaciones del mismo modelo (GGUF, AWQ) | 1.2B | no disponible | GGUF / otros | dependientes del autor de la conversión | no disponible en la información aportada |

No se han identificado alternativas de igual tamaño y misma tarea con datos en la información proporcionada más allá del modelo base del que deriva.

## Limitaciones y advertencias

- Licencia restrictiva: EXAONE AI Model License (investigación, no comercial). Su uso en producto comercial requiere revisión legal y, previsiblemente, licencia aparte.
- El pack de 3 bits "es menos cuidadoso con los hechos": el autor reporta que al preguntarle por el Ganges nombró ciudades que el río no atraviesa. Es un riesgo real de alucinación en cuantización extrema.
- El pack de 16 bits (2.6 GB) es lento en teléfono (7.7 tokens/s) y grande; en móvil se recomienda 8 bits o menos.
- El modelo es solo texto; no hay visión, audio ni tool calling documentados en esta ficha.
- Idiomas soportados declarados en el repo: ninguno (campo vacío en la información de Hugging Face); no se puede asumir cobertura multilingüe.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con ventanas largas.
- Publicación con 0 descargas y 0 likes: es un artefacto reciente, sin validación comunitaria ni issues resueltos.
- La cuantización de 3 bits se describe como "redondeo con calibración"; no se detallan los datos de calibración ni la pérdida de calidad medida.
- Todo el rendimiento reportado procede de un único dispositivo de prueba (Dimensity 1200, 4 hilos, CPU); no hay datos de otros SoC ni de GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/EXAONE-4.0-1.2B-xrt
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B
- Licencia del modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B/blob/main/LICENSE
