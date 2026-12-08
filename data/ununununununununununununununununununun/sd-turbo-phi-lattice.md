# ununununununununununununununununununun/sd-turbo-phi-lattice

## Resumen

sd-turbo-phi-lattice es un build experimental de stabilityai/sd-turbo en el que se ha aplicado una cuantizacion no uniforme post-entrenamiento denominada phi-lattice, junto con una pasada de poda de ruido de baja magnitud, sobre el backbone UNet de difusion de 866 millones de parametros. Lo desarrolla el usuario ununununununununununununununununununun y se publica bajo licencia "other" heredada del modelo base. El objetivo es reducir drasticamente la huella de memoria del UNet manteniendo la calidad visual lo mas cerca posible del modelo original.

El modelo es relevante porque sd-turbo es un modelo de difusion de pocos pasos (2-4 pasos de inferencia, guidance_scale 0.0) que ya de por si esta pensado para generacion rapida; comprimir su UNet a 4 bits empaquetados (459,4 MB frente a 1.651 MB en FP16) abre la puerta a ejecutarlo en GPUs de consumo con muy poca VRAM. La propuesta no es una arquitectura nueva, sino un formato de pesos cuantizados con dos variantes incluidas: indices 4-bit empaquetados con escalas de grupo en fp16 y pesos float16 pre-desempaquetados para carga directa en diffusers y ComfyUI.

Se trata de un artefacto de investigacion y evaluacion visual, con 23 descargas y sin likes en el momento de la consulta, publicado en noviembre de 2026. El autor mantiene una segunda generacion (v2) con carga standalone low_vram_4bit y mejor similitud estructural, mientras que este repositorio se conserva como linea base v1 para comparacion historica y reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (latent diffusion) sobre el pipeline Stable Diffusion, derivado de stabilityai/sd-turbo |
| Parametros totales | 865.910.724 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | 4-bit empaquetado (uint8 + escalas fp16 por grupo), 3-bit, float16 pre-desempaquetado, FP32/FP16 de referencia |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (UNet float16), .pt (UNet 4-bit empaquetado) |

## Arquitectura y entrenamiento

El modelo parte del UNet de sd-turbo, un backbone de difusion latente de tipo transformer convolucional (arquitectura UNet clasica de Stable Diffusion) con 866M de parametros. No se entrena ningun componente nuevo: el proceso consiste en una cuantizacion post-entrenamiento no uniforme (phi-lattice) que sustituye la rejilla de cuantizacion uniforme por una rejilla adaptada a la distribucion de pesos, combinada con una pasada de poda de ruido de baja magnitud. En la variante 4-bit se empaquetan indices uint8 de 4 bits junto con escalas fp16 por grupo, lo que reduce el UNet a 459,4 MB (7,18x frente a FP32 y 3,59x frente a FP16).

La innovacion tecnica destacable es la propia rejilla phi-lattice: segun la model card, mejora el SQNR de pesos de 18,43 dB (uniforme 4-bit) a 18,66 dB, y en 3-bit de 11,20 dB a 12,21 dB. Ademas, la poda deja un 10,45% de pesos a cero en 4-bit (88,9M pesos) y un 21,91% en 3-bit (189,7M pesos). No se dispone de informacion sobre el dataset de calibracion, el numero de tokens de entrenamiento ni el uso de RLHF/DPO, ya que no es un modelo entrenado desde cero sino un post-procesado de pesos.

## Capacidades

- Generacion de imagenes texto-a-imagen mediante el pipeline StableDiffusionPipeline de diffusers.
- Inferencia en muy pocos pasos: el ejemplo de la model card usa num_inference_steps=2 y guidance_scale=0.0, coherente con el diseno de sd-turbo.
- Dos formatos de carga: pesos float16 pre-desempaquetados para plug-and-play en diffusers/ComfyUI, y UNet 4-bit empaquetado para pipelines que implementen el desempaquetado.
- Cuantizacion configurable a 3-bit o 4-bit segun el equilibrio calidad/memoria que se necesite.
- No soporta tool calling ni function calling: es un modelo de difusion, no un LLM.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (los prompts dependen del codificador de texto CLIP heredado del modelo base, no documentado aqui).
- Sin modo thinking, vision de entrada ni audio.

## Casos de uso

- Prototipado rapido en GPU de consumo: cargar el UNet float16 de 1,65 GB o el 4-bit de 459 MB permite iterar en tarjetas con 4-6 GB de VRAM, algo inviable con el UNet FP32 de 3,3 GB.
- Generacion de imagenes en 2 pasos para demos interactivas: la combinacion de sd-turbo con UNet comprimido reduce el coste por imagen, adecuada para interfaces donde el usuario espera respuesta casi inmediata.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye una rejilla de comparacion (baseline vs uniforme vs phi-lattice) que sirve como referencia reproducible para investigar cuantizacion no uniforme en modelos de difusion.
- Despliegue en entornos con VRAM limitada: el formato 4-bit empaquetado (459,4 MB) permite servir el modelo en instancias pequenas o incluso CPU con bfloat16, segun el ejemplo de la model card.
- Generacion de retratos y contenido estilizado: la model card reporta SSIM de hasta 0,7561 en retratos con el build 4-bit, por lo que encaja en casos donde el sujeto principal domina la imagen.
- Investigacion sobre poda y esparsidad: el 10,45% (4-bit) y 21,91% (3-bit) de pesos anulados permiten estudiar el impacto de la esparsidad inducida en la calidad visual de modelos de difusion.
- Reproducibilidad historica: conservado como linea base v1 frente a la v2, util para comparar mejoras de la tecnica phi-lattice entre generaciones.

## Benchmarks y rendimiento

Datos publicados en la model card del autor (no verificados de forma independiente):

| Metodo de cuantizacion | Huella UNet | SQNR de pesos (dB) | Esparsidad (pesos a cero) | PSNR medio (dB) | SSIM medio |
|---|---|---|---|---|---|
| Baseline (FP32 / FP16) | 3.303 MB / 1.651 MB | Referencia | 0,00% | Referencia | 1,0000 |
| Uniforme 4-bit | 459,4 MB | 18,43 | 0,00% | 15,22 | 0,7509 |
| phi-lattice 4-bit (este repo) | 459,4 MB (7,18x) | 18,66 | 10,45% (88,9M) | 15,22 | 0,7375 (hasta 0,7561 en retratos) |
| Uniforme 3-bit | 356,0 MB | 11,20 | 0,00% | 11,94 | 0,3853 |
| phi-lattice 3-bit | 356,0 MB (9,28x) | 12,21 | 21,91% (189,7M) | 12,73 | 0,4693 |

No se han publicado resultados en benchmarks estandar de generacion (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el UNet 4-bit empaquetado ocupa 459,4 MB en disco; el UNet float16 pre-desempaquetado ocupa 1,65 GB. La VRAM total de inferencia depende del codificador de texto, el VAE y el scheduler del pipeline sd-turbo, no cuantificados en este repositorio.
- La model card de la v2 cita 460,0 MiB de VRAM para la carga standalone low_vram_4bit frente a 1.651,6 MiB en FP16, lo que da una referencia del orden de magnitud del ahorro.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el pipeline completo con UNet float16; el UNet 4-bit empaquetado reduce el requisito del backbone.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares, siempre que el pipeline completo quepa en memoria.
- Opciones de despliegue: diffusers (AutoPipelineForText2Image), ComfyUI con los pesos float16 pre-desempaquetados; el formato 4-bit empaquetado requiere scripts de desempaquetado propios (no incluidos en la informacion disponible).
- Latencia y throughput: no disponibles. La inferencia en 2 pasos con guidance_scale 0.0 sugiere latencias bajas, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sd-turbo-phi-lattice (este) | 866M (UNet) | 2-4 pasos de inferencia | 3-bit y 4-bit phi-lattice | other | Hugging Face, 23 descargas |
| stabilityai/sd-turbo (base) | 866M (UNet) | 2-4 pasos de inferencia | FP16/FP32 | other | Hugging Face, ampliamente usado |
| sd-turbo-phi-lattice-v2 (misma autoria) | 866M (UNet) | 2-4 pasos de inferencia | low_vram_4bit standalone | other | Hugging Face, release posterior |

No se dispone de datos de benchmarks comparativos con otras tecnicas de cuantizacion de difusion (por ejemplo, bitsandbytes o GPTQ aplicado a UNet) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo describe como build de prueba para evaluacion visual, no como version de produccion.
- Licencia "other": no se detallan los terminos; es imprescindible revisar la licencia del modelo base stabilityai/sd-turbo antes de cualquier uso comercial.
- Perdida de calidad medible: el SSIM medio del 4-bit es 0,7375 frente a 1,0000 del baseline, y en 3-bit cae a 0,4693; la degradacion es sustancial, especialmente en 3-bit.
- La mejora de SQNR de phi-lattice frente a la cuantizacion uniforme es marginal (18,66 vs 18,43 dB en 4-bit) y el SSIM medio es ligeramente inferior (0,7375 vs 0,7509), aunque la model card reporta mejor comportamiento en retratos.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles plausibles pero incorrectos; la cuantizacion agresiva puede acentuar artefactos.
- Idiomas y sesgos: no documentados; los sesgos del modelo base (sd-turbo) se heredan y no se han evaluado en este build.
- El formato 4-bit empaquetado requiere desempaquetado manual; no hay script incluido en la informacion disponible, lo que limita su uso directo en diffusers/ComfyUI sin trabajo adicional.
- Repositorio con muy poca traccion (23 descargas, 0 likes): no hay validacion comunitaria ni reportes independientes de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/ununununununununununununununununununun/sd-turbo-phi-lattice
- Version v2: https://huggingface.co/ununununununununununununununununununun/sd-turbo-phi-lattice-v2
- Modelo base: https://huggingface.co/stabilityai/sd-turbo
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
