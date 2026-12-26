# Synapsr/komz-mini-v0.5

## Resumen

Komz Mini v0.5 es un modelo de reconocimiento automático del habla (ASR) para bretón (`br`) y francés (`fr`), desarrollado por Synapsr. Deriva de `nvidia/stt_fr_fastconformer_hybrid_large_pc` y está empaquetado en formato ONNX para su ejecución mediante `sherpa-onnx` en dispositivos móviles, edge y servidores solo de CPU. El repositorio ocupa 0,7 GB y la distribución INT8 para móvil pesa 194 MB, con velocidades declaradas de 96–144× tiempo real sobre 4 hilos de CPU y 1.139–1.668× RT en GPU.

El modelo aborda un problema poco cubierto: la transcripción offline de bretón, incluida la variante vannetais (gwenedeg), en hardware de gama baja y sin conexión. Con 115M de parámetros y una arquitectura FastConformer Hybrid, consigue según el autor resultados notablemente mejores que otros modelos de reconocimiento de voz aplicados al bretón, como variantes de Whisper o modelos de Vosk, en el conjunto Public Gold y en evaluaciones ciegas de vannetais.

Es relevante ahora porque el propio autor lo marca como versión anterior: recomienda `Synapsr/komz-mini-v1` para proyectos nuevos. aun así, v0.5 se mantiene intacto para reproducibilidad y sigue siendo útil como referencia de un modelo ASR compacto para una lengua de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer Hybrid (transcriptor NeMo, exportado a ONNX) |
| Parametros totales | 115M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (runtime sherpa-onnx); BF16 en NeMo; decoder y joiner mantenidos en FP32 |
| Idiomas soportados | Breton (br, incluye gwenedeg/vannetais) y frances (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (runtime sherpa-onnx) y pesos NeMo |

## Arquitectura y entrenamiento

El modelo se construye sobre `nvidia/stt_fr_fastconformer_hybrid_large_pc`, un transductor CTC-attention de tipo FastConformer Hybrid. El autor lo reduce a 115M de parámetros para su uso en móvil y edge, y lo exporta a ONNX para sherpa-onnx. En la versión INT8, la parte de decoder y joiner se conserva en FP32 para evitar pérdida de precisión por cuantización. En la evaluación con NeMo se emplea BF16 junto con un modelo de lenguaje de 5-gram.

La model card no detalla el volumen de tokens, la composición del dataset de entrenamiento ni la existencia de fases de ajuste fino o alineamiento con preferencias. sí describe los conjuntos de evaluación empleados, todos específicos de bretón y francés: Public Gold Breton Full (2.725 segmentos, procedentes de archivos BSDB/CRBC y Lingua Libre), Common Voice 22.0 bretón, Selaou-Expert-Clean, Selaou-Vannetais-Eval y un pequeño conjunto de radio francesa. Se indica que el entrenamiento o la evaluación se realizó con documentos limpios y sin huella de `Bretagne/*` para evitar determinados sesgos de fuente.

## Capacidades

- Reconocimiento automático del habla offline en bretón y francés.
- Soporte de la variante vannetais (gwenedeg) del bretón, con evaluación ciega específica.
- Ejecución en iOS, Android, escritorio y servidores solo de CPU mediante los bindings de sherpa-onnx.
- Inferencia en tiempo real: 96–144× RT sobre 4 hilos de CPU y 1.139–1.668× RT en GPU.
- Tolerancia a ruido, música y sintonías: 30,0% de tasa de alucinación en bruto (sin VAD) según el autor.
- Decodificación con modelo de lenguaje de 5-gram opcional en NeMo.
- No incluye generación de texto, visión, tool calling ni modos de razonamiento: es un modelo ASR puro.

## Casos de uso

- Subtitulación y transcripción offline de entrevistas o archivos orales en bretón: el modelo funciona en CPU sin conexión gracias a su tamaño compacto y a la velocidad de 96–144× tiempo real, por lo que puede procesar horas de audio en minutos en un portátil o incluso en un móvil.
- Archivo y digitalización de fondos BSDB/CRBC: la evaluación Public Gold indica que el modelo está orientado a este tipo de grabaciones rurales, y la decodificación con LM de 5-gram mejora el WER de 41,49% a 39,21%.
- Asistentes de voz en dispositivos móviles: el paquete INT8 de 194 MB se integra en apps iOS/Android mediante sherpa-onnx, con inferencia local y sin envío de audio a la nube.
- Herramientas de aprendizaje de bretón: transcripción de grabaciones del alumnado o de radios comunitarias para generar ejercicios, aprovechando la cobertura de la variante vannetais.
- Investigación lingüística sobre el bretón: la versión v0.5 se mantiene para reproducibilidad y permite generar transcripciones comparables con trabajos previos del autor.
- Detección y transcripción de locuciones en radios bretonas: la evaluación con Selaou-Expert-Clean (17,77% WER INT8) mide su comportamiento sobre audio de radio limpio.
- Sistemas embebidos con restricciones de cómputo: los 115M de parámetros y la cuantización INT8 permiten ejecución en Raspberry Pi u otros SoC sin GPU.

## Benchmarks y rendimiento

Datos declarados por el autor, no verificados de forma independiente:

| Conjunto | Metrica | Sherpa INT8 | NeMo BF16 + LM 5-gram |
|---|---|---|---|
| Public Gold Breton Full (2.725 segs) | WER | 41,49% | 39,21% |
| Public Gold Breton Full | CER | 23,59% | No disponible |
| Common Voice 22.0 Breton (2.865 segs) | WER | 16,23% | 14,36% |
| Common Voice 22.0 Breton | CER | 6,79% | No disponible |
| Selaou-Expert-Clean (365 segs) | WER | 17,77% | 16,92% |
| Selaou-Expert-Clean | CER | 9,54% | No disponible |
| Selaou-Vannetais-Eval (559 segs, ciego) | WER | 20,78% | 19,18% |
| Selaou-Vannetais-Eval | CER | 7,31% | No disponible |
| French Radio 20 (20 segs, ciego) | WER | 11,85% | 8,99% |

Comparaciones declaradas por el autor frente a otros modelos evaluados:

| Modelo | Public Gold WER |
|---|---|
| Komz Mini v0.5 (INT8) | 41,49% |
| Bretagne/whisper-large-v3-turbo (809M) | 56,21% |
| gweltou/vosk-model-br-26.01 | 49,03% |

| Modelo | Vannetais WER |
|---|---|
| Komz Mini v0.5 (INT8) | 20,78% |
| Komz Mini v0.4 | 31,27% |
| Bretagne/whisper-large-v3-turbo | 33,25% |
| gweltou/whisper-small | 39,56% |
| gweltou/vosk | 44,06% |

| Modelo | Common Voice 22.0 WER |
|---|---|
| Komz Mini v0.5 (INT8) | 16,23% |
| gweltou/whisper-small | 27,66% |
| gweltou/vosk | 28,17% |

## Requisitos de hardware

- VRAM o huella en memoria: aproximadamente 194 MB en la distribución INT8 para móvil; el repositorio completo en disco ocupa 0,7 GB.
- GPU: no necesita GPU; las pruebas declaradas incluyen ejecución en CPU de teléfono y de forma opcional en cualquier GPU compatible con ONNX Runtime o NeMo. El autor no cita modelos concretos de GPU.
- Cabe en cualquier GPU de consumo y también en CPUs de portátil o móvil.
- Despliegue: sherpa-onnx (móvil, escritorio y servidores CPU) y NeMo para la versión BF16 con LM de 5-gram.
- Rendimiento: 96–144× RT sobre 4 hilos de CPU y 1.139–1.668× RT en GPU, según el autor.
- Latencia y throughput exactos para configuraciones concretas: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER Public Gold | Licencia | Runtime |
|---|---|---|---|---|---|
| Komz Mini v0.5 | 115M | br, fr | 41,49% (INT8) | CC-BY-4.0 | sherpa-onnx, NeMo |
| Komz Mini v1 (recomendada por el autor) | No disponible | br, fr | 40,04% | No disponible | sherpa-onnx |
| Bretagne/whisper-large-v3-turbo | 809M | Multilingue | 56,21% | No disponible | Whisper/ONNX |
| gweltou/whisper-small | No disponible | Multilingue | No disponible | No disponible | Whisper |
| gweltou/vosk-model-br-26.01 | No disponible | br | 49,03% | No disponible | Vosk |

Nota: los datos de los modelos comparables provienen de las cifras citadas por el autor de Komz Mini v0.5.

## Limitaciones y advertencias

- El autor señala que está obsoleta: existe una versión posterior (`Synapsr/komz-mini-v1`) con mejoras. v0.5 se conserva únicamente para reproducibilidad.
- Los resultados de los benchmarks no están verificados de forma independiente (`verified: false` en todos los casos).
- El WER en Public Gold (41,49%) indica margen de mejora amplio en grabaciones rurales dialectales; el rendimiento puede degradarse con audio muy ruidoso o acentos no representados.
- Aunque la tasa de alucinación con música es del 30% sin VAD, el modelo no es fiable en segmentos sin voz; se recomienda usar detección de actividad de voz (VAD).
- El modelo solo cubre bretón y francés; no se declara soporte multilingüe más allá de estos idiomas.
- Licencia CC-BY-4.0: exige atribución; verificar obligaciones concretas para uso comercial y redistribución derivada.
- Es un modelo ASR puro: no genera texto libre, no hace tool calling y no acepta instrucciones.
- Los tamaños de contexto y los detalles de entrenamiento no están documentados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-mini-v0.5
- Versión recomendada por el autor: https://huggingface.co/Synapsr/komz-mini-v1
- Colección Komz (speech-to-text bretón): https://huggingface.co/collections/Synapsr/komz-breton-speech-to-text-6b12d00fc342c49b1d325f03
- Sitio del proyecto: https://komz.synapsr.io
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo base: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
