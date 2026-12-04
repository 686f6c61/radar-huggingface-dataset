# Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit

## Resumen

Qwen3-4B-Thinking-2507-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, publicada por Xylolabs y empaquetada especificamente para el framework MLX de Apple Silicon. El modelo base es un transformer denso de 4.022 millones de parametros (4,02 B) orientado a generacion de texto con modo de razonamiento explicito (thinking mode), derivado de la familia Qwen3. Esta version cuantizada reduce el peso a aproximadamente 4,27 GB, lo que permite ejecutarlo en equipos Mac con memoria unificada de 16 GB en adelante.

La relevancia de esta publicacion radica en que ofrece una ruta de despliegue local en hardware Apple con una fidelidad numerica muy alta respecto al modelo original en BF16: segun la model card, la divergencia KL media frente a la referencia BF16 es de 0,001233 en WikiText-2 y la concordancia top-1 es del 98,00%. Frente a la variante de 4 bits del mismo autor (2,32 GB), la version de 8 bits conserva mucho mejor la distribucion de probabilidad del modelo original, a costa de duplicar el espacio en disco y memoria.

Se trata de un artefacto de cuantizacion, no de un modelo entrenado desde cero: no aporta capacidades nuevas respecto a Qwen3-4B-Thinking-2507, sino que traslada sus capacidades al ecosistema MLX con perdida minima de calidad. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado para MLX |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afin con grupo g=64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer denso de la familia Qwen3, disenado con un modo de razonamiento explicito (thinking mode) que genera una cadena de pensamiento antes de la respuesta final. Esta publicacion no reentrena el modelo: aplica cuantizacion post-entrenamiento de 8 bits con cuantizacion afin por grupos de 64 elementos, manteniendo las normas, escalas y sesgos en BF16 para preservar la estabilidad numerica. El autor menciona el uso de calibracion basada en Hessiana (OBS) para la variante de 4 bits, y evalua ambas variantes mediante divergencia KL contra el modelo de referencia en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta cuantizacion no los detalla. La innovacion tecnica destacable de esta publicacion es la evaluacion cuantitativa de fidelidad (KL y concordancia top-1) sobre WikiText-2 y prosa reservada, que permite comparar objetivamente la perdida de calidad entre las variantes de 4 y 8 bits.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo base Qwen3-4B-Thinking-2507.
- Modo de razonamiento explicito (thinking mode) con etiquetas think, que permite cadenas de pensamiento antes de la respuesta.
- Razonamiento multi-paso y resolucion de problemas.
- Generacion de codigo y matematicas (capacidades tipicas de la familia Qwen3, aunque no se detallan en la model card de esta cuantizacion).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta cuantizacion concreta.
- Capacidades multilingues: no disponible el listado de idiomas soportados.
- Capacidades de vision o audio: no disponibles (el modelo base es de texto).

## Casos de uso

- Asistente de razonamiento local en Mac: el modelo puede ejecutarse integramente en un MacBook Air o Mac mini de 16 GB de memoria unificada con MLX, permitiendo un asistente con modo de razonamiento sin conexion a servicios en la nube.
- Prototipado de agentes con cadenas de pensamiento: gracias al thinking mode y a una ventana de 32K tokens, se puede usar para experimentar con flujos de razonamiento multi-paso en local antes de escalar a modelos mayores.
- Generacion de codigo en entornos de desarrollo Apple: integrado en editores o scripts mediante mlx_lm, el modelo puede sugerir y completar codigo en un portatil sin GPU dedicada.
- Analisis de documentos largos: la ventana de 32K tokens permite procesar informes, articulos o transcripciones extensas en una sola pasada sobre hardware de consumo Apple.
- Educacion y tutoria: el modo de razonamiento permite mostrar el proceso de resolucion de problemas matematicos o logicos, util en herramientas de aprendizaje.
- Evaluacion comparativa de cuantizaciones: la publicacion incluye metricas de KL y top-1 que la hacen util como referencia para estudiar el impacto de la cuantizacion 8 bits frente a 4 bits en MLX.
- Inferencia de bajo consumo en Mac Studio: en equipos con 64 GB o mas de memoria unificada se puede mantener el modelo cargado de forma persistente para servir peticiones de forma continua.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad frente al modelo BF16 de referencia (no benchmarks de tareas como MMLU o HumanEval, que no se han publicado en la informacion disponible).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (esta publicacion) | 4,27 GB | 0,001233 | 98,00% | 0,001450 | 98,21% |
| MLX 4-bit OBS (variante hermana) | 2,32 GB | 0,054477 | 88,30% | 0,057687 | 89,01% |

La variante de 8 bits reduce la divergencia KL en mas de un orden de magnitud respecto a la de 4 bits y eleva la concordancia top-1 de aproximadamente el 88% al 98%.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 4,3 GB; la model card indica que la variante 8 bits cabe en equipos con 16 GB de memoria unificada.
- Hardware recomendado segun el autor: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con memoria unificada de 16, 24, 36, 48, 64, 128 o 256 GB, todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX esta disenado para Apple Silicon; no se documenta soporte para CUDA.
- Cabe en GPU de consumo: no en el sentido tradicional; esta pensado para GPU integradas de Apple Silicon.
- Opciones de despliegue: `mlx_lm.generate` (segun la model card); otras herramientas del ecosistema MLX como `mlx_lm.server` no se mencionan explicitamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit | 4,02 B | 32K | MLX safetensors 8-bit | Apache 2.0 | KL 0,001233 en WikiText-2 |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit | 4,02 B | 32K | MLX safetensors 4-bit | Apache 2.0 | 2,32 GB, KL 0,054477 |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4,02 B | no disponible en esta ficha | safetensors BF16 | Apache 2.0 | Referencia de calidad, mayor peso |

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda todas las limitaciones del modelo base Qwen3-4B-Thinking-2507, incluidas posibles alucinaciones y sesgos del entrenamiento original.
- La cuantizacion 8 bits introduce una pequena perdida de fidelidad (KL 0,001233 en WikiText-2), aunque muy inferior a la de la variante de 4 bits.
- El formato MLX esta ligado a Apple Silicon; no es portable directamente a CUDA ni a otras plataformas sin reconversion.
- El modo de razonamiento (thinking mode) puede aumentar la latencia y el consumo de tokens, ya que genera cadenas de pensamiento antes de la respuesta.
- No se dispone del listado de idiomas soportados en esta publicacion; conviene verificar el rendimiento en castellano contra el modelo base.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3-4B-Thinking-2507 por si hubiera condiciones adicionales.
- Modelo con muy pocas descargas (3) y sin likes en el momento de la consulta: no hay validacion comunitaria extensa de su comportamiento en produccion.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante 4 bits del mismo autor: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
