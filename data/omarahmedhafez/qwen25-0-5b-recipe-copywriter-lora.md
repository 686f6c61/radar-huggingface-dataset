# Omarahmedhafez/qwen25-0.5b-recipe-copywriter-lora

## Resumen

`qwen25-0.5b-recipe-copywriter-lora` es un adaptador LoRA publicado por el usuario Omarahmedhafez sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct` de Alibaba Qwen. Su objetivo es generar fichas de receta estructuradas en JSON con un estilo editorial concreto ("HelloFresh-style") a partir de briefs culinarios de producto (SKU). El adaptador se ha entrenado en dos fases: primero con SFT supervisado y después con DPO para alinear la voz de marca, los límites de longitud SEO y la fidelidad a los ingredientes.

El proyecto es un experimento de post-entrenamiento aplicado a un dominio muy vertical (copywriting culinario) sobre un modelo pequeño de 0,5 mil millones de parámetros. Es relevante como ejemplo reproducible de pipeline LoRA SFT + DPO con TRL y Hugging Face Jobs, y como caso de estudio de los riesgos de sobreajuste y colapso de formato cuando se aplica DPO agresivo sobre un modelo muy pequeño.

La evaluación held-out publicada por el autor (n=12) muestra una mejora clara de la pérdida y la perplejidad tras el SFT, pero un colapso total de la validez del esquema JSON tras la fase DPO (0,0 % de validez de esquema frente al 75,0 % del modelo base). Es, por tanto, un adaptador útil como referencia metodológica más que como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA PEFT |
| Parametros totales | No disponible (modelo base Qwen2.5-0.5B-Instruct: ~0,5 B; el adaptador LoRA añade un subconjunto no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT; requiere cargar el modelo base por separado) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de la familia Qwen2.5. La configuración LoRA utilizada es `r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo `q_proj`, `k_proj`, `v_proj` y `o_proj` (es decir, las proyecciones de atención, sin tocar las MLP). El entrenamiento se ejecutó de forma remota con Hugging Face Jobs sobre GPU NVIDIA A10G en `bf16`.

La fase 1 (SFT con `trl.SFTTrainer`) usó 100 ejemplos curados de `sft_train.jsonl` del dataset `Omarahmedhafez/culinary-recipe-pages-sft-dpo`, con el objetivo de imponer un esquema JSON estricto (`GeneratedCopyPayload`), formato de 6 pasos y escalado de porciones 2/4/6. La fase 2 (DPO con `trl.DPOTrainer`, `beta=0.1`) usó 80 pares de preferencia contrastivos en `dpo_train.jsonl`, incluyendo revisiones editoriales human-in-the-loop, para alinear voz de marca, longitudes SEO de SERP, fidelidad a ingredientes y avisos de alérgenos FDA. Las señales DPO reportadas son: pérdida DPO 0,0806, precisión de recompensa 1,0 y margen de recompensa (chosen − rejected) 18,6309.

## Capacidades

- Generación de texto en inglés orientada a copywriting culinario.
- Generación de fichas de receta en JSON estructurado según el esquema `GeneratedCopyPayload` (en teoría; ver la sección de benchmarks para el colapso observado tras DPO).
- Formato de receta en 6 pasos con indicaciones de escalado para 2, 4 y 6 porciones.
- Alineación de voz de marca y límites de longitud SEO de SERP (objetivo de la fase DPO).
- Avisos de alérgenos con estilo FDA (objetivo de la fase DPO).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Generación de fichas de receta para catálogos de meal-kit: el adaptador recibe un brief de SKU (ingredientes, porciones, claims) y devuelve un JSON con título, descripción, pasos e información de alérgenos, siempre que se controle el formato en post-procesado.
- Prototipado de pipelines editoriales con revisión humana: sirve como primer borrador de copy culinario que un editor revisa antes de publicar, aprovechando el ajuste a voz de marca introducido por DPO.
- Estudio de técnicas de post-entrenamiento: es un caso reproducible de LoRA SFT + DPO con TRL sobre un modelo de 0,5 B, útil para investigar por qué el DPO colapsa el cumplimiento de esquema en modelos pequeños.
- Generación de variantes de texto SEO para fichas de producto: el adaptador fue entrenado para respetar límites de longitud de SERP, aunque la métrica de cumplimiento SEO cayó a 0 % tras DPO.
- Clasificación o reescritura de descripciones de ingredientes en pipelines de contenido: al estar ajustado al dominio culinario, puede usarse para normalizar y reescribir textos de receta antes de pasarlos a un validador de esquema.
- Evaluación comparativa de adaptadores LoRA: como referencia para medir el impacto de DPO frente a SFT puro en métricas de formato y latencia (12,0 s base → 15,3 s SFT → 16,9 s SFT+DPO en la evaluación del autor).

## Benchmarks y rendimiento

Evaluación held-out publicada por el autor sobre `sft_eval.jsonl` (n=12):

| Metrica | Base Qwen2.5-0.5B-Instruct | Tras SFT (LoRA) | Tras SFT + DPO |
|---|---:|---:|---:|
| Eval cross-entropy loss | 1,8058 | 0,9621 | 1,0796 |
| Eval perplexity | 6,085 | 2,617 | 2,944 |
| Validez de esquema JSON (%) | 75,0 % | 50,0 % | 0,0 % |
| JSON crudo estricto sin fences (%) | 75,0 % | 50,0 % | 0,0 % |
| Claves y pasos requeridos (%) | 58,3 % | 50,0 % | 0,0 % |
| Cumplimiento de longitud SEO (%) | 16,7 % | 41,7 % | 0,0 % |
| Pydantic schema pass completo (%) | 16,7 % | 41,7 % | 0,0 % |
| Latencia media de generación (ms) | 12 032,7 | 15 322,6 | 16 919,4 |

Señales DPO de la fase 2: pérdida DPO 0,0806, precisión de recompensa 1,0 y margen de recompensa 18,6309, sobre NVIDIA A10G en `bf16`.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores son específicas del dominio y del esquema del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es pequeño; el consumo dominante es el modelo base Qwen2.5-0.5B-Instruct. En `fp16`/`bf16` el modelo base ocupa aproximadamente 1 GB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; en servidor, A10G, L4, A100 o H100 funcionan sin problema. El autor entrenó en NVIDIA A10G en `bf16`.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM; también es viable en CPU con cuantización.
- Opciones de despliegue: el adaptador se carga con `peft.PeftModel.from_pretrained` sobre el modelo base con `transformers`. Para servir en producción puede fusionarse el adaptador en el modelo base y desplegarse con vLLM, TGI, llama.cpp u Ollama tras convertir a GGUF. No se documenta una receta de despliegue concreta más allá del snippet de inferencia con `transformers` + `peft`.
- Latencia y throughput estimados: la latencia media de generación reportada en la evaluación del autor es de 16,9 s tras SFT+DPO (frente a 12,0 s del modelo base) sobre el hardware de evaluación; no se especifica el tamaño de salida ni el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen25-0.5b-recipe-copywriter-lora` (este) | ~0,5 B base + LoRA | No disponible | Adaptador LoRA SFT+DPO para copywriting culinario en JSON | Apache 2.0 | Hugging Face (23 descargas, 0 likes) |
| `Qwen/Qwen2.5-0.5B-Instruct` (base) | ~0,5 B | No disponible en la informacion proporcionada | Modelo instructivo generalista | Apache 2.0 | Hugging Face |
| Adaptadores LoRA culinarios o de dominio público | No disponible | No disponible | Ajuste fino de dominio sobre modelos pequeños | Variable | No disponible |

No se dispone de comparativas publicadas frente a otros adaptadores LoRA de dominio culinario ni frente a modelos de tamaño similar especializados en generación de recetas estructuradas. La comparación más directa es con el propio modelo base, cuyos resultados en la evaluación del autor se incluyen en la tabla de benchmarks.

## Limitaciones y advertencias

- Colapso de formato tras DPO: la validez de esquema JSON cae al 0,0 % en la evaluación held-out (n=12) tras la fase DPO, frente al 75,0 % del modelo base y el 50,0 % tras SFT. El adaptador no es fiable para producir JSON válido sin validación y reparación en post-procesado.
- Tamaño de evaluación muy reducido: n=12 ejemplos, lo que hace que las métricas tengan alta varianza y no sean concluyentes.
- Sobreajuste probable: el SFT usa solo 100 ejemplos y el DPO 80 pares de preferencia; el dominio de aplicación queda muy restringido al estilo y esquema del dataset del autor.
- Sesgos conocidos: no se documentan sesgos específicos, pero al estar entrenado solo en inglés y en un dominio culinario concreto, el comportamiento fuera de dominio no está caracterizado.
- Riesgo de alucinación: el objetivo declarado de DPO es reducir la alucinación de ingredientes, pero no hay métricas publicadas de fidelidad a ingredientes en la información disponible.
- Limitaciones de idioma: solo inglés (`en`); no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el adaptador depende del modelo base Qwen2.5-0.5B-Instruct, cuya licencia también debe respetarse.
- Caveat para producción: la latencia media de generación (16,9 s) y el colapso de formato hacen que este adaptador no sea apto para producción sin una capa de validación de esquema, reparación de JSON y control de calidad editorial.
- El repositorio tiene un tamaño reportado de 0,0 GB, coherente con un adaptador LoRA de pequeño tamaño, pero no se detalla el número exacto de parámetros del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/Omarahmedhafez/qwen25-0.5b-recipe-copywriter-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Omarahmedhafez/culinary-recipe-pages-sft-dpo
- Librería PEFT: https://github.com/huggingface/peft
- Librería TRL: https://github.com/huggingface/trl
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
