# Suarify/kucing-tts-omar-expression-0.2

## Resumen

Kucing TTS Omar Expression 0.2 es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, publicado bajo licencia Apache-2.0. Se trata de una variante del modelo Kucing TTS que incorpora etiquetas de expresión en línea dentro del texto de entrada, lo que permite controlar el tono emocional (F0, velocidad y energía) y añadir eventos sonoros como risas o suspiros antes de la etapa de vocoder. El modelo se distribuye como un grafo ONNX cuantizado de 8,46 MB, lo que lo hace extremadamente ligero y apto para despliegue en navegador o en entornos con recursos limitados.

La relevancia de este modelo radica en su enfoque práctico: en lugar de requerir un control prosódico complejo o modelos separados por emoción, utiliza etiquetas textuales sencillas (`[sedih]`, `[gembira]`, `[marah]`, etc.) que el modelo interpreta para modular la voz. La versión 0.2 no modifica los pesos respecto a la 0.1, sino que ajusta el grafo para que sea compatible con WebGPU (eliminación de operaciones en float64 y acotado de índices int64 en operaciones slice), lo que facilita su ejecución en navegadores modernos.

El modelo está orientado exclusivamente al idioma malayo (`ms`) y a la voz del personaje "Omar". No se dispone de información sobre el número de parámetros, la arquitectura interna detallada ni el conjunto de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS basado en ONNX, con etapa de vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | modelo distribuido ya cuantizado (`onnx/model_quantized.onnx`); no se detallan los esquemas de cuantización empleados |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafo cuantizado de 8,46 MB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. La model card indica que se trata de un modelo TTS con una etapa de vocoder, y que las etiquetas de estilo modifican F0, velocidad y energía antes de dicha etapa, mientras que las etiquetas de evento insertan clips cortos con la voz de Omar. El pipeline de inferencia se realiza a través de la librería `kucing`, cargando directamente el archivo ONNX cuantizado.

Respecto al entrenamiento, no se especifican el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La versión 0.2 mantiene los pesos de la 0.1 y solo modifica el grafo para compatibilidad con WebGPU: elimina operaciones en float64 y acota los límites de las operaciones slice en int64. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz en malayo con una voz concreta ("Omar").
- Control de expresión mediante etiquetas de estilo insertadas en el texto: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`.
- Inserción de eventos sonoros con la voz del personaje: `[ketawa]` (risa), `[hela]` (suspiro), `[nangis]` (llanto), `[tercungap]` (jadeo).
- Modulación automática de F0, velocidad y energía según la etiqueta de estilo.
- Ejecución en navegador mediante WebGPU (grafo compatible desde la versión 0.2).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz para asistentes conversacionales en malayo: el modelo permite generar respuestas habladas con matices emocionales usando etiquetas como `[tenang]` o `[gembira]`, adecuado para interfaces de voz ligeras que se ejecutan en el navegador gracias al grafo ONNX compatible con WebGPU.
- Audiolibros y narración expresiva: un narrador puede insertar etiquetas de estilo y eventos (`[sedih]`, `[ketawa]`, `[hela]`) en el texto para dar vida a diálogos y pasajes, sin necesidad de grabar varias tomas.
- Contenido para redes sociales y vídeos cortos: generación rápida de voces en off con emoción controlada para piezas de formato corto en malayo, aprovechando el reducido tamaño del modelo (8,46 MB) para integrarlo en herramientas de edición.
- Prototipado de videojuegos y personajes: la voz "Omar" con etiquetas de evento permite crear reacciones habladas de un personaje (risa, suspiro, llanto) en diálogos ramificados, con inferencia local en el cliente.
- Aplicaciones educativas de idiomas: práctica de pronunciación y entonación en malayo con frases etiquetadas por emoción, útil para materiales de aprendizaje interactivos.
- Accesibilidad y lectura de texto en voz alta: conversión de texto a voz con control de tono para usuarios con dificultades visuales, ejecutable localmente sin depender de servicios en la nube.
- Demos y pruebas de concepto de TTS en navegador: al ser un ONNX cuantizado y compatible con WebGPU, sirve para validar pipelines de TTS en el cliente antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el archivo ONNX cuantizado ocupa 8,46 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer y probablemente en memoria compartida de CPU.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte de WebGPU para ejecución en navegador; en servidor, GPUs de gama baja como T4 o incluso CPU son suficientes por el tamaño del modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (GTX 1050 o superior, integradas recientes) e incluso en CPU.
- Opciones de despliegue: librería `kucing` (Python) cargando el ONNX; ejecución en navegador mediante WebGPU; ONNX Runtime para despliegue en servidor o edge.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede señalar que, por tamaño y enfoque, este modelo se sitúa en la categoría de TTS ligero y específico de idioma, pero no se han encontrado datos de parámetros, contexto ni benchmarks de alternativas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kucing TTS Omar Expression 0.2 | no disponible | no disponible | Apache-2.0 | Hugging Face (ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo específico de un único idioma (malayo) y de una única voz ("Omar"); no soporta otros idiomas ni cambio de hablante.
- No se documentan los datos de entrenamiento, por lo que no es posible evaluar sesgos de género, acento o registro presentes en la voz generada.
- Riesgo de alucinación no aplica en el sentido textual, pero la calidad de la prosodia y la naturalidad de los eventos sonoros no están cuantificadas en la información disponible.
- Las etiquetas de estilo y evento deben insertarse con la sintaxis exacta (`[sedih]`, `[ketawa]`, etc.); un uso incorrecto puede producir una salida sin la modulación esperada.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el modelo se distribuye como un artefacto ONNX cuantizado sin documentación sobre el proceso de entrenamiento ni sobre posibles restricciones adicionales de los datos de origen.
- La versión 0.2 solo cambia el grafo para compatibilidad con WebGPU; no hay mejoras de calidad respecto a 0.1, por lo que los defectos de la versión anterior persisten.
- No se dispone de información sobre latencia, throughput ni estabilidad en producción.

## Enlaces

- [Hugging Face: Suarify/kucing-tts-omar-expression-0.2](https://huggingface.co/Suarify/kucing-tts-omar-expression-0.2)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
