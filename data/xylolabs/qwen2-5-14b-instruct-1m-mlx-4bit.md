# Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo Qwen2.5-14B-Instruct-1M de Qwen (Alibaba), publicada por Xylolabs. El modelo base es un transformer dense de 14.000 millones de parametros con instrucciones afinadas y ventana de contexto extendida a 1 millon de tokens; esta version cuantizada pesa 8,54 GB y esta pensada para ejecutarse en Apple Silicon mediante la libreria MLX (mlx-lm).

La cuantizacion emplea una mezcla de precisones (4-bit/6-bit/8-bit con cuantizacion affine de grupo g=64 y normas, escalas y sesgos en BF16, generada con el metodo OBS de Xylolabs). Segun la propia model card, la divergencia KL media frente a la referencia BF16 es de 0,0566 en WikiText-2 y 0,0193 en prosa retenida, con una coincidencia top-1 del 90,77% y 93,36% respectivamente.

Su relevancia radica en que permite ejecutar un modelo de 14B con contexto de 1M en portatiles y equipos de escritorio con Apple Silicon y 16 GB o mas de memoria unificada, con un compromiso de precision conocido y cuantificado, aunque la ventana efectiva queda limitada en la practica por la memoria disponible (la propia card indica 8K con 16 GB y 32K a partir de 24 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dense (Qwen2.5), cuantizado en formato MLX |
| Parametros totales | 14B (modelo base; recuento sin verificar en el repo) |
| Parametros activos | no disponible (modelo dense, no MoE) |
| Longitud de contexto | 1.000.000 de tokens en el modelo base; en la practica 8K con 16 GB y 32K con 24 GB o mas de memoria unificada, segun la model card |
| Tipos de cuantizacion | 4-bit MLX mixed precision (4-bit/6-bit/8-bit, affine con grupo g=64, normas/escalas/sesgos en BF16), metodo OBS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

Otros datos del repo: tamano total 8,54 GB, pipeline `text-generation`, biblioteca `mlx`, 286 descargas, 0 likes, creado el 2026-12-03 y actualizado el 2026-12-23.

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct-1M es un transformer decoder-only de 14B parametros, dense y con atencion causal estandar (no se aporta en la informacion disponible el detalle de capas, dimensiones o datos exactos del preentrenamiento ni del entrenamiento de instrucciones del base). La innovacion relevante de esta variante es de cuantizacion: Xylolabs aplica una mezcla de 4, 6 y 8 bits por tensor (asignando mas precision a las capas sensibles) mediante un algoritmo de cuantizacion consciente de observaciones (OBS), con parametros de normalizacion en BF16, lo que reduce el tamano de ~30 GB en BF16 a 8,54 GB (4bit) manteniendo la divergencia KL acotada.

La model card reporta metricas de fidelidad estrictas frente a la referencia BF16: KL media de 0,056638 y coincidencia top-1 del 90,77% sobre WikiText-2, y KL 0,019256 y top-1 93,36% sobre prosa retenida. Existe tambien una version MLX 8-bit del mismo autor (15,69 GB) con KL 0,00163 (97,74% top-1) en WikiText-2, que sirve como referencia de mayor fidelidad.

## Capacidades

- Generacion de texto y conversacion instructiva (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y seguimiento de instrucciones, heredados del ajuste instructivo del modelo base Qwen2.5-14B-Instruct-1M.
- Generacion de codigo y matematicas (capacidades tipicas de la familia Qwen2.5-Instruct; no hay benchmarks en la informacion proporcionada).
- Ventana de contexto nominal de 1M tokens en el modelo base, util para documentos y conversaciones muy largas, siempre que la memoria unificada lo permita.
- Soporte multilingue: la model card no lista idiomas y la ficha de Hugging Face marca "no disponibles"; no se puede confirmar desde la informacion proporcionada la lista exacta de idiomas.
- Ejecucion local en Apple Silicon via MLX (`mlx_lm.generate`), sin necesidad de GPU discreta NVIDIA.
- Tool calling / function calling y capacidades de agente: no confirmadas en la informacion proporcionada (no aparecen en la model card).
- Modo de razonamiento explicito o "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en MacBook: el modelo puede gestionar conversaciones multi-turno en local con `mlx_lm` sin depender de la nube; con 24 GB o mas de memoria unificada se puede usar el contexto extendido, y con 16 GB se trabaja con ventanas de ~8K.
- Analisis de documentos largos en portatil: gracias a la ventana nominal de 1M del base, se pueden procesar contratos, informes o libros completos en un Mac Studio con 64-256 GB de memoria, aunque la card limita la ventana efectiva a 32K en el rango de 24-256 GB.
- Prototipado rapido de aplicaciones LLM en Apple Silicon: un equipo de desarrollo puede validar prompts, flujos de chat y evaluaciones en portatil con un modelo de 14B y 8,54 GB en lugar de levantar servidores GPU.
- Copiloto de codigo local: el modelo base Qwen2.5-Instruct tiene buen comportamiento en generacion de codigo, y la version 4-bit permite ejecutar autocompletado y explicaciones de codigo en local sin enviar codigo a servicios externos.
- Resumen y extraccion de informacion sobre corpus extensos: clasificacion de emails, resumen de actas o extraccion de entidades en documentacion larga, aprovechando el contexto extendido en equipos con memoria suficiente.
- Entorno de investigacion reproducible: investigar efectos de la cuantizacion (comparando 4-bit OBS frente a 8-bit) con los datos de fidelidad KL/top-1 publicados y ejecutando ambos checkpoints en la misma maquina.
- Evaluacion offline y privacidad: despliegues en entornos sin conexion o con datos sensibles, al no requerir llamadas externas ni GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de fidelidad de la cuantizacion frente al checkpoint BF16:

| Metrica | Xylolabs MLX 4-bit OBS (8,54 GB) | Xylolabs MLX 8-bit (15,69 GB) |
|---|---|---|
| KL media en WikiText-2 | 0,056638 | 0,00163336 |
| Coincidencia top-1 en WikiText-2 | 90,77% | 97,735% |
| KL media en prosa retenida | 0,019256 | 0,00092099 |
| Coincidencia top-1 en prosa retenida | 93,36% | 98,205% |

## Requisitos de hardware

- Inferencia via MLX en Apple Silicon; no es un formato GGUF ni safetensors para NVIDIA/CUDA.
- VRAM/memoria unificada: ~8,54 GB solo de pesos; el consumo total depende del contexto activo (la model card asocia 8K de contexto a 16 GB de memoria unificada y 32K a 24 GB o mas).
- Equipos soportados segun la model card:
  - MacBook Air / Mac mini con 16 GB: contexto 8K.
  - MacBook Pro / Mac mini con 24 GB: contexto 32K.
  - MacBook Pro con 36 GB: contexto 32K.
  - MacBook Pro / Mac mini con 48 GB: contexto 32K.
  - MacBook Pro / Mac Studio con 64 GB: contexto 32K.
  - Mac Studio con 128 GB: contexto 32K.
  - Mac Studio Ultra con 256 GB: contexto 32K.
- GPU Nvidia (A100, H100, RTX 4090) o AMD: no aplican a este formato; no disponible en la informacion proporcionada un vinculo a checkpoints GGUF equivalentes.
- Opciones de despliegue: `mlx_lm.generate --model Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit`; el modelo es compatible con la libreria ml-explore/mlx-lm. vLLM, llama.cpp, Ollama o TGI no estan documentados para este repo en la informacion disponible.
- Latencia y throughput: no disponibles (no se publican cifras de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / libreria | Licencia | Fidelidad / disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit | 14B | 1M nominal; 8K-32K efectivo por memoria | MLX safetensors, 8,54 GB | Apache 2.0 | KL 0,0566 (WikiText-2), top-1 90,77% |
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit | 14B | 1M nominal; 32K efectivo por memoria | MLX safetensors, 15,69 GB | Apache 2.0 | KL 0,00163, top-1 97,74% |
| Qwen/Qwen2.5-14B-Instruct-1M (BF16) | 14B | 1M | safetensors HF | Apache 2.0 | referencia sin cuantizacion |

No se dispone de datos en la informacion proporcionada para comparar contra otros modelos cuantizados de terceros (por ejemplo, variantes GGUF de la comunidad) ni contra modelos de otros proveedores con tamano equivalente.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una perdida medible de fidelidad: ~9,2% de desacuerdo top-1 en WikiText-2 frente al BF16. Para tareas sensibles a precision (matematicas finas, codigo complejo) puede ser preferible la version 8-bit.
- La ventana efectiva queda muy por debajo del 1M nominal del base en hardware de consumo: 8K con 16 GB y 32K con 24 GB o mas, segun la propia model card.
- Riesgo de alucinacion inherente a los modelos de la familia Qwen2.5-Instruct, no cuantificado en la model card.
- Sesgos conocidos del modelo base (idioma, genero, dominio) no documentados en la informacion disponible; se recomienda evaluar antes de produccion.
- Lista de idiomas no disponible; la model card no la explicita, por lo que no se puede garantizar el rendimiento multilingue en produccion sin evaluacion previa.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia; no hay restricciones adicionales documentadas para la cuantizacion.
- Dependencia exclusiva del ecosistema Apple Silicon (mlx-lm): no es directamente desplegable en servidores con GPU NVIDIA sin convertir o buscar un checkpoint equivalente en otro formato.
- Repo con 0 likes y 286 descargas: comunidad reducida, lo que implica menos validacion por terceros y menor soporte que el repositorio oficial de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit
- Guia de ejecucion Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-1m-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks del autor: ./BENCHMARKS.md (relativo al repositorio del modelo en Hugging Face)
