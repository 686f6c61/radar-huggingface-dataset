# ppabis/Nemotron-3.5-Bolt-E4B-LiteRT-LM

## Resumen

Nemotron 3.5 Bolt E4B LiteRT-LM es una exportación cuantizada del modelo NVIDIA Nemotron 3.5 Bolt E4B en formato BF16, empaquetada para el runtime LiteRT-LM de Google. La publica el usuario ppabis (no NVIDIA) y su objetivo es permitir la ejecución del modelo en dispositivos móviles y entornos edge, en concreto en hardware Apple mediante Google AI Edge Gallery. El bundle incluye el decodificador de texto, el codificador de visión, el codificador de audio y ambos proyectores multimedia, además del tokenizer y la plantilla de chat de NVIDIA.

El interés de esta ficha reside en que demuestra una ruta práctica de despliegue on-device de un modelo multimodal de la familia Nemotron: cuantización mixta agresiva (2 bits en embeddings y proyección de salida, 4 bits en atención y MLP, 8 bits en gates y proyecciones), contexto por defecto de 1.024 tokens y una variante con decodificación especulativa (MTP) que añade un drafter INT8 entrenado desde cero contra el modelo congelado. El repositorio ocupa 11,1 GB y contiene dos bundles de aproximadamente 3,7-3,8 GB cada uno.

Es relevante ahora porque muestra cifras medidas en un iPhone 16e (entre 7,7 y 11,74 tok/s de decodificación según configuración), lo que sitúa la inferencia multimodal local en un rango usable para aplicaciones interactivas ligeras. No obstante, se trata de una exportación de terceros con validación limitada y sin benchmarks de calidad publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + codificador de visión + codificador de audio + proyectores), exportado a LiteRT-LM |
| Parametros totales | no disponible (el nombre E4B sugiere del orden de 4B, dato no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024 tokens por defecto |
| Tipos de cuantizacion | Mixta: 2 bits en embeddings de token y por capa y proyección de salida; 4 bits en pesos de atención y MLP; 8 bits en gates y proyecciones por capa; 8 bits en codificadores multimedia y proyectores; drafter MTP en INT8 |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other") |
| Formato de pesos | .litertlm (LiteRT-LM) |
| Tamano del repo | 11,1 GB |
| Tamano de cada bundle | 3,74 GB (sin MTP) / 3,84 GB (con MTP) |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 (revision 49843eed8db1f1c616c47af75cfd36e07aec0667) |
| Runtime | LiteRT-LM 0.18 / 0.19.2 |
| Descargas | 62 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Nemotron 3.5 Bolt E4B de NVIDIA, un transformer multimodal que combina un decodificador de texto con un codificador de visión y otro de audio, cada uno con su proyector correspondiente. Esta exportación no entrena el modelo base: toma el checkpoint BF16 de NVIDIA y lo convierte a grafos LiteRT-LM con una receta de cuantización mixta. El decodificador de texto usa embeddings de token y por capa, así como la proyección de salida, a 2 bits; atención y MLP a 4 bits; y gates y proyecciones por capa a 8 bits. Los dos codificadores multimedia y sus proyectores se cuantizan a 8 bits donde la receta lo permite. Se incluyen el tokenizer y la plantilla de chat originales de NVIDIA.

La innovación técnica destacable es la variante MTP (multi-token prediction): añade un verificador de cuatro posiciones y un drafter G-MTP en INT8 entrenado desde cero contra el Nemotron congelado, capaz de proponer hasta tres tokens por pasada. El bundle estándar no incluye drafter. La release almacena la proyección de vocabulario cuantizada dentro del grafo del decodificador por compatibilidad con LiteRT-LM 0.18. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card de NVIDIA, no a esta exportación.

## Capacidades

- Generación de texto y razonamiento conversacional, con plantilla de chat incluida.
- Procesamiento de visión: el bundle identifica imágenes (por ejemplo, una imagen roja sólida en la validación del mantenedor).
- Procesamiento de audio: transcripción de voz, aunque la validación reporta errores en la transcripción de un sample sintético.
- Multimodalidad nativa: texto, visión y audio en un único bundle.
- Decodificación especulativa opcional mediante el bundle MTP, con hasta tres propuestas por pasada y verificador de cuatro posiciones.
- Ejecución on-device en CPU (Linux ARM64) y GPU (iPhone 16e) a través de LiteRT-LM.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en móvil: el bundle de 3,74 GB cabe en el almacenamiento de un iPhone moderno y ofrece 10-12 tok/s de decodificación en GPU, suficiente para respuestas cortas interactivas sin enviar datos a la nube.
- Descripción de imágenes en el dispositivo: el codificador de visión integrado permite clasificar o describir imágenes capturadas por la cámara sin conexión, útil en aplicaciones de accesibilidad o inventario.
- Transcripción de audio offline: el codificador de audio posibilita notas de voz transcritas localmente; conviene validar la calidad porque la prueba del mantenedor mostró errores en la transcripción.
- Prototipado de aplicaciones edge con LiteRT-LM: el formato .litertlm y los ejemplos de CLI (`litert-lm run ... --backend cpu`) facilitan integrar el modelo en apps Android/iOS mediante Google AI Edge Gallery.
- Evaluación de cuantización mixta: investigadores pueden comparar la variante sin MTP y con MTP para medir el impacto de la decodificación especulativa en latencia y throughput en hardware móvil.
- Demos de inferencia multimodal privada: escenarios donde la confidencialidad impide usar APIs en la nube (salud, legal) y basta un contexto de 1.024 tokens para consultas puntuales.
- Pruebas de concepto en Linux ARM64: el mantenedor validó respuesta a preguntas de texto e identificación de imágenes en CPU ARM64, lo que sirve para integrar el modelo en dispositivos tipo Raspberry Pi o servidores ARM de baja potencia.

## Benchmarks y rendimiento

Datos medidos por el mantenedor en un iPhone 16e (GPU, Google AI Edge Gallery 1.0.17), con 384 tokens de prefill y 512 de decode, tres ejecuciones por bundle:

| Metrica | Sin MTP | Con MTP |
|---|---:|---:|
| Throughput medio de prefill | 122,09 tok/s | 122,42 tok/s |
| Throughput medio de decode | 10,21 tok/s | 11,74 tok/s |
| Tiempo medio hasta el primer token | 3,74 s | 3,71 s |
| Tiempo de inicialización | 14.972,01 ms | 15.755,44 ms |

Sesión previa de validación en iPhone 16e GPU con decodificación especulativa desactivada:

| Metrica | iPhone 16e GPU |
|---|---:|
| Throughput medio de decode | 7,7 tok/s |
| Throughput de prefill | 50,9 tok/s |
| Tiempo hasta el primer token | 4.937 ms |
| RAM reportada en uso | 1,50 GB |

El bundle MTP decodificó aproximadamente un 15 % más rápido en la comparativa del mantenedor, quien advierte de variación entre ejecuciones y sospecha de throttling térmico. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: alrededor de 1,5 GB de RAM reportada en uso durante la validación en iPhone 16e GPU; el tamaño en disco de cada bundle es de 3,74-3,84 GB.
- GPU recomendadas: GPU integrada del iPhone 16e (validada); no hay datos para A100, H100 o RTX 4090 en la información disponible.
- ¿Cabe en GPU consumer? El modelo está pensado para dispositivos móviles y edge; no se documenta su ejecución en GPUs de escritorio.
- Opciones de despliegue: LiteRT-LM 0.18 y 0.19.2 (CLI `litert-lm run`), Google AI Edge Gallery en iOS; backend CPU en Linux ARM64 y backend GPU en iPhone.
- Latencia y throughput: 7,7-11,74 tok/s de decode según configuración y sesión; TTFT de 3,7-4,9 s; prefill de 50,9-122,42 tok/s. La inicialización tarda entre 15 y 16 segundos.
- Integración DFlash: pendiente según el mantenedor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 Bolt E4B LiteRT-LM (esta ficha) | no disponible (familia E4B) | 1.024 tokens | .litertlm / LiteRT-LM | openmdw-1.1 | Hugging Face, 62 descargas |
| NVIDIA Nemotron 3.5 Bolt E4B BF16 (base) | no disponible (familia E4B) | no disponible | safetensors / BF16 | openmdw-1.1 | Hugging Face (NVIDIA) |
| Otras exportaciones LiteRT-LM de la familia Gemma | no disponible | no disponible | .litertlm / LiteRT-LM | según modelo | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada; la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Es una exportación de terceros (ppabis), no oficial de NVIDIA; la validación la realiza el mantenedor y es limitada.
- Contexto por defecto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- La cuantización mixta a 2-4 bits puede degradar la calidad respecto al checkpoint BF16 original; no hay benchmarks de calidad publicados que lo cuantifiquen.
- La transcripción de audio mostró errores en la prueba del mantenedor con un sample sintético.
- El rendimiento medido presenta variación entre ejecuciones y posible throttling térmico; las cifras de un único dispositivo no son extrapolables.
- El checksum, el estado del toggle de especulación y el uso de RAM no se reportaron en la comparativa MTP frente a no-MTP.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; la model card la etiqueta como "other".
- Idiomas soportados no documentados; no se puede garantizar calidad en castellano.
- Riesgo de alucinación inherente a modelos de este tamaño, agravado por la cuantización agresiva.
- La integración DFlash está pendiente y la compatibilidad se limita a LiteRT-LM 0.18/0.19.2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ppabis/Nemotron-3.5-Bolt-E4B-LiteRT-LM
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Google AI Edge Gallery: no disponible enlace directo en la información proporcionada
- LiteRT-LM: no disponible enlace directo en la información proporcionada
