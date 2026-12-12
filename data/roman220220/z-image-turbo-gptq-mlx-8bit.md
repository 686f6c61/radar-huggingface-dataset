# roman220220/z-image-turbo-gptq-mlx-8bit

## Resumen

Z-Image-Turbo — GPTQ, 8-bit (MLX / mflux) es una cuantizacion de 8 bits del modelo de difusion Z-Image-Turbo de Tongyi-MAI, publicada por el usuario roman220220. El modelo base es un diffusion transformer de 6.150 millones de parametros destilado para generar imagenes en 9 pasos de denoising, y esta version lo reempaqueta en el formato de checkpoint MLX que consume la herramienta mflux sobre Apple Silicon. La diferencia frente a una cuantizacion convencional de mflux reside en el metodo: en lugar de redondeo al vecino mas cercano (RTN), se aplica correccion de error GPTQ basada en el hessiano de activaciones reales.

El objetivo es ofrecer un artefacto de 8 bits que sea un reemplazo directo y fiable de `mflux-save --quantize 8`, con el mismo tamano en disco y la misma velocidad de inferencia, pero con pesos mejor preservados. El autor reconoce que a 8 bits la diferencia visual es marginal (PSNR de aproximadamente 35,3 dB frente a la version RTN, con una diferencia media absoluta por pixel de 2,2 sobre 255), por lo que esta publicacion funciona sobre todo como linea base de correccion y como opcion estable para produccion local en macOS.

La relevancia practica esta en el ecosistema: permite ejecutar generacion texto-a-imagen de un modelo de 6,15B en un Mac con Apple Silicon mediante mflux, sin depender de CUDA ni de servicios en la nube. El repositorio ocupa 11,0 GB e incluye transformer, text encoder, VAE y tokenizer. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) destilado, 30 bloques, con atencion y feed-forward lineales |
| Parametros totales | 6,15 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | 8 bits afina (`mx.quantize(mode="affine")`) con correccion GPTQ; existen variantes 4 bits y mixta del mismo autor |
| Idiomas soportados | no disponible (prompts en lenguaje natural; el modelo base no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato de checkpoint MLX (mflux), mismo layout de shards que `mflux-save --quantize 8` |

## Arquitectura y entrenamiento

El modelo base es un diffusion transformer de 6,15B con 30 bloques, cada uno con proyecciones de atencion (`to_q`, `to_k`, `to_v`, `to_out.0`) y de feed-forward (`w1`, `w2`, `w3`). Es un modelo destilado para 9 pasos de denoising, lo que reduce drasticamente el coste de inferencia frente a modelos de difusion con decenas de pasos. Esta publicacion no reentrena el modelo: modifica unicamente los pesos de esas capas lineales mediante cuantizacion post-entrenamiento.

La innovacion tecnica es el uso de GPTQ en lugar de RTN. El proceso recorre columna a columna: cuantiza una columna, mide el error de redondeo y lo distribuye sobre las columnas aun no cuantizadas ponderando por el hessiano de activaciones de esa capa. El hessiano se estimo con activaciones reales capturadas durante el propio bucle de denoising del modelo (hooks en cada capa Linear objetivo, varios prompts y los 9 pasos completos), no con datos de texto o imagen, ya que se trata de un transformer de difusion y no de un LLM. El codigo del metodo esta publicado en el repositorio zimage-quant del autor, que comparte el codigo `gptq_nbit` con su herramienta hermana para LLMs.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en lenguaje natural.
- Generacion en 9 pasos de denoising, lo que permite latencias bajas en hardware de consumo.
- Integracion con mflux mediante el comando `mflux-generate-z-image-turbo`.
- Uso dentro de LLMTray, que invoca el modelo a traves de la herramienta `generate_image` en medio de una conversacion.
- Ejecucion totalmente local en Apple Silicon, sin envio de datos a servicios externos.
- No dispone de tool calling, agentes, vision de entrada, audio ni modo de razonamiento: es exclusivamente un modelo de generacion de imagen.
- Capacidades multilingues de prompt: no documentadas en la informacion disponible.

## Casos de uso

- Generacion de imagenes en local para desarrolladores con Mac: el modelo se ejecuta con mflux sobre Apple Silicon y evita depender de GPUs NVIDIA o de APIs externas, lo que simplifica el cumplimiento de privacidad en entornos con datos sensibles.
- Prototipado rapido de conceptos visuales: con solo 9 pasos de denoising, el ciclo prompt-imagen es corto, lo que permite iterar sobre variaciones de estilo o composicion en una sesion de trabajo.
- Integracion en asistentes conversacionales: LLMTray usa este checkpoint para que un LLM decida invocar `generate_image` a mitad de una conversacion; el modelo sirve como backend de imagen de un agente local.
- Generacion de assets para documentacion tecnica o blogs: banners, ilustraciones y diagramas conceptuales a partir de descripciones textuales, con licencia Apache 2.0 que facilita su uso en publicaciones.
- Pruebas de regresion de pipelines de cuantizacion: al ser una linea base de 8 bits con GPTQ, sirve para comparar calidad frente a RTN y validar futuras variantes de 4 bits o mixtas del mismo autor.
- Despliegue en estaciones de trabajo macOS sin GPU dedicada: el formato MLX aprovecha la memoria unificada del chip, de modo que un Mac con suficiente RAM puede servir el modelo de forma persistente.
- Generacion por lotes en local para equipos pequenos: la ausencia de coste por llamada y la licencia permisiva permiten producir conjuntos de imagenes sin facturacion por uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU u otros) en la informacion disponible. El autor unicamente aporta una comparacion cualitativa y una metrica de similitud entre la version RTN y la GPTQ, con el mismo prompt, semilla 42 y 9 pasos:

| Metrica | RTN 8 bits frente a GPTQ 8 bits |
|---|---|
| PSNR entre ambas salidas | aproximadamente 35,3 dB |
| Diferencia media absoluta por pixel | aproximadamente 2,2 sobre 255 |
| Conclusion del autor | A 8 bits las salidas son visualmente casi identicas; la ventaja de GPTQ se aprecia mejor a 4 bits |

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio completo ocupa 11,0 GB; el transformer cuantizado a 8 bits ronda los 6-7 GB, y el total con text encoder, VAE y tokenizer se situa en torno a 10 GB, por lo que se recomienda disponer de al menos 12-16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con MLX; no esta pensado para CUDA.
- GPU recomendadas: chips Apple M-series con memoria unificada suficiente (M2 Pro o superior con 16 GB o mas es un punto de partida razonable); no se documentan requisitos para A100, H100 ni RTX 4090 porque el formato MLX no las cubre.
- Cabe en GPU de consumo: si, en el sentido de que cabe en Macs de consumo con memoria unificada suficiente; no aplica a GPUs discretas NVIDIA por el formato.
- Opciones de despliegue: mflux (`mflux-generate-z-image-turbo`) y LLMTray en macOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que la velocidad es la misma que la de un `mflux-save --quantize 8` convencional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto o pasos | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo GPTQ MLX 8 bits (este) | 6,15B | 9 pasos de denoising | 8 bits GPTQ, MLX | Apache 2.0 | Hugging Face, 0 descargas |
| Z-Image-Turbo GPTQ MLX 4 bits | 6,15B | 9 pasos de denoising | 4 bits GPTQ, MLX | Apache 2.0 | Hugging Face, mismo autor |
| Z-Image-Turbo GPTQ MLX mixto | 6,15B | 9 pasos de denoising | Atencion 8 bits + feed-forward 4 bits, 6,3 GB | Apache 2.0 | Hugging Face, mismo autor |
| Z-Image-Turbo original (Tongyi-MAI) | 6,15B | 9 pasos de denoising | Sin cuantizar | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo (FID, CLIP score) entre estas variantes en la informacion proporcionada, salvo la comparacion PSNR entre RTN y GPTQ a 8 bits.

## Limitaciones y advertencias

- A 8 bits la mejora de GPTQ frente a RTN es marginal (PSNR de aproximadamente 35,3 dB); quien busque una ganancia de calidad perceptible deberia evaluar la variante de 4 bits o la mixta.
- El modelo es una modificacion de pesos del original; los archivos de este repositorio no son los originales de Tongyi-MAI y cualquier auditoria debe remitirse al modelo base.
- No se documentan sesgos del modelo base ni del proceso de cuantizacion; al ser un modelo de imagen, puede reproducir sesgos de representacion presentes en sus datos de entrenamiento originales, que no se detallan.
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede producir composiciones incoherentes, texto ilegible o anatomias incorrectas, especialmente en prompts complejos.
- Limitacion de plataforma: el formato MLX solo es utilizable en Apple Silicon con mflux o LLMTray; no es portable a CUDA sin reconversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo ni sobre los pesos cuantizados; conviene validar la calidad en el caso de uso concreto antes de desplegar.
- No se especifican los idiomas de los prompts soportados; la calidad multilingue no esta verificada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/roman220220/z-image-turbo-gptq-mlx-8bit
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Variante 4 bits: https://huggingface.co/roman220220/z-image-turbo-gptq-mlx-4bit
- Variante mixta: https://huggingface.co/roman220220/z-image-turbo-gptq-mlx-mixed
- Codigo del metodo de cuantizacion: https://github.com/rromenskyi/quant-ternary/tree/main/zimage-quant
- mflux: https://github.com/filipstrand/mflux
- LLMTray: https://www.ipsupport.us/llmtray/
- Repositorio de LLMTray en GitHub: https://github.com/ipsupport-llc/llmtray
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
