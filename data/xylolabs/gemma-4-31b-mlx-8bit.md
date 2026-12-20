# Xylolabs/gemma-4-31B-MLX-8bit

## Resumen

Xylolabs/gemma-4-31B-MLX-8bit es una cuantizacion en 8 bits del modelo google/gemma-4-31B, empaquetada en formato MLX y distribuida por Xylolabs para su uso con la libreria mlx-lm en hardware Apple Silicon. El modelo base pertenece a la familia Gemma 4 de Google, con 31.000 millones de parametros, y la variante aqui descrita reduce el peso a 32,6 GB (frente a los pesos BF16 originales) manteniendo una fidelidad alta respecto al modelo sin cuantizar.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 31B en equipos Apple con memoria unificada (Mac Studio M5 Max o M5 Ultra), algo inviable con los pesos BF16. La cuantizacion 8-bit de Xylolabs reporta una divergencia KL media de 0,001769 en WikiText-2 con un 97,853 % de acuerdo top-1 frente a BF16, lo que la situa como una opcion practica para inferencia local de calidad casi identica al modelo original.

El pipeline declarado es image-text-to-text, aunque la model card especifica que se trata de pesos MLX solo-texto derivados del modelo base multimodal. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer derivado de google/gemma-4-31B) |
| Parametros totales | 31B (segun nombre del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (MLX); existe tambien variante 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx-lm) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base google/gemma-4-31B en la informacion proporcionada: no se especifica si emplea atencion estandar, atencion lineal, mezcla de expertos o una arquitectura hibrida. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La contribucion tecnica de esta ficha es la cuantizacion: Xylolabs aplica un esquema de cuantizacion 8-bit en formato MLX (compatible con mlx-lm 0.32.2) y publica metricas de fidelidad frente a los pesos BF16 de referencia. Segun la model card, la cuantizacion 8-bit alcanza una divergencia KL de 0,001769 en WikiText-2 (97,853 % top-1), 0,002050 en chat crudo (98,275 % top-1) y 0,002043 en texto retenido (98,000 % top-1). La variante 4-bit del mismo autor, con 17,73 GB, obtiene KL de 0,031330 en WikiText-2 y 93,275 % top-1, lo que evidencia una perdida de fidelidad notablemente mayor.

## Capacidades

- Generacion de texto en formato MLX para mlx-lm; la model card indica explicitamente que son pesos solo-texto, pese a que el pipeline declarado en el repositorio sea image-text-to-text.
- Razonamiento y generacion de codigo y matematicas: no se documentan capacidades especificas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible; la model card aclara que los pesos son solo-texto.
- Contexto de hasta 32K tokens segun la tabla de recomendaciones de hardware.

## Casos de uso

- Inferencia local en Mac Studio: ejecutar un modelo de 31B en 8 bits (32,6 GB) en equipos con 64 GB o mas de memoria unificada, usando mlx-lm como runtime. Es adecuado porque la cuantizacion 8-bit mantiene un 97,853 % de acuerdo top-1 con BF16.
- Prototipado de aplicaciones de texto en Apple Silicon: desarrolladores que necesitan un modelo grande sin depender de GPUs NVIDIA pueden usar esta variante con `mlx_lm.generate` y una sola linea de instalacion.
- Evaluacion comparativa de cuantizaciones: el autor publica curvas de KL y top-1 por tamano de fichero, utiles para decidir entre la variante 8-bit (32,6 GB) y la 4-bit (17,7 GB) segun la memoria disponible.
- Generacion de texto con contexto largo (hasta 32K tokens): adecuado para tareas de resumen de documentos extensos o analisis de conversaciones largas en local.
- Servicio de inferencia en Mac Studio M5 Ultra con 96 GB o mas: el modelo cabe holgadamente y permite atender peticiones concurrentes con un contexto de 32K.
- Investigacion sobre fidelidad de cuantizacion: los datos de KL y top-1 por conjunto (WikiText-2, chat crudo, texto retenido) sirven como referencia reproducible para estudiar el impacto de la cuantizacion 8-bit en modelos de 31B.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Unicamente incluye metricas de fidelidad de la cuantizacion frente a los pesos BF16 del modelo base:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat crudo KL | Chat crudo top-1 | Texto retenido KL | Texto retenido top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 32,600 GB | 0,001769 | 97,853 % | 0,002050 | 98,275 % | 0,002043 | 98,000 % |
| Xylolabs MLX 4-bit | 17,734560 GB | 0,031330 | 93,275 % | 0,026509 | 93,784 % | 0,032655 | 93,255 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 32,6 GB de pesos en 8-bit; la model card recomienda 64 GB de memoria unificada o mas para esta variante.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (Mac Studio M5 Max de 40 nucleos GPU con 64/128 GB, Mac Studio M5 Ultra con 96/256/512 GB). No se documenta soporte para GPU NVIDIA.
- Cabe en consumer GPU: no aplica en el sentido habitual; en Apple Silicon cabe en Mac Studio M5 Max con 64 GB o superior. La variante 4-bit (17,7 GB) cabe en Mac Studio M5 Max con 36 GB.
- Opciones de despliegue: mlx-lm 0.32.2 (`mlx_lm.generate`), segun la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-MLX-8bit | 31B | 32K | MLX safetensors 8-bit | Apache 2.0 | 32,6 GB; fidelidad top-1 97,85 % vs BF16 |
| Xylolabs/gemma-4-31B-MLX-4bit | 31B | 32K | MLX safetensors 4-bit | Apache 2.0 | 17,73 GB; fidelidad top-1 93,28 % vs BF16 |
| google/gemma-4-31B | 31B | no disponible | BF16 (original) | no disponible en la informacion | Modelo base sin cuantizar |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card declara pesos solo-texto, aunque el pipeline del repositorio sea image-text-to-text; no debe asumirse capacidad multimodal en esta variante.
- El recuento de parametros (31B) proviene del nombre del modelo base y no esta verificado; no debe inferirse VRAM a partir de el sin considerar el tamano real del repo (32,6 GB).
- La cuantizacion 8-bit introduce una divergencia KL pequena pero no nula (0,001769 en WikiText-2); para tareas sensibles a la precision puede ser preferible el modelo BF16 original.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-31B tiene su propia licencia no especificada aqui; conviene verificar los terminos del modelo original antes de desplegar en produccion.
- El formato MLX restringe el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA sin reconversion.
- No se documentan latencia, throughput ni soporte de tool calling o agentes, por lo que no se recomienda asumir estas capacidades sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-31b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
