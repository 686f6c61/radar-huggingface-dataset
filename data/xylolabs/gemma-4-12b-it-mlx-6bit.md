# Xylolabs/gemma-4-12B-it-MLX-6bit

## Resumen
Xylolabs/gemma-4-12B-it-MLX-6bit es una cuantizacion a 6 bits en formato MLX del modelo google/gemma-4-12B-it, publicada por Xylolabs el 8 de diciembre de 2026 y actualizada el 28 de diciembre de 2026. Se ha generado con la herramienta propia tensix-bfp-gptq (repositorio XylolabsInc/tensix-bfp-gptq) y esta pensada para ejecucion nativa en Apple Silicon mediante mlx-lm 0.32.2. Los pesos ocupan 9.676 GB y caben en un Mac con 16 GB de memoria unificada.

La relevancia de esta pieza es que preserva el comportamiento del modelo BF16 con un 85.1 % de coincidencia top-1 en la eleccion del siguiente token y una divergencia KL media de 0.2952, medidos frente a la version BF16 en WikiText-2, chat y texto reservado. La ficha se centra en la variante cuantizada MLX; los detalles de arquitectura, contexto, idiomas y datos de entrenamiento del modelo base no aparecen en la informacion disponible y se marcan como tal.

El modelo se distribuye bajo licencia Apache 2.0 con pesos en safetensors para la libreria mlx y tarea de text-generation en modo conversacional. Tiene 942 descargas y 0 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag de modelo indica gemma4_unified; la variante es cuantizacion de google/gemma-4-12B-it) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica si el modelo base es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits por peso; la familia Xylolabs ofrece variantes de 3, 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tamano total 9.676 GB, repositorio de 9.7 GB |

## Arquitectura y entrenamiento
No se ha publicado informacion sobre la arquitectura interna del modelo base google/gemma-4-12B-it en la informacion disponible: se desconoce si emplea transformer denso, mezcla de expertos o una arquitectura hibrida, asi como el numero de parametros totales y activos. El repositorio unicamente etiqueta el modelo como gemma4_unified dentro de la libreria mlx.

El trabajo de esta publicacion es una cuantizacion a 6 bits realizada con la herramienta tensix-bfp-gptq de Xylolabs, aplicada sobre los pesos BF16 originales. La evaluacion de fidelidad frente al modelo BF16 compara la divergencia KL media (0.2952) y la coincidencia top-1 media (85.1 %) en tres conjuntos: WikiText-2, conversaciones y texto reservado. No hay informacion sobre datos de entrenamiento, tokens, RLHF/DPO ni innovaciones tecnicas del modelo base.

## Capacidades
- Generacion de texto en modo conversacional con pipeline text-generation.
- Uso como punto de partida para agentes de codigo: la model card incluye un prompt listo para lanzar el flujo en mlx-lm.
- Inferencia nativa en Apple Silicon via mlx-lm con una orden de generacion sencilla.
- Cuantizacion de 6 bits con un equilibrio entre tasa de compresion (9.676 GB frente a los 12.652 GB de la variante 8-bit) y fidelidad (KL 0.2952, top-1 85.1 %).
- Soporte de tool calling, razonamiento multi-paso, vision o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso
- Ejecucion local en portatil Apple Silicon: la variante cabe en un Mac con 16 GB de memoria unificada, lo que permite generar texto conversacional sin GPU dedicada ni conexion a la nube, usando mlx-lm mediante una sola orden.
- Asistente de programacion en el portatil: el prompt de la model card permite que un agente de codigo instale mlx-lm 0.32.2 y ejecute la generacion directamente; adecuado por el bajo requisito de memoria y por conservar el 85 % de coincidencia top-1 del BF16.
- Experimentacion con agentes en local: al conservar el comportamiento del modelo conversacional base, sirve como backend de pruebas para flujos de conversacion multi-turno en maquinas Sin GPU NVIDIA, sin embargo la ventana de contexto no se encuentra documentada.
- Cache de prompts y transformaciones iterativas sobre texto: la divergencia KL baja (0.2952) frente a BF16 reduce el riesgo de deriva en generaciones extensas, aunque conviene validar en produccion.
- Seleccion de variantes segun presupuesto de memoria: la tabla publicada permite elegir entre 3-bit (5.071 GB, top-1 53.6 %), 4-bit (6.896 GB, 70.3 %), 6-bit (9.676 GB, 85.1 %) y 8-bit (12.652 GB, 87.5 %), lo que facilita ajustar la cuantizacion al hardware disponible.
- Prototipado de asistentes conversacionales para equipos sin infraestructura: la licencia Apache 2.0 y la publicacion abierta en safetensors permiten despliegues internos y modificaciones sin ampliacion legal.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye graficos de KL y top-1 por tamano de fichero, utiles para decidir el formato en un banco de pruebas propio.

## Benchmarks y rendimiento

Se compara esta variante con las demas cuantizaciones de la familia Xylolabs sobre el mismo modelo base. La metrica top-1 indica la frecuencia con la que la variante cuantizada elige el mismo siguiente token que el modelo BF16.

| Variante | Tamano (GB) | KL media | Top-1 media |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 5.071 | 2.0230 | 53.6% |
| Xylolabs MLX 4-bit | 6.896 | 0.8527 | 70.3% |
| Xylolabs MLX 6-bit (esta) | 9.676 | 0.2952 | 85.1% |
| Xylolabs MLX 8-bit | 12.652 | 0.2192 | 87.5% |

Las metricas se calculan frente al modelo google/gemma-4-12B-it en BF16 sobre WikiText-2, chat y texto reservado; una KL menor es mejor. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM/ memoria unificada estimada: 9.676 GB de pesos; cabe en un Mac con 16 GB de memoria unificada (dato de la model card).
- GPUs recomendadas: Apple Silicon (M-series) mediante mlx-lm 0.32.2; no se documentan GPUs NVIDIA recomendadas para esta variante.
- Cabe en consumer GPU: no aplica directamente, ya que el formato MLX esta orientado a Apple Silicon; no se indica compatibilidad con GPU de consumo NVIDIA o AMD.
- Opciones de despliegue: mlx-lm 0.32.2 con el comando `mlx_lm.generate`; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-MLX-6bit | no disponible | no disponible | KL 0.2952, top-1 85.1 % frente a BF16 | Apache 2.0 | MLX 6-bit, 9.676 GB |
| Xylolabs/gemma-4-12B-it-MLX-8bit | no disponible | no disponible | KL 0.2192, top-1 87.5 % frente a BF16 | Apache 2.0 | MLX 8-bit, 12.652 GB |
| Xylolabs/gemma-4-12B-it-MLX-4bit | no disponible | no disponible | KL 0.8527, top-1 70.3 % frente a BF16 | Apache 2.0 | MLX 4-bit, 6.896 GB |
| Xylolabs/gemma-4-12B-it-MLX-3bit | no disponible | no disponible | KL 2.0230, top-1 53.6 % frente a BF16 | Apache 2.0 | MLX 3-bit, 5.071 GB |

Comparativas con otros modelos del mismo tamano o tarea: no disponible. La model card remite a BENCHMARKS.md para metodos y ficheros de otros publicadores, pero los datos concretos no aparecen en la informacion disponible.

## Limitaciones y advertencias
- La cuantizacion introduce una divergencia respecto al BF16: con 6 bits la coincidencia top-1 media es del 85.1 %, por lo que un 14.9 % de los tokens difieren y conviene validar tareas sensibles en produccion.
- No se dispone de informacion sobre la arquitectura, ventana de contexto, idiomas soportados ni datos de entrenamiento del modelo base.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Compatibilidad restringida al ecosistema MLX (Apple Silicon); no se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Requiere mlx-lm 0.32.2 o posterior segun la model card; versiones anteriores pueden no cargar gemma4_unified.
- La licencia Apache 2.0 se comparte con el modelo base segun la model card, pero no se detallan condiciones adicionales de NOTICE o de marca.
- El tag de parametros del repositorio no ha sido verificado, por lo que no debe inferirse el tamano real de pesos ni la VRAM a partir de el; los datos de tamano de la model card indican 9.676 GB.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-mlx-6bit/
- Herramienta de cuantizacion (repositorio): https://github.com/XylolabsInc/tensix-bfp-gptq
- Variantes hermanas:
  - https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-3bit
  - https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
  - https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Fichero de metodologia de benchmarks: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit/blob/main/LICENSE
