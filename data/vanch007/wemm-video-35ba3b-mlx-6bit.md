# vanch007/WeMM-Video-35BA3B-mlx-6bit

## Resumen

WeMM-Video-35BA3B-mlx-6bit es una conversion cuantizada en 6 bits con MLX de tencent/WeMM-Video-35BA3B, un modelo multimodal de video, audio e imagen-a-texto orientado a Apple Silicon. La publica el usuario vanch007 y esta pensada para ejecutarse de forma nativa con MLX y con el motor oMLX, mediante la herramienta mlx-wemm-video.

El modelo base combina una columna vertebral de lenguaje del tipo Qwen3.5 MoE, una torre de vision Qwen3-VL ViT de 27 capas y una torre de audio compuesta por un Whisper de 32 capas mas un Q-Former BERT de 2 capas. La conversion mantiene sin cuantizar las torres de vision y audio, cuantiza el backbone de lenguaje y los 256 expertos MoE en 6 bits afines, y conserva en 8 bits el router MoE y el shared_expert_gate.

Es relevante porque permite ejecutar un modelo multimodal de video y audio de gran tamano en hardware Apple Silicon con un peso total en disco de 31,81 GB, algo inviable para un Mac de consumo en su version sin cuantizar. La licencia Apache 2.0 y el soporte de ingles y chino lo hacen utilizable en entornos de desarrollo e investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (backbone Qwen3.5 MoE con Gated DeltaNet, torre de vision Qwen3-VL ViT de 27 capas, torre de audio Whisper de 32 capas + Q-Former BERT de 2 capas) |
| Parametros totales | 35BA3B (segun el nombre del modelo; no se aporta desglose verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine (group_size=64) para backbone y 256 expertos MoE; 8-bit affine (group_size=64) para router MoE y shared_expert_gate; bfloat16 para torre de vision; float16 para torre de audio; float32 para Gated DeltaNet A_log |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura combina un backbone de lenguaje MoE de la familia Qwen3.5 con 256 expertos, un router y un shared_expert_gate, ademas de un mecanismo Gated DeltaNet con parametro A_log en float32. La torre de vision es un ViT Qwen3-VL de 27 capas mantenido en bfloat16 sin cuantizar, y la torre de audio es un Whisper de 32 capas seguido de un Q-Former BERT de 2 capas en float16, cuya fidelidad frente a la referencia FP32 se verifica con coseno 0,999826.

La conversion cuantiza en 6 bits afines con group_size=64 el backbone de lenguaje y los 256 expertos MoE, y en 8 bits afines el router y el shared_expert_gate, con el objetivo de preservar la precision del enrutamiento de expertos. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto e imagen-a-texto (pipeline image-text-to-text).
- Comprension de video: procesa archivos de video y responde a instrucciones sobre la escena y el habla.
- Comprension de audio: transcripcion y resumen del habla mediante la torre Whisper + Q-Former.
- Razonamiento multimodal sobre contenido audiovisual.
- Conversacion multi-turno (tag conversational).
- Soporte de ingles y chino.
- No se documenta soporte explicito de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Analisis de video en local: el modelo recibe un archivo de video y un prompt como "Describe la escena y resume el habla", devolviendo una descripcion y un resumen del audio. Es adecuado para revisar grabaciones sin subir contenido a la nube.
- Transcripcion y resumen de reuniones: la torre de audio Whisper de 32 capas permite transcribir el habla y el backbone de lenguaje resume y estructura el contenido en ingles o chino.
- Accesibilidad audiovisual: generacion de descripciones de escenas y subtitulos resumidos para videos, util en flujos de revision de contenido.
- Investigacion multimodal en Apple Silicon: permite experimentar con un modelo MoE de 35BA3B en un Mac sin necesidad de GPU dedicada, gracias a la conversion MLX de 31,81 GB.
- Prototipado de aplicaciones de video y audio: la CLI python -m mlx_wemm_video.generate facilita integrar el modelo en scripts de procesamiento por lotes de archivos multimedia.
- Evaluacion de cuantizacion: la disponibilidad de variantes de 4, 6 y 8 bits permite medir el compromiso entre calidad y tamano en disco (23,27 GB, 31,81 GB y 40,35 GB respectivamente) para un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano en disco: 31,81 GB para la variante de 6 bits; 23,27 GB para la de 4 bits y 40,35 GB para la de 8 bits.
- VRAM/memoria unificada estimada: no disponible de forma verificada; el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- Hardware objetivo: Apple Silicon con MLX y oMLX; no se documentan GPU NVIDIA ni otros aceleradores.
- No se indica si cabe en GPU de consumo; el requisito real es memoria unificada suficiente en un Mac para alojar los 31,81 GB de pesos mas el estado de inferencia.
- Opciones de despliegue: MLX y oMLX mediante el repositorio vanch007/mlx-wemm-video; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanch007/WeMM-Video-35BA3B-mlx-6bit | 35BA3B (segun nombre) | no disponible | 6-bit MLX | Apache 2.0 | Hugging Face, MLX/oMLX |
| vanch007/WeMM-Video-35BA3B-mlx-4bit | 35BA3B (segun nombre) | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face, MLX/oMLX |
| vanch007/WeMM-Video-35BA3B-mlx-8bit | 35BA3B (segun nombre) | no disponible | 8-bit MLX | Apache 2.0 | Hugging Face, MLX/oMLX |
| tencent/WeMM-Video-35BA3B | 35BA3B (segun nombre) | no disponible | sin cuantizar | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de otra familia en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se documentan los idiomas ingles y chino; el rendimiento en castellano no esta garantizado.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- La cuantizacion en 6 bits del backbone y de los expertos MoE puede introducir degradacion de calidad frente al modelo base sin cuantizar; no se aportan metricas de evaluacion.
- Las torres de vision y audio se mantienen sin cuantizar, por lo que el ahorro de memoria se concentra en el backbone de lenguaje.
- No se documenta soporte de tool calling, agentes ni contexto largo; conviene validar estos usos antes de llevarlos a produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias de terceros (Qwen3.5, Qwen3-VL, Whisper) deben revisarse por separado.
- El despliegue esta limitado a Apple Silicon con MLX/oMLX; no hay soporte documentado para otros backends.
- Riesgo de alucinacion en descripciones de video y resumenes de audio no evaluado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/WeMM-Video-35BA3B-mlx-6bit
- Modelo base: https://huggingface.co/tencent/WeMM-Video-35BA3B
- Variante 4-bit: https://huggingface.co/vanch007/WeMM-Video-35BA3B-mlx-4bit
- Variante 8-bit: https://huggingface.co/vanch007/WeMM-Video-35BA3B-mlx-8bit
- Repositorio de inferencia: https://github.com/vanch007/mlx-wemm-video
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- X (Twitter) del autor: https://x.com/vanchYe
