# truongan2795/vision-assistant-releases

## Resumen

Vision Assistant Releases es un repositorio de distribución de artefactos binarios y modelos para la aplicación Android `com.visionassistant` (arquitectura `arm64-v8a`), publicada por el usuario truongan2795. No se trata de un modelo entrenado desde cero, sino de un contenedor de releases inmutables que empaqueta un conjunto heterogéneo de modelos de visión, voz y lenguaje listos para ejecución en dispositivo (edge AI). El repositorio alberga runtimes compilados (ONNX Runtime, llama.cpp con `libllama.so` y `libmtmd.so`, QNN de Qualcomm) junto con los pesos de cada modelo en formatos ONNX, GGUF y binarios QNN.

El interés técnico reside en su estrategia de despliegue multinivel para hardware Android: una matriz de fallback que va desde binarios de contexto QNN HTP fijados a un SoC concreto (flagship Snapdragon con NPU) hasta GGUF portables para dispositivos con menos de 6 GB de RAM. Los bundles incluyen modelos como Qwen3-VL en variantes 4B y 2B, detectores YOLO11n y YOLO11s adaptados a un dataset vietnamita de 82 clases, un modelo de fusión denominado vnd-duy-fusion, reconocimiento de voz Moonshine Tiny en vietnamita y síntesis de voz Piper en vietnamita.

El dato de parámetros declarado en safetensors (1.720.574.976, aproximadamente 1,72 mil millones) corresponde a un artefacto concreto del repo y no al conjunto agregado, ya que el repositorio contiene múltiples modelos de tamaños distintos (desde YOLO11n hasta Qwen3-VL 4B). El repo ocupa 18,7 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Contenedor multi-modelo: VLM (Qwen3-VL 2B/4B), detectores YOLO11n/YOLO11s, ASR Moonshine Tiny, TTS Piper, modelo de fusion vnd-duy-fusion |
| Parametros totales | 1.720.574.976 (artefacto safetensors declarado); el repo agrega varios modelos de tamanos distintos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen ONNX, GGUF y binarios QNN; no se detallan niveles de cuantizacion) |
| Idiomas soportados | no disponible (los componentes de voz y deteccion estan orientados a vietnamita) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx`), GGUF (llama.cpp multimodal), QNN (`.bin` context binary y `.dlc`) |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio. Su función es empaquetar y versionar artefactos de terceros y propios: Qwen3-VL (modelo de visión-lenguaje de Alibaba) en variantes 2B y 4B, YOLO11n y YOLO11s (Ultralytics) con una variante `yolo11s-vietnam82` ajustada presumiblemente a 82 clases del contexto vietnamita, Moonshine Tiny para reconocimiento de voz en vietnamita, Piper para síntesis de voz en vietnamita y un modelo de fusión propio (`vnd-duy-fusion`) sin especificación pública. No se aportan datos sobre tokens de entrenamiento, composición de dataset ni técnicas de alineación (RLHF/DPO) para estos componentes.

La innovación destacable es la ingeniería de despliegue, no la del modelo. El sistema define tres niveles: Tier 1 usa binarios de contexto QNN HTP fijados a `soc_model`, `dsp_arch` y `VTCM`, con una sonda de humo FastRPC sobre el cDSP antes de la descarga; Tier 2 usa `.dlc` QNN con ejecución heterogénea GPU/CPU para otros SoC Snapdragon; Tier 3 recurre a ONNX Runtime autocontenido (`save_as_external_data=False`, `batch=1`) y a llama.cpp multimodal GGUF como fallback universal, incluyendo una variante 2B para dispositivos con menos de 6 GB de RAM. La distribución usa punteros de canal (`stable.json`, `beta.json`, `round3-dev.json`) que permiten rollback instantáneo sin copia y actualizaciones delta por bundle, con verificación de integridad mediante `sha256` y `size_bytes` en streaming antes de la activación atómica.

## Capacidades

- Visión-lenguaje: los bundles Qwen3-VL 2B y 4B permiten descripción de imágenes, respuesta a preguntas visuales y conversación multimodal en dispositivo.
- Detección de objetos: YOLO11n y YOLO11s, con una variante especializada en 82 clases de contexto vietnamita.
- Reconocimiento de voz: Moonshine Tiny en vietnamita.
- Síntesis de voz: Piper en vietnamita.
- Fusión multimodal: el bundle `vnd-duy-fusion` integra señales de los componentes anteriores (sin especificación pública del mecanismo).
- Ejecución acelerada en NPU: binarios QNN HTP para Snapdragon con verificación previa de compatibilidad de hardware.
- Fallback portable: inferencia ONNX Runtime y llama.cpp en CPU/GPU para dispositivos sin NPU compatible.
- Actualizaciones delta y rollback por canal (stable/beta/dev) con verificación criptográfica.
- No se documentan tool calling, function calling, modo thinking ni soporte multilingüe general más allá de los idiomas de los componentes.

## Casos de uso

- Asistencia visual en movilidad: la app usa Qwen3-VL para describir el entorno o leer texto a través de la cámara, ejecutándose en la NPU del dispositivo sin enviar imágenes a la nube.
- Detección de objetos en tiempo real en campo: YOLO11s-vietnam82 permite identificar las 82 clases del dataset local en flujos de cámara, útil en inventario, agricultura o señalización vial en Vietnam.
- Dictado y transcripción offline: Moonshine Tiny convierte voz a texto en vietnamita sin conexión, adecuado para notas de voz o formularios por voz.
- Respuesta hablada accesible: Piper sintetiza respuestas en vietnamita para usuarios con discapacidad visual o en contextos manos libres.
- Despliegue en flotas heterogéneas de Android: la matriz de tiers permite publicar la misma app para dispositivos flagship con NPU y para gama media/baja mediante GGUF 2B, reduciendo la fragmentación de builds.
- Distribución OTA controlada: los canales stable/beta/dev con actualizaciones delta y rollback permiten desplegar nuevos modelos o runtimes a producción con reversión inmediata ante fallos.
- Investigación en edge AI: el repo sirve como referencia reproducible de empaquetado QNN/ONNX/GGUF para comparar latencia y precisión entre backends en el mismo dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivo objetivo: Android `arm64-v8a`; no está pensado para servidores x86.
- Tier 1: Snapdragon flagship con NPU Hexagon y soporte cDSP FastRPC; requiere coincidencia exacta de `soc_model`, `dsp_arch` y `VTCM` con el binario QNN publicado.
- Tier 2: otros SoC Snapdragon con ejecución QNN `.dlc` en GPU/CPU.
- Tier 3: cualquier Android con ONNX Runtime o llama.cpp; el bundle Qwen3-VL 2B GGUF está indicado para dispositivos con menos de 6 GB de RAM.
- El bundle Qwen3-VL 4B requiere presumiblemente más memoria que la variante 2B; no se especifica el mínimo exacto.
- Despliegue: QNN SDK (Qualcomm), ONNX Runtime Mobile, llama.cpp con `libllama.so` y `libmtmd.so`; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Vision Assistant Releases | Repos de modelos sueltos (p. ej. Qwen3-VL en HF) | Frameworks edge (p. ej. MLC-LLM, ExecuTorch) |
|---|---|---|---|
| Naturaleza | Repo de releases multi-modelo + runtimes | Pesos de un único modelo | Runtime y toolchain |
| Formatos | ONNX, GGUF, QNN `.bin`/`.dlc` | Safetensors, GGUF | Depende del backend |
| Aceleración NPU Android | Sí (QNN HTP con pinning de SoC) | No | Parcial |
| Versionado y rollback | Canales con punteros y sha256 | No | No aplica |
| Licencia | Apache 2.0 | Variable por modelo | Variable |
| Documentación de benchmarks | No disponible | Habitual | Habitual |

## Limitaciones y advertencias

- No es un modelo único: agregar métricas de rendimiento o contexto a nivel de repo es engañoso; cada bundle tiene sus propias características.
- El dato de 1,72 mil millones de parámetros corresponde a un artefacto safetensors concreto, no al total del repositorio (que incluye Qwen3-VL 4B, entre otros).
- Los binarios QNN Tier 1 están fijados a un SoC y DSP concretos; un cambio de dispositivo o versión de firmware puede invalidarlos.
- El soporte de idiomas parece centrado en vietnamita (ASR, TTS y detector de 82 clases); no hay confirmación de cobertura multilingüe.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad de los componentes.
- La licencia Apache 2.0 del repo no garantiza que los pesos de terceros (Qwen3-VL, YOLO11, Moonshine, Piper) tengan la misma licencia; conviene verificar cada componente antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación comunitaria.
- No hay información sobre cuantización, contexto máximo ni latencias, lo que dificulta planificar producción sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/truongan2795/vision-assistant-releases
- Qwen3-VL (modelo base de los bundles VLM): https://huggingface.co/Qwen
- Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- Moonshine (ASR de Useful Sensors): https://github.com/usefulsensors/moonshine
- Piper TTS: https://github.com/rhasspy/piper
- llama.cpp: https://github.com/ggml-org/llama.cpp
- ONNX Runtime: https://onnxruntime.ai/
- Qualcomm QNN SDK: https://www.qualcomm.com/developer/software/qualcomm-ai-engine-direct-sdk
