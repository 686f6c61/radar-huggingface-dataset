# pantinor/cohere-transcribe-2.0-nano

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) de 450 millones de parametros publicado por CohereLabs bajo licencia Apache 2.0. El repositorio que nos ocupa, `pantinor/cohere-transcribe-2.0-nano`, no contiene el checkpoint original en PyTorch, sino una coleccion de catorce bundles en formato `.litertlm` (uno por idioma) convertidos y cuantizados a int8 para su ejecucion en dispositivo mediante LiteRT-LM, el runtime de Google AI Edge.

Cada bundle fija el prompt del decodificador a un idioma concreto (`<|pnc|><|verbatim|><|lang|>`), de modo que la transcripcion se decodifica siempre en ese idioma y se omite por completo la deteccion automatica de lengua. El bundle ingles procede de la conversion upstream de litert-community; los otros trece los ha generado el autor de este repositorio con la misma receta.

La relevancia de esta ficha es practica: ofrece una via lista para produccion de llevar un ASR multilingue de 450M a moviles y dispositivos embebidos sin depender de servicios en la nube, con paridad de tokens verificada frente al checkpoint PyTorch antes y despues de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de reconocimiento del habla (checkpoint base Cohere Transcribe 2.0 Nano); encoder y decoder exportados como grafos TFLite int8 |
| Parametros totales | 450M (checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; front end de audio de 30 segundos, 128 mel, 16 kHz |
| Tipos de cuantizacion | int8 (encoder y decoder) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (un bundle por idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | `.litertlm` (contenedor LiteRT-LM speech2text con grafos TFLite, tokenizer y front end) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR encoder-decoder de 450M parametros de CohereLabs. El proceso de conversion a LiteRT-LM empaqueta el encoder y el decoder cuantizados a int8 como grafos TFLite, junto con el tokenizer, un front end de 30 segundos y 128 bandas mel a 16 kHz, y el prompt de decodificador fijado al idioma del bundle. La paridad de la exportacion se verifico token a token contra el checkpoint PyTorch, tanto antes como despues de la cuantizacion.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineamiento como RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de este repositorio es el empaquetado on-device: un fichero autocontenido por idioma que elimina la necesidad de deteccion de lengua en tiempo de inferencia y reduce el coste computacional en el dispositivo.

## Capacidades

- Transcripcion de voz a texto en catorce idiomas, con un bundle dedicado por idioma.
- Decodificacion fijada al idioma del bundle: el slot de deteccion de lengua no se consulta nunca.
- Salida con puntuacion y en modo verbatim, segun los tokens de prompt `<|pnc|>` y `<|verbatim|>`.
- Ejecucion on-device mediante el runtime LiteRT-LM, sin dependencia de servicios remotos.
- Integracion con runners basados en MediaPipe y con la CLI `omni_runner` de las releases de LiteRT-LM.
- API `Speech2TextSession` en Kotlin (disponible en la rama main de LiteRT-LM).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del propio ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz en el movil: el bundle del idioma correspondiente se ejecuta en local con el runtime LiteRT-LM, sin enviar audio a la nube y con un front end de 30 segundos por segmento.
- Subtitulado offline de contenido audiovisual: al fijar el prompt al idioma del bundle se evita la confusion de lengua en clips cortos o con ruido, y la cuantizacion int8 reduce el coste por minuto procesado.
- Aplicaciones de accesibilidad para personas con dificultades auditivas: la inferencia on-device garantiza latencia baja y funcionamiento sin conectividad.
- Dictado por voz en aplicaciones Android: el runner puede ejecutarse desde el directorio de librerias nativas de la app, integrándose en el ciclo de vida movil.
- Transcripcion multilingue en centros de atencion al cliente: con catorce bundles se cubren los idiomas mas habituales en Europa, Asia y Oriente Medio sin cambiar de infraestructura.
- Catalogos de modelos en apps de terceros: el proyecto Anti-Vocale ya distribuye estos bundles como variantes descargables por idioma, lo que sirve de referencia para integrar un selector de modelo en la app.
- Procesado por lotes en dispositivos de borde: al ser un modelo de 450M en int8, puede desplegarse en hardware con recursos limitados para transcribir grabaciones almacenadas localmente.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| FLEURS (15 clips de test por idioma) | Los bundles int8 igualaron o superaron los mejores modelos previos por idioma de la app Anti-Vocale en 11 de 12 idiomas evaluados |
| Conjunto emparejado en italiano | Incluido en la evaluacion de Anti-Vocale; resultados reproducibles con el harness del directorio `eval/` del repositorio de la app |
| WER numerico por idioma | no disponible en la informacion proporcionada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un modelo de 450M en int8, la huella de pesos ronda los 0,45 GB, mas el front end y el runtime.
- GPU recomendadas: no aplica de forma directa; el objetivo es ejecucion on-device (CPU/NPU movil) mediante LiteRT-LM.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1-2 GB de memoria libre, aunque el runtime objetivo no es CUDA.
- Opciones de despliegue: LiteRT-LM (`omni_runner` CLI), runners basados en MediaPipe, API Kotlin `Speech2TextSession` en Android y el catalogo integrado de Anti-Vocale.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (este repo, int8) | 450M | Segmentos de 30 s, 128 mel, 16 kHz | 14 | Apache 2.0 | `.litertlm` |
| Cohere Transcribe 2.0 Nano (checkpoint original, CohereLabs) | 450M | no disponible | no disponible | Apache 2.0 | PyTorch (safetensors) |
| Whisper small (referencia de la categoria) | 244M | Segmentos de 30 s, 80 mel, 16 kHz | ~99 | MIT | safetensors, GGUF, etc. |
| Whisper medium (referencia de la categoria) | 769M | Segmentos de 30 s, 80 mel, 16 kHz | ~99 | MIT | safetensors, GGUF, etc. |

La comparacion con Whisper se ofrece como referencia de categoria; no se dispone de resultados de WER comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo transcribe en el idioma fijado por el bundle: no realiza deteccion automatica de lengua, por lo que audio en otro idioma producira una transcripcion incorrecta.
- La evaluacion publicada se limita a 15 clips de test de FLEURS por idioma y a un conjunto emparejado en italiano; la cobertura estadistica es reducida.
- No se han publicado cifras de WER por idioma en la informacion disponible, lo que dificulta estimar la calidad en dominios concretos.
- La cuantizacion int8 puede degradar la precision frente al checkpoint original en condiciones de ruido o acentos no vistos; no se documenta el impacto cuantitativo.
- Riesgo de alucinacion en segmentos de silencio o audio ininteligible, comun en modelos ASR encoder-decoder; no se documenta mitigacion especifica.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base de CohereLabs y de los bundles de litert-community.
- El formato `.litertlm` esta atado al runtime LiteRT-LM; no es portable a vLLM, llama.cpp u otros motores sin reconversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una conversion reciente sin validacion comunitaria amplia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pantinor/cohere-transcribe-2.0-nano
- Checkpoint base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversion upstream en ingles: https://huggingface.co/litert-community/cohere-transcribe-2.0-nano
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
- Anti-Vocale (catalogo de modelos y harness de evaluacion): https://github.com/RisorseArtificiali/anti-vocale
