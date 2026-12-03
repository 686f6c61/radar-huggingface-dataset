# Suarify/kucing-tts-seri-expression-0.2

## Resumen

Kucing TTS — Seri Expression 0.2 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, especializado en malayo (código ISO `ms`) con soporte de etiquetas de expresión emocional. El modelo recibe texto con marcas entre corchetes que modifican parámetros prosódicos (F0, velocidad y energía) antes del vocoder, o que insertan clips cortos pregrabados con la voz del personaje "Seri". Está empaquetado en formato ONNX cuantizado con un tamaño de 8,46 MB, lo que lo hace apto para inferencia en entornos ligeros, incluidos navegadores mediante WebGPU.

La versión 0.2 no modifica los pesos respecto a 0.1: se trata de una revisión de compatibilidad que elimina operaciones en float64 y acota los límites de los slices int64 para que el grafo sea seguro en WebGPU. La licencia es Apache-2.0 y el modelo se declara independiente dentro del ecosistema Suarify.

Por su tamaño reducido y su enfoque en una única lengua, no compite con modelos TTS multilingües de gran escala, sino que cubre un nicho concreto: voces expresivas en malayo para aplicaciones interactivas con requisitos de latencia y recursos muy bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con etapas de modificación prosódica y vocoder; detalles no publicados) |
| Parametros totales | no disponible (pesos ONNX de 8,46 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`) |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna, el número de parámetros, el volumen de datos de entrenamiento ni el proceso de ajuste (RLHF, DPO u otros). La model card únicamente describe el comportamiento en inferencia: las etiquetas de estilo modifican F0, velocidad y energía antes del vocoder, mientras que las etiquetas de evento insertan clips cortos con la voz de Seri. El pipeline se distribuye como un grafo ONNX cuantizado de 8,46 MB.

La innovación técnica documentada en la versión 0.2 es la adaptación del grafo para WebGPU: se eliminan operaciones en float64 y se acotan los límites de los slices int64, sin cambios en los pesos respecto a 0.1. No se detallan los datos de entrenamiento ni la composición del corpus en malayo.

## Capacidades

- Síntesis de voz en malayo a partir de texto.
- Control de expresión mediante etiquetas de estilo: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`.
- Inserción de eventos sonoros vocálicos mediante etiquetas: `[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`.
- Ejecución en navegador mediante WebGPU gracias al grafo compatible de la versión 0.2.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz en malayo para aplicaciones móviles: el modelo puede generar respuestas habladas con entonación emocional ajustable mediante etiquetas, con un peso de 8,46 MB que permite incluirlo en el paquete de la aplicación.
- Lectura de noticias o contenidos con matices emocionales: insertar `[sedih]` o `[gembira]` según el tono del texto permite adaptar la prosodia sin reentrenar el modelo.
- Videojuegos y narrativa interactiva: las etiquetas de evento (`[ketawa]`, `[nangis]`) permiten añadir reacciones vocales cortas a diálogos de personajes sin clips adicionales.
- Audiolibros y contenido educativo en malayo: la modificación de velocidad y energía por etiqueta facilita ajustar la locución a distintos tramos del texto.
- Demos web sin backend: al ser un grafo ONNX compatible con WebGPU, puede ejecutarse íntegramente en el navegador del usuario, lo que simplifica prototipos y pruebas de concepto.
- Accesibilidad: conversión de texto a voz en malayo para lectores de pantalla o interfaces de asistencia, con la posibilidad de transmitir estados de ánimo en la locución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el artefacto ONNX ocupa 8,46 MB y no se documentan requisitos adicionales.
- GPU recomendadas: cualquier GPU con soporte de WebGPU para ejecución en navegador; para escritorio, GPU integradas o dedicadas de gama baja son suficientes por el tamaño del modelo.
- Cabe en GPU de consumo: sí, con margen amplio; también es viable en CPU.
- Opciones de despliegue: ONNX Runtime (incluido el backend WebGPU), paquete `kucing` de Python según el ejemplo de la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- El modelo solo soporta malayo (`ms`); no se documenta cobertura de otros idiomas.
- No se publican detalles sobre sesgos del corpus de entrenamiento ni sobre el riesgo de alucinación o artefactos en la síntesis.
- Las etiquetas de estilo y evento deben escribirse con la sintaxis exacta entre corchetes; un uso incorrecto puede producir una locución sin la modificación esperada.
- No se documentan límites de longitud de texto de entrada ni de contexto.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación sobre calidad en producción.
- El modelo se declara independiente dentro del ecosistema Suarify; no se especifica compatibilidad con otras herramientas del mismo autor.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-seri-expression-0.2
