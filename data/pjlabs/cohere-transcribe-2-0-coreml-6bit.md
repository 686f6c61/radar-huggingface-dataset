# PJlabs/cohere-transcribe-2.0-coreml-6bit

## Resumen

Cohere Transcribe 2.0 Core ML 6-bit es un paquete Core ML de reconocimiento automático del habla (ASR) derivado del modelo Cohere Transcribe 2.0, desarrollado originalmente por Cohere. FluidVoice realizó la conversión inicial a Core ML con cuantización de 8 bits, y PJ Labs ha reempaquetado el codificador para reducir su precisión a 6 bits por peso, dirigido específicamente a Macs con Apple Silicon.

El modelo resuelve la necesidad de transcripción de voz totalmente local (on-device) en macOS, sin depender de servicios en la nube, y se utiliza en la aplicación de dictado Vellum. La cuantización a 6 bits reduce el tamaño del codificador de 2.017 MB a 1.493 MB manteniendo una precisión prácticamente idéntica en alemán (WER de 3,05 % frente a 3,01 % en el conjunto de desarrollo). El modelo soporta 14 idiomas y se distribuye bajo licencia Apache 2.0.

La relevancia actual radica en que demuestra que es posible comprimir modelos de transcripción de nivel producción para su ejecución en hardware de consumo (Apple Silicon) con pérdidas mínimas de precisión, algo clave para aplicaciones de privacidad y latencia baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con cross-attention (Core ML, basado en Cohere Transcribe 2.0) |
| Parametros totales | no disponible (codificador: 1.493 MB en 6 bits) |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana de audio de 35 segundos |
| Tipos de cuantizacion | 6 bits por peso (codificador); cross-attention y decoder en 8 bits |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlmodelc) |

## Arquitectura y entrenamiento

El paquete contiene tres componentes principales en formato Core ML: `CohereEncoder.mlmodelc` (codificador de audio con ventana de 35 segundos y cuantización de 6 bits), `CohereCrossKV.mlmodelc` (claves y valores de cross-attention) y `CohereDecoderStep.mlmodelc` (un paso de decodificador con caché key/value). El codificador original de FluidVoice usaba 8 bits con tablas de 256 valores; PJ Labs lo ha reempaquetado a 6 bits con tablas de 64 valores por grupo de 16 filas, usando k-means unidimensional ponderado sobre los 256 valores originales. No hubo entrenamiento adicional.

El modelo base es Cohere Transcribe 2.0 de Cohere; FluidVoice realizó la cuantización y conversión a Core ML; PJ Labs hizo el reempaquetado a 6 bits. Las cabezas de temporización de palabras (word timing heads) se han eliminado en este paquete, por lo que no soporta timestamps a nivel de palabra.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Transcripcion on-device en macOS con Apple Silicon (requiere macOS 15 o superior para las tablas de 6 bits).
- Ejecucion local sin conexion a la nube.
- No soporta word timestamps (cabezas eliminadas en este paquete).
- No soporta tool calling ni function calling.
- No es un modelo de generacion de texto general, razonamiento o codigo.
- Integrado en la aplicacion de dictado Vellum.

## Casos de uso

- Dictado por voz en macOS: la aplicacion Vellum utiliza este paquete para transcribir voz a texto en tiempo real en Macs Apple Silicon, aprovechando la ventana de 35 segundos del codificador. Adecuado por su ejecucion local y baja latencia.
- Subtitulado y transcripcion de reuniones locales: permite procesar grabaciones de audio de hasta 35 segundos por ventana (segmentando audio largo) sin enviar datos a la nube, lo que resulta idoneo para entornos con requisitos de privacidad.
- Accesibilidad: transcripcion de voz para personas con movilidad reducida en aplicaciones de escritorio macOS, funcionando completamente offline.
- Notas de voz en aplicaciones de productividad: integracion en apps tipo toma de notas que necesitan convertir dictado en texto sin dependencias externas, usando Core ML directamente en el dispositivo.
- Transcripcion de contenido audiovisual en 14 idiomas: util para creadores de contenido que necesitan transcribir videos o podcasts en varios idiomas (aunque la precision en idiomas distintos del aleman no esta verificada a 6 bits).
- Procesamiento de audio en entornos sin conectividad: aplicaciones de campo, periodismo o investigacion donde no hay acceso a internet y se requiere ASR local.
- Transcripcion de llamadas o entrevistas: al ejecutarse on-device, cumple con normativas de proteccion de datos que exigen que el audio no salga del dispositivo.

## Benchmarks y rendimiento

| Conjunto | 8 bits (WER) | 6 bits (WER) |
|---|---|---|
| FLEURS aleman, desarrollo (363 clips) | 3,01 % | 3,05 % |
| FLEURS aleman, check set (434 clips del test) | 2,98 % | 2,95 % |

Solo se ha medido aleman, en minusculas y sin puntuacion. Ambos conjuntos se usaron para elegir entre anchuras de bits, por lo que no son datos completamente no vistos. Se rechazo una version de 4 bits (3,30 % y 3,11 %). Los otros 13 idiomas no estan probados a 6 bits.

## Requisitos de hardware

- Requiere Mac con Apple Silicon y macOS 15 o superior (necesario para las tablas de 6 bits).
- Tamano del repositorio: 1,7 GB; codificador: 1.493 MB.
- No cabe en GPU NVIDIA ni se ha disenado para ello: es un paquete Core ML especifico para Apple Silicon.
- Despliegue mediante Core ML en macOS; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Integracion con la aplicacion Vellum y uso directo via Core ML.
- Latencia y throughput: no disponible (medido en Vellum sobre M5, pero sin cifras publicadas).

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Idiomas | Tamano | Licencia |
|---|---|---|---|---|---|
| Este paquete (PJlabs, 6 bits) | Core ML | 6 bits (encoder) | 14 | 1,7 GB repo | Apache 2.0 |
| FluidVoice 8-bit | Core ML | 8 bits | 14 | no disponible (encoder 2.017 MB) | Apache 2.0 |
| Cohere Transcribe 2.0 original | no disponible (formato original) | no disponible | 14 | no disponible | Apache 2.0 |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se ha medido la precision en aleman; los otros 13 idiomas no estan verificados a 6 bits.
- No incluye cabezas de temporizacion de palabras; para word timestamps hay que usar el paquete de FluidVoice de 8 bits.
- La ventana del codificador es de 35 segundos; audios mas largos requieren segmentacion.
- Requiere macOS 15 o superior para las tablas de 6 bits.
- Los conjuntos de evaluacion se usaron para seleccionar la anchura de bits, por lo que no son datos completamente no vistos.
- Ni Cohere ni FluidVoice han fabricado ni respaldado este paquete concreto.
- Riesgo de alucinacion en transcripcion de audio de baja calidad o ruidoso (comportamiento no documentado en la informacion disponible).
- Licencia Apache 2.0: se debe conservar LICENSE y NOTICE, y atribuir: "Built by Cohere, quantized by FluidVoice".
- Sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/PJlabs/cohere-transcribe-2.0-coreml-6bit
- Modelo base (8 bits de FluidVoice): https://huggingface.co/FluidVoice-Labs/cohere-transcribe-2.0-coreml-8bit
- Modelo original de Cohere: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Cohere: https://cohere.com
- FluidVoice: https://fluidvoice.com
- PJ Labs: https://pjlabs.dev
