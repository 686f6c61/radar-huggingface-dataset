# Valerois/Refraction-Stellar-27B-GGUF

## Resumen

Refraction Stellar 27B es un ajuste fino (finetune) del modelo base Qwen/Qwen3.8-27B, publicado por el usuario Valerois bajo licencia Apache 2.0. Está orientado a la generación de código, la construcción de páginas interactivas y el trabajo con escenas 3D, con un enfoque particular en Three.js y Canvas. Se distribuye exclusivamente en formato GGUF para llama.cpp, con un archivo principal cuantizado IQ3-Mix de 11,59 GiB que, según el autor, cabe en una GPU Tesla T4 de 16 GB.

El modelo incorpora una cabeza de predicción multi-token (MTP) integrada que actúa como borrador especulativo, acelerando la decodificación entre 2,08× y 2,44× según GPU y ventana de contexto. Además, se ofrece un archivo de visión separado (mmproj F16 de 885 MiB) que permite entrada de imagen y texto, aunque el codificador visual y los pesos de proyección no han sido reentrenados. El contexto máximo es de 128K tokens, con configuraciones recomendadas de 96K para decodificación rápida y 32K cuando se usa entrada de imagen.

Con 27.320.697.856 parámetros totales y soporte declarado para inglés y turco, el modelo se posiciona como una opción práctica para desarrolladores que necesitan generar código de frontend y escenas 3D en hardware de gama media, aunque su ecosistema de benchmarks publicados es prácticamente inexistente y su adopción en Hugging Face es nula en el momento de la ficha (0 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.8-27B) con cabeza de predicción multi-token (MTP) para decodificación especulativa |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 128K tokens (96K recomendado con MTP, 32K con visión) |
| Tipos de cuantizacion | IQ3-Mix (archivo principal publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (en), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); archivo de visión mmproj F16 separado |

## Arquitectura y entrenamiento

El modelo parte del transformer Qwen/Qwen3.8-27B y se ajusta mediante finetune sobre una mezcla de datasets declarada en la model card. Entre ellos figuran colecciones orientadas a código y razonamiento (nvidia/OpenCodeReasoning, open-thoughts/OpenThoughts3-1.2M), a desarrollo frontend y Three.js (gamansai/Alpha-WebDesign-Pro-60h, ccore/ThreeJS-3D-Scenes-v2, liumindmind/Fable-Kawaii-3D-ThreeJS, glyphsoftware/opus-4.6-frontend-development), a scripting de Blender (ShubhamRasal/halo-blender-bpy-sft), a razonamiento en turco (barandinho/turkish-reasoning-distilled-sft) y a destilaciones de modelos de razonamiento (angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k, r0b0tlab/qwen3.8-max-glm5.2-kimi-k3-distillation). No se especifican el número total de tokens de entrenamiento, la composición exacta de la mezcla ni si hubo fases de RLHF o DPO.

La innovación técnica destacable es la cabeza MTP embebida, que propone hasta cuatro tokens por paso y permite decodificación especulativa sin descargar un modelo borrador adicional. El autor reporta aceleraciones de 2,08× en T4 y 2,39–2,44× en RTX PRO 6000 Blackwell, y hasta 4,08× con ocho tokens de borrador y 130.037 tokens de entrada. El archivo de visión reutiliza el codificador y la proyección originales sin reentrenamiento, por lo que la capacidad visual es de compatibilidad, no de especialización.

## Capacidades

- Generación de código en múltiples lenguajes, con énfasis en Python, TypeScript, HTML y JavaScript.
- Construcción de páginas interactivas y dashboards con Canvas y HTML/CSS.
- Generación de escenas 3D con Three.js, incluyendo shaders y geometría de baja poligonización.
- Scripting para Blender mediante bpy.
- Razonamiento multi-paso y modo de razonamiento extendido (etiquetas think), heredado del ajuste sobre destilaciones de modelos de razonamiento.
- Entrada de imagen y texto (image-text-to-text) mediante el archivo mmproj separado, orientada a OCR, consulta de tablas y reconocimiento de objetos.
- Capacidades multilingües limitadas a inglés y turco.
- Soporte de contexto largo de hasta 128K tokens.
- Decodificación especulativa integrada mediante cabeza MTP.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes: no disponible en la información proporcionada.

## Casos de uso

- Generación de dashboards y visualizaciones de datos: el modelo puede producir HTML y Canvas autónomos a partir de un brief de diseño, como demuestra el ejemplo "Parallax" del autor, renderizado en Chromium sin modificaciones.
- Prototipado de escenas 3D en Three.js: adecuado para generar geometría, materiales y shaders en escenas interactivas, con capacidad de corregir errores a partir del mensaje de error del navegador, como en el ejemplo del vertex shader no declarado.
- Automatización de scripting en Blender: el ajuste sobre halo-blender-bpy-sft permite generar scripts bpy para tareas de modelado y renderizado.
- Asistencia a desarrolladores frontend: generación de componentes HTML, CSS y TypeScript en un flujo de trabajo con contexto largo para mantener coherencia en proyectos extensos.
- Extracción de información de capturas de pantalla: con el archivo de visión, el modelo responde preguntas simples de OCR y consulta de tablas sobre imágenes, útil para tareas de documentación o verificación.
- Razonamiento asistido en turco e inglés: útil para equipos bilingües que necesitan explicaciones paso a paso en ambos idiomas.
- Inferencia en hardware de gama media: al caber en una T4 de 16 GB con cuantización IQ3-Mix, permite desplegar un modelo de 27B en entornos con VRAM limitada, con decodificación acelerada por MTP.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad de decodificación, no de calidad en benchmarks estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos de throughput disponibles.

| GPU | Ventana | Estándar (tok/s) | MTP ×4 (tok/s) | Aceleración |
|---|---:|---:|---:|---:|
| Tesla T4 · 16 GB | 96K | 10,14 | 21,12 | 2,08× |
| RTX PRO 6000 Blackwell Server Edition | 96K | 85,16 | 203,59 | 2,39× |
| RTX PRO 6000 Blackwell Server Edition | 128K | 83,65 | 203,90 | 2,44× |

| Tokens de entrada | Estándar | MTP ×4 | MTP ×8 |
|---:|---:|---:|---:|
| 549 | 84,8 | 205,6 | 195,7 |
| 32.805 | 53,3 | 171,3 | 165,6 |
| 65.573 | 38,5 | 130,6 | 121,6 |
| 97.317 | 30,6 | 113,0 | 114,7 |
| 130.037 | 25,1 | 97,2 | 102,2 |

En T4 con ventana de 96K y MTP ×4, la misma petición de parser alcanzó 14,04 tok/s tras 97.317 tokens de entrada. El pico de memoria muestreado en T4 con MTP a 96K fue de 14.083 MiB. No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,59 GiB para el archivo IQ3-Mix; con MTP y ventana de 96K el pico medido en T4 es de 14.083 MiB.
- GPU recomendadas: Tesla T4 de 16 GB (probada), RTX PRO 6000 Blackwell Server Edition (probada). Otras GPU consumer no se mencionan explícitamente.
- Cabe en GPU consumer: sí, al menos en T4 de 16 GB; si la GPU también alimenta una pantalla, el autor recomienda reducir el contexto a 65.536 tokens.
- Opciones de despliegue: llama.cpp (versión b13171 o superior) mediante `llama-server`. No se mencionan vLLM, TGI, Ollama ni otros backends.
- Latencia y throughput: 10,14 tok/s estándar y 21,12 tok/s con MTP ×4 en T4 a 96K; 85,16 y 203,59 tok/s respectivamente en RTX PRO 6000 Blackwell a 96K.
- Para visión: añadir el archivo mmproj F16 de 885 MiB junto al modelo principal y usar contexto de 32K.
- CUDA es el backend probado; otros backends pueden comportarse de forma distinta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Refraction Stellar 27B | 27,3B | 128K | Apache 2.0 | GGUF | Finetune de Qwen3.8-27B; MTP integrado; visión vía mmproj |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | no disponible | no disponible | Modelo base del que deriva; sin datos de rendimiento en la información |
| Alternativas de 27B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría. Los datos del modelo base Qwen3.8-27B no se detallan en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) que permitan evaluar el rendimiento real frente a alternativas.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, lo que implica ausencia de validación comunitaria.
- El ajuste se ha realizado sobre datasets de destilación de modelos propietarios (Claude Opus 4.6/4.7, entre otros), lo que puede plantear dudas sobre los términos de uso de esos datos.
- La licencia es Apache 2.0, lo que permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El soporte multilingüe se limita a inglés y turco; no se declaran otros idiomas.
- La capacidad de visión es de compatibilidad, no de especialización: el codificador y la proyección no se han reentrenado y solo se valida con preguntas simples de OCR, tablas y reconocimiento de objetos.
- Riesgo de alucinación inherente a los modelos de lenguaje; el autor advierte explícitamente que se revise el código generado antes de ejecutarlo.
- En T4, la decodificación especulativa con 128K de contexto agota la memoria durante la generación; se recomienda desactivar MTP en ese caso.
- El contexto incluye prompt, razonamiento y respuesta, por lo que debe reservarse espacio para la salida.
- Solo se ha probado el backend CUDA; otros backends pueden presentar comportamientos distintos.
- El modelo requiere una versión específica de llama.cpp (b13171) y conservar la plantilla de chat embebida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valerois/Refraction-Stellar-27B-GGUF
- Archivo principal IQ3-Mix: https://huggingface.co/Valerois/Refraction-Stellar-27B-GGUF/resolve/main/Refraction-Stellar-27B-IQ3-Mix.gguf
- Archivo de visión mmproj F16: https://huggingface.co/Valerois/Refraction-Stellar-27B-GGUF/resolve/main/mmproj-Stellar-27B-F16.gguf
- Release de llama.cpp b13171: https://github.com/ggml-org/llama.cpp/releases/tag/b13171
- Modelo base Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Mediciones de decodificación: https://huggingface.co/Valerois/Refraction-Stellar-27B-GGUF/blob/main/measurements/decode.json
- Mediciones de contexto: https://huggingface.co/Valerois/Refraction-Stellar-27B-GGUF/blob/main/measurements/context.json
- Mediciones de visión: https://huggingface.co/Valerois/Refraction-Stellar-27B-GGUF/blob/main/measurements/vision.json
- Entradas de visión: https://huggingface.co/Valerois/Refraction-Stellar-27B-GGUF/tree/main/measurements/vision-inputs
