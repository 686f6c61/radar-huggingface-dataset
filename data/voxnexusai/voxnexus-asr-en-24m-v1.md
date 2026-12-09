# voxnexusai/VoxNexus-ASR-en-24M-v1

## Resumen

VoxNexus-ASR-en-24M-v1 es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por voxnexusai, con aproximadamente 24 millones de parametros. Emplea una arquitectura Zipformer en modo streaming, lo que lo hace adecuado para transcripcion en tiempo real con baja latencia. El modelo se distribuye en formatos ONNX y MNN, y esta integrado con el ecosistema sherpa-onnx, lo que facilita su despliegue en entornos de produccion y en dispositivos con recursos limitados.

El modelo esta disenado para resolver el problema de la transcripcion de voz a texto en ingles con un coste computacional muy reducido. Su tamano compacto (repo de 0,3 GB) y su orientacion a streaming lo posicionan como una opcion para aplicaciones de dictado, subtitulado en vivo y asistentes de voz embebidos, donde el rendimiento por vatio y la latencia importan mas que la maxima precision posible.

Es relevante ahora porque el despliegue de ASR en el borde (edge computing) y en aplicaciones moviles exige modelos pequenos y exportables a runtimes ligeros como ONNX Runtime y MNN. La licencia es propia (voxnexus-asr-community-1.0) y el acceso esta restringido: requiere aceptar condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (streaming) |
| Parametros totales | ~24 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y MNN; variantes concretas no especificadas) |
| Idiomas soportados | ingles (en) |
| Licencia | voxnexus-asr-community-1.0 (acceso restringido) |
| Formato de pesos | ONNX, MNN |

## Arquitectura y entrenamiento

El modelo se basa en Zipformer, una arquitectura de codificador para ASR que combina bloques tipo U-Net con atencion y convolucion sobre multiples resoluciones temporales, disenada originalmente para reducir el coste computacional manteniendo la precision. La variante aqui publicada opera en modo streaming, lo que implica que procesa el audio por fragmentos y puede emitir transcripciones parciales de forma incremental, con un estado interno que se propaga entre chunks.

No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset, el uso de tecnicas como specaugment o regularizacion, ni sobre el decodificador o el tokenizador empleados. Tampoco se documenta si hubo ajuste fino con RLHF u otras tecnicas de alineacion (no aplicables habitualmente en ASR). La innovacion principal documentada es la exportacion a ONNX y MNN para inferencia ligera y la integracion con sherpa-onnx, que permite ejecutar el modelo en C++, Python, Android y otras plataformas.

## Capacidades

- Reconocimiento automatico del habla en ingles con salida de texto.
- Transcripcion en streaming: emision incremental de resultados a medida que llega el audio.
- Exportacion a ONNX y MNN para inferencia en CPU y dispositivos de borde.
- Integracion con sherpa-onnx, lo que habilita despliegue en aplicaciones de escritorio, moviles y embebidos.
- Modelo unicamente de ASR: no se documentan capacidades de traduccion, diarizacion, deteccion de idioma, tool calling ni razonamiento multi-paso.
- Soporte multilingue: limitado a ingles.

## Casos de uso

- Subtitulado en vivo: el modo streaming permite generar subtitulos incrementales en ingles con baja latencia, adecuado para retransmisiones o videoconferencias.
- Dictado por voz en aplicaciones de escritorio o moviles: el tamano de 24M de parametros y la exportacion a MNN permiten ejecutar el modelo en el propio dispositivo sin enviar audio a la nube.
- Asistentes de voz embebidos: la integracion con sherpa-onnx facilita incorporar ASR a dispositivos con recursos limitados, como Raspberry Pi o telefonos, dentro de un pipeline de comandos de voz.
- Transcripcion de reuniones en tiempo real: el procesamiento por chunks permite alimentar un transcriptor que muestre texto parcial mientras se habla, reduciendo la dependencia de servicios externos.
- Preprocesado de audio para pipelines de NLP: convertir grabaciones en ingles a texto antes de pasarlas a un modelo de lenguaje o a un sistema de busqueda.
- Prototipado rapido de aplicaciones de voz: al estar disponible en ONNX, se puede integrar en Python o C++ con ONNX Runtime para validar ideas sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~24M de parametros, la huella de memoria es muy reducida; en FP32 rondaria los 100 MB y en cuantizaciones de 8 bits, la mitad o menos. No se especifican variantes de cuantizacion concretas.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) seria mas que suficiente si se desea acelerar.
- Cabe en GPU consumer: si, en cualquier GPU moderna, e incluso en CPU y en dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime, MNN y sherpa-onnx son las vias documentadas. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| VoxNexus-ASR-en-24M-v1 | ~24M | no disponible | en | voxnexus-asr-community-1.0 (restringida) | ONNX, MNN |
| Whisper tiny (OpenAI) | ~39M | 30 s de audio | multilingue | MIT | PyTorch, ONNX, GGML |
| Zipformer modelos de k2-fsa/sherpa-onnx | variable (decenas de M) | streaming | varios | Apache 2.0 en la mayoria | ONNX |
| Wav2Vec2 base (Meta) | ~95M | no streaming nativo | multilingue (fine-tuning) | MIT / Apache 2.0 | PyTorch |

La comparativa se basa en caracteristicas publicas de modelos de la misma categoria; no se dispone de datos de rendimiento comparativo para VoxNexus-ASR-en-24M-v1.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta deteccion automatica de idioma ni soporte multilingue.
- No hay informacion publica sobre sesgos, calidad en acentos o robustez ante ruido.
- Riesgo de alucinacion y errores de transcripcion inherente a todo modelo ASR, especialmente en audio con ruido o habla solapada.
- La licencia voxnexus-asr-community-1.0 es propia y el acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face. No se detallan en la informacion disponible las restricciones exactas para uso comercial.
- No se especifican requisitos de atribucion ni limitaciones de redistribucion mas alla del nombre de la licencia.
- El modelo esta orientado a streaming; su comportamiento en transcripcion offline de audio largo no esta documentado.
- Al ser un modelo de 24M de parametros, la precision esperada sera inferior a la de modelos ASR de mayor tamano en condiciones dificiles.

## Enlaces

- Hugging Face: https://huggingface.co/voxnexusai/VoxNexus-ASR-en-24M-v1
- sherpa-onnx (ecosistema de despliegue): https://github.com/k2-fsa/sherpa-onnx
- ONNX Runtime: https://onnxruntime.ai/
- MNN: https://github.com/alibaba/MNN
