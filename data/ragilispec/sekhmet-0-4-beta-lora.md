# ragilispec/Sekhmet-0.4-beta-LoRA

## Resumen

Sekhmet-0.4-beta-LoRA es un conjunto de adaptadores LoRA de rango 32 publicados por ragilispec sobre el modelo base Sekhmet-0.3-beta-Code-VL-MTP-BF16, un modelo multimodal de generacion de codigo de 9.000 millones de parametros basado en la arquitectura hibrida Qwen3.5. El paquete no contiene pesos completos: distribuye cuatro adaptadores PEFT (unos 145 MB cada uno en `adapter_model.safetensors`, 0,6 GB de repositorio) y un fichero `BUILD_RECIPES.json` con los coeficientes y hashes necesarios para reconstruir las variantes 0.4-beta Code (Model A), B-Balanced y B-Math.

La propuesta tecnica es un post-entrenamiento en dos etapas: primero rejection fine-tuning (RFT) con verificacion de ejecucion de tests para fusionar varios seeds, y despues una combinacion 2:1 de SFT multidisciplinar y aprendizaje de preferencias. Los adaptadores cubren 168 proyecciones lineales del modelo de texto, incluyendo las capas MLP (`gate_proj`, `up_proj`, `down_proj`), frente a las 72 proyecciones centradas en atencion de la version 0.3.

Su relevancia ahora es acotada pero concreta: es una receta reproducible y verificable de mejora de un modelo de 9B para C++17, Python y matematicas, con ganancias reportadas sobre el modelo base en GenCode (58 a 66 sobre 100), C++17 (21 a 25 sobre 40), GSM8K (84,91% a 91,13%) y MMLU-Pro CS (68,54% a 74,39%). Las cifras son autoinformadas por el autor y las evaluaciones se hicieron aplicando las diferencias directamente sobre Q8_0, no sobre BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformer hibrido Qwen3.5 (incluye Gated DeltaNet y Native MTP) |
| Parametros totales | No disponible para el adaptador; modelo base de 9B parametros |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (matriz objetivo de parche), F16, F32 y BF16 en el modelo base; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | `ornith-openfrontier-beta-notice` (categoria "other", fichero LICENSE en el repositorio) |
| Formato de pesos | safetensors (PEFT LoRA), `adapter_model.safetensors` de 145.273.480 bytes por adaptador; GGUF disponible en el repositorio hermano Sekhmet-0.4-beta-Code-GGUF |

Detalles adicionales del adaptador: rango `r=32`, `lora_alpha=64` (escala `alpha/r = 2,0`), 336 tensores A/B en total, y cobertura sobre `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `out_proj`, `q_proj`, `v_proj` y `o_proj`. Las claves se guardan con el prefijo `base_model.model.model.layers.*`.

## Arquitectura y entrenamiento

El modelo base es un hibrido sobre Qwen3.5 con 9.000 millones de parametros, componentes de vision (333 tensores) y Native MTP (15 tensores, `mtp.*` en BF16 y `blk.32.nextn.*` en GGUF). Los adaptadores LoRA solo afectan al modelo de texto: las proyecciones `linear_attn.in_proj_qkv` y `linear_attn.out_proj` de Gated DeltaNet se reordenaron para alinearlas con el layout GGUF, y los tensores de imagen y MTP se dejan intactos.

El entrenamiento parte de tres conjuntos de RFT con verificacion de ejecucion (los P325a, fusionando seeds s42 a s44 para Code y s42 a s46 para Unified) y de un adaptador especializado (P295a-s42). Las diferencias se combinan en FP32 con `ΔW = α × ΔW(P295a-s42) + β × mean(ΔW(P325a seeds))`, con α=0,3 y β=1,0 para Code. Sobre 0.3-beta Code se aplica un segundo ciclo: SFT multidisciplinar RC344 (1.326 ejemplos reales) con peso 0,50 y aprendizaje de preferencias RC356 con peso 0,25. RC356 combina SimPO (β=2,0, γ=0,5) con SFT sobre respuestas correctas (peso de perdida 1,0 y 0,5 respectivamente), usando 154 pares profesor-alumno (75 de C++17, 44 de Python y 35 de STEM), 1 epoca y 20 pasos con learning rate 8e-6. Se excluyeron 5 pares con mas de 1.408 tokens.

La composicion de preferencias es MOPD (mezcla de preferencias y SFT de respuestas correctas). El autor advierte que la comparacion de rank r=32 frente a r=8 esta contaminada porque los adaptadores y coeficientes difieren, y que el efecto aislado de cada cambio (por ejemplo, excluir ejemplos sinteticos de IFEval) no es separable porque cambiaron tambien las condiciones de evaluacion.

## Capacidades

- Generacion de codigo en C++17 y Python, con entrenamiento especifico en correccion de errores de compilacion y de tests.
- Razonamiento matematico (evaluado con GSM8K y B-Math).
- Capacidades de vision heredadas del modelo base (333 tensores de imagen no modificados por los adaptadores).
- Prediccion multi-token nativa (Native MTP) conservada en el modelo base.
- Generacion de texto general en japones e ingles.
- Soporte de tool calling y de conversacion multi-turno atribuido al modelo hermano Unified-GGUF; no se documenta explicitamente para este adaptador.
- Formato de salida estable: el autor reporta 0 errores de formato en la evaluacion Q8_0.

No se documentan capacidades de audio, modo thinking ni contextos extendidos en la informacion disponible.

## Casos de uso

- Generacion de codigo C++17 en local: el adaptador Model A resuelve 25 de 40 problemas de la evaluacion C++17 frente a 21 del modelo base, lo que lo hace adecuado para asistencia de programacion en entornos con GPU de 16 GB usando el GGUF Q8_0 ya parcheado.
- Reparacion de codigo que falla en tests: el entrenamiento RFT con verificacion de ejecucion y la mezcla MOPD con pares profesor-alumno estan orientados a corregir soluciones que no compilan o no pasan las pruebas, un escenario habitual en pipelines de CI.
- Razonamiento matematico asistido: con GSM8K en torno al 91-92%, es util para tutoria de problemas de aritmetica de varios pasos y para generar explicaciones paso a paso en ingles o japones.
- Replicacion de investigacion en post-entrenamiento: `BUILD_RECIPES.json` incluye hashes y coeficientes, permitiendo reproducir la mezcla 0.50×RC344 + 0.25×RC356 sobre el GGUF base y comparar variantes B-Balanced y B-Math.
- Evaluacion comparativa de tecnicas de alineacion: los cuatro adaptadores publicados (SFT, SFT ampliado, SimPO+SFT y un checkpoint intermedio) permiten medir el efecto de SFT frente a preferencias en un mismo modelo base de 9B.
- Desarrollo multilingue japones-ingles: el soporte declarado de ambos idiomas permite generar documentacion, comentarios de codigo y respuestas tecnicas en los dos idiomas con el mismo modelo.
- Base de investigacion para modelos hibridos Qwen3.5: al mantener intactos los tensores de vision y MTP, sirve para estudiar el efecto de adaptadores de texto sobre un backbone hibrido con Gated DeltaNet.

## Benchmarks y rendimiento

Todas las cifras son autoinformadas por el autor y se midieron aplicando las diferencias directamente sobre Q8_0, no sobre BF16.

| Benchmark | Base (Ornith-1.5-9B) | 0.3-beta Code | 0.4-beta Code |
|---|---|---|---|
| GenCode (interno, /100) | 58 | — | 66 |
| GenCode v2 (seleccion, /40) | — | — | 27 |
| Qwen3.5-9B-Q8_0 GenCode v2 | — | — | 27 (empate); total Qwen 70/100 |
| C++17 (/40) | 21 | 24 | 25 |
| GSM8K (N=1.319) | — | 84,91% | 91,13% |
| MMLU-Pro CS (N=410) | — | 68,54% | 74,39% |
| GSM8K parcial (N=200) | — | — | 92,00% (184/200) |
| MMLU-Pro CS parcial (N=150) | — | — | 78,67% (118/150) |
| B-Math GSM8K parcial (N=200) | — | — | 92,50% (185/200) |

Referencias de ablation del propio autor: RC341 con r=32 obtiene 66/100 en GenCode frente a 64/100 de la mezcla r=32/r=8; RC337 evaluado en RC339 con N=50 y 5-shot da 78,00% en GSM8K, mientras RC344 (sin ejemplos IFEval sinteticos) da 91,00% con N=200 y 8-shot; aplicar solo preferencias con peso 0,50 resuelve `cpp09` pero falla `v2_cpp12`; RC344 solo reduce GenCode de 66/100 a 64/100 al aplicarlo sobre Q8_0.

## Requisitos de hardware

- Inferencia del modelo base de 9B: aproximadamente 9-10 GB en Q8_0 y 5-6 GB en cuantizaciones de 4 bits (estimacion por tamano, no publicada por el autor).
- El autor muestra una demostracion local en GPU de 16 GB con llama.cpp; el repositorio GGUF de 0.4-beta Code pesa 9,97 GiB.
- Cabe en GPU de consumo como RTX 4090 (24 GB) y de forma ajustada en GPU de 16 GB (RTX 4060 Ti 16 GB, RTX 4080, RTX 5080) con Q8_0 y contexto moderado.
- Para entrenamiento o fusion de adaptadores se recomienda BF16 o FP32: el repositorio BF16 del modelo base ocupa 18,00 GiB, por lo que se necesita GPU de 24 GB o A100/H100 con memoria suficiente.
- Despliegue: llama.cpp (verificado por el autor sobre GGUF Q8_0), PEFT con Transformers para injertar y fusionar adaptadores, vLLM y TGI como opciones del ecosistema Qwen3.5 (no verificadas en la model card).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sekhmet-0.4-beta-LoRA | 9B (base) | No disponible | GenCode 66/100, C++17 25/40, GSM8K 91,13% | ornith-openfrontier-beta-notice | LoRA PEFT en HF |
| Sekhmet-0.3-beta-Code-VL-MTP-BF16 | 9B | No disponible | GenCode 58/100, C++17 21/40, GSM8K 84,91% | No disponible | BF16 en HF (18 GiB) |
| Qwen3.5-9B-Q8_0 | 9B | No disponible | GenCode v2 27/40; total 70/100 | No disponible | GGUF Q8_0 |
| Sekhmet-0.3-beta-Unified-GGUF | 9B | No disponible | No disponible | No disponible | GGUF en HF (17,01 GiB) |

La comparacion mas limpia es contra Ornith-1.5-9B y su propia variante 0.3-beta Code: las ganancias son medibles pero con evaluaciones internas y parciales. Frente a Qwen3.5-9B-Q8_0, Sekhmet empata en v2 (27/40) pero queda por debajo en el total (66 frente a 70), segun los datos del propio autor.

## Limitaciones y advertencias

- No es un modelo autonomo: necesita el modelo base Sekhmet-0.3-beta-Code-VL-MTP-BF16 y, para las recetas, el GGUF original `Sekhmet-0.3-Code-Q8_0.gguf` (SHA-256 `bf06e997...`), que no se incluye en el repositorio.
- El coeficiente por defecto de PEFT (1,0) es el doble del usado en evaluacion (0,50); cargar RC344 sin reescalar degrada GenCode de 66/100 a 64/100. Hay que usar `rescale_adapter_scale`.
- Aplicar el adaptador sobre el GGUF ya parcheado de 0.4-beta Code provoca doble aplicacion de las diferencias; el autor lo advierte explicitamente.
- Las evaluaciones se hicieron parcheando Q8_0 en FP32 y requantizando en bloques de 32; la equivalencia con la fusion en BF16 no esta verificada.
- Todos los benchmarks son internos, con muestras parciales (N=150 a N=200 en varios casos) y condiciones de evaluacion cambiantes; no hay resultados de MMLU, HumanEval ni otros benchmarks publicos.
- Idiomas limitados a japones e ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- Riesgo de alucinacion y sesgos no cuantificados: la model card no incluye evaluaciones de seguridad ni de sesgo.
- Licencia personalizada `ornith-openfrontier-beta-notice` y etiqueta beta: no se aclaran los terminos de uso comercial y el autor califica dos adaptadores (rc360) como material de investigacion comparativa, no listo para produccion.
- El modelo base incluye vision y MTP, pero los adaptadores no los entrenan ni los evaluan.
- Deriva observada: al aplicar la mezcla 2:1 se gana una tarea de C++17 pero se pierde una de Python; no hay garantia de mejora monotona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ragilispec/Sekhmet-0.4-beta-LoRA
- Modelo base: https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Code-VL-MTP-BF16
- GGUF de 0.4-beta Code: https://huggingface.co/ragilispec/Sekhmet-0.4-beta-Code-GGUF
- GGUF Unified 0.3-beta: https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Unified-GGUF
- BF16 Unified 0.3-beta: https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Unified-VL-MTP-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Repositorio base citado (Ornith-1.5-9B): https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Fichero de licencia: https://huggingface.co/ragilispec/Sekhmet-0.4-beta-LoRA/blob/main/LICENSE
