# voxnexusai/VoxNexus-ASR-zh-28M-v1

## Resumen

VoxNexus-ASR-zh-28M-v1 es un modelo de reconocimiento automatico del habla (ASR) en streaming, desarrollado por voxnexusai y publicado en Hugging Face bajo acceso restringido. Con solo 28 millones de parametros, esta disenado especificamente para transcripcion de voz en chino (zh) con latencia baja, lo que lo situa en la categoria de modelos ultracompactos orientados a despliegue en dispositivos y entornos con recursos limitados.

El modelo emplea la arquitectura Zipformer, una variante eficiente de transformer con atencion por bloques y conexiones U-Net que se ha consolidado como referencia en ASR streaming dentro del ecosistema k2/icefall. Se distribuye en formato ONNX y MNN, con soporte explicito para sherpa-onnx, lo que facilita su integracion en aplicaciones moviles, navegadores y sistemas embebidos sin necesidad de infraestructura GPU dedicada.

Su relevancia actual radica en la demanda creciente de transcripcion en tiempo real en chino para asistentes de voz, subtitulado y aplicaciones de accesibilidad, donde los modelos grandes de ASR resultan inviables por coste y latencia. El modelo esta referenciado con el identificador arXiv 2612.14803 y su licencia es la voxnexus-asr-community-1.0, con restricciones que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transformer eficiente con atencion por bloques) |
| Parametros totales | 28 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y MNN; cuantizaciones int8 tipicas del ecosistema sherpa-onnx no confirmadas en la informacion) |
| Idiomas soportados | chino (zh) |
| Licencia | voxnexus-asr-community-1.0 (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | ONNX, MNN |
| Tamano del repositorio | 0,4 GB |
| Modo de ejecucion | streaming (reconocimiento en linea) |
| Framework de despliegue | sherpa-onnx |

## Arquitectura y entrenamiento

El modelo se basa en Zipformer, una arquitectura presentada originalmente en el ecosistema k2/icefall que reorganiza el transformer convencional para reducir coste computacional manteniendo precision en tareas de ASR. Zipformer combina atencion por bloques con resoluciones temporales variables a lo largo de las capas, aplica conexiones de tipo U-Net entre codificadores y utiliza un mecanismo de atencion con sesgo relativo que favorece el reconocimiento en streaming. Con 28 millones de parametros, el modelo esta optimizado para inferencia en tiempo real en CPU y dispositivos de bajos recursos.

No se dispone en la informacion proporcionada de detalles sobre el volumen de datos de entrenamiento, la composicion del corpus, el uso de tecnicas de aumento de datos ni si se aplicaron etapas de ajuste fino supervisado o con refuerzo. El tag `arxiv:2612.14803` sugiere la existencia de un articulo tecnico asociado, pero su contenido no se ha facilitado. El modelo se exporta a ONNX y MNN, lo que indica un flujo de despliegue orientado a portabilidad y ejecucion en entornos sin dependencias de PyTorch.

## Capacidades

- Reconocimiento automatico del habla en chino (zh) en modo streaming, con salida incremental de transcripciones.
- Transcripcion de audio en tiempo real con latencia baja, adecuada para dictado, subtitulado y asistentes de voz.
- Despliegue en dispositivos mediante ONNX Runtime y MNN, sin requerir GPU.
- Integracion con sherpa-onnx para pipelines de ASR en movil, escritorio y web.
- Modelo unicamente de ASR: no soporta generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.
- Soporte multilingue limitado al chino; no se documentan otros idiomas.
- No se documentan modos especiales como thinking, vision o audio mas alla del propio ASR.

## Casos de uso

- Subtitulado en tiempo real en chino: el modelo puede generar transcripciones incrementales mientras se reproduce el audio, gracias a su modo streaming y su tamano reducido, lo que permite incrustarlo en reproductores y plataformas de video.
- Asistentes de voz en aplicaciones moviles: al ejecutarse via MNN u ONNX en el dispositivo, permite dictado y comandos de voz sin enviar audio a la nube, reduciendo latencia y mejorando la privacidad.
- Transcripcion de reuniones y notas de voz: integrado en aplicaciones de productividad, convierte grabaciones en texto en chino con un consumo de recursos minimo.
- Atencion al cliente telefonica: puede alimentar sistemas de IVR y analitica de llamadas en chino, transcribiendo en linea para enrutamiento y busqueda de palabras clave.
- Accesibilidad para personas con discapacidad auditiva: genera subtitulos en vivo en eventos y videollamadas en chino con un modelo ligero que cabe en hardware de bajo coste.
- Sistemas embebidos y IoT: al ocupar 0,4 GB y ejecutarse en CPU, es viable en dispositivos de borde como altavoces inteligentes, camaras con voz y terminales de punto de venta con interfaz hablada.
- Investigacion en ASR eficiente: sirve como referencia compacta de Zipformer para experimentos de destilacion, cuantizacion y comparativas de latencia en chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso general; el modelo esta pensado para CPU. En GPU, el peso en ONNX/MNN de 28M de parametros ocupa del orden de decenas de MB en fp32 y menos en int8, aunque no se confirman cuantizaciones en la informacion.
- GPU recomendadas: no necesarias; cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo con holgura, pero el objetivo es CPU.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual, aunque su ventaja es funcionar sin GPU.
- Opciones de despliegue: sherpa-onnx (soporte explicito), ONNX Runtime y MNN; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de ASR.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por su naturaleza streaming y su tamano, se espera latencia de decenas de milisegundos por fragmento, pero no se confirma con datos.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VoxNexus-ASR-zh-28M-v1 | 28M | chino | no disponible | ONNX, MNN | voxnexus-asr-community-1.0 (gated) | Hugging Face, acceso restringido |
| Whisper tiny | 39M | multilingue | 30 s de audio | PyTorch, ONNX, GGML | MIT | Abierto |
| Whisper small | 244M | multilingue | 30 s de audio | PyTorch, ONNX, GGML | MIT | Abierto |
| Zipformer streaming (icefall) | variable (decenas de M) | multilingue | streaming | PyTorch, ONNX | Apache 2.0 (tipico) | Abierto |

La comparativa se limita a caracteristicas estructurales; no se dispone de resultados de benchmarks del modelo VoxNexus que permitan una comparacion cuantitativa de WER. Frente a Whisper, la diferencia clave es el modo streaming nativo y el enfoque monoingue en chino, mientras que Whisper ofrece multilingue pero con ventanas de 30 segundos y mayor coste por su arquitectura encoder-decoder.

## Limitaciones y advertencias

- Solo soporta chino (zh); no es util para otros idiomas sin reentrenamiento.
- Es un modelo exclusivamente de ASR; no genera texto libre, no razona ni soporta tool calling.
- No se dispone de datos publicos de WER ni de benchmarks que permitan estimar su precision real frente a alternativas.
- El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados.
- La licencia voxnexus-asr-community-1.0 es de tipo "other" y no se han detallado en la informacion las restricciones para uso comercial; debe revisarse el texto completo antes de desplegarlo en produccion.
- Riesgo de alucinacion y errores en audio con ruido, acentos o vocabulario tecnico, comun en modelos ASR compactos; no se documenta el comportamiento en estos escenarios.
- No se documentan sesgos especificos, pero al entrenarse presumiblemente con corpus en chino puede presentar sesgos dialectales o de dominio.
- El modelo tiene solo 65 descargas y 18 likes, por lo que su validacion por la comunidad es limitada.
- No se confirman cuantizaciones oficiales ni tamanos de ventana de contexto, lo que dificulta planificar el despliegue con precision.

## Enlaces

- Hugging Face: https://huggingface.co/voxnexusai/VoxNexus-ASR-zh-28M-v1
- Articulo referenciado (arXiv 2612.14803): https://arxiv.org/abs/2612.14803
- sherpa-onnx (framework de despliegue): https://github.com/k2-fsa/sherpa-onnx
- icefall (ecosistema Zipformer): https://github.com/k2-fsa/icefall
- MNN (motor de inferencia): https://github.com/alibaba/MNN
