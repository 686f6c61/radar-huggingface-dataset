# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix es una versión cuantizada del modelo Ornith-1.5-9B, publicada por Xylolabs para su ejecución sobre aceleradores NPU de Tenstorrent (arquitectura Tensix). El modelo base lo desarrolla Ornith Team y está construido sobre Qwen3.5, del que hereda parte de su arquitectura. Esta variante no introduce cambios en los pesos originales más allá de la cuantización: su objetivo es hacer viable el despliegue del modelo de 9.000 millones de parámetros en hardware Tensix con un formato de precisión reducida (BFP4/BFP8) que mantiene una divergencia controlada respecto al modelo en BF16.

La relevancia de esta ficha radica en que ejemplifica el ecosistema creciente de cuantizaciones específicas para hardware no convencional. Frente a las alternativas GGUF o AWQ orientadas a GPU de consumo, aquí el formato está optimizado para las matrices de datos de bloque (block floating point) de los NPU de Tenstorrent, con un tamaño empaquetado de 8,231 GB y una divergencia media de KL de 0,0545 respecto al modelo BF16.

El modelo soporta generación de texto con modo de razonamiento opcional (etiquetas think), plantilla de chat compatible con Qwen y capacidades multimodales heredadas del base (el código de ejemplo usa `AutoModelForImageTextToText`). Los idiomas declarados son inglés y coreano. La licencia es MIT, con la salvedad de que el modelo base incorpora componentes de Qwen3.5 bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5, con capas DeltaNet y atención; cuantización para Tensix (BFP) |
| Parametros totales | 9.000 millones (9B, según nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en entradas DeltaNet, Q/K/V de atención y MLP; BFP8 (bfloat8_b) en salidas DeltaNet/atención; resto en BF16 |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | MIT (modelo base); componentes Qwen3.5 bajo Apache 2.0 |
| Formato de pesos | safetensors, empaquetado para Tenstorrent Tensix (carpeta `bfp4/`) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B se construye sobre Qwen3.5, lo que implica una arquitectura transformer con capas de atención y componentes DeltaNet (mecanismo de atención lineal/estado recurrente característico de las variantes Qwen con DeltaNet). La model card menciona explícitamente entradas y salidas de DeltaNet, atención Q/K/V y capas MLP, lo que confirma la presencia de estos bloques híbridos. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada.

La innovación técnica de esta publicación es la cuantización BFP (block floating point) para Tensix: los tensores se agrupan en bloques con exponente compartido, lo que permite representar valores en bfloat4_b y bfloat8_b con menor huella de memoria y mayor eficiencia en las matrices de datos del NPU. La divergencia media de KL frente al modelo BF16 es de 0,0545, un valor que cuantifica la pérdida de fidelidad de la distribución de salida. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` (de tensix-bfp-gptq v0.1.0) para empaquetar y verificar los pesos en el formato Tensix.

## Capacidades

- Generación de texto autoregresiva con plantilla de chat compatible con Qwen (`apply_chat_template`).
- Modo de razonamiento opcional mediante etiquetas think, activable o desactivable con `enable_thinking`.
- Capacidades multimodales heredadas del base: el código de ejemplo carga el modelo con `AutoModelForImageTextToText`, lo que sugiere soporte de entrada imagen-texto (no confirmado en detalle en la model card).
- Soporte multilingüe limitado a inglés y coreano según los metadatos de idioma.
- Integración con Hugging Face Transformers (`from_pretrained`, `generate`).
- Ejecución sobre NPU Tenstorrent Tensix mediante empaquetado previo de pesos.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso con agentes en la información disponible.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el caso principal es ejecutar un modelo de 9B en NPU Tensix sin GPU, aprovechando el formato BFP4/BFP8 para reducir la huella de memoria a 8,231 GB empaquetados. Adecuado para entornos que ya operan hardware Tenstorrent y quieren evitar la dependencia de CUDA.
- Inferencia de texto en inglés y coreano: el modelo puede gestionar generación de respuestas y resúmenes en ambos idiomas, útil para productos dirigidos a mercados coreano-parlantes o documentación bilingüe.
- Razonamiento con modo thinking: para tareas que requieren cadena de razonamiento (matemáticas, lógica, análisis), se puede activar el modo de razonamiento y desactivarlo en consultas simples para reducir latencia.
- Prototipado de asistentes conversacionales: con la plantilla de chat de Qwen y `apply_chat_template`, se puede integrar en un backend de conversación multi-turno, siempre que la ventana de contexto (no documentada) sea suficiente.
- Evaluación de cuantización BFP en producción: investigadores pueden usar esta variante para medir el impacto real de BFP4/BFP8 en calidad (KL 0,0545) frente al BF16, comparando salidas en tareas concretas.
- Procesamiento multimodal ligero: si se confirma el soporte de imagen, podría emplearse para descripción de imágenes o extracción de información de documentos escaneados, aunque la model card no detalla esta capacidad.
- Verificación y empaquetado de pesos en pipelines internos: los scripts `pack_tensix.py` y `verify_grid.py` permiten integrar la conversión y validación de pesos en un flujo de CI para hardware Tensix.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El único dato de rendimiento disponible es la divergencia de cuantización:

| Metrica | Valor |
|---|---|
| Tamano empaquetado (GB) | 8,231 |
| Divergencia media KL a BF16 | 0,0545 |
| Formato | BFP4 (bfloat4_b) + BFP8 (bfloat8_b) + BF16 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: los pesos empaquetados ocupan 8,231 GB en formato BFP4; en BF16 el modelo de 9B requeriría aproximadamente 18 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (no GPU NVIDIA). La ejecución requiere el empaquetado previo con `pack_tensix.py`.
- GPU de consumo: no es el objetivo de esta variante; el formato BFP está pensado para Tensix, no para CUDA. Para GPU de consumo habría que recurrir a otras cuantizaciones del modelo base (GGUF, AWQ), no disponibles en este repositorio.
- Opciones de despliegue: Hugging Face Transformers con `device_map="auto"` (según el ejemplo de la model card) y el flujo de empaquetado Tensix (`pack_tensix.py`, `verify_grid.py`).
- Latencia y throughput: no disponibles en la información proporcionada.
- Memoria: el repo completo ocupa 19,3 GB, aunque la carpeta `bfp4/` empaquetada son 8,231 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Tenstorrent-Tensix | 9B | no disponible | BFP4/BFP8 | MIT | Tenstorrent Tensix |
| Ornith-1.5-9B (base) | 9B | no disponible | BF16 | MIT | GPU/CPU genérica |
| Qwen3.5 (upstream) | no disponible | no disponible | BF16 y otras | Apache 2.0 | GPU/CPU genérica |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada. La comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- La cuantización BFP4/BFP8 introduce una divergencia de distribución (KL media 0,0545) respecto a BF16; en tareas sensibles a precisión (matemáticas, código) puede degradar la calidad.
- Solo se declaran inglés y coreano; el rendimiento en castellano no está garantizado ni documentado.
- No se especifica la longitud de contexto soportada, lo que impide planificar casos de uso con documentos largos.
- No se documentan capacidades de tool calling ni de agentes; asumirlas sería una extrapolación no verificada.
- El hardware objetivo es NPU Tenstorrent Tensix; no es directamente ejecutable en GPU NVIDIA sin conversión adicional.
- La licencia MIT del modelo base convive con componentes Qwen3.5 bajo Apache 2.0; conviene revisar `UPSTREAM_QWEN_LICENSE` y `NOTICE` antes de un uso comercial.
- Riesgo de alucinación inherente a los modelos de lenguaje de 9B; no hay evaluación publicada que lo cuantifique.
- El modelo tiene pocas descargas (161) y ningún like, lo que sugiere una validación comunitaria escasa.
- El código de ejemplo de la model card usa una ruta local (`Ornith-1.5-9B-Tenstorrent-Tensix/bfp4`) en lugar del ID de Hugging Face, lo que puede requerir ajustes para descarga directa.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix)
- [Modelo base Ornith-1.5-9B](https://huggingface.co/ornith-ai/Ornith-1.5-9B)
- [Repositorio tensix-bfp-gptq v0.1.0](https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0)
- [Documentación de Tenstorrent](https://docs.tenstorrent.com)
- [Página de release de Ornith-1.5](https://ornith.ai/ornith_1_5.html)
- [BENCHMARKS.md del repositorio](https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md)
- [Licencia MIT del repositorio](https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix/blob/main/LICENSE)
