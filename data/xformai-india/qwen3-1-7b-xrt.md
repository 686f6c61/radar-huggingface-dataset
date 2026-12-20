# XformAI-india/Qwen3-1.7B-xrt

## Resumen

Qwen3-1.7B-xrt es una conversión del modelo Qwen3-1.7B de Alibaba Qwen al formato propietario `.xrt` de XRT, el runtime de inferencia on-device de XformAI. Cada fichero `.xrt` empaqueta el modelo completo junto con su tokenizador y plantilla de chat en un único archivo, pensado para ejecutarse en dispositivos móviles sin infraestructura de servidor. Los pesos son los originales publicados por Qwen, convertidos directamente desde el checkpoint sin reentrenamiento; la única diferencia entre ficheros es el número de bits por peso.

El modelo base es un transformer denso de 1.700 millones de parámetros con modo de razonamiento (etiquetas think) y una ventana de contexto amplia, orientado a tareas de texto a texto. Esta conversión resulta relevante porque demuestra la portabilidad de un LLM de 1,7B a un runtime de borde con cuantizaciones agresivas (hasta 3 bits) manteniendo velocidades de 14 a 22 tokens por segundo en un SoC móvil de gama media-alta como el MediaTek Dimensity 1200.

El repositorio ocupa 10,0 GB y contiene seis cuantizaciones (16, 8, 6, 5, 4 y 3 bits por peso), con tamaños que van de 3444 MB a 903 MB. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso (formato .xrt) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .xrt (single-file pack con tokenizador y plantilla de chat) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen3-1.7B, un transformer denso de 1,7B parámetros. No se ha realizado ningún reentrenamiento en esta conversión: los pesos son los publicados por Qwen y se han convertido directamente desde el checkpoint al formato `.xrt`. La única variación entre los seis ficheros es la precisión de los pesos (16, 8, 6, 5, 4 y 3 bits), y el fichero de 3 bits emplea redondeo con calibración.

La conversión se ha validado contra la librería `transformers` sobre los pesos publicados: el pack de 16 bits selecciona el mismo token en 96 de 96 posiciones evaluadas, con una diferencia máxima en la primera puntuación de 0,0000, y el tokenizador y la plantilla de chat producen los mismos tokens en 40 de 40 textos de prueba. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto a texto (entrada y salida en texto).
- Modo de razonamiento del modelo base Qwen3, con etiquetas think para cadenas de pensamiento.
- Tokenizador y plantilla de chat incluidos en cada fichero `.xrt`, lo que permite conversaciones multi-turno sin dependencias externas.
- Ejecución on-device en dispositivos móviles mediante el runtime XRT.
- Selección de precisión por fichero: desde 16 bits (máxima fidelidad) hasta 3 bits (mínimo tamaño, 903 MB).
- Soporte de tool calling, visión, audio o agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en móvil: el fichero de 4 bits (1079 MB) permite mantener conversaciones multi-turno en un teléfono sin conexión a red, con 21,9 tokens/s en un Dimensity 1200, adecuado para asistentes personales con requisitos de privacidad.
- Generación de texto en aplicaciones Android de gama media: el pack de 3 bits (903 MB) es el más ligero y mantiene 22,3 tokens/s, lo que lo hace viable para resúmenes, reescritura y autocompletado integrados en apps con presupuesto de almacenamiento ajustado.
- Razonamiento de cadena de pensamiento en el dispositivo: el modo de razonamiento del modelo base permite resolver problemas de lógica o matemáticas básicas localmente, útil en apps educativas que no pueden enviar datos a la nube.
- Prototipado de pipelines de IA generativa sin GPU: el pack de 8 bits (1727 MB) ofrece la máxima fidelidad práctica con 16,0 tokens/s, adecuado para desarrolladores que quieren validar prompts y plantillas de chat antes de desplegar en servidor.
- Clasificación y extracción de información en documentos: con el tokenizador y la plantilla de chat embebidos, el modelo puede procesar texto de formularios o correos localmente en aplicaciones de gestión documental.
- Chat de soporte embebido en apps de campo: en entornos sin cobertura (logística, inspección industrial), el pack de 5 bits (1294 MB, 14,0 tokens/s) permite respuestas guiadas por plantilla de chat sin depender de conectividad.
- Evaluación comparativa de cuantizaciones: el repositorio permite medir el impacto de la precisión (16 a 3 bits) en calidad de generación sobre un mismo modelo base, útil para equipos que calibran el compromiso tamaño/calidad en despliegues de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de velocidad de inferencia en un MediaTek Dimensity 1200 (cuatro hilos, ejecución en CPU) y de fidelidad de la conversión:

| Fichero | Bits por peso | Tamano | Velocidad en Dimensity 1200 |
|---|---|---|---|
| Qwen3-1.7B-q16.xrt | 16 | 3444 MB | no medida (sin espacio en el dispositivo) |
| Qwen3-1.7B-q8.xrt | 8 | 1727 MB | 16,0 tokens/s |
| Qwen3-1.7B-q6.xrt | 6 | 1509 MB | 16,1 tokens/s |
| Qwen3-1.7B-q5.xrt | 5 | 1294 MB | 14,0 tokens/s |
| Qwen3-1.7B-q4.xrt | 4 | 1079 MB | 21,9 tokens/s |
| Qwen3-1.7B-q3.xrt | 3 | 903 MB | 22,3 tokens/s |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 0,9 GB (3 bits) y 3,4 GB (16 bits) de pesos, más overhead del runtime; no disponible el overhead exacto de XRT.
- GPU recomendadas: no aplica; el runtime XRT está orientado a ejecución on-device en CPU de móviles.
- Cabe en consumer GPU: sí, cualquier GPU con más de 4 GB de VRAM puede alojar el pack de 16 bits; no obstante, el formato `.xrt` está pensado para dispositivos móviles, no para GPU de escritorio.
- Dispositivo de referencia medido: MediaTek Dimensity 1200 (cuatro hilos, CPU), con 14,0 a 22,3 tokens/s en los packs de 3 a 8 bits.
- Opciones de despliegue: runtime XRT de XformAI; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: throughput de 14,0 a 22,3 tokens/s según cuantización en el dispositivo de referencia; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-xrt (este) | 1,7B | no disponible | Apache 2.0 | .xrt (16 a 3 bits) | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B | 1,7B | no disponible en esta ficha | Apache 2.0 | safetensors (transformers) | Hugging Face, modelo base oficial |
| Alternativas de 1-2B on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base Qwen/Qwen3-1.7B en formato `transformers`: misma arquitectura y pesos, pero el pack `.xrt` añade cuantizaciones de 3 a 8 bits y empaquetado single-file con tokenizador y plantilla de chat para ejecución móvil. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El formato `.xrt` es propietario de XformAI: requiere el runtime XRT y no es directamente cargable por `transformers`, llama.cpp, vLLM u otras herramientas estándar.
- La cuantización a 3 bits emplea redondeo con calibración; no se han publicado métricas de degradación de calidad para los packs de baja precisión más allá de la validación del pack de 16 bits.
- La validación de fidelidad reportada (96/96 tokens y 40/40 textos) corresponde al pack de 16 bits; no se documenta la fidelidad de los packs de 8, 6, 5, 4 y 3 bits.
- El pack de 16 bits no pudo medirse en el dispositivo de referencia por falta de espacio, por lo que no hay dato de velocidad para la máxima fidelidad.
- No se especifican los idiomas soportados ni la longitud de contexto en la información disponible; conviene consultar la model card del modelo base Qwen/Qwen3-1.7B.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; son heredados del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del runtime XRT, que no se detallan en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de adopción ni soporte comunitario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/Qwen3-1.7B-xrt
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
