# Xylolabs/Ming-Image-0.2-Design-GGUF

## Resumen

Ming-Image-0.2-Design-GGUF es una distribucion cuantizada en formato GGUF del modelo de generacion de imagenes Ming-Image-0.2-Design, desarrollado originalmente por inclusionAI y convertido por Xylolabs. El modelo base es un pipeline de texto-a-imagen compuesto por un diffusion transformer (DiT) y un codificador de texto basado en el modelo Ling-mini-2.0 de tipo MoE (mixture of experts) con su conector, proyecciones y torre de vision. Esta version GGUF permite ejecutar el modelo en hardware de consumo mediante ComfyUI o stable-diffusion.cpp, algo inviable con los pesos originales en BF16.

El repositorio incluye cuantizaciones del DiT (desde BF16 de 12,31 GB hasta Q2_K de 2,65 GB) y del codificador de texto (desde Q8_0 de 19,31 GB hasta Q3_K_M de 9,62 GB). El VAE no se incluye y debe descargarse por separado desde Comfy-Org. El modelo base cuenta con 6.154.901.056 parametros segun los safetensors originales.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de generacion de imagenes con capacidades de renderizado de texto (OCR verificado en las pruebas del autor) en equipos con GPU de consumo, manteniendo la licencia MIT del modelo original y proporcionando metricas detalladas de degradacion por cuantizacion (error L2, LPIPS, PSNR y verificacion OCR).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) + codificador de texto Ling-mini-2.0 (MoE) con torre de vision |
| Parametros totales | 6.154.901.056 (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (DiT y text encoder) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Ming-Image-0.2-Design emplea una arquitectura de diffusion transformer (DiT) para la generacion de imagenes, combinada con un codificador de texto basado en Ling-mini-2.0, un modelo de mezcla de expertos (MoE) que incluye conector, proyecciones y torre de vision. Esta version GGUF convierte ambos componentes: el DiT y el codificador de texto, fusionando las proyecciones Q/K/V del DiT en un unico tensor y renombrando los tensores al esquema de ComfyUI. El VAE se distribuye por separado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de esta distribucion es la cuantizacion del DiT y del text encoder con metricas de fidelidad publicadas: el autor reporta el error relativo L2 de la prediccion del DiT en cada uno de los 11 pasos de muestreo (flow shift 6), ademas de LPIPS y PSNR frente a BF16 en 32 imagenes (16 prompts, semillas 42 y 43, 1024x1024). El pipeline original ejecuta 11 pasos efectivos, ya que el decimosegundo tiene longitud cero.

## Capacidades

- Generacion de imagenes texto-a-imagen con resolucion de 1024x1024 en las pruebas publicadas.
- Renderizado de texto en imagen con verificacion OCR: el autor reporta lectura completa del texto citado en 18 imagenes de prueba, con aciertos entre 13/18 y 17/18 segun la cuantizacion.
- Codificador de texto con torre de vision (hereda la arquitectura Ling-mini-2.0 MoE), lo que sugiere capacidades multimodales en el pipeline original, aunque no se detallan en la informacion disponible.
- Integracion con ComfyUI mediante nodos Unet Loader (GGUF) y CLIPLoader (GGUF) con tipo `qwen_image`.
- Ejecucion en stable-diffusion.cpp mediante script DGL incluido.
- Soporte de tool calling, agentes o modo thinking: no disponible (modelo de generacion de imagenes, no de texto conversacional).
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de imagenes en equipos de consumo: con la cuantizacion Q4_K_M del DiT (4,13 GB) y Q4_K_M del text encoder (11,82 GB), el modelo puede ejecutarse en GPUs consumer de gama alta, permitiendo generar imagenes de 1024x1024 sin infraestructura de datacenter.
- Creacion de material grafico con texto integrado: la verificacion OCR del autor (hasta 17/18 imagenes con texto legible en Q5_K_M y Q4_K_M) lo hace adecuado para carteles, banners y mockups donde el texto debe ser legible.
- Prototipado rapido en ComfyUI: la integracion mediante ComfyUI-GGUF permite a disenadores construir flujos de trabajo con nodos estandar y probar variantes de cuantizacion sin reentrenar.
- Pipelines automatizados por linea de comandos: el script DGL y sd-cli permiten integrar la generacion de imagenes en scripts de CI/CD o procesos batch para generar variaciones masivas con semillas controladas.
- Investigacion en cuantizacion de modelos generativos: las tablas de error L2, LPIPS y PSNR por cuantizacion ofrecen un punto de referencia para estudiar el impacto de la cuantizacion en DiT y text encoders MoE.
- Despliegue en entornos con restricciones de VRAM: las variantes Q3_K_M (3,41 GB) y Q2_K (2,65 GB) del DiT permiten ejecutar el modelo en GPUs con menos de 8 GB, a costa de mayor degradacion (LPIPS 0,1748 y 0,2792 respectivamente).
- Generacion de imagenes de diseno con licencia permisiva: la licencia MIT permite uso comercial sin restricciones adicionales, adecuado para productos derivados.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a BF16 (error relativo L2 de la prediccion del DiT en 11 pasos, LPIPS y PSNR en 32 imagenes, verificacion OCR en 18 imagenes). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al tratarse de un modelo de generacion de imagenes.

| Cuantizacion | Componente | Tamano | Error vs BF16 | LPIPS | PSNR | OCR |
|---|---|---:|---:|---:|---:|---:|
| BF16 | DiT | 12,31 GB | 0 (referencia) | - | - | 15/18 |
| Q8_0 | DiT | 6,66 GB | 0,0137 | 0,0508 | 28,21 dB | 15/18 |
| Q6_K | DiT | 5,55 GB | 0,0346 | 0,0559 | 26,63 dB | 16/18 |
| Q5_K_M | DiT | 5,14 GB | 0,0465 | 0,0841 | 24,48 dB | 17/18 |
| Q4_K_M | DiT | 4,13 GB | 0,0842 | 0,1434 | 20,01 dB | 17/18 |
| Q3_K_M | DiT | 3,41 GB | 0,1438 | 0,1748 | 19,03 dB | 17/18 |
| Q2_K | DiT | 2,65 GB | 0,2523 | 0,2792 | 16,12 dB | 15/18 |
| Q8_0 | Text encoder | 19,31 GB | 0,0239 | 0,0661 | 26,94 dB | 15/18 |
| Q4_K_M | Text encoder | 11,82 GB | 0,0319 | 0,0739 | 24,45 dB | 17/18 |
| Q3_K_M | Text encoder | 9,62 GB | 0,0442 | 0,0871 | 23,17 dB | 16/18 |

Referencia de ruido: dos ejecuciones BF16 que solo difieren en el kernel de atencion obtienen LPIPS 0,0339.

## Requisitos de hardware

- VRAM estimada: la combinacion DiT Q4_K_M (4,13 GB) + text encoder Q4_K_M (11,82 GB) + VAE BF16 requiere aproximadamente 16-18 GB de VRAM en total, aunque el text encoder puede descargarse tras la codificacion del prompt segun el flujo de ComfyUI.
- Combinacion minima: DiT Q2_K (2,65 GB) + text encoder Q3_K_M (9,62 GB) + VAE, en torno a 13-14 GB de VRAM.
- Combinacion de maxima calidad: DiT BF16 (12,31 GB) + text encoder Q8_0 (19,31 GB) + VAE, por encima de 32 GB de VRAM.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 completo; RTX 4090 (24 GB) para Q8_0/Q6_K en ambos componentes; RTX 4080/4070 Ti Super (16 GB) para Q4_K_M; GPUs de 12 GB para Q3_K_M/Q2_K.
- Cabe en GPU consumer: si, con cuantizaciones Q5_K_M o inferiores en ambos componentes.
- Opciones de despliegue: ComfyUI v0.46.0 o superior con ComfyUI-GGUF (PR #486 para el text encoder), stable-diffusion.cpp master-1141-e637c7b o superior con script DGL. No se menciona soporte para vLLM, llama.cpp u Ollama (no aplicables a diffusion models).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-GGUF (este) | 6.154.901.056 | no disponible | GGUF | MIT | Hugging Face, ComfyUI, stable-diffusion.cpp |
| Ming-Image-0.2-Design (base) | 6.154.901.056 | no disponible | safetensors | MIT | Hugging Face |
| Alternativas de generacion texto-a-imagen cuantizadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El VAE no esta incluido en el repositorio; debe descargarse por separado desde Comfy-Org/Ming-Image, lo que anade un paso de configuracion.
- El text encoder requiere ComfyUI-GGUF con el PR #486, una version no fusionada en el momento de la publicacion; sin ella, el flujo no funciona.
- La cuantizacion degrada la calidad de forma medible: Q4_K_M presenta LPIPS 0,1434 (frente al ruido de referencia de 0,0339) y Q2_K alcanza LPIPS 0,2792, con perdida notable de fidelidad.
- El texto renderizado en imagen no es perfecto: incluso BF16 acierta 15/18 en la verificacion OCR, por lo que no es fiable para texto critico sin revision.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion visual o limitaciones idiomaticas del modelo base.
- El pipeline original declara 12 pasos pero ejecuta 11 efectivos (el decimosegundo tiene longitud cero); usar el script DGL incluido evita discrepancias.
- La licencia MIT del modelo base se mantiene, pero conviene verificar las condiciones de los componentes de terceros (Ling-mini-2.0, torre de vision) antes de uso comercial.
- El repositorio ocupa 110,5 GB, lo que exige espacio de almacenamiento considerable si se descargan todas las variantes.
- No se han publicado datos de latencia o throughput, lo que dificulta la planificacion de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ming-Image-0.2-Design-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- VAE (Comfy-Org): https://huggingface.co/Comfy-Org/Ming-Image/blob/main/vae/ming_image_vae_bf16.safetensors
- ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- PR #486 de ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF/pull/486
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
