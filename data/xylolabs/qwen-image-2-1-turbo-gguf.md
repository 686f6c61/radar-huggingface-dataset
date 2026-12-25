# Xylolabs/Qwen-Image-2.1-Turbo-GGUF

## Resumen

Qwen-Image-2.1-Turbo-GGUF es la conversion a formato GGUF del checkpoint acelerado Qwen-Image-2.1-Turbo de Alibaba (Qwen), un modelo de generacion y edicion de imagenes que produce resultados en 8 pasos de denoising. Esta publicacion concreta la mantiene Xylolabs, que ha convertido el transformer de imagenes a GGUF, ha fusionado tensores (`gate_layer` y `proj` de cada bloque en un unico tensor) y ha aplicado cuantizacion con imatrix.

El modelo base emplea una arquitectura de generacion visual de 7B de parametros (7.115.124.736 segun los metadatos del Hub) y se distribuye sin el codificador de texto ni el VAE, que deben descargarse por separado (Qwen3-VL-8B-Instruct en GGUF para el codificador y `qwen_image_2.1_vae_bf16.safetensors` para el VAE). Esta pensado para ejecutarse en stable-diffusion.cpp y ComfyUI, lo que permite inferencia local en hardware de consumo.

Su relevancia actual radica en que traslada un modelo de difusion de 7B a infraestructura de inferencia ligera: las cuantizaciones Q4_K_M (4,20 GB) y Q3_K_M (3,17 GB) permiten generar imagenes en GPUs consumer, manteniendo un error de prediccion frente al modelo BF16 del 3,1 % y 6,3 % respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para generacion de imagenes (modelo visual de 7B), cuantizado a GGUF con imatrix |
| Parametros totales | 7.115.124.736 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | en, zh |
| Licencia | qwen-research (Qwen Research License Agreement; solo uso no comercial) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion de 7B de parametros para generacion texto-a-imagen y edicion de imagenes, acelerado mediante destilacion para converger en 8 pasos de denoising con CFG=1 por defecto. El checkpoint incluye su calendario de muestreo recomendado (`--sigmas qwen-image-2.1-turbo`), de modo que no es necesario configurar el scheduler manualmente. Ademas, emplea prefix KV caching para reutilizar el contexto de texto y de imagen de referencia entre pasos de denoising.

Esta variante GGUF de Xylolabs no entrena el modelo: convierte los pesos del checkpoint original (`fc13ba1986`) a GGUF, fusiona los tensores `gate_layer` y `proj` de cada bloque y cuantiza el resultado con imatrix. No se han publicado datos sobre el conjunto de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion disponible. El codificador de texto (Qwen3-VL-8B-Instruct) y el VAE no estan incluidos en este repositorio.

## Capacidades

- Generacion de imagenes texto-a-imagen en 8 pasos de denoising, en multiples proporciones de aspecto (la evaluacion del autor cubre cuatro).
- Edicion de imagenes, indicada como capacidad del modelo base.
- Soporte de prompt en ingles y chino.
- Inferencia local mediante stable-diffusion.cpp (`sd-cli`) y ComfyUI.
- Compatibilidad con el pipeline `QwenImage21Pipeline` de Diffusers en el modelo base (no aplica directamente a los pesos GGUF, que usan stable-diffusion.cpp).
- Inferencia con CFG=1 simplificado por defecto y calendario de sigmas especifico.

## Casos de uso

- Generacion de ilustraciones locales sin conexion: con la cuantizacion Q4_K_M (4,20 GB) el modelo se ejecuta en GPUs consumer mediante stable-diffusion.cpp, generando imagenes 1024x1024 en 8 pasos con CFG=1, lo que reduce considerablemente el coste computacional frente a modelos de 20-50 pasos.
- Integracion en ComfyUI para flujos de trabajo creativos: el formato GGUF es compatible con los nodos GGUF de ComfyUI, por lo que puede encajarse en pipelines de upscaling, inpainting o composicion existentes.
- Prototipado de herramientas de edicion de imagenes: la capacidad de edicion del modelo base permite construir demos de retoque o edicion guiada por texto antes de pasar a produccion.
- Evaluacion comparativa de cuantizaciones en pipelines de I+D: el repositorio publica tablas de error de prediccion, LPIPS y PSNR por cuantizacion, utiles para decidir el equilibrio calidad/memoria en un proyecto.
- Generacion de imagenes con prompts bilingues (ingles/chino) para mercados asiaticos o contenido multilingue.
- Despliegue en entornos con memoria limitada: Q3_K_M (3,17 GB) permite ejecutar el modelo en equipos con menos de 8 GB de VRAM, asumiendo una perdida de calidad notable (PSNR 19,9 dB).
- Investigacion academica: la licencia qwen-research permite uso no comercial, adecuada para experimentos universitarios o publicaciones de investigacion.

## Benchmarks y rendimiento

El autor publica una evaluacion de fidelidad frente al modelo BF16 generando las mismas 16 prompts desde el mismo ruido en cuatro proporciones de aspecto. El error de prediccion mide la desviacion de un paso de denoising respecto del BF16 partiendo del mismo latente; LPIPS y PSNR comparan las imagenes finales (el autor advierte que con 16 imagenes son demasiado ruidosas para ordenar ficheros de tamano similar).

| Cuantizacion | Tamano | Error de prediccion | LPIPS | PSNR |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 7,61 GB | 0,8 % | 0,014 | 35,3 dB |
| Xylolabs Q6_K | 6,27 GB | 1,1 % | 0,029 | 32,8 dB |
| Xylolabs Q5_K_M | 5,39 GB | 1,5 % | 0,043 | 29,9 dB |
| Xylolabs Q4_K_M | 4,20 GB | 3,1 % | 0,118 | 23,8 dB |
| Xylolabs Q3_K_M | 3,17 GB | 6,3 % | 0,219 | 19,9 dB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un modelo de generacion de imagenes. El repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con numeros de otros publicadores.

## Requisitos de hardware

- VRAM estimada para el transformer de imagenes: aproximadamente 8 GB con Q8_0 (7,61 GB de pesos), 5-6 GB con Q5_K_M (5,39 GB), 4-5 GB con Q4_K_M (4,20 GB) y 3-4 GB con Q3_K_M (3,17 GB). A esta cifra hay que anadir la del codificador de texto Qwen3-VL-8B-Instruct (que tambien puede cuantizarse a Q4_K_M) y el VAE en bf16.
- GPU recomendadas: no hay recomendaciones explicitas del autor; por tamano y formato GGUF, resulta adecuado para GPUs consumer como RTX 4070, RTX 4080 o RTX 4090, y puede ejecutarse en GPUs de 8-12 GB con Q4_K_M o Q3_K_M combinandolo con un codificador de texto cuantizado.
- Cabe en GPU consumer: si, siempre que se cuantice tambien el codificador de texto y se elija Q4_K_M o Q3_K_M.
- Opciones de despliegue: stable-diffusion.cpp (`sd-cli`, con las opciones `--diffusion-model`, `--llm`, `--vae`, `--sigmas`) y ComfyUI. El modelo base (no GGUF) es compatible con Diffusers mediante `QwenImage21Pipeline`, aunque requiere una version de Diffusers con soporte de sigmas configuradas en el pipeline (PR #14950) y `transformers>=5.17.0`.
- Latencia y throughput estimados: no disponibles. El autor solo indica 8 pasos de denoising, CFG=1 y prefix KV caching, pero no publica tiempos de generacion.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, la version BF16 del mismo modelo (Qwen/Qwen-Image-2.1-Turbo) ofrece fidelidad completa pero requiere el conjunto completo de pesos sin cuantizar; esta version GGUF cambia calidad por reduccion de memoria. No se han encontrado datos de otros modelos de generacion de imagenes de tamano y licencia equivalentes en el material disponible.

| Modelo | Parametros | Tamano en disco | Licencia | Formato | Contexto | Notas |
|---|---|---|---|---|---|---|
| Qwen-Image-2.1-Turbo-GGUF (Q8_0) | 7,1B | 7,61 GB | qwen-research | GGUF | no disponible | Error 0,8 % frente a BF16 |
| Qwen-Image-2.1-Turbo-GGUF (Q4_K_M) | 7,1B | 4,20 GB | qwen-research | GGUF | no disponible | Error 3,1 % frente a BF16 |
| Qwen-Image-2.1-Turbo (BF16) | 7,1B | no disponible | qwen-research | safetensors | no disponible | Referencia de calidad |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible | Sin datos en el material |

## Limitaciones y advertencias

- Licencia: Qwen Research License Agreement, solo uso no comercial. Cualquier uso comercial requiere una licencia separada de Qwen.
- Sesgos conocidos: no se han documentado en la informacion disponible; al ser un modelo entrenado principalmente en ingles y chino, es previsible un sesgo cultural hacia esos idiomas y contextos.
- Riesgo de alucinacion visual y errores de fidelidad al prompt: no se han publicado metricas de alineacion prompt-imagen en la informacion disponible.
- Limitaciones de idioma: solo se declaran en y zh; los prompts en castellano u otros idiomas no estan soportados oficialmente.
- La cuantizacion Q3_K_M tiene un error de prediccion del 6,3 % y un PSNR de 19,9 dB, valores que el propio autor desaconseja salvo en configuraciones con memoria muy limitada.
- El repositorio no incluye codificador de texto ni VAE: es necesario descargar Qwen3-VL-8B-Instruct en GGUF y el VAE por separado, y la ruta de ejecucion esta ligada a stable-diffusion.cpp y ComfyUI.
- Los pesos han sido modificados por Xylolabs (conversion a GGUF, fusion de `gate_layer` y `proj`, cuantizacion); no son bit-exactos respecto al checkpoint original.
- Los benchmarks de fidelidad publicados usan solo 16 prompts y cuatro proporciones, por lo que el propio autor reconoce que no permiten ordenar cuantizaciones de tamano similar.
- Requiere Diffusers con la PR #14950 y `transformers>=5.17.0` si se usa el modelo base en Python.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen-Image-2.1-Turbo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1-Turbo
- GitHub: https://github.com/QwenLM/Qwen-Image-2.1
- Blog de Qwen-Image-2.1: https://qwen.ai/blog?id=qwen-image-2.1
- Discord: https://discord.gg/BEYSk3pkSu
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Diffusers PR #14950: https://github.com/huggingface/diffusers/pull/14950
- Benchmark detallado (repositorio del autor): `BENCHMARKS.md` y `accuracy-by-size.csv` en el repositorio Hugging Face
- Licencia: `LICENSE` en el repositorio Hugging Face
- Avisos: `NOTICE` en el repositorio Hugging Face
