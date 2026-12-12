# YuCeong-May/WakeCue-ASR

## Resumen

WakeCue-ASR es un framework de reconocimiento automático del habla (ASR) orientado a un hablante objetivo, desarrollado por YuCeong-May y publicado con licencia Apache 2.0. Su particularidad es que no requiere inscripción de voz (enrollment): el usuario indica una palabra de activación (wake word) como pista textual y el modelo transcribe únicamente al hablante que la pronuncia, ignorando al resto de interlocutores. Si la pista no aparece en el audio o la pronuncia otro hablante, el sistema devuelve un token explícito de rechazo.

Técnicamente es un speech-LLM que combina un codificador de pista textual, un codificador acústico de tipo Conformer condicionado por atención cruzada y un decodificador basado en Qwen2.5-0.5B con adaptación LoRA. El conjunto suma aproximadamente 494 millones de parámetros base más 45 millones de LoRA, además de los módulos auxiliares de entrenamiento. Está diseñado para escenarios ruidosos complejos, con solapamiento de voces y ruido doméstico.

El modelo está entrenado y evaluado exclusivamente en mandarín (audio a 16 kHz, con recomendación de fragmentos de hasta 20 segundos) y se presenta como una pieza para interacción persona-máquina sin contacto, especialmente en entornos de hogar inteligente. Su relevancia actual reside en eliminar la necesidad de módulos de huella vocal o de detección manual de fronteras de la wake word, integrando selección de hablante y transcripción en un único proceso autoregresivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speech-LLM: codificador de pista textual + Conformer condicionado por atención cruzada + proyector + decodificador Qwen2.5-0.5B con LoRA |
| Parametros totales | 494 M (base Qwen2.5-0.5B) + 45 M (LoRA) + 7,5 M (CueEncoder) + 27,5 M (AcousticEncoder) + 3,6 M (Projector); cabezas auxiliares de entrenamiento: 2,2 M (CTC) y 1,8 M (speaker) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (se recomienda audio de hasta 20 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino mandarín (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (1,6 GB), pesos completos incluyendo la base Qwen2.5-0.5B |

## Arquitectura y entrenamiento

La arquitectura se organiza en cuatro bloques principales. El front end extrae características fbank de 80 dimensiones de Kaldi (ventana de 25 ms, desplazamiento de 10 ms) con submuestreo convolucional 4x hasta 25 Hz. El CueEncoder convierte la wake word en representaciones léxicas contextuales mediante un vocabulario de 8406 unidades (caracteres y subpalabras chinas) y 4 capas Transformer de dimensión 256. El AcousticEncoder consta de 9 capas Conformer (dimensión 256, 4 cabezas, FFN de 2048, kernel convolucional de 15) en las que cada capa aplica atención cruzada sobre la representación de la pista. El proyector, una Conv1d con compuerta sobre 4 fotogramas y stride 2, genera 12,5 tokens de audio por segundo y los proyecta a la dimensión 896 del LLM. Finalmente, Qwen2.5-0.5B (24 capas, hidden 896) con LoRA r=64 y alpha=128 sobre q/k/v/o, gate/up/down y lm_head genera la salida de forma autoregresiva y greedy.

El entrenamiento se apoya en un pipeline de generación de datos sintéticos: Qwen3-TTS sintetiza la wake word y el comando preservando la identidad del hablante de grabaciones de referencia; Qwen3-ForcedAligner localiza las fronteras de ambos segmentos; se construyen pares del mismo hablante (ejemplos positivos) y de hablantes distintos (ejemplos de rechazo); y finalmente se simulan mezclas en línea con hablantes interferentes, silencio y ruido de fondo en condiciones acústicas variadas. Las cabezas CTC y de clasificación de hablante se emplean solo como auxiliares de entrenamiento (etapas 1 y 4 respectivamente) y no intervienen en inferencia. El prompt de inferencia es fijo en chino e incluye la pista textual y los rasgos acústicos proyectados.

## Capacidades

- Reconocimiento de habla dirigido a un hablante objetivo sin inscripción previa de voz ni módulo de huella vocal.
- Selección del hablante mediante una wake word proporcionada como pista textual, sin detección manual de fronteras.
- Transcripción del comando del hablante objetivo en un único proceso autoregresivo.
- Rechazo explícito mediante el token `<reject/>` cuando la pista no aparece en el audio o la pronuncia otro hablante.
- Robustez ante solapamiento de voces (hasta dos hablantes simultáneos) y ruido doméstico, con SNR de -5 a 5 dB.
- Procesamiento de audio a 16 kHz en fragmentos de hasta 20 segundos recomendados.
- Soporte exclusivo de chino mandarín, tanto en la pista textual como en la salida.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio más allá del ASR descrito.

## Casos de uso

- Control por voz en hogar inteligente: el modelo permite que un electrodoméstico (aire acondicionado, televisión, altavoz) responda solo a la persona que pronuncia su wake word, ignorando conversaciones de fondo y otros miembros del hogar, gracias a la selección de hablante sin enrollment.
- Asistentes de voz en entornos ruidosos: en cocinas o salones con música, televisión o electrodomésticos en marcha, el modelo mantiene la transcripción del comando dirigido con SNR de hasta -5 dB, evitando activaciones cruzadas.
- Interacción manos libres en dispositivos sin pantalla: al no requerir inscripción ni huella vocal, cualquier usuario puede activar el dispositivo pronunciando la wake word configurada, lo que simplifica el despliegue en altavoces y electrodomésticos.
- Filtrado de comandos en reuniones o espacios compartidos: el sistema transcribe únicamente al hablante que pronuncia la pista y rechaza el resto, lo que resulta útil para capturar instrucciones dirigidas a un asistente sin registrar conversaciones ajenas.
- Integración en pipelines de domótica: la salida estructurada con el formato de pista y texto permite enrutar comandos a distintos servicios del hogar según la wake word empleada, con rechazo explícito cuando la pista no corresponde.
- Evaluación y prototipado de ASR multi-hablante: el framework y su pipeline de datos sintéticos sirven como base para investigadores que quieran reproducir o adaptar la selección de hablante guiada por pista textual a otros dominios.

## Benchmarks y rendimiento

Los resultados publicados en la información disponible corresponden al conjunto midea-test, un test de wake word más comando de hogar inteligente procedente del Midea AI challenge: 1838 enunciados con solapamiento de voz e interferencias domésticas (aires acondicionados y otros electrodomésticos, música, canto, habla de fondo), con SNR de -5 a 5 dB, solapamiento de hablantes del 0 al 100 % y como máximo dos hablantes simultáneos. La información proporcionada solo incluye la métrica pos-CER (tasa de error de caracteres sobre comandos positivos) en porcentaje, sin el valor numérico completo ni comparaciones con otros modelos.

| Conjunto | Metrica | Resultado |
|---|---|---|
| midea-test | pos-CER | no disponible (el dato aparece truncado en la información) |

No se han publicado resultados completos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso `model.pt` ocupa 1,6 GB, por lo que en precisión original se requiere aproximadamente 2 GB de VRAM; con cuantización adicional podría reducirse, aunque no se documentan formatos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente para inferencia en FP16. Para procesamiento por lotes o baja latencia, se recomiendan A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM, dado el tamaño reducido del modelo.
- Opciones de despliegue: el repositorio proporciona el paquete `inference` y el script `infer.py`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que el modelo incluye componentes acústicos personalizados que requieren el código de inferencia propio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Cualitativamente, WakeCue-ASR se distingue de los sistemas ASR multi-hablante convencionales por no requerir enrollment ni módulo de huella vocal, y de los speech-LLM genéricos por su mecanismo de selección de hablante guiado por pista textual con rechazo explícito.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| WakeCue-ASR | ~494 M + 45 M LoRA | no disponible (audio hasta 20 s) | zh | Apache 2.0 | ASR de hablante objetivo sin enrollment, guiado por wake word |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta chino mandarín; no se ha entrenado ni evaluado en otros idiomas.
- El prompt de inferencia es fijo en chino y debe respetarse tal cual; no se contempla adaptación a otras plantillas.
- Se recomienda audio de hasta 20 segundos; fragmentos más largos pueden degradar el rendimiento o no estar soportados.
- El modelo está pensado para escenarios con como máximo dos hablantes simultáneos; con más solapamiento su comportamiento no está documentado.
- No se documentan sesgos específicos, pero al entrenarse con datos sintéticos generados por Qwen3-TTS y grabaciones del challenge de Midea, puede heredar sesgos acústicos y lingüísticos de esas fuentes.
- Riesgo de alucinación: al ser un modelo generativo autoregresivo, puede producir texto no presente en el audio, especialmente en condiciones de ruido extremo o con pistas ambiguas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo depende de Qwen2.5-0.5B, cuyos términos deben verificarse por separado.
- El token de rechazo `<reject/>` es parte del formato de salida; los sistemas de producción deben parsearlo correctamente para no tratar rechazos como transcripciones válidas.
- No se documentan cuantizaciones oficiales ni soporte para motores de inferencia estándar, lo que puede complicar el despliegue en producción a gran escala.

## Enlaces

- [Hugging Face: YuCeong-May/WakeCue-ASR](https://huggingface.co/YuCeong-May/WakeCue-ASR)
- [Paper en arXiv](https://arxiv.org/abs/2611.19844)
- [Repositorio de código en GitHub](https://github.com/YuCeong-May/WakeCue-ASR)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/YuCeong-May/WakeCue-ASR)
- [Midea AI challenge](https://ai.midea.com/#/match-detail)
- [Modelo base Qwen2.5-0.5B](https://huggingface.co/Qwen/Qwen2.5-0.5B)
