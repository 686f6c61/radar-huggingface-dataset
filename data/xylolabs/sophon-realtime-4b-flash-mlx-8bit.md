# Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit

## Resumen

Sophon-Realtime-4B-Flash-MLX-8bit es una cuantizacion en 8 bits del modelo Sophon-Realtime-4B-Flash de adventists-ai, publicada por Xylolabs para el ecosistema MLX de Apple. El modelo base es un transformer de 4.000 millones de parametros derivado de la familia Qwen 3, orientado a generacion de texto conversacional y despliegue en tiempo real. Esta version cuantizada reduce el peso en disco a 4,27 GB manteniendo una fidelidad muy alta respecto a la referencia en BF16.

La relevancia de esta publicacion reside en que permite ejecutar un modelo de 4B parametros con una degradacion minima en Apple Silicon, incluyendo equipos con 16 GB de memoria unificada, y con una ventana de contexto de 32K tokens. La cuantizacion emplea 8 bits afines con grupo de 64 y mantiene las normas, escalas y sesgos en BF16, lo que explica que la divergencia KL media frente al modelo original sea de solo 0,001425 en WikiText-2.

El repositorio se publica bajo licencia Apache 2.0, con un total de 286 descargas y 0 likes en el momento de la consulta, y actualizacion el 26 de diciembre de 2026. Se ofrece tambien una variante de 4 bits (OBS) de 2,32 GB para equipos mas justos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3, segun tags; detalles internos no disponibles) |
| Parametros totales | 4B nominales (recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware del README) |
| Tipos de cuantizacion | 8-bit afine con grupo de 64; variante 4-bit OBS disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4B parametros de la familia Qwen 3, segun las etiquetas del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO en el modelo original; la model card no documenta esos datos.

La contribucion tecnica de esta version es la cuantizacion en 8 bits para MLX: pesos cuantizados con 8 bits y grupo de 64, manteniendo normas, escalas y sesgos en BF16. Esta configuracion logra una divergencia KL media de 0,001425 en WikiText-2 y una tasa de acuerdo top-1 del 97,81 % frente al BF16 de referencia; en prosa retenida, los valores son 0,001437 y 98,25 % respectivamente. El repositorio tambien publica una variante de 4 bits (OBS) de 2,32 GB con divergencia KL de 0,050297 y acuerdo top-1 del 88,89 %.

## Capacidades

- Generacion de texto conversacional y de proposito general, con pipeline `text-generation`.
- Se le asocia la etiqueta Qwen 3, lo que suele implicar capacidad razonable de razonamiento, codigo y matematicas, aunque la modelo card no detalla benchmarks que lo confirmen.
- Ventana de contexto de 32K tokens, adecuada para conversaciones multi-turno extensas o documentos medianos.
- Capacidades multilingues no documentadas en la model card.
- No se documentan tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Compatible con la libreria MLX (ml-explore/mlx-lm) y con el flujo de Model Zoo de Xylolabs.

## Casos de uso

- Asistencia conversacional local en Mac: ejecutar un asistente conversacional completamente offline en MacBook Air, Mac mini o MacBook Pro con 16 GB o mas de memoria unificada, aprovechando la ventana de 32K para mantener contexto de conversacion.
- Generacion de texto en editores y herramientas de escritorio: integrar el modelo en apps de escritorio macOS mediante mlx-lm para autocompletado, resumenes o reescritura de parrafos.
- Prototipado de agentes conversacionales en local: servir el modelo con mlx_lm.generate o integrarlo en un bucle de agente para pruebas de dialogo antes de desplegar en infraestructura mayor.
- Cumplimiento y privacidad: procesar documentos internos en local sin enviar datos a un servicio en la nube, dado que los pesos son descargables y la licencia Apache 2.0 permite uso comercial.
- Aplicaciones educativas y de investigacion: uso en cursos y experimentos de cuantizacion comparando la fidelidad del 8-bit frente al 4-bit y al BF16 de referencia, con metricas KL y top-1 documentadas.
- Despliegue en equipos con poca memoria: la variante 4-bit (2,32 GB) permite ejecutar el modelo en Mac con 16 GB donde el 8-bit dejaria menos margen para el resto de la aplicacion.

## Benchmarks y rendimiento

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---|---|
| Tamano en disco | 4,27 GB | 2,32 GB |
| WikiText-2 KL | 0,001425 | 0,050297 |
| WikiText-2 top-1 | 97,81 % | 88,89 % |
| Prosa retenida KL | 0,001437 | 0,055977 |
| Prosa retenida top-1 | 98,25 % | 89,49 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores miden fidelidad de la cuantizacion frente al BF16 de referencia, no calidad de tarea.

## Requisitos de hardware

- Memoria unificada estimada: 16 GB o superior en Apple Silicon; el 8-bit ocupa 4,27 GB de peso, por lo que la memoria total debe cubrir pesos, cache KV para 32K y el resto del sistema.
- Equipos recomendados: MacBook Air, Mac mini (16 GB), MacBook Pro (24/36/48/64 GB), Mac Studio (64/128 GB) y Mac Studio Ultra (256 GB), segun la tabla del README.
- GPU no Apple: el repositorio es MLX, orientado a Apple Silicon; no se documenta soporte para GPU NVIDIA, AMD ni CUDA.
- Rendimiento: no se documentan latencia ni throughput en la informacion disponible.
- Despliegue: `mlx_lm.generate --model Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit --prompt "Hello"`; compatible con ml-explore/mlx-lm y con el Model Zoo de Xylolabs.
- Variante 4-bit de 2,32 GB disponible para equipos con el presupuesto de memoria mas ajustado.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime-4B-Flash-MLX-8bit | 4B | MLX 8-bit (4,27 GB) | 32K | Apache 2.0 | Hugging Face |
| Sophon-Realtime-4B-Flash-MLX-4bit (OBS) | 4B | MLX 4-bit (2,32 GB) | 32K | Apache 2.0 | Hugging Face |
| Sophon-Realtime-4B-Flash (base, BF16) | 4B | BF16 safetensors | No disponible | No disponible | Hugging Face |

No disponible para modelos comparables de otros autores: en la informacion proporcionada no se citan alternativas de terceros.

## Limitaciones y advertencias

- La cuantizacion en 8 bits introduce una pequena perdida de fidelidad (KL media 0,001425, top-1 97,81 % en WikiText-2); el 4-bit pierde bastante mas (top-1 88,89 %).
- No se dispone de informacion sobre sesgos, idiomas soportados, calidad en tareas concretas ni sobre riesgo de alucinacion mas alla de lo inferible del modelo base.
- La model card no documenta datos de entrenamiento, RLHF/DPO ni evaluaciones de seguridad.
- El recuento de parametros es nominal y no verificado; no debe inferirse VRAM a partir de el.
- El repositorio esta orientado exclusivamente a MLX y Apple Silicon; no se documentan portes a otros runtimes.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base adventists-ai/Sophon-Realtime-4B-Flash, cuyo licencia no figura en la informacion disponible.
- El modelo tiene 286 descargas y 0 likes; su ecosistema de terceros y validaciones es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Variante 4-bit: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash-MLX-4bit (enlace declarado como `https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit` en la model card)
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/sophon-realtime-4b-flash-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: no disponible como URL directa en la informacion proporcionada
