# tim518/Qwen3.8-27B-Wenyan-GGUF

## Resumen

Qwen3.8-27B-Wenyan-GGUF es una compilación en formato GGUF (cuantización Q4_K_M) del modelo Qwen3.8-27B-Wenyan, una edición del modelo base Qwen/Qwen3.8-27B realizada por el usuario tim518. La modificación consiste en una edición de pesos sin gradientes (gradient-free) que fuerza al modelo a responder en chino clásico tradicional (文言文) independientemente del idioma de la pregunta, sin necesidad de system prompt alguno. No hay fine-tuning, ni LoRA, ni bucle de entrenamiento: solo se modifican ocho tensores del modelo base.

El interés técnico de esta ficha reside en el método de edición: se calculan direcciones de estilo mediante activaciones contrastivas y se aplican actualizaciones de rango 1 sobre las capas 40 a 47 del modelo, concretamente en el tensor `mlp.down_proj.weight`. El resultado es un modelo que conserva la estructura y gran parte de las capacidades del Qwen3.8-27B original, pero cuya salida queda estilísticamente desplazada hacia el chino clásico. El repositorio incluye además un proyector visual (mmproj) sin probar.

El modelo tiene 26.895.998.464 parámetros totales (aproximadamente 27B), licencia Apache-2.0 y un tamaño de repositorio de 17,7 GB. Está pensado para experimentación con edición de modelos y estilización lingüística, no para uso en producción como agente o herramienta de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B) con edición de pesos en capas 40-47 |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (4,98 bits/peso) para el modelo de texto; F16 para el proyector visual (mmproj) |
| Idiomas soportados | zh, en (salida forzada a chino clásico tradicional) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (también existe una build NF4 para transformers en otro repositorio) |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 27B parámetros. La edición no implica entrenamiento: se generaron 200 preguntas cortas (mitad en inglés, mitad en chino tradicional) y se obtuvieron respuestas del modelo sin modificar en dos condiciones: sin system prompt y con un system prompt que solicitaba chino clásico tradicional. A partir de esas activaciones se calculó una dirección de estilo `û_L` como la diferencia de medias de activaciones del residual stream sobre los tokens de respuesta (teacher-forced) entre las respuestas clásicas y las por defecto, capa por capa.

Dado que `û` por sí sola hacía que las preguntas en inglés respondieran en chino clásico pero con caracteres simplificados, se añadió una segunda dirección `d_trad,L` (chino clásico tradicional menos chino clásico simplificado) para corregir el script. La incorporación se realiza mediante `W'_L = W_L + outer(Δ_L, v_L)`, con `Δ_L = ‖r_L‖ · (0.144 · û_L + 0.036 · d̂_trad,L)` y `v_L = h̄_L / ‖h̄_L‖²`, donde `h̄_L` es la media de la entrada a `down_proj` en tokens de respuesta por defecto. Como las capas lineales del modelo de texto no tienen sesgo, `v·h ≈ 1` hace que cada actualización de rango 1 actúe como un sesgo a lo largo de `Δ`. Solo cambian ocho tensores: `mlp.down_proj.weight` en las capas 40 a 47. El resto es idéntico al modelo base.

La conversión a GGUF se realizó con llama.cpp `786da85` (b12827): `convert_hf_to_gguf.py --no-mtp` a bf16 y posterior `llama-quantize Q4_K_M` sin imatrix. El GGUF embebe la plantilla de chat (thinking desactivado por defecto) y los valores de muestreo por defecto: temperatura 0,7, top_p 0,8, top_k 20, repeat penalty 1,05, min_p 0.

## Capacidades

- Generación de texto en chino clásico tradicional (文言文) de forma consistente, independientemente del idioma de entrada.
- Estilización lingüística forzada sin system prompt: la dirección de estilo está incorporada en los pesos.
- Conservación parcial de las capacidades del modelo base: respuesta a preguntas generales, explicaciones conceptuales y conversación multi-turno.
- Capacidad de visión teórica mediante el proyector `mmproj-Qwen3.8-27B-Wenyan-F16.gguf`, aunque no ha sido probada.
- Soporte de plantilla de chat embebida con opción de thinking (desactivado por defecto; activable por petición con `chat_template_kwargs: {"enable_thinking": true}`).
- Capacidades multilingües limitadas a zh y en en la práctica; la salida siempre se desplaza al chino clásico.
- No se garantiza soporte fiable de tool calling, function calling ni razonamiento agéntico multi-paso (la model card lo desaconseja explícitamente).

## Casos de uso

- Experimentación con edición de modelos: el repositorio sirve como caso de estudio reproducible de edición de pesos sin gradientes mediante direcciones de activación contrastivas, útil para investigadores que quieran replicar o extender la técnica.
- Generación de texto estilizado en chino clásico: redacción de textos con registro literario tradicional para proyectos editoriales, educativos o de recreación histórica, sin necesidad de prompts de sistema.
- Docencia de chino clásico: generación de ejemplos y paráfrasis en 文言文 para materiales didácticos, con revisión humana obligatoria por la pérdida de precisión factual.
- Investigación sobre sesgos de estilo: análisis de cómo una edición de rango 1 en capas tardías afecta a la distribución de salida y a la fidelidad factual, comparando con el modelo base.
- Pruebas de robustez de cuantización: evaluación de si una edición de pesos sobrevive a la cuantización Q4_K_M (la model card reporta que sí, con 93%/100% de respuestas en clásico para EN/ZH).
- Demostraciones interactivas de estilización: despliegue local con llama-server para mostrar la transformación de registro en tiempo real (aproximadamente 12 tokens/s en una NVIDIA GB10).
- No recomendado para atención al cliente, generación de código en producción, agentes o cualquier tarea que requiera exactitud numérica o JSON válido.

## Benchmarks y rendimiento

Evaluación sobre 60 preguntas retenidas (30 EN / 30 ZH), sin system prompt, muestreo por defecto del GGUF, `max_tokens 800`. Juez: Qwen3.8-27B sin editar (build NVFP4).

| Version | Clasico = si (EN / ZH) | Correcto = si (EN / ZH) |
|---|---|---|
| bf16 (vLLM) | 93% / 97% | 60% / 60% |
| Q4_K_M (este repo, llama-server) | 93% / 100% | 53% / 73% |
| FP8 (vLLM, no publicado) | 93% / 97% | 67% / 63% |

Control: el modelo base sin editar, convertido y cuantizado del mismo modo y con los mismos ajustes, respondió 0 de 12 preguntas de muestra en chino clásico (inglés entra, inglés sale). Las diferencias en "correcto" están dentro del ruido para este tamaño de muestra (una pregunta equivale a 3,3 puntos). Velocidad en una NVIDIA GB10 con llama-server: aproximadamente 12 tokens/s para una petición individual.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 16,7 GB; se recomienda al menos 18-20 GB de VRAM para cargar el modelo con contexto moderado. El proyector visual F16 añade 0,93 GB.
- GPU recomendadas: NVIDIA GB10 (probada, ~12 tokens/s), A100, H100 para mayor throughput; RTX 4090 (24 GB) puede alojar el Q4_K_M con contexto limitado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 20 GB o más con cuantización Q4_K_M; no cabe en GPUs de 16 GB sin reducir contexto o usar cuantizaciones menores (no publicadas en este repositorio).
- Opciones de despliegue: llama.cpp / llama-server (probado), con `--jinja --reasoning off -ngl 999`. Existe build NF4 para transformers en `tim518/Qwen3.8-27B-Wenyan-NF4`. llama-cpp-python, Ollama y LM Studio no fueron probados según la model card.
- Latencia y throughput: ~12 tokens/s en una NVIDIA GB10 con llama-server para una petición individual; no se han publicado datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Wenyan-GGUF (este) | ~27B | no disponible | Apache-2.0 | Edición de pesos para chino clásico | GGUF Q4_K_M y NF4 |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | Apache-2.0 | Modelo generalista | Pesos originales (bf16) |
| Qwen3.8-27B-Wenyan-NF4 | ~27B | no disponible | Apache-2.0 | Misma edición, formato NF4 | Transformers |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (edición estilística de pesos) en la información proporcionada. La comparación con el modelo base se limita a la tasa de respuestas en chino clásico (0/12 en el base frente a 93%/100% en el editado).

## Limitaciones y advertencias

- Precisión degradada, especialmente en inglés, ciencia, programación y preguntas numéricas; el contenido se sustituye a menudo por cosmología vaga (magnetismo explicado como 陰陽之氣, dígitos de pi incorrectos, secuencias mal contadas).
- Código, JSON, tool calls y números exactos se rompen; no debe usarse como agente ni como modelo de tool calling.
- Las peticiones de traducción se responden en chino clásico en lugar de traducirse.
- Algunos prompts provocan bucles sobre una frase.
- El proyector visual mmproj no está probado; llama-cpp-python, Ollama y LM Studio tampoco.
- La evaluación es pequeña (30 preguntas por idioma), por lo que las diferencias de precisión están dentro del ruido.
- Es obligatorio usar `--reasoning off` en llama-server; de lo contrario, el modo auto activa thinking e inyecta un system message, lo que rompe el comportamiento previsto.
- No debe añadirse system prompt: la edición está diseñada para funcionar sin él.
- Licencia Apache-2.0 permite uso comercial, pero la degradación factual hace desaconsejable su uso en producción para tareas que requieran exactitud.
- El modelo base bf16 original no está publicado; solo existen las builds GGUF y NF4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tim518/Qwen3.8-27B-Wenyan-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build NF4 para transformers: https://huggingface.co/tim518/Qwen3.8-27B-Wenyan-NF4
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
