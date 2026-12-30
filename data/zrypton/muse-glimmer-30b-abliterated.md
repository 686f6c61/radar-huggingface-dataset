# zrypton/Muse-Glimmer-30B-abliterated

## Resumen

Muse Glimmer 1.5 (30B) — Abliterated es una derivada de investigación en `bfloat16` del modelo multimodal denso `Muse-Glimmer-1.5-30B` de Meta Superintelligence Labs, publicada por el usuario `zrypton`. El checkpoint aplica ortogonalización direccional en el espacio de pesos para atenuar las direcciones de rechazo (refusal) del modelo original, con el objetivo declarado de estudiar cómo los modelos multimodales densos representan el rechazo, la abstención epistémica y el razonamiento con canales separados (`to=self` / `to=user`) a través de capas híbridas de atención local y global.

El modelo conserva la arquitectura del original: un decoder de 52 capas con `hidden_size=6656`, GQA con 32 cabezas de consulta y 2 de clave-valor, y un patrón de atención híbrido de tres capas de atención deslizante (2048 tokens) por cada capa de atención completa (39 locales y 13 globales), junto con un encoder de visión `ViT-G/14` de 1,8B parámetros. La ventana de contexto es de 1.048.576 tokens. La relevancia de esta ficha reside en que ilustra el patrón de modelos abliterated como objeto de estudio de interpretabilidad mecanística, no como artefacto listo para producción.

Con 160 descargas y apenas 2 likes en el momento de la consulta, se trata de una publicación de nicho, reciente (creada el 24 de diciembre de 2026) y orientada explícitamente a laboratorio. El autor advierte en la model card de que el checkpoint no está alineado para seguridad y no debe desplegarse sin moderación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (VLM): decoder de texto de 52 capas + encoder visual ViT-G/14 |
| Parametros totales | 29,78B (según metadatos del Hub); la model card desglosa 27,8B de decoder de texto + 1,8B de encoder visual |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | BF16 en safetensors; GGUF Q4_K_M (17 GB) publicado en un repo separado |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16); GGUF para llama.cpp/Ollama |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso multimodal de tipo vision-language. El decoder de texto consta de 52 capas con `hidden_size=6656`, `intermediate_size=19968` y atención GQA con 32 cabezas de consulta, 2 de clave-valor y `head_dim=128`. El patrón de atención es híbrido: cada bloque de tres capas con atención deslizante de ventana 2048 se alterna con una capa de atención completa, resultando en 39 capas locales y 13 globales. El modelo integra un encoder visual ViT-G/14 de 1,8B parámetros y una configuración de razonamiento con canales diferenciados: un canal `to=self` para razonamiento interno y un canal `to=user` para la respuesta final, cuyo presupuesto se controla mediante el parámetro `reasoning_effort` con cuatro niveles (`low` = 8, `medium` = 32, `high` = 256, `xhigh` = 512, este último por defecto).

No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, fases de RLHF/DPO). Respecto a la derivación, la model card indica que el checkpoint se ha obtenido mediante ortogonalización direccional en el espacio de pesos para atenuar las direcciones de rechazo, y que forma parte de un estudio de interpretabilidad con evaluación emparejada de 100 prompts frente al modelo base. La model card menciona una evaluación con `reasoning_effort="medium"`, `max_new_tokens=2048` y decodificación greedy, pero el texto proporcionado se interrumpe antes de exponer los resultados numéricos.

## Capacidades

- Generación de texto y razonamiento en inglés con canal de razonamiento interno configurable mediante `reasoning_effort` (cuatro niveles de presupuesto: 8, 32, 256 y 512).
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante el encoder ViT-G/14.
- Razonamiento de múltiples pasos con separación explícita entre canal `to=self` y canal `to=user`, decodificable con `skip_special_tokens=False` para aislar ambos canales.
- Atención de largo alcance: combinación de 13 capas globales con 39 capas de ventana deslizante de 2048 tokens, sobre una ventana total declarada de 1M tokens.
- Ajuste por template de chat con `apply_chat_template` usando `reasoning_effort`.
- Capacidad de razonamiento incremental con presupuesto controlado (`max_new_tokens` recomendado de 512 a 2048 según el nivel).
- No se documenta soporte de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Investigación en interpretabilidad mecanística: el modelo es un objeto de estudio para analizar cómo se codifica la dirección de rechazo en modelos multimodales densos y qué utilidad se conserva tras la ortogonalización direccional en el espacio de pesos. Requiere GPU de gama alta y evaluación controlada frente al checkpoint base.
- Estudio de canales de razonamiento: permite analizar la transición `to=self` → `to=user` y el efecto del presupuesto de razonamiento en la calidad de la respuesta final, útil para equipos que investigan modelos con razonamiento separado.
- Análisis de atención híbrida: con 39 capas locales de ventana 2048 y 13 globales, sirve para experimentar sobre cómo las capas globales capturan dependencias de largo alcance frente a las locales en tareas de visión y lenguaje.
- Evaluación comparativa de checkpoints: el par base/abliterated permite medir la degradación (o no) de capacidad en tareas estándar mediante benchmarks emparejados, como el estudio de 100 prompts publicado por el autor.
- Investigación de seguridad y alineamiento: el checkpoint facilita estudiar el fenómeno de la atenuación de rechazo y sus límites, siempre en condiciones de laboratorio aislado y con moderación externa.
- Experimentos de cuantización y despliegue en local: la disponibilidad de GGUF Q4_K_M (17 GB) permite validar el modelo en GPUs de consumo de 24 GB con Ollama, útil para prototipado de herramientas de análisis.

## Benchmarks y rendimiento

La model card menciona una evaluación emparejada de 100 prompts entre el modelo base y la versión abliterated en BF16 (`reasoning_effort="medium"`, `max_new_tokens=2048`, decodificación greedy, 100/100 turnos completados hasta `<|eot|>`), pero los resultados numéricos no están incluidos en la información disponible.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 60 GB solo de pesos (el repo ocupa 59,6 GB), lo que exige aceleradores de 80 GB o reparto en varias GPU; en GGUF Q4_K_M (17 GB) caben los pesos en una GPU de 24 GB con margen para la caché KV.
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16; en cuantización Q4_K_M, RTX 4090 / RTX 3090 (24 GB) son viables.
- Cabe en GPU de consumo: sí, únicamente en versiones cuantizadas (Q4_K_M de 17 GB) sobre GPU de 24 GB o superior; en BF16 no cabe en ninguna tarjeta de consumo actual.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `trust_remote_code=True` (obligatorio, ya que `AutoModelForCausalLM` no es correcto para esta configuración multimodal); Ollama (`zrypton/muse-glimmer-30b-abliterated` o desde GGUF en el Hub); llama.cpp mediante el GGUF; el repo no documenta vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `zrypton/Muse-Glimmer-30B-abliterated` | 29,78B | 1.048.576 | Apache 2.0 | HF, Ollama, GGUF | Derivada abliterated del base; no alineado para producción |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | 29,6B (27,8B texto + 1,8B visión) | 1.048.576 | Apache 2.0 | HF | Modelo original alineado; referencia para evaluación emparejada |
| Otros VLMs abliterated de tamaño 7B-14B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos fiables de alternativas equivalentes |

No se dispone de información suficiente para una comparativa detallada con modelos alternativos de la misma categoría; la referencia más directa y verificable es el modelo base del que deriva.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el checkpoint no está alineado para seguridad y puede producir respuestas inseguras o contrarias a políticas si se estimula de forma adversa. Cualquier uso debe acompañarse de moderación y filtrado externos.
- Las direcciones de rechazo están deliberadamente atenuadas; el modelo no debe usarse para fines ilegales, peligrosos o no éticos.
- Solo soporta inglés, según los metadatos; no hay declaración de capacidades multilingües.
- No hay datos de benchmarks publicados en la información disponible que permitan cuantificar pérdida o retención de capacidad en comparación con el base.
- La ventana de 1M tokens es declarada por la model card, pero no se documentan métricas de degradación en el extremo de esa longitud.
- La carga requiere `trust_remote_code=True` y la clase `AutoModelForImageTextToText`; usar `AutoModelForCausalLM` falla por tratarse de una configuración multimodal.
- Riesgo de alucinación: no cuantificado en la información disponible; siendo un modelo de 30B denso con canal de razonamiento y sin resultados de benchmarks, las alucinaciones son esperables.
- La licencia Apache 2.0 es permisiva, pero la model card impone una restricción ética adicional en forma de aviso de uso responsable que conviene respetar en despliegues.
- Es un artefacto de investigación con 160 descargas y 2 likes en la fecha de publicación; no hay evidencia de madurez ni de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zrypton/Muse-Glimmer-30B-abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF: https://huggingface.co/zrypton/Muse-Glimmer-30B-abliterated-GGUF
- Ollama: https://ollama.com/zrypton/muse-glimmer-30b-abliterated
- Repositorio de evaluación y análisis: https://github.com/sannidhyasahoo/muse-glimmer-interpretability
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
