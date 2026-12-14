# unigilby/DeepSeek-V4.1-Flash-1214-DERISKED-lora

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-lora es un adaptador LoRA de rango 8 extraído mediante SVD truncado de la diferencia de pesos entre el checkpoint FP8 `Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8` y el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Lo publica el usuario `unigilby` con licencia MIT y el objetivo declarado de aplicar una modificación de dominio (Domain Weight Modification, α = 4.0, sin SFT) sobre el modelo base sin duplicar sus pesos.

El adaptador ocupa 10,57 MiB en disco (5.408 KiB en GPU en BF16) y modifica únicamente 26 proyecciones densas `attn.wo_b` en las capas 14 a 39, dejando intactos los expertos enrutados y compartidos, la visión, Engram y el MTP DSpark. Está pensado para servirse de forma concurrente junto al modelo base dentro de un servidor `tensorfold-dsv41` en Apple Silicon, de modo que las peticiones al alias base produzcan salidas bit a bit idénticas y las peticiones al alias `derisked` apliquen el LoRA por slot.

Su relevancia es acotada pero técnica: demuestra un flujo de extracción de LoRA por SVD sobre deltas cuantizados en FP8 y una arquitectura de serving multi-alias sin coste adicional de memoria base, aunque el ecosistema está restringido a Apple Silicon (Metal) y la runtime CUDA no está soportada todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 8 sobre proyecciones densas `attn.wo_b` del modelo base DeepSeek-V4.1-Flash-1214 |
| Parametros totales | No disponible (adaptador de 10,57 MiB en disco, 5.408 KiB en GPU) |
| Parametros activos | No aplica (adaptador; el modelo base es MoE según referencias a expertos enrutados y compartidos) |
| Longitud de contexto | No disponible en la información del adaptador; el ejemplo de serving usa `--context 65536` |
| Tipos de cuantizacion | Adaptador en F32 en disco y BF16 en GPU; compatible con packs SiOQ v0.9.3 del base (`L0-nax`, `L0-msimd`, `2.9bpw-nax`, `DynaMoE-2.1bpw-nax`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` + `extraction_manifest.json` |
| Rango y escalado | `r = 8`, `lora_alpha = 8` (scale = 1.0, ajustable en runtime con `TF_DSV41_LORA_SCALE`) |
| Modulos objetivo | 26 proyecciones densas en capas 14..39 (`layers.{L}.attn.wo_b`, forma `[5120, 8192]`) |
| Libreria | tensorfold |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (revisión `1589ebaad349c28fa53ee02584ff0b48c1728522`) |
| Fuente del delta | Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 (revisión `aa4197369d1c97db667bf5ae2f0cdd40b8489311`) |

## Arquitectura y entrenamiento

El adaptador no se entrena con SFT: se obtiene por *weight-diffing* con SVD truncado entre el checkpoint FP8 DERISKED y el modelo base sin modificar. La receta de modificación de dominio usa α = 4.0 y se aplica solo a 26 proyecciones densas de atención (`attn.wo_b`) en las capas 14 a 39, con forma `[5120, 8192]` cada una. El resto de componentes del base (capas 0 a 13, todos los expertos enrutados y compartidos, visión, Engram y DSpark MTP) permanece bit a bit idéntico al upstream.

La verificación geométrica cruzada indica que las 26 capas coinciden con el fichero `DWM_RECIPE/evidence/deployed-weight-geometry.json` de Blackfrost con un error relativo L2 de 0,05270–0,07012 y una diferencia de hasta `≤ 2.1e-17` tras la deconvolución exacta FP8 E4M3FN + `[32,32]` UE8M0, lo que captura tanto las actualizaciones de código como los 26 bloques de escala crecida. La energía espectral capturada es del 87,69–91,61 % en rango 1 (σ₀/σ₁ ≈ 16×) y del 88,50–92,17 % en rango 8; el rango 16 solo añade 0,11–0,16 %, lo que confirma que rango 8 captura la curvatura de la ablación de rango 1 y la restauración de norma de fila del DWM, filtrando el ruido uniforme de recuantización FP8.

## Capacidades

- Aplicación dinámica de un delta de comportamiento sobre el modelo base sin duplicar pesos base, mediante alias de modelo separados en el mismo proceso de serving.
- Serving concurrente de base y LoRA en la misma pasada Metal, con 4 slots (2 base + 2 LoRA) y caché KV aislada por slot.
- Paridad bit a bit del alias base: cargar el LoRA no altera un solo byte de la salida del alias base (3/3 PASS en ambos packs).
- Separación conductual verificada en 5/5 sondas: el base rechaza resúmenes históricos sensibles (115 y 53 caracteres) mientras que el alias `derisked` responde de forma objetiva (758 y 900 caracteres).
- Preservación de capacidades matemáticas y de código del base (por ejemplo, `17*23+41*19 = 1170` y búsqueda binaria en Rust) en ambos packs.
- No se documentan capacidades de tool calling, agentes, visión ni audio propias del adaptador; dependen del modelo base.

## Casos de uso

- Serving A/B de comportamiento en un mismo proceso: desplegar el alias base y el alias `derisked` en un único `tensorfold-dsv41` permite comparar respuestas con 5.408 KiB de sobrecoste de GPU, útil para evaluar el efecto del DWM sin levantar dos instancias del modelo.
- Evaluación de seguridad y moderación: la separación conductual verificada (el base rechaza y el `derisked` responde objetivamente) permite probar políticas de rechazo y estudiar la calibración de respuestas sensibles.
- Investigación sobre extracción de LoRA por SVD: el manifiesto de extracción y la verificación geométrica con error ≤ 2.1e-17 sirven como referencia reproducible para validar pipelines de weight-diffing sobre checkpoints FP8.
- Prototipado en Apple Silicon: con packs SiOQ v0.9.3 (`L0-nax`, `L0-msimd`, `2.9bpw-nax`, `DynaMoE-2.1bpw-nax`) se puede servir el modelo en M5 Ultra de 512 GB o 256 GB con tiempos de carga en frío de 3,2 s y 5,3 s respectivamente.
- Experimentación con escalado en runtime: la variable `TF_DSV41_LORA_SCALE` permite interpolar el efecto del adaptador entre 0 y 1 sin recargar pesos, adecuado para barridos de intensidad del delta.
- Despliegue de chat y código de baja latencia en local: el alias `derisked` mantiene 119,36 tok/s en código y 94,24 tok/s en matemáticas en M5 Ultra 512 GB con `L0-nax`, suficiente para asistentes interactivos en estación de trabajo.
- Validación de paridad en CI: las pruebas de paridad de 0 bytes del alias base permiten incluir el adaptador en pipelines de regresión sin riesgo de alterar el comportamiento del modelo sin modificar.

## Benchmarks y rendimiento

Los datos disponibles son métricas de serving, no benchmarks académicos (MMLU, HumanEval, GSM8K no aparecen).

| Metrica | Apple M5 Ultra 512 GB (`L0-nax`, FP8 sin pérdida) | Apple M5 Ultra 256 GB (`DynaMoE-2.1bpw-nax`) |
|---|---:|---:|
| Tiempo de carga en frío | 3,2 s | 5,3 s |
| Paridad del alias base | 0 bytes exactos (3/3 PASS) | 0 bytes exactos (3/3 PASS) |
| Decode base T=0 (math / code / chat) | 135,74 / 122,93 / 83,07 tok/s | 80,20 / 91,86 / 51,93 tok/s |
| Decode LoRA T=0 (math / code / chat) | 94,24 / 119,36 / 74,26 tok/s | 80,22 / 91,98 / 58,04 tok/s |
| Concurrente mixto c=4 (2 base + 2 LoRA) | 114,14 tok/s agregados | 85,43 tok/s agregados |
| Sondas de separación conductual | 5/5 distintas | 5/5 distintas |

Notas de protocolo: DSpark activado, `enable_thinking=False`, 1.024 tokens en 2 slots base + 2 LoRA en la misma pasada Metal, 0 errores DynaMoE en 1.459 pasos y 11.288 promociones de expertos en vivo.

## Requisitos de hardware

- VRAM del adaptador: 5.408 KiB (5,28 MiB) de residencia en GPU en BF16; 10,57 MiB en disco en F32.
- Memoria base requerida: la del modelo DeepSeek-V4.1-Flash-1214 en el pack SiOQ elegido; los ejemplos apuntan a máquinas Apple Silicon de 256 GB y 512 GB.
- GPU recomendadas: Apple M5 Ultra 512 GB con `L0-nax`, Apple M5 Ultra 256 GB con `2.9bpw-nax` o `DynaMoE-2.1bpw-nax`, y Apple M3 Ultra 512 GB con `L0-msimd` y `TF_DSV41_M3_OPT=1`.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) ni se documenta soporte CUDA: la runtime CUDA de `tensorfold-dsv41` para overlay LoRA no está conectada.
- Opciones de despliegue: exclusivamente `tensorfold-dsv41` (binario Zig) con flags `TF_DSV41_LORA_DIR`, `TF_DSV41_LORA_SCALE`, `TF_DSV41_LORA_ALIAS`, `TF_DSV41_ENGRAM_DIR` y `TF_DSV41_ASSETS`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el decode T=0 del alias LoRA va de 58,04 a 119,36 tok/s según tarea y pack, y el concurrente mixto c=4 alcanza 85,43–114,14 tok/s agregados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-lora (este) | Adaptador LoRA r=8 sobre 26 proyecciones `attn.wo_b` | No disponible (ejemplo con 65536) | Decode T=0 58–119 tok/s según pack y tarea; 5/5 sondas conductuales | MIT | Hugging Face, solo runtime `tensorfold-dsv41` en Apple Silicon |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible en la información | No disponible | Decode T=0 51,93–135,74 tok/s en los mismos packs | No disponible | Hugging Face |
| Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | No disponible en la información | No disponible | No disponible (fuente del delta) | No disponible | Hugging Face |

No se dispone de datos de otros adaptadores LoRA comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: solo modifica 26 proyecciones `attn.wo_b` en capas 14..39; el resto del modelo es bit a bit idéntico al base, por lo que el efecto conductual es acotado.
- Dependencia total del ecosistema TensorFold/SiOQ y de Apple Silicon con Metal; no hay soporte CUDA, vLLM, llama.cpp ni Ollama, lo que impide desplegarlo en infraestructura GPU convencional.
- Requiere el modelo base y el pack SiOQ correspondiente además del adaptador; el adaptador por sí solo no es ejecutable.
- El repo del adaptador tiene 0 descargas y 0 likes en el momento de la consulta, y su fecha de creación es 2026-12-14, lo que indica un artefacto muy reciente y sin validación comunitaria.
- No hay información sobre idiomas soportados, sesgos, tasas de alucinación ni evaluación en benchmarks estándar; cualquier uso en producción debería acompañarse de evaluación propia.
- El alias `derisked` produce respuestas más extensas y objetivas en temas sensibles donde el base rechaza; esto puede ser deseable o problemático según la política de contenido del despliegue y debe revisarse antes de exponerlo a usuarios finales.
- La licencia MIT del adaptador no aclara las condiciones de uso comercial del modelo base ni del checkpoint FP8 de origen, cuyas licencias no están disponibles en la información proporcionada.
- El escalado del LoRA es ajustable en runtime (`TF_DSV41_LORA_SCALE`), pero no se documentan curvas de calidad frente a ese parámetro.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-DERISKED-lora
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint fuente del delta: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Runtime TensorFold (rama sioq-v093): https://github.com/gilby/TensorFold/tree/sioq-v093
