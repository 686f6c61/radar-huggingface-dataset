# XformAI-india/Qwen2-VL-2B-Instruct-xrt

## Resumen

Qwen2-VL-2B-Instruct-xrt es una conversión del modelo multimodal Qwen2-VL-2B-Instruct de Qwen (Alibaba) al formato `.xrt`, el runtime de inferencia on-device de XformAI. El modelo original acepta texto e imágenes como entrada y genera texto, con 2.000 millones de parámetros y una arquitectura de tipo transformer multimodal con capacidades de visión y manejo de vídeo.

La ficha corresponde a una redistribución cuantizada: los pesos son los publicados originalmente por Qwen, convertidos directamente desde el checkpoint sin reentrenamiento. La diferencia entre los ficheros publicados es únicamente el número de bits por peso (16, 8, 6, 5, 4 y 3 bits; el de 3 bits usa calibración para el redondeo). Cada fichero `.xrt` es un paquete único que incluye el modelo completo, el tokenizador y la plantilla de chat.

Su relevancia radica en la orientación a despliegue en dispositivo: el autor indica que todas las anchuras respondieron correctamente a una pregunta de texto y describieron una imagen de prueba en un portátil y, salvo el fichero de 16 bits (sin espacio), también en un teléfono MediaTek Dimensity 1200. La licencia se mantiene como Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), heredada de Qwen2-VL-2B-Instruct |
| Parametros totales | 2.000 millones (2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso; el de 3 bits con calibración |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (paquete único con modelo, tokenizador y plantilla de chat) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen2-VL-2B-Instruct, un transformer multimodal de 2.000 millones de parámetros que procesa texto e imágenes y produce texto. No se ha realizado ningún reentrenamiento: los pesos son los del checkpoint original de Qwen, convertidos directamente al formato `.xrt` de XformAI.

La única transformación aplicada es la cuantización a distintas anchuras de bits (16, 8, 6, 5, 4 y 3 bits), con calibración en el caso del fichero de 3 bits. Cada fichero empaqueta el modelo completo junto con el tokenizador y la plantilla de chat, de modo que el despliegue no requiere ficheros auxiliares. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre técnicas de alineación como RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto a partir de entradas de texto e imagen (visión-lenguaje).
- Descripción de imágenes: el autor verifica que el modelo describe correctamente una imagen de prueba.
- Respuesta a preguntas de texto en todas las anchuras cuantizadas publicadas.
- Ejecución on-device: el formato `.xrt` está pensado para inferencia local en portátil y en teléfono (probado en MediaTek Dimensity 1200).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio, vídeo): no disponible en la información proporcionada.

## Casos de uso

- Asistente visual en dispositivo móvil: el modelo puede ejecutarse en un teléfono MediaTek Dimensity 1200 con las cuantizaciones de 8 bits o inferiores, permitiendo responder preguntas sobre imágenes capturadas por la cámara sin enviar datos a la nube.
- Descripción de imágenes para accesibilidad: integrado en una aplicación de lectura de pantalla, el modelo puede generar descripciones de fotografías o documentos escaneados localmente en un portátil.
- Clasificación y extracción de información de documentos: con la entrada de imagen y la salida de texto, puede extraer campos de facturas, recibos o formularios en un flujo on-device con la cuantización de 4 o 5 bits.
- Prototipado de aplicaciones de visión-lenguaje en local: los ficheros `.xrt` permiten probar el modelo completo (pesos, tokenizador y plantilla de chat en un solo archivo) sin infraestructura de servidor, útil para validar casos de uso antes de escalar.
- Asistencia en campo sin conectividad: en escenarios de inspección o mantenimiento sin red, un portátil con el fichero de 8 bits puede analizar fotografías de equipos y responder consultas técnicas.
- Evaluación comparativa de cuantización: al publicarse seis anchuras del mismo checkpoint, el modelo sirve para medir el impacto de la cuantización (de 16 a 3 bits) en calidad de respuesta sobre tareas de texto e imagen en el mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una verificación cualitativa: todas las anchuras respondieron a una pregunta de texto y describieron una imagen de prueba en un portátil, y todas salvo la de 16 bits en un teléfono MediaTek Dimensity 1200.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia por tamaño del checkpoint de 2B parámetros, el fichero de 16 bits ocupa aproximadamente 4 GB, el de 8 bits unos 2 GB, y el de 4 bits alrededor de 1 GB (estimación basada en el número de parámetros y bits por peso, no en datos del autor).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; el autor solo menciona ejecución en portátil y en un teléfono MediaTek Dimensity 1200.
- Opciones de despliegue: runtime XRT de XformAI (formato `.xrt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2-VL-2B-Instruct-xrt | 2B | no disponible | Apache 2.0 | `.xrt` | Conversión cuantizada (16-3 bits) para runtime XRT on-device |
| Qwen2-VL-2B-Instruct (base) | 2B | no disponible | Apache 2.0 | safetensors (original) | Checkpoint original de Qwen; misma arquitectura y pesos |
| Otras cuantizaciones de Qwen2-VL-2B (GGUF, etc.) | 2B | no disponible | Apache 2.0 | GGUF y otros | No se dispone de datos en la información proporcionada |

La comparativa se limita al propio modelo base, ya que no se han proporcionado datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Es una conversión de pesos sin reentrenamiento: hereda todas las limitaciones del Qwen2-VL-2B-Instruct original.
- Las cuantizaciones bajas (especialmente 3 y 4 bits) pueden degradar la calidad de las respuestas; el fichero de 3 bits usa calibración, pero no se han publicado métricas de degradación.
- El fichero de 16 bits no cupo en el teléfono MediaTek Dimensity 1200 según el autor, por lo que en dispositivos con poca memoria hay que usar anchuras inferiores.
- El autor indica que los ficheros se iban añadiendo a medida que terminaban de subirse; conviene verificar que todas las anchuras están disponibles.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; es un riesgo inherente a los modelos de visión-lenguaje de 2B parámetros.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, igual que el modelo original.
- Idiomas soportados: no disponible en la información proporcionada.
- Longitud de contexto: no disponible; conviene consultar la ficha del modelo base para planificar entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/Qwen2-VL-2B-Instruct-xrt
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
