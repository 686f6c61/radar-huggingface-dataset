# qwegnai/Qwen4-35B-A3B-QAT-v2-QWP_4

## Resumen

Qwen4-35B-A3B-QAT-v2-QWP_4 es una cuantizacion entrenada con QAT (Quantization-Aware Training) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario qwegnai. El modelo original es un transformer MoE (Mixture of Experts) de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos, disenado para tareas de texto e imagen-a-texto (pipeline `image-text-to-text`) en ingles y chino.

La principal novedad de esta version es el formato propietario QWP1, que combina esquemas hibridos Tile16 (`hq4a8_g64` para expertos MoE enrutados, `hq8a8_g64` para `lm_head` y proyecciones `qkvZ`, `hq8_g32` y `hq4_g32` para el resto de capas densas) con un fichero `ngram.bin` autocontenido (`QNGRAM v3`). El resultado pesa 20,719 GiB (22.246.900.327 bytes) mas 10,900 GiB de n-gramas, y solo carga en el runtime Qwegn v0.57.0+ sobre Apple Silicon con Metal 4.

Es relevante porque demuestra que una cuantizacion de 4 bits activada por QAT puede mantener una fidelidad alta frente al BF16 original (KL forward de 0,03295, acuerdo Top-1 del 94,72%) y superar en velocidad a la version v1 QAT: 5.034 t/s de prefill y 187,8 t/s de decode en un M5 Max con KV en `q4`. Al tratarse de un formato cerrado vinculado a un runtime concreto, su interes es experimental y de evaluacion, no de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con capas GDN, HC/mixer y torre de vision (ViT) |
| Parametros totales | ~35B en el modelo base; 34,50B en tensores cuantizados no-MTP medidos |
| Parametros activos | ~3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 73.728 tokens configurados en servidor (`--context-tokens 73728`) |
| Tipos de cuantizacion | Formato propietario QWP1: `hq4a8_g64` (80 tensores), `hq8a8_g64` (3), `hq8_g32` (62), `hq4_g32` (420), BF16 + `VQ2_G32` (752), mas `ngram.bin` en `VQ2_G32` |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | `model.qwp` (20,719 GiB) + `ngram.bin` (10,900 GiB); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atencion y capas GDN (`in_proj_{a,b}`, `qkvZ`), modulos HC/mixer en las 162 instancias detectadas y una torre de vision (ViT) para la entrada de imagen. La cuantizacion se exporta en una sola pasada desde `Qwen/Qwen4-35B-A3B` (revision `c93e56b8`) y se entrena con STE por bloques de 40 capas combinado con un LoRA Pure-KL de 150 pasos (`max_seq_len=3072`, `ema=0.99`, profesor BF16 exacto con `top-128`).

La innovacion tecnica es el esquema hibrido Tile16 sobre Metal 4: los expertos MoE enrutados usan `hq4a8_g64` con rotacion Tile16 y busqueda de clips por MSE; `lm_head` y una proyeccion `qkvZ` de la capa 36 usan `hq8a8_g64`; las proyecciones sensibles (`in_proj_{a,b}` y PLE) usan `hq8_g32`; y el resto de capas densas y HC/mixer usan `hq4_g32`. Los escalares (norms, embed, routers, ViT) se mantienen en BF16. Ademas se empaqueta un modelo de n-gramas local (`QNGRAM v3`) en `ngram.bin` que permite decodificacion especulativa (`DFlash-2` y `DSpine` con `d=7`).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multimodal texto-imagen, gracias a la torre ViT del modelo base.
- Modo de razonamiento "think" (las metricas del autor separan evaluaciones `think` y `direct`, con KL de 0,03676 y 0,02843 respectivamente).
- Razonamiento de tipo matematico y cientifico: el autor reporta resultados en suites con GPQA, SGPQA, AIME, Olimpia y MMLU.
- Generacion de codigo, con metricas de HumanEval y MBPP en el conjunto Code-100.
- Decodificacion especulativa integrada mediante n-gramas locales (DFlash-2 y DSpine, con 7 borradores).
- Inferencia con KV cache cuantizada (`--kv-mode q4`) y politicas de memoria (`maxResident`).
- No hay informacion sobre tool calling, function calling ni soporte de agentes multi-paso en la documentacion disponible.

## Casos de uso

- Evaluacion local de cuantizaciones en Apple Silicon: el modelo permite medir fidelidad frente a BF16 (KL, acuerdo Top-1, cosine de pesos) en un M5 Max sin GPUs dedicadas, util para investigar QAT de 4 bits en MoE.
- Despliegue de servidor local de bajo consumo: con `qwg serve --memory-policy maxResident --kv-mode q4 --context-tokens 73728` se puede servir un chat multimodal en chino e ingles con contexto de hasta 73.728 tokens en una maquina Apple Silicon.
- Prototipado de asistentes de codigo en local: las metricas Code-100 (74/100) y la velocidad de decode con DFlash-2 (287,4 t/s en codigo) permiten iterar sobre generacion de codigo en un portatil.
- Razonamiento cientifico y matematico de forma privada: el modelo obtiene 73/92 en Core-92 (GPQA, SGPQA, AIME) lo que lo hace apto para bancos de pruebas de razonamiento sin enviar datos a la nube.
- Investigacion de decodificacion especulativa con n-gramas: el pack `ngram.bin` de 10,900 GiB permite experimentar con DFlash-2 y DSpine para reducir la latencia de verificacion (reporta hasta -7,1% en ms/peticion).
- Sistemas de extraccion de informacion sobre imagenes y documentos escaneados en chino o ingles, aprovechando la torre ViT y el contexto largo.

## Benchmarks y rendimiento

Resultados reportados por el autor en Apple M5 Max con Qwegn v0.57.0+ y `--kv-mode q4`:

| Suite / metrica | v1 QAT | v2 QAT-v2 | Delta |
|---|---|---|---|
| `llmprobe` Core-92 (GPQA / SGPQA / AIME / Sec) | 70/92 (17/18/17/17/1) | 73/92 (17/21/17/17/1) | +3 |
| `llmprobe` Code-100 (HE / MBPP) | 73/100 (45/28) | 74/100 (44/30) | +1 |
| `llmprobe` Hard-50 (MMLU / Oly / LB / NJ) | 36/50 (26/2/3/5) | 37/50 (24/4/4/5) | +1 |
| `llmprobe` Quick (conf / dec / pref / TTFT / spec) | 89/89 · 185,8 · 4.305 · 74 ms · 394,6 | 89/89 · 187,8 · 5.034 · 67,5 ms · 410,8 | +16,9% prefill |
| Serial `T=1` / `8K` | 122,0 / 116,2 t/s | 125,1 / 121,2 t/s | +2,5% / +4,3% |
| `DFlash-2` Code / Math (`d=7`) | 277,9 / 280,0 t/s | 287,4 / 283,4 t/s | -7,1% / -4,5% ms/r |
| `DSpine` Code / Math (`d=7`) | 280,5 / 269,9 t/s | 276,0 / 285,4 t/s | -7,5% / -5,6% ms/r |
| `qwegn-gym ab` Direct Parity (2x24) | 83,33% (8,02 s) | 83,33% (7,53 s) | PASS (-6,1% wall) |

Fidelidad frente a BF16 original (evaluado en `eval32`, 13.723 tokens supervisados, `bf16_ppl=2.1617`):

| Metrica | v1 QAT | v2 QAT-v2 | Delta |
|---|---|---|---|
| MLX Forward KL overall | 0,03390 | 0,03295 | -2,8% |
| MLX Forward KL (think / direct) | 0,03788 / 0,02917 | 0,03676 / 0,02843 | -0,00112 / -0,00074 |
| Reverse KL / p95 Token KL | 0,03557 / 0,13825 | 0,03543 / 0,13430 | -0,00014 / -0,00395 |
| Top-1 Agreement (MLX / Metal f16 / Metal q4) | 94,57% / 94,32% / 94,29% | 94,72% / 94,67% / 94,45% | +0,15 / +0,34 / +0,15 pp |
| Hidden Cosine (mean / p05) | 0,9597 / no disponible | 0,9596 / 0,8908 | Igual |
| Weight Cosine / SQNR (34,50B) | 0,99640 / 21,51 dB | 0,99646 / 21,51 dB | +0,00006 |
| SQNR 2D denso / 3D expertos / HC / lm_head | 22,53 / 21,33 / no disponible / 46,76 dB | 22,70 / 21,32 / 22,51 / 44,53 dB | Denso +0,17 dB |

## Requisitos de hardware

- Almacenamiento: 34,0 GB de repositorio (20,719 GiB para `model.qwp` + 10,900 GiB para `ngram.bin`).
- Plataforma obligatoria: Apple Silicon con Metal 4 y el runtime Qwegn v0.57.0 o superior. No carga en otras plataformas ni formatos.
- Hardware de referencia del autor: Apple M5 Max, con prefill de 5.034 t/s, decode de 187,8 t/s y TTFT de 67,5 ms.
- No se ha publicado requisito de VRAM ni de memoria unificada; el flag `--stream-ngrams` indica que los n-gramas se pueden transmitir desde NVMe para reducir la memoria residente.
- Opciones de despliegue: solo Qwegn (`qwg run`, `qwg serve`, `qwg-gym ab`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Decodificacion especulativa opcional: `--mtp-backend dflash2` con pack `Qwen4-35B-A3B-QAT-DFlash2-QWP_4`, `--mtp-drafts 7`, o `DSpine` con `d=7`.
- KV cache cuantizada `q4` recomendada para maximizar velocidad y reducir memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponible |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QAT-v2-QWP_4 | ~35B totales, ~3B activos | hasta 73.728 tokens configurados | QWP1 hibrido Tile16 | Apache-2.0 | Solo Qwegn v0.57.0+ en Apple Silicon |
| Qwen4-35B-A3B-QAT-v1-QWP_4 | ~35B totales, ~3B activos | no disponible | QWP1 | Apache-2.0 | Solo Qwegn |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Formatos GGUF/MLX/AWQ del base | no disponible | no disponible | GGUF, MLX, AWQ | Apache-2.0 (heredada) | no confirmado en la informacion |

## Limitaciones y advertencias

- Riesgo de alucinacion propio de un modelo de lenguaje de 35B, atenuado pero no eliminado por la cuantizacion (KL forward de 0,03295 frente a BF16 sigue implicando desviacion en logits).
- Idiomas limitados a ingles y chino; el castellano no esta declarado como idioma soportado.
- Formato propietario QWP1: incompatible con safetensors, GGUF y MLX; no existe ruta de conversion documentada.
- Dependencia dura del runtime Qwegn v0.57.0+ y de Metal 4 (Apple Silicon); no funciona en GPUs NVIDIA ni en CPUs x86.
- El modelo base no esta documentado en la informacion disponible mas alla de su identificador; no hay datos de seguridad, sesgos ni red teaming.
- Licencia Apache-2.0 heredada: permite uso comercial con las obligaciones de la licencia, pero el formato y el runtime pueden imponer restricciones propias no detalladas.
- Despliegue en produccion desaconsejado frente a alternativas estandares por la falta de soporte en herramientas consolidadas y por la dependencia de un unico implementador.
- La informacion de benchmarks la proporciona el propio autor, sin verificacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-v2-QWP_4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion disponible.
