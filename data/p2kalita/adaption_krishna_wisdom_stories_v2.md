# p2kalita/adaption_krishna_wisdom_stories_v2

## Resumen

`adaption_krishna_wisdom_stories_v2` es un adaptador LoRA (PEFT) publicado por el usuario `p2kalita` sobre el modelo base `Qwen/Qwen3.5-4B`. No es un modelo completo, sino un conjunto de pesos de ajuste fino generado con la plataforma AutoScientist de Adaption Labs mediante SFT (supervised fine-tuning) sobre un dataset de 3.969 filas denominado `kRISHNA_wisdom_stories_v2`, orientado a historias de sabiduría y consejo práctico en inglés.

El adaptador se entrenó en precisión mixta BF16 con pesos maestros FP32 y se guarda como tensores float32 sin cuantizar, con rango LoRA 64, alpha 128 y dropout 0,05 aplicado a los módulos de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El repositorio ocupa 0,4 GB, coherente con un adaptador de ese rango sobre un modelo de 4B.

Su relevancia es limitada y muy específica: se trata de un experimento de adaptación de dominio con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks públicos ni pipeline declarado. Es útil como ejemplo reproducible de un flujo SFT+LoRA gestionado por AutoScientist y como adaptador de nicho para respuestas con tono de consejo narrativo en inglés, pero no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `Qwen/Qwen3.5-4B` |
| Parametros totales | No disponible (adaptador LoRA r=64 sobre base de 4B; el tamaño del repo es 0,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Adaptador guardado en FP32 sin cuantizar; entrenado en BF16 mixto. No se documentan variantes GGUF/AWQ/GPTQ |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` (no se especifican terminos concretos) |
| Formato de pesos | safetensors (adaptador PEFT), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B`, un transformer decoder-only del que no se detallan en la informacion disponible el número de capas, cabezas ni longitud de contexto. El ajuste es un LoRA con `lora_r=64`, `lora_alpha=128`, `lora_dropout=0.05`, aplicado a los siete módulos lineales `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. El entrenamiento usó SFT en formato chat, con `train_on_inputs=false`, 4 épocas, batch size máximo, learning rate 1,5e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,06, weight decay 0,01, `max_grad_norm=1` y `min_lr_ratio=0,1`. Se realizaron 5 evaluaciones durante el proceso (`n_evals=5`).

Los pesos entrenables se mantuvieron como maestros FP32 y el adaptador se exportó directamente desde ellos en FP32, sin cuantización posterior. El dataset de entrenamiento tiene 3.969 filas con una distribución de dominios muy sesgada hacia `medical` (21%), `personal-growth` (17%) y `parenting-family` (11%), seguidas de `legal` y `career-workplace` (6% cada uno), `dating` (5%), `religion`, `math` y `personal-finance` (3% cada uno) y una cola larga de dominios con 1-2% o menos, incluyendo `code` (0%). No se documenta el número de tokens de entrenamiento, la composición lingüística del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con estilo narrativo y de consejo, orientada por el dataset de historias de sabiduría.
- Respuestas en formato chat multi-turno, ya que el entrenamiento usa `data_format: chat`.
- Cobertura temática amplia pero desequilibrada: salud, crecimiento personal, familia, legal, carrera, matemáticas básicas y finanzas personales.
- Capacidad de razonamiento y código: heredada del modelo base, pero el adaptador no fue entrenado específicamente en esos dominios (`code` aparece con 0% en el dataset).
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no documentados.

## Casos de uso

- Generación de contenido editorial de temática espiritual o de sabiduría: el adaptador produce respuestas con tono narrativo y consejo en inglés, adecuado para blogs, newsletters o fichas devocionales donde se quiera un estilo consistente.
- Asistente conversacional de nicho en inglés: para consultas de crecimiento personal, familia o salud con un registro cercano, aprovechando el formato chat con el que fue entrenado.
- Prototipado de flujos SFT+LoRA con AutoScientist: sirve como referencia reproducible de hiperparámetros (r=64, alpha=128, 4 épocas, LR 1,5e-4) para replicar el proceso en otros datasets.
- Evaluación de adaptadores de dominio: útil para estudiar cómo un LoRA de rango 64 sobre un modelo de 4B desplaza el comportamiento en dominios concretos frente al base, usando el conjunto de test held-out mencionado en la model card.
- Filtrado y reescritura de textos con estilo homilético: para reformular notas o apuntes en inglés con un tono de historia moral, siempre con revisión humana por el riesgo de alucinación.
- Base para ajustes posteriores: al ser un adaptador PEFT fusionable (`merge_and_unload`), puede combinarse con otros adaptadores o servir de punto de partida para un SFT adicional en dominios con 0% de cobertura como código o análisis de datos.
- Demostraciones educativas de PEFT: ejemplo mínimo de carga, fusión y despliegue con `transformers` + `peft` en un modelo de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación sobre un conjunto de test held-out in-distribution y otro de dominio más amplio para medir generalización, con gráficas de `win rates` y métricas de entrenamiento, pero no se incluyen cifras numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre un modelo base de 4B, los requisitos vienen determinados por `Qwen/Qwen3.5-4B`. En BF16 se estiman del orden de 8-10 GB de VRAM para pesos más overhead de contexto; en cuantización de 4 bits del modelo base, aproximadamente 3-4 GB. El adaptador en FP32 añade una fracción pequeña (repo de 0,4 GB).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia cómoda en BF16; GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070) son viables si se cuantiza el modelo base.
- Cabe en GPU consumer: sí, siempre que se cuantice el base o se use una GPU de 12 GB o más en BF16.
- Opciones de despliegue: `transformers` + `peft` (con `merge_and_unload` para fusionar el adaptador), vLLM con soporte LoRA, TGI con adaptadores, y llama.cpp/Ollama si se exporta el modelo fusionado a GGUF (no se documenta un GGUF publicado).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `adaption_krishna_wisdom_stories_v2` (LoRA sobre Qwen3.5-4B) | Adaptador r=64 sobre base de 4B | No disponible | Sin benchmarks publicados | `other` | Hugging Face, 0 descargas |
| `Qwen/Qwen3.5-4B` (modelo base) | 4B | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| Otros adaptadores LoRA de dominio sobre Qwen3.5-4B | Adaptadores de rango variable | Heredado del base | No disponible | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la comparación relevante es frente al propio modelo base, del que no se detallan cifras en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio fuerte: el 49% del dataset se concentra en `medical`, `personal-growth` y `parenting-family`; dominios como `code`, `data-analysis-visualization` o `travel` aparecen con 0%, por lo que el adaptador puede degradar el rendimiento del base en esas áreas.
- Riesgo de alucinación en temas sensibles: al estar orientado a consejo en salud, legal y finanzas, las respuestas deben revisarse; no hay evidencia de salvaguardas específicas.
- Idioma: entrenado solo en inglés; el rendimiento en castellano no está garantizado y probablemente sea inferior al del base.
- Licencia `other` sin términos detallados: no se puede confirmar que el uso comercial esté permitido; hay que consultar los términos del modelo base y del adaptador antes de producción.
- Sin benchmarks públicos: no hay métricas verificables de calidad ni comparativas frente al base.
- Estado del repositorio: 0 descargas y 0 likes, sin pipeline declarado, lo que sugiere un artefacto experimental sin validación comunitaria.
- Al ser un adaptador, requiere cargar el modelo base `Qwen/Qwen3.5-4B` y fusionar o servir el LoRA; no es un checkpoint autónomo.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no deben asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/p2kalita/adaption_krishna_wisdom_stories_v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs (plataforma AutoScientist): https://adaptionlabs.ai
