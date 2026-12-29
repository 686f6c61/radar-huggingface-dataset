# Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit

## Resumen
Ornith-1.5-35B-A3B-MLX-8bit es una cuantizacion en 8 bits del modelo Ornith-1.5-35B-A3B (desarrollado por ornith-ai y publicado por Xylolabs), pensada para ejecutarse con `mlx-lm` en hardware Apple Silicon. Se trata de un transformer de tipo mixture-of-experts derivado del codigo `qwen3_5_moe`, que permite procesar texto y conversacion manteniendo una fidelidad muy alta respecto al modelo original en precisión BF16.

La relevancia de esta publicacion radica en su eficiencia en el entorno de MLX: con 37,734 GB de pesos ocupa aproximadamente un 20 % menos de espacio que la version BF16 y reproduce la misma prediccion del siguiente token que el modelo original en el 94,7 % de los casos, con una divergencia KL media de 0,0173 sobre WikiText-2, chat y textos reservados. La licencia MIT facilita su uso comercial sin restricciones adicionales.

La ficha describe esta variante cuantizada concreta; la arquitectura y las capacidades detalladas de la familia Ornith-1.5-35B-A3B dependen del modelo base, sobre el que la informacion disponible es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (familia `qwen3_5_moe`) |
| Parametros totales | 35B indicados en el nombre; recuento no verificado |
| Parametros activos | A3B indicado en el nombre; no disponible el detalle de expertos activos |
| Longitud de contexto | El modelo cuantizado cabe con 32K de contexto en un Mac de 64 GB; el maximo nativo no esta disponible |
| Tipos de cuantizacion | 8 bits en punto fijo de MLX; tambien existen variantes de 3 y 4 bits publicadas por el mismo autor |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX format), 37,734 GB; libreria `mlx-lm` |

## Arquitectura y entrenamiento
El modelo es un transformer de tipo mixture-of-experts (el identificador de arquitectura es `qwen3_5_moe`), con 35B de parametros totales y 3B activos segun la nomenclatura del nombre. Al tratarse de una cuantizacion, no hay entrenamiento adicional: los pesos provienen del modelo base ornith-ai/Ornith-1.5-35B-A3B, procesado al formato MLX con precision de 8 bits. El proceso de cuantizacion (metodo BFP-GPTQ segun la referencia del repositorio del autor) conserva un acuerdo top-1 del 94,7 % con el modelo BF16.

No se dispone de informacion sobre conjunto de entrenamiento, numero de tokens, uso de RLHF/DPO ni innovaciones tecnicas del modelo base. La model card menciona soporte de decodificacion especulativa mediante MTP (multi-token prediction) en `oMLX >= 0.8.6rc1`, configurable con `mtp_enabled = true`; no hay detalle adicional sobre el mecanismo.

## Capacidades
- Generacion de texto y conversacion multi-turno mediante pipeline `text-generation`.
- Razonamiento y generacion de codigo: no disponibles detalles especificos del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: los idiomas no estan documentados.
- Decodificacion especulativa MTP opcional con `oMLX >= 0.8.6rc1`.
- Ejecucion local en hardware Apple Silicon mediante `mlx-lm` u `omlx`.

## Casos de uso
- Inferencia local en Mac: el modelo cabe en un Mac de 64 GB (uni­ficada) con 32K de contexto, lo que permite ejecutar un MoE de 35B sin GPU dedicada. Adecuado para desarrollo y prototipado sin conexion.
- Asistente conversacional local: con soporte de conversacion multi-turno y 32K de contexto, es apto para asistentes privados que no salgan del dispositivo.
- Generacion de codigo en un editor local: `mlx-lm` expone una interfaz de generacion simple que se puede integrar en IDEs o herramientas de linea de comandos en equipos Apple.
- Despliegue de bajo coste en equipos de escritorio: frente a la version BF16, el 8 bits reduce el peso a 37,7 GB con un 94,7 % de acuerdo top-1, optimizando memoria y latencia en entornos con cuota de memoria unificada.
- Evaluacion de modelos y benchmarks: adecuado para comparar cuantizaciones de la misma familia (3, 4, 6 y 8 bits) con la tabla publicada de KL y top-1.
- Batching ligero y servidores `omlx`: el autor documenta el uso de `omlx serve` para servir el modelo desde un directorio local, util para pruebas de API.
- Investigacion sobre calidad de cuantizacion: las cifras de KL (barrido de 0,1017 a 0,0173) sirven como referencia para estudiar el impacto de la precision en modelos MoE.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de fidelidad frente al modelo BF16:

| Variante | Tamano de pesos (GB) | Mean KL (menor es mejor) | Mean Top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 17,601 | 0,1017 | 87,4 % |
| Xylolabs MLX 4-bit | 22,298 | 0,0415 | 92,0 % |
| ornith-ai MLX 6-bit | 28,169 | 0,0296 | 93,0 % |
| Xylolabs MLX 6-bit | 29,074 | 0,0215 | 94,1 % |
| Xylolabs MLX 8-bit | 37,734 | 0,0173 | 94,7 % |

Las metricas se calculan sobre WikiText-2, chat y textos reservados; la divergencia KL mide la diferencia frente a BF16 y Top-1 la frecuencia con la que ambos modelos eligen el mismo token. El autor indica que las versiones de 3 y 4 bits estan por debajo de 4,5 bpw.

## Requisitos de hardware
- VRAM / memoria unificada: 37,734 GB solo de pesos; la model card indica que un Mac de 64 GB admite 32K de contexto.
- GPU recomendadas: solo hardware Apple Silicon con soporte de MLX (`mlx-lm` u `oMLX >= 0.8.6rc1`). No hay datos para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en consumer GPU convencional: no disponible; el formato es MLX, orientado a Apple Silicon.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y `omlx serve` con `mtp_enabled = true` para decodificacion especulativa MTP en versiones `>= 0.8.6rc1`.
- Latencia y throughput: no disponibles; el tiempo de generacion no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | NOTAS |
|---|---|---|---|---|---|
| Xylolabs MLX 8-bit | 35B totales / 3B activos (indicados) | 32K en Mac 64 GB | MLX safetensors, 8 bits, 37,734 GB | MIT | KL 0,0173, top-1 94,7 % |
| Xylolabs MLX 4-bit | 35B totales / 3B activos | No disponible | MLX safetensors, 4 bits, 22,298 GB | MIT | KL 0,0415, top-1 92,0 % |
| Xylolabs MLX 3-bit | 35B totales / 3B activos | No disponible | MLX safetensors, 3 bits, 17,601 GB | MIT | KL 0,1017, top-1 87,4 % |
| ornith-ai MLX 6-bit | 35B totales / 3B activos | No disponible | MLX, 6 bits, 28,169 GB | No disponible | KL 0,0296, top-1 93,0 % |

No hay modelos de otras familias comparables documentados en la informacion disponible.

## Limitaciones y advertencias
- El recuento de parametros del nombre (35B totales, 3B activos) no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.
- Es una cuantizacion 8-bit: aunque el acuerdo top-1 es del 94,7 %, existe una divergencia Kl de 0,0173 respecto al BF16 que puede acumularse en generaciones largas.
- La informacion sobre capacitades de la familia (tool calling, agentes, multilingue, codigo) no esta disponible; no debe asumirse.
- No hay datos de sesgos, alucinacion ni comportamiento en produccion.
- La licencia MIT permite uso comercial, pero conviene revisar la licencia del modelo base ornith-ai/Ornith-1.5-35B-A3B, que no esta detallada en esta ficha.
- Restriccion de plataforma: MLX requiere Apple Silicon; no es portable a CUDA sin conversion adicional.
- La decodificacion especulativa MTP requiere `oMLX >= 0.8.6rc1`; en versiones anteriores no esta disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante MLX 6-bit de Xylolabs: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Variante MLX 4-bit de Xylolabs: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Variante MLX 3-bit de Xylolabs: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (metodo de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- Metodologia de benchmarks: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit/blob/main/BENCHMARKS.md
