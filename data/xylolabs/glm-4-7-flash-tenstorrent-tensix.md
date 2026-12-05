# Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix

## Resumen

GLM-4.7-Flash-Tenstorrent-Tensix es una versión cuantizada del modelo zai-org/GLM-4.7-Flash, preparada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs). El modelo base pertenece a la familia GLM-4.5/4.7 del equipo GLM (Zhipu AI), una arquitectura MoE (Mixture of Experts) orientada a razonamiento, uso agéntico y generación de código. Esta variante no introduce cambios de arquitectura: su aportación es un pipeline de cuantización en formato block-floating-point bfloat4_b (BFP4) compatible con tt-metal, ttnn y tt-forge.

El repositorio contiene los pesos empaquetados en la carpeta `bfp4/`, con un tamaño de 17,764 GB frente a los 59,89 GB del modelo en BF16, lo que supone una reducción de aproximadamente el 70 % del peso. La cuantización se aplica a las proyecciones MLA, las MLP densas, las MLP enrutadas y las MLP compartidas, mientras que el resto de tensores se mantienen en bf16 o float32. La divergencia respecto al modelo original es baja: la KL media frente a BF16 es de 0,093059 sobre 16.288 posiciones de texto en inglés y coreano.

Es relevante para quienes despliegan modelos grandes en hardware no convencional: permite ejecutar un MoE de la clase GLM-4.7 sobre NPUs Tenstorrent sin recurrir a GPUs NVIDIA, con licencia MIT y scripts de empaquetado y verificación incluidos. El modelo está pensado para generación de texto en inglés y chino, y requiere Transformers 5.22.2 o superior para el quickstart de decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia GLM-4.5/4.7, tag `glm4_moe_lite`), con atención MLA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en MLA, MLP densa, MLP enrutada y MLP compartida; resto en bf16/float32 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (carpeta `bfp4/`, con `quant4.json` y `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia GLM-4.5/4.7, identificado en el repositorio con el tag `glm4_moe_lite`. La arquitectura emplea atención MLA (Multi-head Latent Attention), tal como se deduce de la presencia de las proyecciones `q_b_proj` y `kv_a_proj_with_mqa` en cada una de las 47 capas del decodificador. El proceso de cuantización de Xylolabs actúa sobre las proyecciones MLA, las MLP densas, las enrutadas y las compartidas, aplicando formato block-floating-point bfloat4_b; el resto de tensores permanece en bf16 o float32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original dentro de la información proporcionada. La model card tampoco detalla innovaciones de decodificación especulativa ni atención lineal. La contribución técnica destacable de esta variante es el pipeline de empaquetado para Tensix: antes de empaquetar, es necesario reordenar `q_b_proj` y `kv_a_proj_with_mqa` en cada capa, conservando las primeras 192 filas de cada cabeza de `q_b_proj` y las primeras 512 filas de `kv_a_proj_with_mqa`, y aplicando una permutación par/impar a los últimos 64 elementos del sufijo rotatorio. Los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar y verificar la ida y vuelta de los valores.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y generación de código, heredados del modelo base GLM-4.7-Flash orientado a tareas ARC (agénticas, razonamiento y código).
- Ejecución sobre NPUs Tenstorrent Tensix mediante ttnn y tt-metal, con layout TILE y memoria DRAM.
- Compatibilidad con Transformers 5.22.2 o superior para el flujo de decodificación estándar.
- Empaquetado y verificación de matrices cuantizadas mediante los scripts incluidos.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión ni audio para esta variante concreta.

## Casos de uso

- Despliegue de inferencia en hardware Tenstorrent: el modelo permite servir un MoE de la clase GLM-4.7 sobre NPUs Tensix, evitando la dependencia de GPUs NVIDIA y aprovechando el formato BFP4 nativo de tt-metal.
- Evaluación de cuantización BFP4 en producción: con una KL media de 0,093059 frente a BF16, sirve para medir la pérdida de calidad real en tareas de generación antes de adoptar el formato en un pipeline.
- Generación de texto bilingüe inglés-chino: adecuado para asistentes y herramientas internas que operen en ambos idiomas, los únicos declarados en la model card.
- Investigación en aceleradores alternativos: útil para comparar el rendimiento de tt-forge y ttnn frente a llama.cpp (Q4_K_M, 18,123 GB) o BF16 (59,89 GB) en el mismo modelo.
- Prototipado de asistentes de código: el modelo base está orientado a tareas de coding, por lo que esta variante permite probar flujos de generación de código sobre Tensix.
- Integración en pipelines de Transformers: el quickstart con `AutoModelForCausalLM` y `device_map="auto"` permite validar la corrección del modelo empaquetado antes de portarlo a la NPU.
- Verificación de empaquetado en CI: los scripts `pack_tensix.py` y `verify_grid.py`, con la opción `--device`, permiten comprobar de forma automática que los pesos empaquetados reproducen los valores originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas de fidelidad de la cuantización:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| `bfp4/` (este repo) | 17,764 | 0,093059 |
| Q4_K_M (llama.cpp) | 18,123 | 0,075853 |
| BF16 (modelo base) | 59,89 | 0 |

La KL se calcula sobre 16.288 posiciones de WikiText-2 (test) y Wikipedia en coreano, en texto plano y con la plantilla de chat.

## Requisitos de hardware

- VRAM/NPU: el formato BFP4 ocupa 17,764 GB empaquetados, frente a 18,123 GB de Q4_K_M y 59,89 GB de BF16; el espacio necesario en memoria del dispositivo debe cubrir los pesos más las activaciones y la caché KV.
- Hardware objetivo: NPUs Tenstorrent Tensix, mediante ttnn (`ttnn.open_device`, `ttnn.as_tensor` con `ttnn.bfloat4_b` y `ttnn.DRAM_MEMORY_CONFIG`).
- GPU consumer: no se documenta soporte en GPU consumer para esta variante; el flujo estándar de Transformers requiere `dtype="bfloat16"` y `device_map="auto"`, por lo que la memoria necesaria en GPU sería la del modelo en bf16, no la del empaquetado BFP4.
- Opciones de despliegue: Transformers 5.22.2 o superior para el quickstart; tt-metal/ttnn/tt-forge para ejecución en Tensix; llama.cpp solo como referencia comparativa de cuantización (Q4_K_M), no como formato de este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Tenstorrent-Tensix (este) | no disponible | no disponible | BFP4 (bfloat4_b) | MIT | Hugging Face, 200 descargas |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | BF16 | MIT | Hugging Face |
| GLM-4.7-Flash en Q4_K_M (llama.cpp) | no disponible | no disponible | Q4_K_M | MIT | Derivado del base |

La comparación se limita a variantes del mismo modelo base, ya que la información disponible no incluye datos de arquitecturas alternativas de tamaño comparable. La diferencia principal entre las tres variantes es el formato de cuantización y el hardware objetivo: BFP4 para Tensix, Q4_K_M para llama.cpp y BF16 como referencia de calidad.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte de castellano ni de otros idiomas.
- La cuantización BFP4 introduce una divergencia medible (KL 0,093059) superior a la de Q4_K_M (0,075853); conviene validar la calidad en la tarea concreta antes de producción.
- El pipeline de empaquetado exige reordenar `q_b_proj` y `kv_a_proj_with_mqa` con una permutación par/impar específica; una implementación que no respete este orden producirá resultados incorrectos.
- El quickstart de Transformers requiere la versión 5.22.2 o superior; versiones anteriores pueden no cargar el modelo.
- No se documentan capacidades de tool calling, agentes, visión ni audio para esta variante; no deben asumirse por herencia del modelo base.
- No hay datos publicados de benchmarks de tareas ni de latencia/throughput, lo que dificulta estimar el rendimiento real en producción.
- Riesgo de alucinación y sesgos del modelo base no documentados en la información disponible.
- La licencia MIT se hereda del modelo original; el código de los scripts (`pack_tensix.py`, `verify_grid.py`) es Apache-2.0 según `LICENSE-CODE`, y `NOTICE` identifica la revisión de origen y los cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio de código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper citado (arXiv:2508.06471): https://arxiv.org/abs/2508.06471
