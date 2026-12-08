# pavbar/cohere-transcribe-2.0-coreml-int4

## Resumen

Cohere Transcribe 2.0 Core ML INT4 es una conversión comunitaria del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0 de Cohere Labs, empaquetada para su ejecución local en Apple Silicon mediante Core ML. El autor de la conversión es pavbar, que parte de una conversión previa a FP16 y aplica cuantización INT4 con signo en bloques de 32 sobre pesos seleccionados del codificador y el decodificador, manteniendo el front end acústico en su precisión original. El resultado son varios paquetes Core ML (un front end, seis bloques de codificador y un decodificador independiente) que suman aproximadamente 1,19 GiB.

El modelo resuelve la transcripción de clips cortos de audio en inglés de forma totalmente local, sin depender de servicios en la nube ni de GPU dedicadas. Está pensado para flujos de trabajo en macOS 15 o superior sobre chips de la familia Apple Silicon, donde Core ML puede aprovechar la CPU y la GPU integradas. La conversión prioriza el tamaño reducido y la portabilidad frente a la fidelidad absoluta del modelo original.

Es relevante porque demuestra un patrón práctico de despliegue de ASR en el dispositivo con cuantización agresiva INT4 y empaquetado modular, aunque con limitaciones de alcance claras: solo inglés, clips de menos de 8 segundos, sin marcas de tiempo y con decodificación greedy. No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de ASR; empaquetado Core ML con front end, 6 bloques de codificador y decodificador) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 800 tramas de características por clip en el codificador; 48 tokens en el decodificador (incluido el prompt) |
| Tipos de cuantizacion | INT4 con signo en bloques de 32 (pesos seleccionados); front end acústico en precisión original; conversión base en FP16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | paquetes Core ML (.mlpackage/.mlmodelc); repositorio de 1,3 GB, paquetes ~1,19 GiB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0 (tipo de transformer, número de capas, dimensión oculta o datos de entrenamiento). Lo que sí se describe es el empaquetado de la conversión: un front end acústico que conserva la precisión original, seis paquetes Core ML que implementan bloques del codificador y un paquete Core ML separado para el decodificador de texto. Los pesos seleccionados de codificador y decodificador se cuantizan a INT4 con signo en bloques de 32, partiendo de una conversión FP16 previa (revisión 639c9bd del repositorio de pavbar).

El modelo base procede de la revisión 48365bd de CohereLabs/cohere-transcribe-2.0. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La conversión usa decodificación greedy, procesa cada clip de forma independiente y omite las cabezas de marcas de tiempo por palabra y de alineación forzada presentes en el modelo original.

## Capacidades

- Transcripción de voz a texto en inglés para clips cortos de audio (menos de 8 segundos).
- Entrada de audio mono en WAV a 16 kHz.
- Ejecución local en Apple Silicon mediante Core ML, usando el ajuste de CPU y GPU.
- Salida de texto plano sin marcas de tiempo ni alineación forzada.
- Decodificación greedy, un clip por inferencia, sin procesamiento por lotes.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de notas de voz cortas en macOS: el modelo procesa clips de menos de 8 segundos de forma local, adecuado para dictado rápido o mensajes de voz sin enviar audio a la nube.
- Subtitulado de fragmentos breves en aplicaciones de escritorio: integrable en apps nativas de Apple Silicon que necesiten convertir pequeños segmentos de audio en texto en tiempo real.
- Privacidad en el procesamiento de audio: al ejecutarse íntegramente en el dispositivo, es apto para entornos donde el audio no puede salir del equipo, como grabaciones internas o datos sensibles.
- Prototipado de pipelines ASR en el dispositivo: sirve como base para evaluar el rendimiento de Core ML con cuantización INT4 antes de invertir en infraestructura mayor.
- Herramientas de accesibilidad: transcripción local de comandos de voz cortos en aplicaciones de asistencia para usuarios con movilidad reducida.
- Preprocesado de audio en flujos de trabajo de investigación: segmentación y transcripción de clips cortos en inglés como paso previo a análisis posteriores, con la ventaja de no requerir GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (Mac con chip de la familia M) con macOS 15 o superior.
- VRAM estimada: no aplica en el sentido tradicional; los paquetes Core ML suman aproximadamente 1,19 GiB en disco y se cargan en memoria unificada del sistema.
- GPU recomendadas: GPU integrada de Apple Silicon mediante el ajuste CPU y GPU de Core ML; no se especifican modelos concretos de chip.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon; no está pensado para GPU NVIDIA ni AMD.
- Opciones de despliegue: Core ML (librería coreml), con un script de ejemplo `transcribe.py` y dependencias en `requirements.txt` sobre Python 3.12.
- Latencia y throughput: no disponibles; la model card advierte que la primera transcripción puede tardar más mientras Core ML prepara los paquetes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| pavbar/cohere-transcribe-2.0-coreml-int4 | no disponible | 800 tramas / 48 tokens | inglés | Apache 2.0 | Core ML INT4 |
| pavbar/cohere-transcribe-2.0-coreml (FP16) | no disponible | 800 tramas / 48 tokens | inglés | Apache 2.0 | Core ML FP16 |
| CohereLabs/cohere-transcribe-2.0 (original) | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no se ha validado para otros idiomas.
- Diseñado para clips de menos de 8 segundos; el audio más largo debe dividirse antes de la transcripción.
- El codificador acepta un máximo de 800 tramas de características y el decodificador un máximo de 48 tokens, incluido el prompt.
- Omite las cabezas de marcas de tiempo por palabra y de alineación forzada del modelo original.
- Usa decodificación greedy y procesa cada clip de forma independiente, sin opciones de decodificación más sofisticadas.
- La cuantización INT4 puede degradar la precisión respecto a la conversión FP16; no se documentan métricas de esa degradación.
- La primera inferencia puede ser más lenta por la preparación de los paquetes Core ML.
- Requiere macOS 15 o superior y hardware Apple Silicon; no es portable a otras plataformas.
- Riesgo de alucinación y errores en audio con ruido, acentos no ingleses o vocabulario técnico no cubierto.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la conversión no ofrece garantías sobre el comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pavbar/cohere-transcribe-2.0-coreml-int4
- Conversión FP16 de origen: https://huggingface.co/pavbar/cohere-transcribe-2.0-coreml/tree/639c9bd6c6519e8a5a060cdcfe8f31f2e17acd08
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Revisión del modelo base usada: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/48365bd792a8542f8a833ee468c261106a9dc80d
- Perfil del autor de la conversión: https://huggingface.co/pavbar
