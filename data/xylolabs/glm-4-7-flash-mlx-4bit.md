# Xylolabs/GLM-4.7-Flash-MLX-4bit

## Resumen

GLM-4.7-Flash-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs. El modelo original pertenece a la familia GLM-4.7-Flash de Z.ai y emplea una arquitectura MoE ligera (etiqueta `glm4_moe_lite`), orientada a generacion de texto conversacional. Esta version cuantizada reduce el peso del repositorio a 18,4 GB, lo que permite ejecutar el modelo en equipos Apple con memoria unificada de 36 GB o superior.

La relevancia de esta ficha radica en que ofrece una alternativa practica para desplegar un modelo MoE de la familia GLM en portatiles y equipos de escritorio Mac, sin necesidad de GPU dedicada. La cuantizacion emplea una mezcla de precisiones (4-bit/6-bit/8-bit con escalas afines de grupo 64 y parametros de normalizacion en BF16) calibrada mediante el metodo Hessian OBS, con una perdida de fidelidad medida frente a la referencia BF16.

El modelo se distribuye bajo licencia MIT y se integra con la libreria `mlx-lm` de Apple. La informacion disponible sobre el modelo base es limitada en esta ficha: no se detallan parametros totales, longitud de contexto nativa ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE ligera (`glm4_moe_lite`), transformer con mezcla de expertos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit, 6-bit y 8-bit mixtos (afin g=64, normas/escalas/sesgos en BF16); calibracion Hessian OBS |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-4.7-Flash emplea una arquitectura de mezcla de expertos (MoE) ligera, identificada en los metadatos como `glm4_moe_lite`. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion de Xylolabs aplica una mezcla de precisiones (4-bit, 6-bit y 8-bit) con escalas afines de grupo 64 y parametros de normalizacion, escalas y sesgos mantenidos en BF16. La calibracion se realizo con el metodo Hessian OBS (One-Shot Brain Surgery), una tecnica de cuantizacion post-entrenamiento que minimiza el error de reconstruccion ponderado por la curvatura de la perdida. La evaluacion de fidelidad se realizo midiendo la divergencia KL media y la coincidencia top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base GLM-4.7-Flash, no detalladas en la model card).
- Soporte de cuantizacion mixta para reducir huella de memoria manteniendo fidelidad.
- Ejecucion nativa en Apple Silicon mediante MLX.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse en un MacBook Pro con 36 GB de memoria unificada con una ventana de contexto de 32K, lo que permite mantener conversaciones largas sin depender de la nube.
- Prototipado de aplicaciones de IA en Apple Silicon: desarrolladores que necesitan probar un modelo MoE de la familia GLM en local pueden usar `mlx_lm.generate` para integrarlo en flujos de trabajo de investigacion.
- Generacion de texto en entornos con restricciones de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, lo que resulta adecuado para procesar documentos sensibles.
- Evaluacion comparativa de cuantizaciones: investigadores que comparan la fidelidad de la cuantizacion 4-bit frente a la 8-bit pueden usar las metricas KL y top-1 publicadas como referencia.
- Educacion y formacion: el modelo permite a estudiantes experimentar con arquitecturas MoE en hardware de consumo sin necesidad de GPU dedicada.
- Despliegue en Mac mini o Mac Studio como servidor local: con 48 GB o mas de memoria unificada, el modelo puede servir peticiones de generacion de texto en un entorno de oficina o laboratorio.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 18,38 GB | 0,058462 | 91,48% | 0,062533 | 92,36% |
| Xylolabs MLX 8-bit | 31,82 GB | 0,030652 | 93,69% | 0,051276 | 94,25% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,38 GB de pesos; la model card indica que cabe en equipos con 36 GB de memoria unificada o superior.
- GPU recomendadas: Apple Silicon (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra). No se contempla GPU NVIDIA en esta ficha.
- Cabe en consumer GPU: si, en equipos Apple con 36 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx_lm` (libreria MLX de Apple); el modelo no esta en formato GGUF ni es compatible directamente con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Contexto operativo segun la model card: 32K en todos los equipos listados (36 GB a 256 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/GLM-4.7-Flash-MLX-4bit | no disponible | 32K | MIT | MLX safetensors | Hugging Face |
| Xylolabs/GLM-4.7-Flash-MLX-8bit | no disponible | 32K | MIT | MLX safetensors | Hugging Face |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a las variantes de la misma familia publicadas por Xylolabs y al modelo base. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una perdida de fidelidad medible: KL de 0,058 en WikiText-2 y coincidencia top-1 del 91,48%, inferior a la variante 8-bit (KL 0,031, top-1 93,69%).
- Riesgo de alucinacion: no cuantificado en la informacion disponible; debe evaluarse en el caso de uso concreto.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue adecuado.
- Restricciones de licencia: MIT permite uso comercial, pero se recomienda verificar la licencia del modelo base zai-org/GLM-4.7-Flash, que no se detalla en esta ficha.
- Solo es ejecutable en Apple Silicon mediante MLX; no es compatible con ecosistemas CUDA ni con herramientas estandar como llama.cpp o vLLM.
- El contexto operativo listado (32K) puede ser inferior al contexto nativo del modelo base, que no se especifica.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-4bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante 8-bit: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/glm-4.7-flash-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
