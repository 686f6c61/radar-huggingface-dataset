# Synchopate/Unlimited-SVG-GGUF

## Resumen

Unlimited-SVG-GGUF es una coleccion de cuantizaciones GGUF del modelo multimodal `baidu/Unlimited-SVG`, publicada por el usuario Synchopate. El modelo base es un generador especializado de graficos vectoriales SVG a partir de imagenes raster (pipeline image-text-to-text), con arquitectura MoE de 12 capas DeepSeek-V2 acoplada a un codificador visual SAM-ViT-B + CLIP-L. La cuantizacion esta disenada para ejecutarse en CPU pura (sin GPU) con llama.cpp, ofreciendo entre 85 y 100 tokens por segundo en procesadores x86-64 con AVX-512.

La relevancia de esta ficha radica en que demuestra un flujo completo de cuantizacion especializada (imatrix calibrada sobre distribuciones SVG, precision mixta quirurgica, plantilla Jinja `plain` embebida en los metadatos) para un modelo de vision-lenguaje pequeno (3,34B parametros totales, ~0,5B activos) que puede desplegarse en portatiles de 8 GB de RAM. La licencia MIT permite uso comercial segun los terminos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (12 capas DeepSeek-V2) + codificador visual SAM-ViT-B + CLIP-L |
| Parametros totales | 2.934.734.080 (~3,34B incluyendo codificador visual) |
| Parametros activos | ~0,5B (MoE, segun model card) |
| Longitud de contexto | no disponible (ejemplos de ejecucion con `-c 16384`) |
| Tipos de cuantizacion | Q8_0, Q5_K, IQ4_NL, F32, F16, BF16 (precisión mixta MaxQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |

## Arquitectura y entrenamiento

El modelo base `baidu/Unlimited-SVG` emplea un decodificador MoE de 12 capas basado en DeepSeek-V2, con aproximadamente 0,5B de parametros activos sobre un total de 3,34B (incluyendo el codificador visual). El codificador visual combina SAM-ViT-B y CLIP-L, lo que permite procesar imagenes raster y generar codigo SVG editable y semanticamente agrupado. El pipeline es image-text-to-text, orientado especificamente a la vectorizacion de imagenes.

Las cuantizaciones de Synchopate introducen dos innovaciones tecnicas: (1) una matriz de importancia (imatrix) calibrada sobre distribuciones SVG (trazados Bezier, colores, XML) en lugar de calibracion generica, y (2) precision mixta "MaxQ" que protege a Q8_0 todas las proyecciones de atencion (`attn_q/k/v/output`), los expertos compartidos (`ffn_*_shexp`), la capa densa 0 (`blk.0.*`), los embeddings y `lm_head`, mientras cuantiza los expertos enrutados. Ademas, se embebe la plantilla Jinja `plain` oficial en los metadatos GGUF, ya que el modelo base no incluye `chat_template` y los clientes OpenAI/llama-server caerian en ChatML, corrompiendo la cabecera ``. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre si hubo RLHF/DPO.

## Capacidades

- Generacion de graficos vectoriales SVG a partir de imagenes raster (image-to-SVG).
- Procesamiento multimodal imagen-texto mediante codificador visual SAM-ViT-B + CLIP-L.
- Salida XML/SVG valida con agrupacion semantica y trazados Bezier editables.
- Ejecucion en CPU pura (0 GPU) con llama.cpp, Ollama, LM Studio, CUDA, Metal y Vulkan.
- Compatibilidad con `llama-server --jinja` y clientes OpenAI-compatible gracias a la plantilla `plain` embebida.
- Aceleracion opcional con `llama-modchip v4.2.0` (decodificacion especulativa RouteCrack 2.0, kernels AVX-512/AVX2/NEON/Metal).
- No es un modelo de chat generalista: esta especializado en vision-to-SVG.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Vectorizacion automatica de logotipos e iconos: el modelo convierte capturas raster en SVG limpio y editable, adecuado para disenadores que necesitan recuperar activos vectoriales a partir de imagenes de baja resolucion.
- Digitalizacion de diagramas tecnicos y esquemas: al generar SVG con agrupacion semantica, los planos y esquemas pueden editarse posteriormente en Inkscape o Illustrator sin reconstruccion manual.
- Procesamiento por lotes en servidores sin GPU: con 2,22 GiB de pesos y ~5,5 GiB de RAM pico, puede desplegarse en flotas de CPU para convertir catalogos de imagenes a SVG a 85-100 tok/s.
- Integracion en pipelines de diseno web: mediante `llama-server --jinja` se expone una API OpenAI-compatible que devuelve SVG valido, integrable en flujos de CI/CD de generacion de activos.
- Conversion de graficos cientificos (matplotlib, R) a SVG editable: permite recuperar figuras de articulos o informes en formato vectorial para su reutilizacion.
- Prototipado en portatiles de 8 GB: el tier MaxQ-4bit (1,78 GiB, ~5 GiB RAM pico) permite ejecutar el modelo en equipos consumer sin GPU dedicada.
- Generacion de iconografia para interfaces: a partir de bocetos o capturas, el modelo produce SVG con colores y trazados que pueden normalizarse en un sistema de diseno.

## Benchmarks y rendimiento

Resultados medidos por el autor en CPU x86-64 AVX-512 de 12 hilos (0 GPU, `-c 16384 -fa on`), con KLD calculado mediante `llama-perplexity --kl-divergence` frente a referencia BF16 (PPL base = 18,1307) sobre un corpus SVG disjunto:

| Fichero | Receta | Tamano | KLD medio vs BF16 | Top-1 igual | Velocidad CPU (tg) | RAM pico |
|---|---|---|---|---|---|---|
| MaxQ | Q5_K gate/up + Q8_0 down/attn/shexp/L0/embd/out | 2,22 GiB | 0,0069 | 93,30% | 85,0-93,1 tok/s | 5,23-5,58 GiB |
| MaxQ-4bit | IQ4_NL routed exps + Q8_0 attn/shexp/L0/embd/out | 1,78 GiB | 0,0227 | 89,18% | 92,7-100,3 tok/s | 4,83-5,17 GiB |
| Q8_0 | Q8_0 uniforme | 2,91 GiB | 0,0033 | 95,46% | 76,8-81,8 tok/s | 5,94-6,30 GiB |

Segun la model card, MaxQ-4bit logra un KLD 3,8 veces menor que MXFP4 (0,0227 frente a 0,0862). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 4,83-5,17 GiB de RAM pico para MaxQ-4bit; 5,23-5,58 GiB para MaxQ; 5,94-6,30 GiB para Q8_0 (incluyendo mmproj de vision).
- GPU recomendadas: no requiere GPU; funciona en CPU pura. Compatible con CUDA, Metal y Vulkan si se dispone de acelerador.
- Cabe en GPU consumer: si, en cualquier GPU con 6-8 GB de VRAM (por ejemplo RTX 3060, RTX 4060) usando los mismos GGUF.
- Opciones de despliegue: llama.cpp (b12981+), llama-server con `--jinja`, Ollama, LM Studio, y opcionalmente llama-modchip v4.2.0 para aceleracion CPU/hibrida.
- Latencia y throughput: 85-100 tok/s en CPU Zen 5 de 12 hilos con AVX-512; 76,8-81,8 tok/s para Q8_0. No se dispone de datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-GGUF (este) | 3,34B totales / ~0,5B activos | no disponible | Vision-to-SVG especializado | MIT | GGUF en HF |
| baidu/Unlimited-SVG (base) | 3,34B totales | no disponible | Vision-to-SVG | MIT | HF (Transformers) |
| DeepSeek-OCR | no disponible | no disponible | OCR multimodal | no disponible | HF |
| Modelos VLM generalistas (p. ej. Qwen2-VL-2B) | ~2B | 32K (segun version) | Vision-language general | Apache 2.0 (segun version) | HF |

La comparativa directa con alternativas especializadas en vectorizacion SVG no esta disponible en la informacion proporcionada. Frente a VLM generalistas, Unlimited-SVG esta optimizado para salida SVG valida y no para chat abierto.

## Limitaciones y advertencias

- Es un generador especializado en vision-to-SVG, no un modelo de chat generalista; su uso fuera de esa tarea no esta soportado.
- En niveles inferiores a 4 bits se observa una simplificacion vectorial menor (segun la model card).
- Riesgo de alucinacion en la reconstruccion de detalles finos de la imagen de entrada; la fidelidad visual depende de la calidad del raster.
- Idiomas soportados no disponibles; el modelo no esta orientado a generacion de texto libre multilingue.
- La plantilla Jinja `plain` debe usarse con `--jinja` en llama-server para evitar corrupcion de la cabecera SVG; sin ella, los clientes OpenAI pueden degradar la salida.
- Licencia MIT permite uso comercial segun los terminos del modelo base; verificar siempre los terminos exactos del repositorio upstream.
- Los benchmarks de velocidad son mediciones del autor en un unico entorno (Zen 5, 12 hilos); el rendimiento en otras CPU puede variar.
- No se dispone de datos sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones independientes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Synchopate/Unlimited-SVG-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Acelerador llama-modchip: https://github.com/synchopate/llama-modchip
