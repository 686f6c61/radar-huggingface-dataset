# omko-ai/Omko-SpeakerID-2MB-STM32N6-ONNX

## Resumen

Omko-SpeakerID-2MB-STM32N6-ONNX es un modelo de identificacion de hablante (speaker identification) publicado por omko-ai, disenado especificamente para ejecutarse en microcontroladores STM32N6 de STMicroelectronics aprovechando su NPU Neural-ART. El modelo se distribuye en formato ONNX con cuantizacion INT8 y un tamano de aproximadamente 2 MB, lo que lo situa en la categoria de modelos TinyML orientados a inferencia en el borde (edge) sobre hardware con recursos muy limitados.

El problema que resuelve es la verificacion o identificacion de locutores en tiempo real directamente en el dispositivo, sin necesidad de enviar audio a la nube. Esto es relevante para aplicaciones de privacidad, wearables, domotica por voz y sistemas embebidos donde la latencia y el consumo energetico son criticos. El modelo esta pensado para flujos de audio en streaming, lo que implica que procesa tramas de audio de forma continua.

La informacion publicada es muy limitada: no se detallan la arquitectura interna, el numero de parametros, el dataset de entrenamiento ni los resultados de benchmarks. El acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face. La licencia indicada es "ooml" (Open Omko Model License, presumiblemente una licencia propia del autor), lo que anade incertidumbre sobre las condiciones exactas de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificacion de audio para identificacion de hablante) |
| Parametros totales | no disponible (tamano de pesos ~2 MB en INT8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento de audio en streaming) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | no disponible (la identificacion de hablante es independiente del idioma en la mayoria de casos) |
| Licencia | ooml (Open Omko Model License, licencia propia) |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo. Por la categoria (speaker identification), el tamano (2 MB en INT8) y el hardware objetivo (STM32N6 con NPU Neural-ART), se trata con alta probabilidad de una red neuronal convolucional o un modelo ligero de embeddings de hablante optimizado para extraccion de caracteristicas tipo MFCC o mel-espectrograma. El modelo esta disenado para inferencia en streaming, lo que sugiere procesamiento por tramas con estado interno o ventanas deslizantes.

No se han publicado datos sobre el conjunto de entrenamiento (numero de hablantes, horas de audio, composicion del dataset), ni sobre el uso de tecnicas como RLHF, DPO o aumento de datos. Tampoco se documentan innovaciones tecnicas especificas mas alla de la optimizacion para la NPU Neural-ART del STM32N6 y la cuantizacion INT8 para reducir el tamano y el consumo.

## Capacidades

- Identificacion de hablante (speaker identification): clasifica la identidad de un locutor a partir de audio.
- Reconocimiento de hablante (speaker recognition): presumiblemente soporta tareas de verificacion o identificacion segun la etiqueta del repositorio.
- Clasificacion de audio (pipeline audio-classification): salida orientada a clases de hablante.
- Procesamiento en streaming: disenado para audio continuo en tiempo real.
- Inferencia en microcontrolador: ejecutable en STM32N6 con NPU Neural-ART, sin necesidad de GPU ni servidor.
- Integracion con OpenMV: etiquetado para el ecosistema OpenMV, lo que facilita su uso en plataformas de vision/audio embebidas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento extendido (no aplica a esta categoria).

## Casos de uso

- Control de acceso por voz en dispositivos embebidos: el modelo puede identificar al usuario autorizado a partir de su voz directamente en el STM32N6, sin enviar audio a la nube, lo que mejora la privacidad y reduce la latencia.
- Wearables y dispositivos portatiles: con 2 MB en INT8 y ejecucion sobre NPU, es adecuado para auriculares o pulseras que necesiten distinguir entre usuarios o activar funciones personalizadas por voz.
- Domotica y asistentes de voz locales: permite que un dispositivo del hogar reconozca que miembro de la familia esta hablando y adapte la respuesta o los permisos, todo en el borde.
- Sistemas de autenticacion de segundo factor: combinado con otros sensores, puede usarse como verificacion biometrica de voz en dispositivos de bajo consumo.
- Etiquetado y diarizacion ligera en grabadoras: en dispositivos de grabacion portatiles, puede marcar que tramas de audio pertenecen a un mismo hablante para post-procesado.
- Investigacion en TinyML y audio embebido: sirve como referencia para experimentar con identificacion de hablante en microcontroladores con NPU, comparando latencia y consumo frente a alternativas en CPU.
- Kioscos interactivos o juguetes: personalizacion de la interaccion segun el hablante detectado, con coste energetico minimo y sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para ejecucion en microcontrolador, no en GPU.
- GPU recomendadas: no aplica para el caso de uso objetivo; para pruebas en escritorio podria ejecutarse en CPU con ONNX Runtime, sin requisitos de GPU.
- Cabe en consumer GPU: si, pero es irrelevante; el objetivo es el STM32N6.
- Hardware objetivo: STM32N6 de STMicroelectronics con NPU Neural-ART; tambien compatible con plataformas OpenMV.
- Opciones de despliegue: ONNX Runtime (escritorio/servidor para validacion), toolchain de STMicroelectronics para STM32N6 (STM32Cube.AI / ST Edge AI), ecosistema OpenMV.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omko-SpeakerID-2MB-STM32N6-ONNX | ~2 MB INT8 | no disponible | Speaker ID en MCU | ooml | Gated en HF |
| Modelos tipo ECAPA-TDNN (p. ej. SpeechBrain) | ~20 MB+ | no aplica | Speaker verification | Apache 2.0 (segun variante) | Publicos |
| Modelos tipo x-vector (Kaldi) | ~5-10 MB | no aplica | Speaker recognition | Varía | Publicos |
| Modelos TinyML de keyword spotting | <1 MB | no aplica | Keyword spotting | Varía | Publicos |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo de omko-ai para establecer una comparacion cuantitativa con alternativas. La principal diferencia es su orientacion explicita al STM32N6 y su empaquetado ONNX INT8 listo para NPU.

## Limitaciones y advertencias

- Informacion muy escasa: no se documentan arquitectura, dataset, numero de hablantes ni metricas; evaluar su calidad real requiere probarlo.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; no es de descarga libre inmediata.
- Licencia propietaria ("ooml"): no es una licencia OSI conocida; es imprescindible revisar los terminos exactos antes de cualquier uso comercial.
- Riesgo de sesgo: al no conocer el dataset de entrenamiento, no se puede evaluar el sesgo por idioma, acento, genero, edad o calidad del microfono.
- Robustez ante ruido: sin datos publicados, se desconoce el comportamiento en entornos ruidosos o con audio de baja calidad.
- Generalizacion a hablantes no vistos: no se especifica si el modelo identifica hablantes fijos (closed-set) o admite hablantes nuevos (open-set); esto es critico para el diseno de la aplicacion.
- Dependencia de hardware: optimizado para la NPU Neural-ART del STM32N6; el rendimiento en otras plataformas puede degradarse.
- Sin benchmarks publicos: no se puede comparar objetivamente con alternativas establecidas.
- Advertencia de privacidad: la biometria de voz es un dato personal sensible; su uso en produccion requiere cumplimiento normativo (RGPD en la UE).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omko-ai/Omko-SpeakerID-2MB-STM32N6-ONNX
- Perfil del autor en Hugging Face: https://huggingface.co/omko-ai
- STM32N6 (STMicroelectronics): https://www.st.com/en/microcontrollers-microprocessors/stm32n6-series.html
- OpenMV: https://openmv.io/
- ONNX Runtime: https://onnxruntime.ai/
- ST Edge AI (STM32Cube.AI): https://www.st.com/en/development-tools/stedgeai-core.html
