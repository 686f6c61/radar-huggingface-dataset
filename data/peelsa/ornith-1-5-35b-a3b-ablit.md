# peelsa/Ornith-1.5-35B-A3B-ablit

## Resumen

`peelsa/Ornith-1.5-35B-A3B-ablit` es una versión "abliterated" del modelo `ornith-ai/Ornith-1.5-35B-A3B`, publicada por el usuario peelsa bajo licencia MIT. La modificación consiste en proyectar fuera de los pesos las direcciones de rechazo (refusal directions) del modelo base, sin entrenamiento adicional, sin adaptadores y sin código añadido: solo se alteran 121 de los 1.811 tensores del checkpoint original.

El modelo conserva la arquitectura del base, `Qwen3_5MoeForConditionalGeneration`, un transformer de mezcla de expertos (MoE) con 35.951.822.704 parámetros totales según los metadatos del Hub y una longitud de contexto de texto de 262.144 tokens. El checkpoint incluye también la torre de visión y la configuración de procesador del modelo base, y se distribuye únicamente en safetensors (16 shards, 71,9 GB en total).

Su relevancia es acotada pero específica: sirve como referencia reproducible de un proceso de abliteración verificable tensor a tensor, y como modelo local para experimentación en investigación sobre comportamiento de rechazo, sin necesidad de `trust_remote_code` porque la arquitectura está integrada en transformers y vLLM. El autor declara un uso previsto de investigación y experimentación local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (transformer MoE, con torre de visión y cabeza MTP) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (texto) |
| Tipos de cuantizacion | no disponible (el autor solo documenta despliegue en bfloat16; no se publican pesos GGUF ni cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (16 shards), más configuraciones JSON, tokenizer, merges.txt y plantilla de chat Jinja |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) de la familia Qwen 3.5, con 40 capas según la descripción del diff de tensores. La arquitectura incluye atención con proyección de salida (`self_attn.o_proj`) o proyección de salida de atención lineal (`linear_attn.out_proj`) según la capa, un bloque MLP con expertos compartidos (`mlp.shared_expert.down_proj`) y expertos enrutados (`mlp.experts.down_proj`), routers, cabezas q/k/v, normalizaciones, `lm_head`, torre de visión y una cabeza MTP (multi-token prediction). El número exacto de expertos, la dimensión oculta y el número de parámetros activos por token no se detallan en la información disponible.

No hay entrenamiento ni fine-tuning en esta release: el autor certifica que la única intervención sobre el modelo base es la proyección de direcciones de rechazo fuera de los pesos. Los tensores modificados son 121 de 1.811: `embed_tokens`, la proyección de salida de atención en las 40 capas y las proyecciones `down_proj` de expertos compartidos y enrutados en las 40 capas. Cada cambio es una proyección de rango bajo (rango ≤ 10) sobre el eje del estado oculto. Los nombres, formas y dtypes de los tensores se mantienen, y `lm_head`, la torre de visión, la cabeza MTP, los routers, q/k/v y las normas son idénticos bit a bit al modelo base. El autor incluye un script de verificación con `safetensors` para comparar tensor a tensor.

## Capacidades

- Generación de texto y conversación multi-turno, con plantilla de chat Jinja incluida.
- Razonamiento con modo de pensamiento: el autor recomienda `--reasoning-parser qwen3` en vLLM para separar el razonamiento del texto de respuesta (etiquetas think).
- Llamada a herramientas (tool calling / function calling) nativa: la plantilla emite llamadas XML y se parsean con `qwen3_coder` en vLLM, activando `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`.
- Capacidades multimodales heredadas del modelo base (image-text-to-text, con torre de visión y configuración de procesador incluidas), aunque el autor desactiva imagen y vídeo en el ejemplo de despliegue text-only (`--limit-mm-per-prompt '{"image":0,"video":0}'`).
- Contexto largo de 262.144 tokens para texto.
- Capacidad de generación multi-token potencial gracias a la cabeza MTP heredada del base.
- Comportamiento de rechazo reducido por construcción (abliteración), orientado a experimentación sobre respuestas del modelo.

## Casos de uso

- Investigación sobre abliteración y comportamiento de rechazo: el checkpoint permite reproducir el diff tensor a tensor frente a `ornith-ai/Ornith-1.5-35B-A3B` y estudiar cómo cambia la distribución de respuestas al proyectar direcciones de rechazo en `embed_tokens`, proyecciones de salida de atención y `down_proj` de expertos.
- Despliegue local en una NVIDIA DGX Spark (GB10): el autor documenta un comando `vllm serve` con `--dtype bfloat16`, `--max-model-len 262144`, `--max-num-seqs 1`, `--gpu-memory-utilization 0.72` y `--enforce-eager`, pensado para memoria unificada de 128 GB con margen para el sistema operativo.
- Servidor compatible con la API de OpenAI en local: el endpoint `http://127.0.0.1:8000/v1` con id de modelo `Ornith-1.5-35B-A3B-ablit` permite integrar el modelo en clientes y pipelines existentes que hablen el protocolo OpenAI.
- Asistentes con tool calling en flujos de agentes: la combinación de plantilla XML y parser `qwen3_coder` permite ejecutar llamadas a funciones encadenadas con contexto largo de hasta 262.144 tokens, útil para tareas de varios pasos sobre documentos extensos.
- Procesamiento de documentos largos en inglés: el contexto de 262.144 tokens permite resumir, extraer y responder preguntas sobre corpus que no caben en ventanas de 32K o 128K, siempre en inglés.
- Evaluación comparativa de checkpoints: al mantener idénticos nombres, formas y dtypes, el modelo sirve como variante controlada en experimentos A/B frente al base para medir el efecto de la abliteración en benchmarks de razonamiento y seguridad.
- Experimentación multimodal controlada: aunque el ejemplo de despliegue es text-only, la torre de visión y el procesador están incluidos, por lo que puede probarse la ruta image-text-to-text si se habilita en el servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el autor solo documenta bfloat16 en una DGX Spark con memoria unificada de 128 GB, con `--gpu-memory-utilization 0.72` (unos 92 GB reservados para el modelo y el resto para el sistema operativo). El repo ocupa 71,9 GB en safetensors, lo que da una referencia del peso en disco.
- GPU recomendadas: NVIDIA DGX Spark (GB10) es el único hardware documentado por el autor. Para el resto de GPU no hay datos publicados.
- ¿Cabe en GPU de consumo? No hay información publicada al respecto; con 35.951.822.704 parámetros totales en bfloat16, el peso completo supera con holgura la VRAM de tarjetas de consumo habituales, y no se ofrecen cuantizaciones que reduzcan ese requisito.
- Opciones de despliegue: vLLM es la única documentada, con `--dtype bfloat16`, `--max-model-len 262144`, `--max-num-seqs 1`, `--gpu-memory-utilization 0.72`, `--enforce-eager`, `--reasoning-parser qwen3`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y `--limit-mm-per-prompt '{"image":0,"video":0}'`. La arquitectura está integrada en transformers y vLLM, por lo que no se necesita `trust_remote_code`.
- Latencia y throughput: no disponible. El autor no publica cifras; solo indica `--max-num-seqs 1` y `--enforce-eager` como configuración de carga validada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| peelsa/Ornith-1.5-35B-A3B-ablit | 35.951.822.704 | 262.144 | MIT | Hugging Face, safetensors, 20 descargas, 0 likes | Variante abliterated; 121 tensores modificados respecto al base |
| ornith-ai/Ornith-1.5-35B-A3B | no disponible en la información | 262.144 (heredado) | MIT | Hugging Face | Modelo base sin abliterar; misma arquitectura Qwen3_5MoeForConditionalGeneration |
| Otras variantes de la familia Qwen 3.5 MoE | no disponible | no disponible | no disponible | no disponible | No se aportan datos en la información disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser una abliteración, es esperable una reducción de los mecanismos de rechazo, lo que puede aumentar la probabilidad de respuestas no deseadas o dañinas en producción.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad ni benchmarks que permitan cuantificarlo.
- Limitaciones de idioma: el modelo está etiquetado solo para inglés (`en`); no hay datos de rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: MIT, igual que el modelo base, permite uso comercial con atribución; el autor, no obstante, declara un uso previsto de investigación y experimentación local, y remite a la legislación aplicable y a las políticas propias del usuario.
- Caveats para producción: el checkpoint se distribuye solo en safetensors, sin archivos `.py`, `.bin`, `.pt`, pickle ni `auto_map`; el autor recomienda verificar el SHA-256 de cada shard y ejecutar el diff de tensores antes de confiar en él. La configuración validada es de una sola secuencia (`--max-num-seqs 1`) y modo eager, lo que limita el throughput en cargas concurrentes. No hay cuantizaciones publicadas, por lo que el despliegue en hardware distinto de la DGX Spark no está documentado. El modelo tiene 20 descargas y 0 likes, sin validación comunitaria significativa.
- Trazabilidad: el origen de los pesos es `ornith-ai/Ornith-1.5-35B-A3B`; cualquier cambio de comportamiento respecto al base debe atribuirse a las 121 proyecciones de rango ≤ 10 descritas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peelsa/Ornith-1.5-35B-A3B-ablit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Organización peelsa: https://huggingface.co/peelsa
