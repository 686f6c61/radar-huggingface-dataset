# poppo884/Qwen3.5-4B-Autoround-DFlash-a16w4

## Resumen

Qwen3.5-4B-Autoround-DFlash-a16w4 es un paquete compilado del modelo multimodal Qwen3.5-4B-Autoround, empaquetado por el usuario poppo884 a partir de los checkpoints publicados por SiMa.ai. No se trata de un modelo entrenado desde cero, sino de una build optimizada y precompilada para ejecutarse sobre hardware SiMa.ai Modalix mediante el runtime Neat, con decodificacion especulativa DFlash. El modelo base es un transformer de 4.000 millones de parametros con capacidad image-text-to-text (procesa imagen y texto y genera texto).

La relevancia de esta ficha es acotada y muy especifica: el artefacto solo es utilizable en dispositivos Modalix con Neat Runtime 0.6.0 o superior. Incluye tanto el modelo objetivo como su modelo borrador (draft) emparejado para decodificacion especulativa, lo que permite acelerar la generacion entre 2 y 4 veces respecto a la decodificacion estandar segun el autor. El contexto maximo es de 4.096 tokens (ampliable a 8.192 recompilando) y la entrada de imagen esta fijada a 448x448.

La cuantizacion es mixta: activaciones en BF16, pesos del modelo objetivo en INT4 y pesos del borrador/assistant en INT8. El repositorio ocupa 7,9 GB y se distribuye bajo licencia Apache 2.0. No es cargable con transformers.AutoModel: es un artefacto compilado para un acelerador concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), modelo base Qwen3.5-4B; compilado para SiMa.ai Modalix con decodificacion especulativa DFlash |
| Parametros totales | 4.000 millones (modelo base Qwen3.5-4B); el paquete incluye ademas un modelo borrador DFlash |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (entrada + salida); recompilable a 8.192 con MAX_NUM_TOKENS=8192 |
| Tipos de cuantizacion | Activaciones BF16, pesos objetivo INT4, pesos borrador/assistant INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos compilados para Modalix (LLiMa); no compatible con transformers.AutoModel ni GGUF/safetensors estandar |
| Resolucion de imagen | 448 x 448 fija |
| Tamano del repositorio | 7,9 GB |
| Runtime requerido | SiMa.ai Neat Runtime 0.6.0 o superior con LLiMa y soporte DFlash |

## Arquitectura y entrenamiento

El paquete se construye sobre Qwen3.5-4B-Autoround, un transformer de 4.000 millones de parametros con capacidad multimodal (procesa imagenes y texto y genera texto). Sobre ese modelo objetivo se acopla un modelo borrador DFlash (draft checkpoint basado en Qwen3.5-4B-DFlash-RTN-INT8) que implementa decodificacion especulativa: el borrador propone tokens que el modelo objetivo verifica, acelerando la generacion. Ambos componentes se compilan de forma conjunta con el compilador de SiMa.ai para ejecutarse en la NPU de Modalix.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable de este artefacto no es el entrenamiento, sino la compilacion: fusion de modelo objetivo y borrador, cuantizacion mixta INT4/INT8/BF16 y empaquetado para inferencia en hardware de borde. El proceso de recompilacion esta documentado en compile.sh y recompile.json, que fijan las revisiones de los checkpoints fuente.

## Capacidades

- Generacion de texto multimodal: acepta imagen y texto como entrada y produce texto (pipeline image-text-to-text).
- Descripcion y comprension de imagenes a resolucion fija de 448x448.
- Conversacion multi-turno dentro de una ventana de 4.096 tokens (entrada mas salida).
- Decodificacion especulativa DFlash con el modelo borrador emparejado, que acelera la generacion.
- Despliegue mediante CLI LLiMa (llima run) y APIs compatibles con OpenAI u Ollama segun la guia de SiMa.ai.
- Capacidades de tool calling, function calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en dispositivo de borde: sobre un Modalix, el modelo responde preguntas sobre imagenes capturadas localmente (por ejemplo, inspeccion visual) sin enviar datos a la nube, gracias a la compilacion para la NPU y a la resolucion fija de 448x448.
- Descripcion de imagenes en tiempo real con latencia reducida: la decodificacion especulativa DFlash ofrece entre 2 y 4 veces mas throughput de generacion que la decodificacion estandar, adecuado para aplicaciones interactivas donde importa el tiempo por token.
- Automatizacion industrial con privacidad: al ejecutarse en hardware Modalix local, permite procesar imagenes de planta o producto sin salir del entorno, cumpliendo requisitos de confidencialidad.
- Prototipado de asistentes visuales: mediante la demo GenAI Multimodal Assistant de SiMa.ai se puede validar rapidamente un asistente que combina imagen y texto antes de integrarlo en producto.
- Servicio de inferencia compatible con OpenAI/Ollama: siguiendo la guia "Serve GenAI Models", se puede exponer el modelo como endpoint para integrarlo en aplicaciones existentes que ya hablan esos protocolos.
- Evaluacion comparativa de decodificacion especulativa: el paquete incluye benchmarks.md y un modelo de decodificacion estandar equivalente, lo que permite medir la ganancia real de DFlash en un despliegue concreto.

## Benchmarks y rendimiento

El autor indica una aceleracion indicativa de 2 a 4 veces en throughput de generacion (decodificacion tras el primer token) frente al modelo de decodificacion estandar Qwen3.5-4B-Autoround-a16w4, dependiendo de la aplicacion, la entrada y la tasa de aceptacion del borrador. La model card remite a benchmarks.md para mediciones detalladas, pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K, tokens/s) en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: dispositivo SiMa.ai Modalix (acelerador de borde); no se ejecuta en GPU convencional.
- Runtime: SiMa.ai Neat Runtime 0.6.0 o superior, con LLiMa y soporte DFlash.
- Almacenamiento: aproximadamente 7,9 GB para el paquete completo (modelo objetivo mas borrador); la guia sugiere descargarlo en /media/nvme/llima/models/.
- VRAM estimada en GPU: no aplica; el artefacto esta compilado para la NPU de Modalix y no es cargable con transformers.AutoModel.
- GPU recomendadas (A100, H100, RTX 4090): no aplica para este artefacto compilado.
- Opciones de despliegue: CLI LLiMa (llima run), demo GenAI Multimodal Assistant y APIs compatibles con OpenAI u Ollama mediante la guia de SiMa.ai.
- Latencia y throughput: ganancia de 2 a 4 veces en generacion frente a la decodificacion estandar segun el autor; cifras absolutas no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3.5-4B-Autoround-DFlash-a16w4 (este) | 4.000 M + borrador | 4.096 (8.192 recompilando) | BF16 act., INT4 objetivo, INT8 borrador | Apache 2.0 | SiMa.ai Modalix |
| Qwen3.5-4B-Autoround-a16w4 | 4.000 M | no disponible | BF16 act., INT4 pesos | Apache 2.0 | SiMa.ai Modalix |
| Qwen3.5-4B-Autoround-Safetensors | 4.000 M | no disponible | safetensors (checkpoint fuente) | Apache 2.0 | GPU/CPU convencional |
| Qwen3.5-4B-DFlash-RTN-INT8-Safetensors | no disponible (borrador) | no disponible | INT8 | no disponible | GPU/CPU convencional |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto no es cargable con transformers.AutoModel; solo funciona en hardware SiMa.ai Modalix con el runtime Neat adecuado.
- Contexto limitado a 4.096 tokens en el paquete descargable; ampliarlo a 8.192 exige recompilar ambos componentes.
- La entrada de imagen esta fijada a 448x448; no admite otras resoluciones sin recompilar.
- La aceleracion de 2 a 4 veces es indicativa y depende de la tasa de aceptacion del borrador; no se aplica necesariamente al prefill ni a la latencia total de la aplicacion.
- Riesgo de alucinacion y sesgos: propios del modelo base Qwen3.5-4B; no se documentan en la informacion disponible.
- Idiomas soportados no documentados.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de los checkpoints fuente (simaai) y del modelo base Qwen.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; autor poppo884, no el empaquetador oficial SiMa.ai, aunque deriva de sus checkpoints.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/poppo884/Qwen3.5-4B-Autoround-DFlash-a16w4
- Modelo de decodificacion estandar: https://huggingface.co/simaai/Qwen3.5-4B-Autoround-a16w4
- Checkpoint objetivo: https://huggingface.co/simaai/Qwen3.5-4B-Autoround-Safetensors
- Checkpoint borrador: https://huggingface.co/simaai/Qwen3.5-4B-DFlash-RTN-INT8-Safetensors
- GenAI con LLiMa: https://developer.sima.ai/software/genai-llima/
- Servir modelos GenAI: https://developer.sima.ai/software/tutorials/serve-genai-models
- Guia de inicio de Neat: https://developer.sima.ai/software/getting-started/
- Demo GenAI Multimodal Assistant: https://developer.sima.ai/examples/app/genai%2Fmultimodal-assistant
- Benchmarks detallados: benchmarks.md (incluido en el repositorio)
