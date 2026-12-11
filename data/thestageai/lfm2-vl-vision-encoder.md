# TheStageAI/lfm2-vl-vision-encoder

## Resumen

TheStageAI/lfm2-vl-vision-encoder es un componente aislado del modelo de vision-lenguaje LFM2-VL-450M de Liquid AI: concretamente, la torre de vision (image encoder) empaquetada y comprimida por TheStage AI para su ejecucion en dispositivos Apple (iOS, macOS) y Android con Qualcomm Snapdragon. No es un modelo generativo: convierte una imagen RGB en los tokens visuales que posteriormente consume el modelo de lenguaje de LFM2-VL. Por tanto, no responde preguntas ni produce texto por si mismo.

El paquete se distribuye en formato CoreML y en formato propietario para el SDK de Android, con dos variantes de calidad (`high` y `medium`). Procesa la imagen en mosaicos (tiles) de 512 x 512 con patch size de 16, hasta 10 mosaicos mas una miniatura, y genera entre 64 y 256 tokens visuales por mosaico. El repositorio ocupa 1,8 GB e incluye binarios cifrados que solo pueden abrirse a traves del SDK de TheStage, previa obtencion de un token de acceso en app.thestage.ai.

Es relevante para desarrolladores que quieran ejecutar inferencia multimodal completamente en el dispositivo (on-device) sin depender de la nube, especialmente en el ecosistema Apple Silicon y en telefonos Snapdragon 8 Gen 3. Conviene advertir que la propia model card indica que este repositorio es una exportacion temprana solo del encoder y que las versiones actuales del SDK no lo cargan: para preguntas sobre imagenes debe usarse el paquete completo TheStageAI/LFM2.5-VL-450M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de vision de un VLM (LFM2-VL); empaquetado CoreML / SDK propietario |
| Parametros totales | no disponible (corresponde al vision tower de LFM2-VL-450M; el dato exacto del encoder no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (es un encoder de imagen, no un modelo de lenguaje) |
| Tipos de cuantizacion | variantes `high` y `medium` (niveles de compresion definidos por TheStage AI; no se detallan bits) |
| Idiomas soportados | no disponible (componente no linguistico) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | CoreML (Apple) y formato propietario del SDK Android (Snapdragon 8 Gen 3, `qualcomm_sm8650`, `v75`) |
| Entrada | Imagen RGB, mosaicos de 512 x 512, patch size 16, hasta 10 mosaicos + miniatura |
| Salida | 64 a 256 tokens visuales por mosaico |
| Modelo base | LiquidAI/LFM2-VL-450M (relacion: quantized) |
| Tamano del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo nuevo: es una compresion y empaquetado del vision tower del LFM2-VL-450M de Liquid AI, orientado a inferencia on-device. La arquitectura subyacente es la del encoder visual de LFM2-VL, que divide la imagen en mosaicos de 512 x 512 con patch size de 16 y produce entre 64 y 256 tokens visuales por mosaico, ademas de procesar una miniatura global. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ya que esos detalles pertenecen al modelo original y no se reproducen en esta ficha.

La innovacion tecnica del paquete es la conversion a formatos nativos de dispositivo: CoreML para Apple Silicon (macOS/iOS) y un formato propietario para el SDK de Android sobre Qualcomm Snapdragon 8 Gen 3. Los binarios se distribuyen cifrados y son descargados, cacheados y abiertos por el SDK de TheStage; no estan pensados para cargarse directamente. Existen dos variantes (`high` y `medium`) que permiten intercambiar calidad de representacion visual por coste computacional.

## Capacidades

- Extraccion de caracteristicas visuales: convierte imagenes RGB en tokens visuales consumibles por el modelo de lenguaje de LFM2-VL.
- Procesamiento por mosaicos: maneja hasta 10 mosaicos de 512 x 512 mas una miniatura, util para imagenes de alta resolucion.
- Ejecucion on-device: inferencia completamente local en Apple Silicon (macOS/iOS) y Android con Snapdragon 8 Gen 3.
- Dos niveles de calidad (`high` y `medium`) para ajustar precision y coste.
- No genera texto, no responde preguntas y no soporta tool calling ni razonamiento multi-paso por si mismo.
- No dispone de capacidades multilingues propias (es un componente no linguistico).
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Pipeline multimodal on-device: usar este encoder para preprocesar imagenes localmente y alimentar el modelo de lenguaje de LFM2-VL, evitando enviar imagenes a la nube por privacidad.
- Aplicaciones iOS/macOS con CoreML: integrar la variante `high` en una app nativa para extraer caracteristicas de imagen antes de tareas de descripcion o clasificacion.
- Aplicaciones Android en Snapdragon 8 Gen 3: emplear el build `qualcomm_sm8650` para extraccion de caracteristicas visuales en dispositivos moviles de gama alta.
- Prototipado de sistemas de vision-lenguaje: usar el encoder como bloque aislado para experimentar con representaciones visuales sin cargar el VLM completo.
- Preprocesamiento de documentos escaneados: los mosaicos de 512 x 512 permiten procesar paginas de alta resolucion en fragmentos manejables.
- Evaluacion comparativa de variantes: comparar `high` frente a `medium` para medir el impacto en calidad frente a latencia en un dispositivo concreto.
- Investigacion en eficiencia on-device: analizar el comportamiento de un vision tower comprimido en hardware movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: no disponible de forma explicita; el repositorio ocupa 1,8 GB y el encoder se ejecuta en memoria unificada en Apple Silicon y en RAM del dispositivo en Android.
- Apple: ejecucion en Apple Silicon (macOS/iOS) mediante CoreML; variantes `high` y `medium`.
- Android: Snapdragon 8 Gen 3 (codigo `qualcomm_sm8650`, `v75`) con el SDK de Android de TheStage en su formato temprano (sdk-0.1).
- GPU de escritorio (A100, H100, RTX 4090): no aplica; el paquete esta orientado a dispositivos, no a servidores.
- Opciones de despliegue: SDK de TheStage para Apple (github.com/TheStageAI/AppleSDK) y para Android (github.com/TheStageAI/AndroidSDK); requiere token de acceso de app.thestage.ai pasado a `initialize`.
- vLLM, llama.cpp, Ollama o TGI: no soportados para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TheStageAI/lfm2-vl-vision-encoder | Vision encoder on-device (CoreML/Android) | no disponible (deriva de LFM2-VL-450M) | no aplica | LFM Open License v1.0 | Cifrado, via SDK de TheStage |
| LiquidAI/LFM2-VL-450M | VLM completo | 450M (aprox.) | no disponible | LFM Open License v1.0 | Hugging Face |
| TheStageAI/LFM2.5-VL-450M | VLM completo on-device con encoder propio | 450M (aprox.) | no disponible | LFM Open License v1.0 | Via SDK de TheStage (recomendado por el autor) |

## Limitaciones y advertencias

- No es un modelo generativo: solo produce tokens visuales; no responde preguntas ni genera texto.
- La model card indica que este repositorio es una exportacion temprana solo del encoder y que las versiones actuales del SDK no lo cargan; para uso real debe emplearse TheStageAI/LFM2.5-VL-450M.
- Los binarios estan cifrados y requieren token de acceso y el SDK de TheStage; no pueden cargarse directamente.
- Dependencia de plataforma: solo Apple (CoreML) y Android con Snapdragon 8 Gen 3 en el formato sdk-0.1; no hay soporte para GPU de servidor ni para otros runtimes.
- Licencia LFM Open License v1.0: es necesario revisar sus terminos para uso comercial, ya que no es una licencia permisiva estandar.
- No es una release oficial de Liquid AI; el mantenimiento y soporte dependen de TheStage AI.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (no aplica al encoder) ni cobertura de idiomas.
- El rendimiento real y la calidad de los tokens visuales de las variantes `high` y `medium` no estan documentados con metricas publicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TheStageAI/lfm2-vl-vision-encoder
- Modelo original: https://huggingface.co/LiquidAI/LFM2-VL-450M
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2-VL-450M/blob/main/LICENSE
- Modelo completo recomendado: https://huggingface.co/TheStageAI/LFM2.5-VL-450M
- Plataforma TheStage: https://app.thestage.ai
- SDK Apple: https://github.com/TheStageAI/AppleSDK
- SDK Android: https://github.com/TheStageAI/AndroidSDK
- Documentacion: https://docs.thestage.ai
- Coleccion de modelos on-device: https://huggingface.co/collections/TheStageAI/ios-android-sdk-69a17f4744db23e25ab48be5
- X (TheStageAI): https://x.com/TheStageAI
- Contacto: contact@thestage.ai
