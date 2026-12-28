# Xylolabs/Unlimited-SVG-GGUF

## Resumen

Unlimited-SVG GGUF es la cuantizacion en formato GGUF, preparada para llama.cpp, del modelo baidu/Unlimited-SVG, un modelo multimodal image-text-to-text especializado en convertir imagenes en codigo SVG. Lo publica Xylolabs y mantiene la licencia MIT del modelo base. El repositorio incluye pesos cuantizados en varios niveles (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS) y dos proyectores de vision (Q8_0 y BF16), ademas de un parche para llama.cpp que habilita el soporte del proyector.

Con 2.934.734.080 parametros totales de pesos (metadatos del Hub) y una arquitectura de mezcla de expertos (MoE), el modelo procesa imagenes sin mosaico de hasta 2048 x 2048 pixeles y genera SVG como texto. Su relevancia practica esta en que, gracias a la cuantizacion, el nivel Q8_0 cabe en una GPU de 8 GB con contexto de 32K, lo que permite ejecutar generacion de SVG de forma local sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal image-text-to-text |
| Parametros totales | 2.934.734.080 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (ejemplo de ejecucion con -c 32768) |
| Tipos de cuantizacion | Q8_0 (3,13 GB), Q6_K (2,73 GB), Q5_K_M (2,27 GB), Q4_K_M (1,91 GB), IQ4_XS (1,74 GB); proyectores de vision Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); proyectores en GGUF (Q8_0 y BF16) |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG es un modelo de mezcla de expertos (MoE) con entrada de imagen y salida de texto, orientado a la generacion de marcado SVG. El proyector de vision admite una imagen sin dividir en mosaicos de 2048 x 2048 pixeles; el flujo recomienda rellenar a 2048 x 2048 sobre gris y aplanar la transparencia sobre blanco. El prompt de entrada es `<image> SVG:` y en la ejecucion con llama-mtmd-cli se pasa la imagen primero y el texto ` SVG:` con espacio inicial. Los datos de entrenamiento (tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La cuantizacion de Xylolabs se realizo con imatrix (según las etiquetas del repositorio) y se recalibro el 2026-12-24: Q4_K_M bajo su divergencia KL en texto SVG de evaluacion de 0,0565 a 0,0199, lo que motivo la sustitucion de los archivos IQ4_XS, Q4_K_M, Q5_K_M y Q6_K. El repositorio incluye un parche (`llama.cpp-unlimited-svg.patch`) para una revision concreta de llama.cpp (`ce94c09`), necesario para aplicar el soporte del proyector.

## Capacidades

- Generacion de codigo SVG a partir de imagenes (image-text-to-text), con imagenes de hasta 2048 x 2048 sin mosaico.
- Procesamiento multimodal: entrada de imagen y salida de texto; el chat template recomendado es `deepseek-ocr`.
- Generacion de secuencias largas: el ejemplo usa `-n 30000` con contexto de 32K, adecuado para documentos SVG extensos.
- Modo conversacional (etiqueta `conversational` en el repositorio).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y ejecucion local via llama.cpp.
- Uso de decodificacion determinista con `--temp 0` en los ejemplos de produccion de SVG.

## Casos de uso

- Conversion de bocetos o capturas en SVG: a partir de una imagen de interfaz o un dibujo, el modelo genera el marcado vectorial correspondiente; es adecuado por su pipeline image-text-to-text y su proyector de vision para imagenes de hasta 2048 x 2048.
- Vectorizacion de logotipos y iconos: se aplana la transparencia sobre blanco, se rellena a 2048 x 2048 sobre gris y se obtiene un SVG editable, que despues puede revisarse o integrarse en un sistema de diseno.
- Generacion de graficos e infografias: con el contexto de 32K y `-n 30000`, el modelo puede emitir SVG complejos con muchos elementos; conviene fijar `--temp 0` para resultados reproducibles.
- Automatizacion en pipelines de diseno o documentacion: el despliegue via llama-mtmd-cli con `--ngl 99` permite generar SVG en lote desde un servidor con GPU.
- Prototipado offline en estaciones de trabajo: al caber Q8_0 en 8 GB de VRAM con 32K de contexto, se puede probar el modelo en portatiles con GPU consumer sin conexion.
- Investigacion sobre modelos MoE multimodales cuantizados: el repositorio ofrece metricas de fidelidad (KL, top-1, SVG validos) por nivel de cuantizacion, util para estudiar el impacto de la cuantizacion en la calidad de salida.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion publicadas en la model card: divergencia KL media respecto a BF16 y acuerdo top-1 en texto SVG de evaluacion (llama.cpp, bloques de 512 tokens, micro-batch 512). SVG validos: salidas greedy en ocho imagenes de evaluacion que cierran y se analizan como XML.

| Cuantizacion | Tamano | KL | Top-1 | SVG validos |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 3,13 GB | 0,0028 | 96,9 % | 8/8 |
| Xylolabs Q6_K | 2,73 GB | 0,0033 | 96,8 % | 8/8 |
| Xylolabs Q5_K_M | 2,27 GB | 0,0068 | 96,0 % | 8/8 |
| Xylolabs Q4_K_M | 1,91 GB | 0,0199 | 93,0 % | 8/8 |
| Xylolabs IQ4_XS | 1,74 GB | 0,0267 | 91,2 % | 8/8 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 cabe en una GPU de 8 GB con contexto de 32K (dato de la model card). Con los tamanos de archivo por cuantizacion, Q4_K_M (1,91 GB) e IQ4_XS (1,74 GB) dejan mas margen para contexto y proyector.
- GPU recomendadas: no se especifican modelos concretos; la model card solo menciona compatibilidad con GPU de 8 GB. El ejemplo usa `-ngl 99` (todas las capas en GPU).
- GPU consumer: si es viable; Q8_0 en GPU de 8 GB y niveles inferiores en GPUs con menos memoria.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, compilado con el parche incluido y `-DGGML_CUDA=ON` para NVIDIA), ejecucion directa desde Hugging Face con `-hf Xylolabs/Unlimited-SVG-GGUF:Q5_K_M`.
- Recomendaciones de ejecucion: `--chat-template deepseek-ocr`, `--temp 0`, `-c 32768`, `--flash-attn off`, `-ngl 99`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Unlimited-SVG GGUF (este) | 2.934.734.080 | 32K | GGUF (llama.cpp) | MIT | Cuantizado con imatrix; proyector de vision; metricas KL por cuantizacion |
| baidu/Unlimited-SVG (BF16) | no disponible | no disponible | safetensors (probable, no confirmado) | no disponible | Modelo base sin cuantizar |
| Otros modelos image-to-SVG | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El proyecto requiere aplicar un parche a una revision concreta de llama.cpp (`ce94c09`); sin el, el proyector de vision no funciona tal como se describe.
- La imagen debe prepararse explicitamente (aplanar alfa sobre blanco y rellenar a 2048 x 2048 sobre gris); no hacerlo puede degradar la calidad del SVG generado.
- La validacion de calidad se limita a ocho imagenes de evaluacion (8/8 SVG validos en todos los niveles), muestra muy pequena.
- Riesgo de alucinacion y de SVG mal formados fuera de los casos evaluados; se recomienda `--temp 0` y validacion XML posterior.
- No hay datos de idiomas soportados; el comportamiento con prompts fuera del template `deepseek-ocr` no esta documentado.
- La model card no informa de sesgos ni de evaluaciones de seguridad.
- Licencia MIT: permite uso comercial, pero conviene conservar los avisos de licencia y revisar la licencia del modelo base baidu/Unlimited-SVG, que no se detalla en la informacion disponible.
- Los archivos cuantizados se sustituyeron el 2026-12-24; descargas anteriores a esa fecha corresponden a pesos con peor fidelidad (KL 0,0565 en Q4_K_M).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/unlimited-svg-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Parche y utilidades del repositorio: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: BENCHMARKS.md (en el propio repositorio)
- Licencia: LICENSE (en el propio repositorio)
