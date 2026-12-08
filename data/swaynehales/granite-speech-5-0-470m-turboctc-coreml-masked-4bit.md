# swaynehales/granite-speech-5.0-470m-turboctc-coreml-masked-4bit

## Resumen

Granite Speech 5.0 470M TurboCTC CoreML masked 4-bit es una conversion no oficial al formato Core ML del modelo de reconocimiento automatico del habla (ASR) `ibm-granite/granite-speech-5.0-470m-turboctc` de IBM, publicada por el usuario swaynehales. El modelo original es un sistema CTC de 470 millones de parametros basado en 16 bloques conformer, disenado para transcripcion multilingue con puntuacion y mayusculas nativas. Esta version concreta aplica cuantizacion de pesos lineales a 4 bits y anade una entrada de longitud valida (`valid_frames`) que reproduce las mascaras de atencion y padding de IBM, pensada para inferencia en dispositivo en Macs con Apple Silicon.

La relevancia de esta ficha reside en que permite ejecutar un modelo ASR multilingue de tamano medio de forma totalmente local en hardware de consumo Apple, sin depender de servicios en la nube. El paquete ocupa unos 0,3 GB en el repositorio, lo que lo hace adecuado para aplicaciones de escritorio, transcripcion offline y prototipos de privacidad estricta. No obstante, el propio autor advierte de que la cuantizacion a 4 bits sacrifica precision frente a la version de 8 bits, especialmente en portugues y en grabaciones largas.

Se trata de una release multilingue (21 de octubre de 2026) que cubre ingles, frances, aleman, espanol, portugues, italiano y japones. La licencia del modelo base es Apache 2.0, lo que permite uso comercial y redistribucion con las obligaciones habituales de atribucion y aviso de cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer CTC (16 bloques conformer) con atencion por bloques sobre 128 frames y submuestreo temporal 8x (100 Hz a 12.5 Hz) |
| Parametros totales | 470 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 frames de entrada (padding fijo); el modelo procesa audio de hasta 286,5 s en una sola pasada segun las pruebas del autor |
| Tipos de cuantizacion | 4-bit (pesos lineales); existe variante 8-bit y fp16 en otros repositorios del mismo autor |
| Idiomas soportados | Ingles, frances, aleman, espanol, portugues, italiano, japones (multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (programa de forma fija, `model_type` `granite_speech5_coreml_ctc_masked`) |
| Cabecera de salida | BPE multilingue de 16.384 tokens |
| Entrada adicional | `valid_frames` (int32 [1]) para enmascaramiento de padding |
| Salida adicional | `valid_output_frames` (int32 [1]) = floor(valid_frames / 4) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura conformer con 16 bloques entrenados mediante CTC (Connectionist Temporal Classification), con una cabeza BPE multilingue de 16.384 tokens. Aplica submuestreo temporal de factor 8, pasando de 100 Hz a 12,5 Hz, y utiliza atencion por bloques sobre ventanas de 128 frames. Incorpora CTC auto-condicionado desde la capa intermedia (self-conditioned CTC), una tecnica que realimenta las predicciones intermedias para estabilizar el entrenamiento y mejorar la convergencia. El total de parametros es de 470 millones.

La conversion a Core ML mantiene la estructura del modelo pero la empaqueta como un programa de forma fija que procesa 16.384 frames con padding de ceros y aplica cuatro pasos de enmascaramiento equivalentes a los de IBM: tras la proyeccion de entrada, sobre las claves de atencion, antes de cada convolucion depthwise y reduciendo la longitud a la mitad tras cada capa de submuestreo. La cuantizacion a 4 bits afecta a los pesos lineales. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que esos datos pertenecen a la model card original de IBM y no se detallan en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla multilingue en siete idiomas: ingles, frances, aleman, espanol, portugues, italiano y japones.
- Puntuacion y mayusculas nativas, incluyendo el punto final de frase y el signo `。` en japones.
- Procesamiento de audio largo en una sola pasada (hasta 286,5 s en las pruebas del autor) gracias al esquema de enmascaramiento por longitud valida.
- Manejo correcto de padding mediante la entrada `valid_frames`, lo que evita artefactos en el texto generado por frames de relleno.
- Transcripcion con diferencias de palabra o caracter muy bajas frente a la inferencia oficial de IBM en varios idiomas (ver seccion de benchmarks).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, vision ni audio generativo; su unica salida es la transcripcion.

## Casos de uso

- Transcripcion offline en macOS: el paquete Core ML se ejecuta de forma nativa en Apple Silicon, permitiendo dictado y transcripcion de reuniones sin conexion y sin enviar audio a terceros.
- Aplicaciones de privacidad estricta: al residir el modelo en el dispositivo, cumple requisitos de RGPD y de sectores regulados donde el audio no puede salir del equipo del usuario.
- Subtitulado local de video: con capacidad de procesar clips de hasta casi cinco minutos en una pasada, puede generar subtitulos en varios idiomas para contenido grabado.
- Asistentes de voz de escritorio: integrado en apps nativas de macOS, sirve como motor ASR para comandos y dictado en ingles, espanol, frances, aleman, italiano, portugues y japones.
- Prototipado rapido de pipelines ASR: al ocupar solo 0,3 GB y cargarse con Core ML, es adecuado para pruebas de concepto en portatiles Apple sin GPU dedicada.
- Investigacion en cuantizacion: sirve como referencia para estudiar el impacto de 4 bits frente a 8 bits y fp16 en tareas CTC multilingues, con metricas publicadas por el autor.
- Herramientas de accesibilidad: transcripcion en tiempo real o diferida para personas con discapacidad auditiva en entornos sin conectividad.

## Benchmarks y rendimiento

El autor publica diferencias de palabra o caracter en porcentaje (normalizadas; menor es mejor) medidas a traves de la ruta Python del paquete, comparando con su propia fp16 enmascarada, su 8-bit enmascarada y la inferencia oficial de IBM:

| Conjunto (clips) | vs fp16 enmascarada | vs 8-bit enmascarada | vs inferencia oficial IBM |
|---|---:|---:|---:|
| LibriSpeech en (73) | 1,11 | 1,20 | 1,11 |
| FLEURS fr (10) | 2,33 | 2,33 | 2,33 |
| FLEURS de (10) | 0,41 | 0,41 | 0,41 |
| FLEURS es (10) | 0,86 | 1,72 | 0,86 |
| FLEURS pt (10) | 6,59 | 6,23 | 6,59 |
| FLEURS it (10) | 1,70 | 2,13 | 1,70 |
| FLEURS ja (10, CER) | 2,50 | 2,50 | 2,50 |
| Audio largo (5 clips con politica emparejada; el clip de 286,5 s en una sola pasada) | 1,69 | 1,66 | 1,69 (vs oficial troceado) |

Los conjuntos FLEURS contienen solo 10 clips cada uno, por lo que la significacion estadistica es limitada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio pesa 0,3 GB, por lo que la huella en memoria es reducida; se recomienda al menos 2-4 GB de memoria unificada libre para margen de ejecucion.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con Neural Engine o GPU integrada; el formato Core ML esta optimizado para estos chips.
- Cabe en GPUs de consumo Apple: si, en cualquier Mac con Apple Silicon; no esta pensado para GPUs NVIDIA ni AMD.
- Opciones de despliegue: Core ML directamente; el loader de Granite-MLX en la release fijada (`7ad6b19`) no carga aun este `model_type`, por lo que hasta que se actualice hay que usar el ejemplo Python incluido en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo reporta metricas de precision, no de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Granite Speech 5.0 470M TurboCTC CoreML masked 4-bit (este) | 470 M | 16.384 frames; hasta 286,5 s por pasada | 7 idiomas | Apache 2.0 | Core ML 4-bit |
| Granite Speech 5.0 470M TurboCTC CoreML masked 8-bit (mismo autor) | 470 M | Igual | 7 idiomas | Apache 2.0 | Core ML 8-bit |
| Granite Speech 5.0 470M TurboCTC original de IBM | 470 M | Igual | 7 idiomas | Apache 2.0 | safetensors / PyTorch |
| Granite Speech 5.0 470M TurboCTC-nc (IBM) | 470 M | No disponible | Solo ingles | CC-BY-NC-SA-4.0 | No disponible |

La variante 8-bit del mismo autor es la alternativa recomendada por el propio creador cuando la precision importa mas que el tamano. El modelo original de IBM es la referencia de maxima fidelidad. La variante `-nc` no debe confundirse con este paquete: es otro modelo, solo en ingles y con licencia no comercial.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada la precision: el autor reporta un 6,59 % de diferencia en portugues frente a la inferencia oficial y un 3,33 % en una grabacion privada de 5 minutos, y anade un punto final inexistente en 3 de 141 clips.
- El autor no reclama ninguna garantia de precision para este paquete; lo describe explicitamente como una opcion de tamano sobre precision.
- Requiere un loader que soporte el `model_type` `granite_speech5_coreml_ctc_masked`; la release fijada de Granite-MLX no lo carga, lo que limita su integracion directa.
- Es una conversion no oficial: IBM no la ha revisado ni respaldado.
- Riesgo de alucinacion inherente a los modelos CTC en audio con ruido, silencios largos o dominios alejados del entrenamiento; no se han publicado evaluaciones de sesgo.
- Los conjuntos de evaluacion FLEURS son muy pequenos (10 clips por idioma), por lo que las cifras deben tomarse como indicativas.
- No soporta tool calling, agentes ni razonamiento; su unico proposito es ASR.
- La licencia Apache 2.0 permite uso comercial, pero exige incluir una copia de la licencia y un aviso de cambios, tal como hace el autor con `LICENSE` y `MODIFICATIONS.md`.
- No confundir con `ibm-granite/granite-speech-5.0-470m-turboctc-nc`, que tiene licencia CC-BY-NC-SA-4.0 y no permite uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/swaynehales/granite-speech-5.0-470m-turboctc-coreml-masked-4bit
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Revision fijada del modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc/tree/91dcb0605daf65f88dbb04fef015c423241d941d
- Model card del modelo base en la revision fijada: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc/blob/91dcb0605daf65f88dbb04fef015c423241d941d/README.md
- Variante 8-bit enmascarada del mismo autor: https://huggingface.co/swaynehales/granite-speech-5.0-470m-turboctc-coreml-masked-8bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
