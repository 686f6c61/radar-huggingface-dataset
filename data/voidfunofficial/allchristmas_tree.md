# VoidFunOfficial/allchristmas_tree

## Resumen

All Christmas Tree (EvoTree v2) es un modelo de generación de imágenes text-to-image especializado en la síntesis de árboles de Navidad a 1024x1024, desarrollado por VoidFunOfficial y publicado en Hugging Face bajo licencia Apache 2.0. No es un difusor de propósito general: su propuesta es un sistema evolutivo en el que cada árbol se codifica como una secuencia de ADN de 512 dígitos en base 8 (64 genes de 8 dígitos), de modo que el mismo ADN produce siempre exactamente el mismo árbol.

El pipeline combina Qwen3-Embedding-0.6B (texto y etiquetas), DINOv2 con registers small (imágenes de entrada), un generador de ADN de 13,7 millones de parámetros (`writer2.pt`) y un backbone SANA 0.6B afinado y empaquetado en int8 (`evotree2.pt`), seguido de un decodificador DC-AE f32c32 sin modificar. El resultado se obtiene en 8 pasos de difusión y se renderiza a 1024x1024.

Su relevancia es acotada pero singular: documenta un experimento de representación latente estructurada con cruce genético entre árboles, esteganografía de ADN en el canal de croma de la imagen guardada (resistente a compresión JPEG hasta calidad 60) y re-renderizado determinista. El repositorio ocupa 1,1 GB y se publicó el 26 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión SANA 0.6B afinada (int8) + generador de ADN `writer2.pt` + decodificador DC-AE f32c32 + encoder DINOv2 small |
| Parametros totales | No disponible de forma agregada; `writer2.pt`: 13,7 M; backbone SANA: 0,6 B; Qwen3-Embedding: 0,6 B; DINOv2 small: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantizacion | Backbone SANA empaquetado en int8; decodificador DC-AE en f32c32; no se declaran variantes GGUF |
| Idiomas soportados | No disponible (prompts de texto libre, idioma no especificado por el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`decoder.safetensors`), PyTorch `.pt` (`evotree2.pt`, `writer2.pt`), y carpeta `eye_model/` (DINOv2) |

## Arquitectura y entrenamiento

El modelo es un pipeline modular de tres fases. La entrada puede ser un prompt de texto o etiquetas, que se embeben con Qwen3-Embedding-0.6B y pasan por el `writer2.pt` (13,7 M de parámetros, generador de ADN texto-etiquetas a ADN enmascarado); o una imagen ordinaria, que pasa por `facebook/dinov2-with-registers-small` y su módulo `Reader` para extraer el ADN; o el cruce de dos árboles progenitores. El ADN resultante consta de 512 dígitos base 8 agrupados en 64 genes: los índices 0–15 codifican material, 16–31 forma, 32–47 lugar, 48–62 estilo y el gen 63 es la semilla de ruido. Tras el ADN, el módulo `Ribosome` lo transforma en tokens de condicionamiento para el backbone SANA 0.6B, que genera en 8 pasos y decodifica con DC-AE f32c32 a 1024x1024.

En el cruce genético, los genes de material se mezclan gen a gen, mientras que forma, lugar y estilo se heredan como cromosomas completos. Las tarjetas guardadas miden 1024x1216: el árbol arriba (1024x1024) y una tira de espectro debajo (1024x192) donde se incrustan los 1536 bits de ADN más un CRC32 de 32 bits en los canales de croma sin alterar la luminancia. Los objetivos de entrenamiento se destilaron de FLUX.2-klein-4B, con 4200 imágenes a 1024x1024 y 15000 a 512x512. No se declara en la información disponible si hubo RLHF, DPO ni número total de tokens de entrenamiento.

## Capacidades

- Generación text-to-image a 1024x1024 especializada en árboles de Navidad, con 8 pasos de inferencia.
- Generación condicionada por etiquetas cerradas según los cinco rasgos (material, forma, lugar, estilo y semilla de ruido).
- Extracción de ADN a partir de una foto ordinaria mediante DINOv2 y el módulo `Reader`, permitiendo re-renderizar imágenes cotidianas como árboles.
- Re-renderizado determinista: el mismo ADN produce siempre el mismo árbol.
- Cruce genético entre dos padres para producir descendencia con mezcla de material por gen y herencia completa de forma, lugar y estilo.
- Esteganografía de ADN en la tira de espectro: los 1536 bits de ADN y el CRC32 sobreviven a compresión JPEG hasta calidad 60, lo que permite recuperar el árbol exacto desde un JPEG.
- Recuperación de texto a ADN sobre palabras no vistas (39 % Top-1, 77 % Top-5 en recuperación de 30 vías).
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, visión de salida, audio ni modo thinking.

## Casos de uso

- Generación navideña bajo demanda: el modelo sintetiza un árbol coherente a 1024x1024 en 8 pasos a partir de un prompt, útil para contenido editorial o campañas que necesitan árboles con rasgos controlados (material, forma, lugar, estilo).
- Personalización a partir de una foto del usuario en aplicaciones tipo web o móvil: el módulo `Reader` con DINOv2 extrae el ADN de una imagen cotidiana y el sistema renderiza una versión árbol sin reentrenar.
- Reproducibilidad y trazabilidad de activos: al incrustar el ADN y un CRC32 en la tira de espectro, un archivo JPEG guardado permite verificar integridad y regenerar el árbol idéntico, útil en catálogos de imágenes.
- Juegos de cría genética: el cruce entre dos árboles ofrece un mecanismo de coleccionismo o breeding con reglas explícitas, fácil de integrar en un backend que gestione ADN como cadena de 512 dígitos.
- Demo interactiva con etiquetas cerradas: el espacio de cinco rasgos permite construir un selector simple sin parser de prompts complejos, con coste de inferencia bajo (1,6 s por árbol en un Apple M5 Pro).
- Docencia y experimentación sobre representaciones latentes estructuradas: el repositorio documenta un caso de ADN discreto de 512 dígitos frente a embeddings continuos, útil para estudiar condicionamiento y control de rasgos.
- Evaluación de robustness ante compresión: la capacidad de recuperar ADN en JPEG hasta calidad 60 permite estudiar esteganografía en canales de croma.

## Benchmarks y rendimiento

Precisión top-5 de vocabulario sobre imágenes de test no vistas, evaluada con un evaluador SigLIP2 independiente:

| Metrica | Material | Form | Place | Style |
|---|---|---|---|---|
| Imagenes de referencia del profesor | 76% | 74% | 90% | 68% |
| Reconstruido desde ADN | 44% | 57% | 85% | 48% |
| Intercambio de un solo cromosoma (rasgo nuevo reconocido) | 26% | 52% | 88% | 43% |
| Azar | 1% | 4% | 4% | 6% |

Otros datos reportados por el autor:
- Re-renderizado de 360 imágenes no vistas a partir de su ADN extraído: coincidencia con la imagen original en el 94 % de los casos.
- Texto a ADN sobre palabras no vistas (recuperación de 30 vías): 39 % Top-1 y 77 % Top-5 (azar: 3 % y 17 %).
- Latencia: aproximadamente 1,6 s por árbol a 1024x1024 y 6,6 s para cuatro hijos en un Apple M5 Pro.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la información disponible.

## Requisitos de hardware

- Peso en disco del repositorio: 1,1 GB (incluye `evotree2.pt` de 639 MB, `decoder.safetensors` de 318 MB, `writer2.pt` de 27 MB y `eye_model/` de 84 MB). Hay que añadir 1,1 GB de Qwen3-Embedding-0.6B descargado por separado, lo que suma unos 2,2 GB.
- VRAM estimada para inferencia: no publicada. Con un backbone SANA empaquetado en int8 de 0,6 B de parámetros, el modelo debería caber en GPUs consumer de 8 GB o menos, aunque la cifra exacta no está confirmada en la información disponible.
- GPU recomendadas: no especificadas por el autor. El único dato de rendimiento se ofrece en Apple M5 Pro (1,6 s por árbol).
- Cabe en consumer GPU: previsiblemente sí, dado el tamaño del backbone en int8 y el decodificador f32c32 de 318 MB, pero no hay confirmación explícita.
- Opciones de despliegue: el autor proporciona una aplicación web local (`server.py`) con el código de inferencia del ModelScope Studio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF.
- Latencia y throughput: 1,6 s por árbol y 6,6 s para cuatro hijos en Apple M5 Pro; no se han publicado cifras para GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| All Christmas Tree (EvoTree v2) | Difusion especializada en arboles navidenos | SANA 0.6B + 13,7 M writer + DC-AE | 1024x1024, ADN de 512 digitos | Apache 2.0 | Hugging Face + demo en ModelScope |
| SANA 0.6B 1024 (upstream) | Difusion text-to-image general | 0,6 B | 1024x1024 | Apache 2.0 | Hugging Face |
| FLUX.2-klein-4B (fuente de datos) | Difusion text-to-image general | 4 B | No disponible | Apache 2.0 | No disponible |
| Qwen3-Embedding-0.6B | Embedding de texto | 0,6 B | No disponible | Apache 2.0 | Hugging Face |

No se dispone de comparativas de rendimiento frente a otros modelos de la misma categoria; las métricas publicadas son propias y evaluadas con un evaluador SigLIP2, sin referencias externas.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo produce árboles de Navidad; no es un generador de imágenes general.
- Material es el rasgo más débil: el intercambio de material durante el cruce puede ser sutil o difícil de distinguir, con un 26 % en intercambio de un solo cromosoma frente al 52 % de forma o el 88 % de lugar.
- Deriva de prompts libres: el autor reporta casos como "shaped like a tank" que tiende a un coche pequeño y "glowing milk tea" que se inclina hacia un reloj luminoso.
- Reconstrucción desde ADN por debajo de la referencia del profesor en todos los rasgos (44 % frente a 76 % en material y 48 % frente a 68 % en estilo).
- Texto a ADN con palabras no vistas tiene un Top-1 del 39 %, insuficiente para uso sin intervención humana en recuperación semántica fina.
- La esteganografía sobrevive a JPEG hasta calidad 60; no se declara comportamiento por debajo de ese umbral ni frente a recompresión agresiva u otras transformaciones.
- La información disponible no detalla sesgos demográficos ni culturales; el dominio tampoco los hace directamente evaluables.
- Riesgo de alucinación visual: con derivas de prompt documentadas, las etiquetas cerradas son más fiables que el texto libre.
- Restricciones de licencia: Apache 2.0 en el modelo y en los upstreams declarados (SANA 0.6B, DINOv2, Qwen3-Embedding, FLUX.2-klein-4B); DC-AE es MIT. No se indican cláusulas adicionales, pero conviene verificar los términos de los modelos base por separado.
- El repositorio tiene 0 descargas y 0 likes y se publicó el 26 de diciembre de 2026: no hay validación comunitaria independiente.
- La aplicación de demo y el código de inferencia se alojan en ModelScope, no en el repositorio de Hugging Face; la disponibilidad del servicio no está garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VoidFunOfficial/allchristmas_tree
- Demo e inferencia en ModelScope Studio: https://www.modelscope.cn/studios/voidfun/allchristmas_tree
- Código de inferencia (repositorio ModelScope): https://www.modelscope.cn/studios/voidfun/allchristmas_tree.git
- Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
