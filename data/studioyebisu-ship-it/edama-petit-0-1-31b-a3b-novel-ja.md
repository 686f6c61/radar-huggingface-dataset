# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja

## Resumen
edama-petit-0.1-31b-a3b-novel-ja es un ajuste fino mediante LoRA del modelo base third-intelligence/edama-petit-0.1-31b-a3b, orientado a la escritura creativa de novelas en japonés. El desarrollo corre a cargo de StudioYebisu-ship-it y se publica como checkpoint completo en BF16 (12 shards, 58,34 GiB) junto con el adaptador PEFT independiente y un kit de inferencia de bajo consumo de VRAM.

El modelo base es una arquitectura híbrida de tipo Mamba-2 más atención con MoE de 128 expertos (implementación `NemotronHForCausalLM`), con 31,2B parámetros totales y 3,2B activos. La especialización busca resolver dos problemas concretos del uso en japonés: la deriva de idioma durante el razonamiento y la escasa densidad descriptiva de las salidas del modelo base en tareas narrativas.

Es relevante ahora porque el autor documenta una comparación directa base frente a ajustado con métricas de generación real, y también porque el ecosistema publicado cubre el despliegue desde 8 GiB de VRAM hasta servidores con OpenAI-compatible `/v1/chat/completions`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + atención + MoE de 128 expertos (`NemotronHForCausalLM`, 52 capas) |
| Parametros totales | 31.269.676.480 (31.2B), BF16 |
| Parametros activos | 3.2B |
| Longitud de contexto | no disponible (la model card solo indica `max_seq_len=3072` durante el entrenamiento LoRA) |
| Tipos de cuantizacion | BF16 en este repositorio; GGUF `Q8_0` en el repositorio hermano `edama-petit-0.1-31b-a3b-novel-ja-gguf`; en la familia RP: `TQ2_0-Ternary`, `MXFP4_MOE`, `Q4_0`, `Q8_0`, `W4A8`, ternario estricto `{-1, 0, +1}` |
| Idiomas soportados | ja, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, 12 shards, 58.34 GiB) + adaptador PEFT LoRA (`adapters/edama-novel-ja-lora/`) |

## Arquitectura y entrenamiento
El modelo hereda del base una arquitectura híbrida de 52 capas que combina bloques Mamba-2 con bloques de atención y un MoE de 128 expertos, lo que activa 3,2B parámetros por token sobre un total de 31,2B. Sobre esa base se aplicó un ajuste LoRA con `r=64`, `alpha=128`, `dropout=0.05`, `max_seq_len=3072` y módulos objetivo `in_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj` y `down_proj`: 45.436.928 parámetros entrenables sobre 31.269.676.480 (0,145 %), repartidos en 93 módulos. La fusión se realizó en FP32 con volcado en streaming a BF16, con `unmatched_keys=0` y 93/93 tensores modificados.

La curva de validación parte de `val_loss` 2,8721 (`val_ppl` 17,67) en el paso 0 y llega al mejor valor en el paso 200: `val_loss` 1,2984 y `val_ppl` 3,66 (paso 50: 1,3320/3,79; paso 100: 1,3096/3,70; paso 150: 1,3007/3,67). La diferencia media de logits entre el adaptador PEFT y el modelo fusionado, medida en BF16 sobre tres sondas, es de 0,069687 (máximo 3,398438). No hay información sobre la composición del conjunto de datos de entrenamiento ni sobre etapas de RLHF o DPO.

## Capacidades
- Generación de texto narrativo en japonés para seis géneros evaluados: literatura pura, fantasía, fantasía oscura, misterio juvenil, novela de época y steampunk.
- Modo de razonamiento con etiquetas think, redactado íntegramente en japonés (ratio 1,0 frente a 0,0 en el base, que emitía notas en inglés).
- Diseño de trama en cinco fases dentro del bloque de razonamiento, con aumento medido de la longitud media del texto generado (1288,0 caracteres frente a 616,7 del base, 2,09x).
- Generación multi-turno: la model card documenta la ausencia de fugas al inglés en el segundo turno que sí aparecían en el base.
- Capacidad bilingüe ja/en (el inglés queda como idioma secundario, no como idioma de razonamiento).
- Integración con el ecosistema de despliegue: plantilla de chat (`chat_template.jinja`) y servidor compatible con `/v1/chat/completions` vía edama-studio.
- No se documenta soporte de tool calling, agentes, visión ni audio.

## Casos de uso
- Escritura de novela por capítulos: el modelo genera pasajes de 1200 caracteres aproximadamente por respuesta en japonés con modo de razonamiento activado, lo que permite trabajar con continuaciones largas y consistentes a partir de un esquema argumental.
- Diseño de trama previo a la redacción: el bloque de razonamiento en japonés produce estructuras en cinco fases, útil como paso intermedio en un pipeline de generación por fases.
- Continuación multi-turno de relatos: el comportamiento documentado en el segundo turno mantiene el idioma japonés, adecuado para sesiones de escritura iterativa con contexto acumulado.
- Estudio de integración con SillyTavern u otros clientes frontend: el servidor OpenAI-compatible de edama-studio permite conectar el modelo a interfaces de chat sin adaptar código.
- Evaluación de ajustes LoRA en modelos MoE híbridos: el repositorio incluye el adaptador PEFT independiente, métricas de entrenamiento y código de inferencia `--low-vram`, lo que sirve de referencia reproducible para entrenar adaptadores sobre arquitecturas Mamba-2 + atención con expertos dispersos.
- Inferencia en hardware de gama baja: combinado con el motor C++17/Rust de edama-studio con expertos en CPU, el autor reporta 5,10 GiB de pico de VRAM y 16,93 tok/s de decodificación en una configuración con límite de 8,0 GiB y variante ternaria RP.
- Entrenamiento adicional de LoRA en GPU de 16 GiB o más: el `kit/` incluido incluye código de inferencia con cuantización INT4 para MoE, orientado a ese rango de memoria.

## Benchmarks y rendimiento
Se incluye la comparativa de generación real documentada por el autor (GPU 0 con BF16, `temperature=0.7`, `top_p=0.95`, `top_k=20`, seis géneros):

| Metrica | base | novel-ja |
|---|---:|---:|
| Longitud media del texto | 616.7 | 1288.0 (2.09x) |
| Ratio de japonés en etiquetas think | 0.0 | 1.0 |
| Finalizacion correcta en fin de texto (/6) | 6 | 4 |
| Diversidad media de bigramas | 0.8042 | 0.5743 |
| Texto corrupto / fugas de herramientas | 0 / 0 | 0 / 0 |
| Velocidad media de generacion (tok/s) | 13.31 | 10.53 |

| Metrica de validacion | Valor |
|---|---:|
| val_loss paso 0 (base) | 2.8721 |
| val_loss paso 200 (mejor) | 1.2984 |
| val_ppl paso 0 (base) | 17.67 |
| val_ppl paso 200 (mejor) | 3.66 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM para el checkpoint BF16 completo: 58,34 GiB de pesos en 12 shards, no cabe en GPU de consumo.
- GGUF `Q8_0`: 30,92 GiB (8,51 bpw), orientado a equipos con 32 GB o más de memoria.
- Variante ternaria RP (`TQ2_0-Ternary`, 9,55 GiB) con exclusión de expertos a CPU y kernel AVX2+FMA en C++17/Rust: pico medido de 5,10 GiB de VRAM y 16,93 tok/s de decodificación dentro de un límite de 8,0 GiB, con 2,81x respecto al offload por PCIe.
- Capa no-experta (Mamba-2 + atención + experto compartido) estimada en unos 3,46 GiB residentes en GPU.
- Variante PyTorch `W4A8` de la familia RP: 4 shards, 17,97 GiB, compatible con T4 de 15 GiB.
- Variante ternaria estricta PyTorch: 3 shards, 11,14 GiB, con 23/23 expertos MoE residentes en GPU.
- El `kit/` incluido está pensado para 16 GB o más de VRAM y admite el modo `--low-vram`.
- Opciones de despliegue documentadas: `transformers` (librería declarada), `llama.cpp` para el GGUF `Q8_0`, notebook de Colab para la versión cuantizada y el motor edama-studio con servidor OpenAI-compatible.
- Latencia y throughput: 13,31 tok/s para el base y 10,53 tok/s para el ajustado en BF16 sobre GPU 0; 16,93 tok/s con el motor híbrido de offload en CPU.
- No se especifican modelos concretos de GPU (A100, H100, RTX 4090) recomendados en la información disponible.

## Comparativa con modelos similares
No se ha publicado en la información disponible una comparación con modelos de terceros. La única referencia cuantitativa es frente al modelo base del que deriva:

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-novel-ja | 31.2B totales / 3.2B activos | no disponible | 1288.0 caracteres medios, 10.53 tok/s, 100 % japonés en razonamiento | apache-2.0 | Hugging Face, GGUF Q8_0, kit de inferencia |
| third-intelligence/edama-petit-0.1-31b-a3b (base) | 31.2B totales / 3.2B activos | no disponible | 616.7 caracteres medios, 13.31 tok/s, 0 % japonés en razonamiento | no disponible | Hugging Face |
| edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja | 31.2B totales / 3.2B activos | no disponible | no disponible | apache-2.0 (según familia) | Hugging Face, BF16 y GGUF cuantizado |

## Limitaciones y advertencias
- Truncamientos prematuros: en la comparativa del autor, 2 de 6 casos terminaron antes del fin del texto (fantasía oscura y el segundo turno de la serie de dos turnos), y solo 4 de 6 completaron correctamente el final.
- Reducción de diversidad léxica: la diversidad media de bigramas baja de 0,8042 a 0,5743, lo que indica repetición mayor que en el modelo base.
- Caída de velocidad: 10,53 tok/s frente a 13,31 tok/s del base en las mismas condiciones de BF16.
- Idiomas limitados a ja y en; no está verificado el comportamiento en castellano ni en otros idiomas.
- Longitud de contexto efectiva no especificada; el entrenamiento LoRA se hizo con `max_seq_len=3072`, por lo que la generalización a ventanas mayores no está documentada.
- El checkpoint publicado en este repositorio es BF16 de 58,34 GiB: no es desplegable en GPU de consumo sin recurrir a los repositorios cuantizados de la familia.
- Licencia apache-2.0 en este repositorio; conviene verificar la licencia del modelo base y de los artefactos derivados antes de uso comercial, ya que no aparece detallada en la información disponible.
- Riesgo de alucinación y sesgos: no hay evaluación publicada al respecto en la información disponible; la naturaleza narrativa del ajuste incrementa las terminales creativas sin verificación factual.
- Las cifras de 5,10 GiB y 16,93 tok/s corresponden a la variante RP ternaria con offload, no al checkpoint BF16 de este repositorio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- GGUF Q8_0: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf
- Colab de la versión cuantizada: https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf/blob/main/colab/edama_quantized_colab_ja.ipynb
- Repositorio RP con kit y Engram: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja
- Colab de comparación base frente a ajustado: https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja/blob/main/kit/colab/edama_base_vs_ft_showcase.ipynb
- GGUF de rol: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-gguf
- PyTorch W4A8 de rol: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-w4a8
- PyTorch ternario estricto de rol: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary
- Motor de inferencia edama-studio (Apache-2.0): https://github.com/yebisu0529-ship-it/edama-studio
- Informe de comparación base frente a ajustado (incluido en el repositorio): `reports/base_vs_ft_showcase.md`
