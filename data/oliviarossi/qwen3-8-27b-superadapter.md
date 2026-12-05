# OliviaRossi/Qwen3.8-27B-SuperAdapter

## Resumen

Qwen3.8-27B-SuperAdapter es un checkpoint fusionado publicado por el usuario OliviaRossi que aplica el adaptador LoRA `harness-hub/Qwen3.8-27B-super-adapter` sobre el modelo base `Qwen/Qwen3.8-27B`. La fusión se realiza con `LORA_STRENGTH=1.0`, un rango de 96, alpha de 192.0 y 256 matrices objetivo fusionadas en float32, lo que produce un modelo denso de aproximadamente 27.780 millones de parámetros (27,78 B) listo para inferencia sin necesidad de cargar el adaptador por separado.

El interés del checkpoint radica en que integra el adaptador de forma permanente y sincroniza una plantilla de chat mejorada (`Improved-Chat-Template-for-Qwen-3.x`) tanto en `chat_template.jinja` como en `tokenizer_config.json`, lo que facilita su uso directo en pipelines conversacionales y de codificación agéntica. La model card lo etiqueta como `image-text-to-text` y `agentic-coding`, lo que sugiere capacidades multimodales y orientación a tareas de agentes.

Se trata de una publicación de la comunidad con escasa tracción (155 descargas y 2 likes en el momento de la consulta), distribuida bajo licencia Apache 2.0 y con un tamaño de repositorio de 55,6 GB en formato safetensors. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8, tag `qwen3_5`/`qwen3.8`); detalles internos no disponibles |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repos de terceros (mradermacher: `Qwen3.8-27B-SuperAdapter-GGUF` y `-i1-GGUF`); cuantizaciones concretas no especificadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 55,6 GB); GGUF en repos externos |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión LoRA, no de un entrenamiento desde cero. Sobre el checkpoint base `Qwen/Qwen3.8-27B` se aplica el adaptador `harness-hub/Qwen3.8-27B-super-adapter` con fuerza 1.0, rango 96 y alpha 192.0, fusionando 256 matrices objetivo en precisión float32 para preservar la fidelidad numérica de la combinación. La política MTP (multi-token prediction) se mantiene según el modelo base (`keep_base`), es decir, no se altera respecto al checkpoint original.

No se dispone de información sobre el volumen de tokens de entrenamiento del adaptador, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card únicamente documenta el proceso de fusión y la sincronización de la plantilla de chat. El tag `agentic-coding` sugiere que el adaptador fue entrenado para reforzar comportamientos de codificación agéntica, pero no se aportan detalles técnicos sobre dicho entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational`.
- Procesamiento image-text-to-text (entrada de imagen y texto), según el `pipeline_tag` declarado.
- Codificación agéntica (`agentic-coding`), orientada a tareas de agentes y razonamiento multi-paso.
- Plantilla de chat mejorada integrada, sincronizada en `chat_template.jinja` y `tokenizer_config.json`.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Modo thinking: no disponible.

## Casos de uso

- Asistentes de codificación en IDE: el tag `agentic-coding` y la plantilla de chat mejorada permiten integrar el modelo en extensiones de editor para autocompletado, refactorización y explicación de código en conversaciones multi-turno.
- Agentes autónomos de resolución de tareas: al estar orientado a flujos agénticos, puede emplearse como motor de razonamiento en pipelines que descomponen tareas en pasos y ejecutan acciones sobre herramientas externas.
- Análisis de documentos con imagen: gracias al pipeline image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto a instrucciones textuales.
- Chat de soporte técnico: la plantilla de chat sincronizada facilita conversaciones multi-turno con formato consistente en aplicaciones de atención al usuario.
- Prototipado rápido de aplicaciones conversacionales: al ser un checkpoint fusionado en safetensors, se carga directamente sin gestionar adaptadores LoRA, lo que simplifica el despliegue en entornos de desarrollo.
- Investigación sobre fusión de adaptadores: sirve como referencia reproducible para estudiar el efecto de fusionar LoRA con fuerza 1.0 y rango 96 sobre un modelo base de 27 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 55,6 GB solo de pesos, más overhead de KV cache; se recomienda al menos 64-80 GB de VRAM.
- VRAM en cuantización GGUF (según repos de mradermacher): no se especifican los tamaños concretos de cada cuantización; a título orientativo, un modelo de 27,78 B en Q4 ronda los 16-18 GB, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: A100 80 GB, H100 80 GB para precisión completa; para cuantizaciones GGUF, GPUs consumer de gama alta (RTX 4090 con 24 GB) podrían ser suficientes en cuantizaciones de 4 bits, aunque no se confirma.
- Cabe en GPU consumer: probablemente en cuantización GGUF de 4 bits sobre RTX 4090 o similar; no confirmado.
- Opciones de despliegue: llama.cpp u Ollama para los GGUF de mradermacher; vLLM o TGI para safetensors en BF16 (compatibilidad con la arquitectura Qwen3.8 no verificada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-SuperAdapter | 27,78 B | No disponible | Apache 2.0 | safetensors, GGUF | Checkpoint fusionado con LoRA de codificación agéntica |
| Qwen/Qwen3.8-27B (base) | ~27 B | No disponible | Apache 2.0 (presumible) | safetensors | Modelo original sin adaptador |
| harness-hub/Qwen3.8-27B-super-adapter | Adaptador LoRA (rango 96) | No disponible | No disponible | safetensors (adaptador) | Requiere cargarse sobre el base |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Publicación de la comunidad con muy baja tracción (155 descargas, 2 likes); no hay validación independiente de calidad.
- No se han publicado benchmarks, por lo que el rendimiento real frente al modelo base es desconocido.
- No se documentan idiomas soportados; el comportamiento multilingüe no está garantizado.
- No se confirma soporte de tool calling ni de modo thinking, pese al tag `agentic-coding`.
- Riesgo de alucinación inherente a los modelos de lenguaje de esta escala; sin datos de evaluación específicos.
- La fusión LoRA con fuerza 1.0 puede alterar el comportamiento del modelo base de formas no documentadas.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del adaptador original antes de uso comercial.
- El pipeline declarado es image-text-to-text, pero no se detalla la arquitectura de visión ni su calidad.
- Tamaño de 55,6 GB en safetensors: requiere hardware de gama alta para inferencia en precisión completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OliviaRossi/Qwen3.8-27B-SuperAdapter
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Plantilla de chat mejorada: https://huggingface.co/OliviaRossi/Improved-Chat-Template-for-Qwen-3.x
- GGUF (mradermacher): https://huggingface.co/mradermacher/Qwen3.8-27B-SuperAdapter-GGUF
- GGUF i1 (mradermacher): https://huggingface.co/mradermacher/Qwen3.8-27B-SuperAdapter-i1-GGUF
