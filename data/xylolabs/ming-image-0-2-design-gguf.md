# Xylolabs/Ming-Image-0.2-Design-GGUF

## Resumen

Ming-Image-0.2-Design es un modelo de generacion de imagenes texto-a-imagen desarrollado por inclusionAI, publicado originalmente en formato BF16 y distribuido aqui como cuantizaciones GGUF por Xylolabs bajo el identificador `Xylolabs/Ming-Image-0.2-Design-GGUF`. El modelo sigue la estela de los modelos de difusion basados en transformer (DiT) y esta pensado para generar ilustraciones y disenos de alta fidelidad a partir de descripciones textuales, incluyendo representacion de texto legible dentro de la imagen.

La relevancia de esta ficha concreta reside en el empaquetado GGUF: Xylolabs convierte el DiT y el codificador de texto (un MoE de la familia Ling-mini-2.0 con su conector, proyecciones y torre de vision) a bloques cuantizados de 8, 6, 5, 4, 3 y 2 bits, de modo que el modelo pueda ejecutarse en ComfyUI y en stable-diffusion.cpp sin necesidad de GPU de datacenter. El VAE no se incluye y debe descargarse por separado desde el repositorio de Comfy-Org.

El modelo base cuenta con aproximadamente 6.150 millones de parametros segun los safetensors originales, y el repositorio GGUF ocupa 110,5 GB en total al contener todas las variantes de cuantizacion. La licencia es MIT, lo que facilita su uso comercial, y la unica dependencia critica es disponer de versiones recientes de ComfyUI-GGUF (con el PR #486) o de stable-diffusion.cpp (master-1141-e637c7b o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con codificador de texto MoE Ling-mini-2.0 y torre de vision |
| Parametros totales | 6.154.901.056 |
| Parametros activos | no disponible (el codificador MoE no publica el desglose) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (DiT y text encoder por separado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un DiT, es decir, un transformer de difusion que opera sobre latentes en lugar de sobre pixeles, con un codificador de texto externo de tipo MoE perteneciente a la familia Ling-mini-2.0 que incluye conector, proyecciones y torre de vision. Esta combinacion permite condicionar la generacion tanto por texto como, presumiblemente, por imagenes de referencia, aunque la model card no detalla el esquema exacto de entrenamiento ni la composicion del dataset.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la mezcla de datos, ni sobre si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica documentada en esta ficha es la conversion a GGUF: Xylolabs fusiona las proyecciones Q/K/V del DiT en un unico tensor, renombra los tensores al layout de ComfyUI y aplica cuantizacion por bloques. El pipeline original corre 11 pasos de muestreo con flow shift 6 (la model card original indica 12, pero el duodecimo paso tiene longitud cero), y el script DGL incluido reproduce esa programacion.

## Capacidades

- Generacion de imagenes texto-a-imagen en resoluciones tipo 1024 x 1024.
- Representacion de texto legible dentro de la imagen: la model card reporta comprobaciones OCR sobre 18 imagenes, con hasta 17/18 lecturas completas en algunas cuantizaciones.
- Condicionamiento por texto mediante el codificador Ling-mini-2.0, que incluye torre de vision (posible uso de referencias visuales, no confirmado en la documentacion).
- Ejecucion en ComfyUI mediante los nodos Unet Loader (GGUF) y CLIPLoader (GGUF) con tipo `qwen_image`.
- Ejecucion en stable-diffusion.cpp con el script DGL incluido.
- Soporte de cuantizaciones agresivas (hasta Q2_K) con degradacion medible y documentada.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, al no ser un modelo de lenguaje.

## Casos de uso

- Generacion de ilustraciones para articulos y blogs: el modelo produce imagenes de 1024 x 1024 a partir de descripciones textuales, y la variante Q6_K (5,55 GB) mantiene un LPIPS de 0,0559 frente a BF16, suficiente para publicacion web sin reentrenamiento.
- Diseno de carteles y material promocional con texto integrado: la comprobacion OCR de la model card (17/18 en Q4_K_M y Q5_K_M) lo hace util para piezas donde el texto debe ser legible, aunque conviene revisar manualmente cada salida.
- Prototipado rapido en estaciones de trabajo sin GPU de datacenter: la variante Q4_K_M del DiT (4,13 GB) mas el text encoder Q4_K_M (11,82 GB) caben en GPUs de consumo de 24 GB, permitiendo iterar localmente en ComfyUI.
- Integracion en pipelines de stable-diffusion.cpp: el script DGL incluido permite lanzar generaciones por linea de comandos en servidores sin interfaz grafica, util para lotes automatizados.
- Generacion de assets para videojuegos o entornos 3D: la capacidad de producir texto legible dentro de la imagen sirve para texturas de carteles, senalizacion o interfaces diegeticas.
- Experimentacion academica con cuantizacion de DiT: la tabla de precision frente a BF16 (error L2 relativo, LPIPS, PSNR) permite estudiar el impacto de la cuantizacion en modelos de difusion sin entrenar desde cero.
- Despliegue en entornos con VRAM limitada: la variante Q2_K del DiT (2,65 GB) permite ejecutar el modelo en GPUs de 8 GB, a costa de un LPIPS de 0,2792 y un PSNR de 16,12 dB.

## Benchmarks y rendimiento

La model card no incluye benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K no aplican a un modelo de imagen). Si incluye una tabla de precision de las cuantizaciones frente a BF16, medida sobre 16 prompts a 1024 x 1024 con semillas 42 y 43 (32 imagenes), con error L2 relativo de la prediccion del DiT en cada uno de los 11 pasos de muestreo:

| Cuantizacion | Parte | Tamano | Error vs BF16 | LPIPS | PSNR | Texto OCR |
|---|---|---:|---:|---:|---:|---:|
| BF16 | DiT | 12,31 GB | 0 (referencia) | - | - | 15/18 |
| Q8_0 | DiT | 6,66 GB | 0,0137 | 0,0508 | 28,21 dB | 15/18 |
| Q6_K | DiT | 5,55 GB | 0,0346 | 0,0559 | 26,63 dB | 16/18 |
| Q5_K_M | DiT | 5,14 GB | 0,0465 | 0,0841 | 24,48 dB | 17/18 |
| Q4_K_M | DiT | 4,13 GB | 0,0842 | 0,1434 | 20,01 dB | 17/18 |
| Q3_K_M | DiT | 3,41 GB | 0,1438 | 0,1748 | 19,03 dB | 17/18 |
| Q2_K | DiT | 2,65 GB | 0,2523 | 0,2792 | 16,12 dB | 15/18 |
| Q8_0 | Text encoder | 19,31 GB | 0,0239 | 0,0661 | 26,94 dB | 15/18 |
| Q6_K | Text encoder | 15,60 GB | 0,0250 | 0,0617 | 25,95 dB | 16/18 |
| Q5_K_M | Text encoder | 14,25 GB | 0,0263 | 0,0514 | 26,68 dB | 14/18 |
| Q4_K_M | Text encoder | 11,82 GB | 0,0319 | 0,0739 | 24,45 dB | 17/18 |
| Q3_K_M | Text encoder | 9,62 GB | 0,0442 | 0,0871 | 23,17 dB | 16/18 |

La model card advierte de que dos ejecuciones BF16 que solo difieren en el kernel de atencion ya presentan un LPIPS de 0,0339, lo que sirve de referencia para interpretar las diferencias. Tambien incluye comparaciones con cuantizaciones de terceros (etiquetadas como Abiray), que en general muestran mayor error y menor PSNR a tamanos similares.

## Requisitos de hardware

- VRAM estimada para el DiT: 12,31 GB en BF16, 6,66 GB en Q8_0, 5,55 GB en Q6_K, 4,13 GB en Q4_K_M y 2,65 GB en Q2_K.
- VRAM estimada para el text encoder: 19,31 GB en Q8_0, 15,60 GB en Q6_K, 11,82 GB en Q4_K_M y 9,62 GB en Q3_K_M.
- Combinacion minima realista: DiT Q4_K_M (4,13 GB) + text encoder Q4_K_M (11,82 GB) + VAE BF16, en torno a 16-18 GB de VRAM, apta para RTX 4090 (24 GB) y A100/H100.
- Combinacion para GPUs de 8-12 GB: DiT Q2_K (2,65 GB) + text encoder Q3_K_M (9,62 GB), con perdida notable de calidad (LPIPS 0,2792 en el DiT).
- GPUs recomendadas: RTX 4090 o A100/H100 para BF16 o Q8_0; RTX 3090/4080 para Q6_K; RTX 3060 12 GB o similar para Q4_K_M.
- Opciones de despliegue: ComfyUI v0.46.0 o superior con ComfyUI-GGUF (PR #486 para los ficheros de text encoder) y stable-diffusion.cpp master-1141-e637c7b o superior.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design (este) | 6.154.901.056 | no disponible | GGUF (BF16 a Q2_K) | MIT | DiT con text encoder MoE Ling-mini-2.0 y torre de vision |
| inclusionAI/Ming-Image-0.2-Design | 6.154.901.056 | no disponible | safetensors (BF16) | MIT | Modelo base sin cuantizar |
| Cuantizaciones Abiray del mismo modelo | 6.154.901.056 | no disponible | GGUF | MIT | Terceros; mayor error y menor PSNR a tamano similar segun la model card |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a las cuantizaciones de terceros del mismo modelo.

## Limitaciones y advertencias

- El VAE no esta incluido en el repositorio; es obligatorio descargar `ming_image_vae_bf16.safetensors` desde Comfy-Org/Ming-Image.
- Los ficheros de text encoder requieren ComfyUI-GGUF con el PR #486, que puede no estar en la version estable.
- La cuantizacion degrada la calidad de forma medible: Q4_K_M ya presenta un LPIPS de 0,1434 y Q2_K de 0,2792 frente a BF16.
- La representacion de texto en la imagen falla en 1-4 de cada 18 casos segun la cuantizacion, por lo que no es fiable para texto critico sin revision.
- No se documentan sesgos conocidos, pero al ser un modelo de imagen entrenado con datos no especificados, es probable que herede sesgos de representacion.
- Riesgo de alucinacion visual: el modelo puede generar elementos inexistentes o malformados, especialmente en cuantizaciones bajas.
- No se especifican los idiomas soportados; la model card no confirma el comportamiento multilingue del codificador de texto.
- El pipeline original corre 11 pasos con flow shift 6, no 12 como indica la model card original; usar el script DGL incluido para reproducir el comportamiento correcto.
- La licencia MIT se hereda del modelo base, pero conviene verificar los terminos de los datos de entrenamiento originales antes de uso comercial a gran escala.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Ming-Image-0.2-Design-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- VAE: https://huggingface.co/Comfy-Org/Ming-Image/blob/main/vae/ming_image_vae_bf16.safetensors
- ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- PR #486 de ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF/pull/486
- Repositorio de Xylolabs (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
