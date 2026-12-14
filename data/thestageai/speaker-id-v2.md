# TheStageAI/speaker-id-v2

## Resumen

Speaker ID v2 es un artefacto de inferencia para reconocimiento de hablante (speaker recognition) distribuido por TheStageAI como parte de su SDK para Apple. No se trata de un modelo con pesos abiertos en el sentido habitual: el repositorio contiene un paquete CoreML cifrado, empaquetado en un archivo `.thestage` protegido con contrasena y ligado a un bundle concreto, que el SDK descifra y ejecuta en el dispositivo. El modelo subyacente es `PalabraAI/redimnet2`, checkpoint `b0-vox2-lm.pt`, una red de embeddings de hablante derivada de la familia ReDimNet.

La relevancia de esta ficha es acotada: el repositorio no expone pesos, no documenta la arquitectura interna ni el proceso de entrenamiento, y no publica metricas de evaluacion. Su interes practico reside en que ejemplifica el patron de distribucion de modelos "on-device" para el ecosistema Apple, donde el binario se entrega cifrado y solo es utilizable a traves del SDK propietario. Para un desarrollador que evalue alternativas de identificacion de hablante en iOS o macOS, esto implica dependencia de un proveedor y ausencia de verificabilidad del artefacto.

El modelo genera embeddings de hablante (speaker embeddings) a partir de audio, que despues se comparan por similitud coseno para tareas de verificacion o identificacion. El tamano del repositorio es de 0.0 GB segun los metadatos, lo que sugiere que el contenido real se sirve desde la revision `v1.5` o que los metadatos no reflejan el peso del archivo cifrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet (modelo base `PalabraAI/redimnet2`, checkpoint `b0-vox2-lm.pt`); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings de audio, no de texto) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye como motores CoreML cifrados (QLPA) |
| Idiomas soportados | no disponible (el reconocimiento de hablante es independiente del idioma en la mayoria de casos, pero no se documenta) |
| Licencia | no disponible |
| Formato de pesos | CoreML cifrado dentro de archivo `.thestage` (no se distribuyen safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es ReDimNet, una familia de redes neuronales para extraccion de embeddings de hablante. El checkpoint referenciado, `b0-vox2-lm`, sugiere un modelo de la variante "b0" entrenado sobre VoxCeleb2, con el sufijo `lm` que en la nomenclatura de ReDimNet suele indicar un cabezal de clasificacion o una variante de entrenamiento con margen (large margin). No se dispone de informacion sobre el numero de tokens de audio, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos, discriminacion angular o fine-tuning especifico.

La innovacion tecnica destacable no esta en el modelo sino en el empaquetado: TheStageAI distribuye motores CoreML cifrados con QLPA (un esquema de cifrado ligado al bundle) que el SDK descifra en tiempo de ejecucion. Esto impide la inspeccion del artefacto y ata su uso al SDK propietario version 1.5.0 o superior. No se documenta si el modelo se ha cuantizado (por ejemplo, a int8 o float16) para su ejecucion en Neural Engine, ni si se ha aplicado poda o destilacion respecto al checkpoint original.

## Capacidades

- Extraccion de embeddings de hablante a partir de audio, orientada a tareas de verificacion (1:1) e identificacion (1:N).
- Ejecucion on-device en plataformas Apple mediante CoreML, con integracion en el pipeline `SpeakerIDPipeline` del SDK.
- Descarga y descifrado automatico del bundle por parte del SDK, sin gestion manual de claves por parte del desarrollador.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling: el modelo es exclusivamente de representacion de audio.
- No se documenta soporte multilingue explicito ni deteccion de idioma.
- No se documentan modos especiales (thinking, streaming, diarizacion) mas alla de lo que ofrezca el SDK.

## Casos de uso

- Verificacion de identidad por voz en apps iOS: el modelo genera un embedding del audio capturado y se compara por similitud coseno contra el embedding de referencia del usuario, todo en el dispositivo sin enviar audio a un servidor.
- Desbloqueo o autenticacion secundaria en apps sensibles: como factor adicional junto a biometria facial o PIN, aprovechando que el procesamiento es local y no requiere conectividad.
- Diarizacion en grabaciones de reuniones: combinando los embeddings por segmento con un clustering (por ejemplo, agglomerative clustering) para etiquetar quien habla en cada tramo de una transcripcion.
- Personalizacion de asistentes de voz: identificar al hablante para cargar perfiles, preferencias o historial de conversacion sin pedir seleccion manual.
- Moderacion y control parental en apps infantiles: detectar si el hablante registrado es un adulto o un menor y ajustar el contenido en consecuencia.
- Analisis forense de audio en entornos controlados: comparar muestras de voz para tareas de verificacion, siempre con las cautelas legales y de consentimiento aplicables.
- Filtrado de ruido de fondo en llamadas: usar el embedding para distinguir la voz del usuario principal de voces secundarias y aplicar supresion selectiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de EER (equal error rate), minDCF, accuracy de identificacion ni latencia de inferencia. Tampoco se comparan resultados con el checkpoint original de ReDimNet, por lo que no es posible verificar si el empaquetado CoreML introduce perdida de precision.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en hardware Apple (Neural Engine, GPU o CPU) mediante CoreML, no en GPUs NVIDIA.
- Dispositivos recomendados: iPhone y iPad con chip A12 Bionic o superior, y Mac con chip Apple Silicon (M1 o posterior) para aprovechar el Neural Engine.
- Cabe en dispositivos de consumo: si, por diseno; es un modelo "on-device" pensado para moviles y portatiles Apple.
- Opciones de despliegue: exclusivamente a traves de TheStage Apple SDK 1.5.0 o superior, que descarga y descifra el bundle. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. No se documenta el coste por inferencia ni el tamano del embedding resultante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TheStageAI/speaker-id-v2 | no disponible | no aplica | no disponible | no disponible | Solo via SDK propietario, artefacto cifrado |
| PalabraAI/redimnet2 (upstream) | no disponible | no aplica | no disponible | no disponible | Pesos en GitHub, checkpoint `b0-vox2-lm.pt` |
| pyannote/embedding | no disponible | no aplica | EER publicados en su model card | MIT (habitual en pyannote) | Pesos abiertos en Hugging Face |
| speechbrain/spkrec-ecapa-voxceleb | no disponible | no aplica | EER publicados en su model card | Apache 2.0 | Pesos abiertos en Hugging Face |

La comparativa es limitada porque TheStageAI no publica parametros, licencia ni metricas. Frente a alternativas abiertas como pyannote o SpeechBrain, la ventaja de speaker-id-v2 es la integracion CoreML y el cifrado ligado al bundle; la desventaja es la falta de transparencia y la dependencia total del SDK.

## Limitaciones y advertencias

- Ausencia total de informacion sobre licencia: no se puede determinar si el uso comercial esta permitido, lo que es un bloqueante para produccion.
- El artefacto esta cifrado y ligado al bundle: no es inspeccionable, no se puede auditar ni modificar, y su uso queda atado a la version del SDK (1.5.0 o superior).
- No se publican metricas de precision, EER ni robustez ante ruido, lo que impide evaluar su idoneidad frente a alternativas abiertas.
- Riesgo de sesgo por hablante: los modelos entrenados en VoxCeleb2 suelen tener peor rendimiento con voces infantiles, ancianas, con acento marcado o con audio telefónico de baja calidad; no se documenta ningun analisis al respecto.
- Riesgo de alucinacion en el sentido de falsos positivos: en verificacion 1:1, un umbral mal calibrado puede aceptar hablantes distintos; no se documentan umbrales recomendados.
- Limitaciones de idioma: no se especifica si el modelo es independiente del idioma o si esta sesgado hacia el ingles, dado el origen de VoxCeleb.
- Dependencia de proveedor: la migracion a otra solucion implica reescribir la integracion con el SDK.
- El repositorio muestra 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que sugiere que el contenido real esta en la revision `v1.5` y que la adopcion publica es practicamente nula.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TheStageAI/speaker-id-v2
- Revision del bundle v1.5: https://huggingface.co/TheStageAI/speaker-id-v2/tree/v1.5/subscription/macos_ios
- Modelo base ReDimNet (PalabraAI): https://github.com/PalabraAI/redimnet2
- Bundle anterior del SDK (v1.4): https://huggingface.co/TheStageAI/redimnet2
