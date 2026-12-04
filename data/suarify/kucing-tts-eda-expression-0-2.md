# Suarify/kucing-tts-eda-expression-0.2

## Resumen

Kucing TTS Eda Expression 0.2 es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, publicado bajo licencia Apache-2.0. Se trata de una variante del modelo Kucing TTS que incorpora etiquetas de expresión emocional en línea dentro del texto de entrada, lo que permite modificar parámetros prosódicos como la frecuencia fundamental (F0), la velocidad y la energía antes de la etapa de vocoder, además de insertar clips cortos con la voz de Eda para eventos como risas o suspiros.

El modelo se distribuye exclusivamente en formato ONNX cuantizado con un tamaño de 8,46 MB, lo que lo hace extremadamente ligero y apto para inferencia en navegador o en dispositivos con recursos limitados. La versión 0.2 introduce un grafo compatible con WebGPU (elimina operaciones en float64 y acota los límites de slice en int64), manteniendo los pesos sin cambios respecto a la versión 0.1.

Su relevancia radica en la combinación de un tamaño mínimo, licencia permisiva y control expresivo explícito mediante etiquetas, lo que facilita su integración en aplicaciones de voz para malayo sin necesidad de infraestructura GPU dedicada. El alcance lingüístico se limita al malayo (código `ms`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS estilo style_text_to_speech_2 con etapa de vocoder; detalles internos no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`); no se detallan otros niveles |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (cuantizado) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de la etiqueta `style_text_to_speech_2` y la mención de una etapa de vocoder posterior al modelado prosódico. El mecanismo de expresión funciona en dos vías: las etiquetas de estilo (`[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`) modifican F0, velocidad y energía antes del vocoder, mientras que las etiquetas de evento (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`) insertan clips cortos con la voz del personaje Eda.

No se han publicado datos sobre el volumen de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La versión 0.2 no altera los pesos: únicamente reescribe el grafo ONNX para eliminar operaciones en float64 y acotar los índices de slice en int64, con el objetivo de garantizar compatibilidad con WebGPU.

## Capacidades

- Síntesis de voz en malayo a partir de texto con control expresivo mediante etiquetas en línea.
- Modulación prosódica de nueve estilos emocionales que afectan a F0, velocidad y energía.
- Inserción de cuatro eventos vocales no lingüísticos (risa, suspiro, llanto, jadeo).
- Ejecución en formato ONNX cuantizado de 8,46 MB, apta para entornos con recursos limitados.
- Compatibilidad con WebGPU gracias al grafo revisado de la versión 0.2.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.
- Capacidad multilingüe limitada al malayo.

## Casos de uso

- Asistentes de voz en malayo para aplicaciones móviles: el modelo puede generar respuestas habladas con tono adecuado al contexto (por ejemplo, `[tenang]` para calmar a un usuario) con un peso de 8,46 MB que cabe en el bundle de una app.
- Audiolibros y narración expresiva: la inserción de etiquetas de estilo permite alternar emociones entre pasajes y añadir eventos como `[ketawa]` o `[hela]` para enriquecer la narración sin cambiar de modelo.
- Contenido para redes sociales y vídeos cortos: generación rápida de locuciones con matices emocionales en malayo, integrable en pipelines de edición automatizada.
- Prototipado de interfaces conversacionales: el tamaño reducido y el formato ONNX permiten desplegar el modelo en el navegador con WebGPU para demos interactivas sin backend.
- Accesibilidad: conversión de texto a voz con entonación emocional para lectores de pantalla dirigidos a usuarios malayohablantes.
- Doblaje y localización de contenido: generación de voces con expresividad controlada para versiones en malayo de material audiovisual, usando las etiquetas de evento para reacciones puntuales.
- Pruebas de experiencia de usuario en productos de voz: iteración rápida sobre distintos estilos emocionales sin necesidad de infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el artefacto ONNX cuantizado ocupa 8,46 MB, por lo que la huella de memoria es mínima (no se publica cifra exacta de VRAM en ejecución).
- GPU recomendadas: cualquier GPU integrada o dedicada es suficiente; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo y en hardware de gama baja; también es viable en CPU.
- Opciones de despliegue: ONNX Runtime (incluido WebGPU en navegador); el ejemplo de la model card usa la librería `kucing` con `Kucing('onnx/model_quantized.onnx')`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tamano | Formato | Licencia | Control expresivo |
|---|---|---|---|---|---|
| Kucing TTS Eda Expression 0.2 | Malayo | 8,46 MB (ONNX cuantizado) | ONNX | Apache-2.0 | Etiquetas de estilo y evento |
| Kucing TTS (variantes base de Suarify) | Malayo | no disponible | ONNX | Apache-2.0 (segun repositorio del autor) | no disponible en la informacion proporcionada |
| Modelos TTS multilingües de gran tamano (p. ej. familia XTTS) | Multilingüe | Cientos de MB a GB | PyTorch, ONNX | Varía segun modelo | Clonación de voz y estilo, sin etiquetas en linea equivalentes documentadas |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta malayo; no se debe esperar calidad en otros idiomas.
- No se han publicado evaluaciones de sesgos; al ser un modelo de voz, puede heredar sesgos prosódicos o de pronunciación del dataset de entrenamiento no documentado.
- Riesgo de alucinación no aplica en el sentido textual, pero la síntesis puede producir pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento.
- Las etiquetas de expresión y evento deben escribirse con la sintaxis exacta (`[sedih]`, `[ketawa]`, etc.); un uso incorrecto puede degradar la salida o ignorarse.
- La licencia Apache-2.0 permite uso comercial, pero el autor se declara modelo independiente de Suarify; conviene verificar derechos sobre la voz del personaje Eda si se usa en productos comerciales.
- El repo tiene 0,0 GB de tamano reportado y solo 30 descargas, lo que sugiere poca validación comunitaria; no hay benchmarks ni métricas de calidad publicadas.
- No se documentan limitaciones de longitud de texto de entrada; textos largos podrían requerir segmentación manual.
- El soporte WebGPU depende del navegador y del backend ONNX Runtime; no se garantiza en todos los entornos.

## Enlaces

- [Hugging Face: Suarify/kucing-tts-eda-expression-0.2](https://huggingface.co/Suarify/kucing-tts-eda-expression-0.2)
