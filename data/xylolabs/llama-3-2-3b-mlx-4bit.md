# Xylolabs/Llama-3.2-3B-MLX-4bit

## Resumen

Llama-3.2-3B-MLX-4bit es una cuantizacion de 4 bits del modelo meta-llama/Llama-3.2-3B, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base es un transformer decoder-only de 3.212.749.824 parametros desarrollado por Meta, disenado originalmente para generacion de texto, razonamiento ligero y tareas de instrucciones en un rango de tamano que cabe en hardware de consumo. Esta version concreta reduce el peso del repositorio a 1,9 GB, lo que permite ejecutarlo en equipos con 16 GB de memoria unificada.

La relevancia de esta ficha radica en que no se trata de una cuantizacion convencional: Xylolabs aplica calibracion Hessian OBS con precision mixta (4/6/8 bits, affine con grupo de 64 y normas/escalas/biases en BF16) y publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16. Es, por tanto, una de las pocas cuantizaciones de Llama 3.2 3B con evaluacion cuantitativa explicita de degradacion. El contexto declarado es de 32K tokens en todos los perfiles de hardware listados.

El modelo esta pensado para desarrolladores que quieren inferencia local en Mac sin depender de GPU dedicada ni de servicios en la nube. Su licencia es la Llama 3.2 Community License, con la Acceptable Use Policy incluida en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens (segun model card) |
| Tipos de cuantizacion | 4-bit mixta 4/6/8-bit, affine con grupo de 64; normas, escalas y biases en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 3B, un transformer decoder-only denso de Meta con atencion causal estandar y 3.212.749.824 parametros. No es un modelo MoE ni hibrido; toda la capacidad se activa en cada token. La model card de esta cuantizacion no aporta detalles sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card de meta-llama/Llama-3.2-3B, no incluida aqui.

La innovacion tecnica de esta publicacion esta en el proceso de cuantizacion: se aplica calibracion Hessian OBS (Optimal Brain Surgeon) para decidir los pesos a cuantizar, con una asignacion mixta de 4, 6 y 8 bits segun la sensibilidad de cada capa, manteniendo normas, escalas y biases en BF16. El resultado se evalua con divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada. Segun la model card, la version 4-bit alcanza un KL de 0,035929 y un top-1 del 90,18% en WikiText-2, y un KL de 0,036630 con top-1 del 88,92% en el conjunto reservado. La variante de 8 bits del mismo autor baja el KL a 0,0010349 y sube el top-1 al 97,68% en WikiText-2.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas (la model card no detalla la lista de idiomas soportados).
- Razonamiento basico y respuesta a instrucciones, heredado del modelo base Llama 3.2 3B.
- Generacion de codigo y tareas de matematicas simples, limitadas por el tamano de 3B parametros.
- Ejecucion local en Apple Silicon mediante MLX, con contexto de hasta 32K tokens.
- Inferencia en memoria unificada, sin necesidad de GPU dedicada.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en esta model card; dichas capacidades dependerian del modelo base y de la plantilla de chat que se aplique, no de la cuantizacion.

## Casos de uso

- Asistente de texto local en Mac: el modelo cabe en 1,9 GB y puede ejecutarse con `mlx_lm.generate` en un MacBook Air de 16 GB, lo que permite prototipar asistentes sin conexion ni coste de API.
- Generacion de borradores y resumenes en el propio portatil: con 32K tokens de contexto se pueden procesar documentos de varias decenas de paginas en una sola pasada, util para resumir actas o articulos.
- Clasificacion y etiquetado de texto por lotes: al ser un modelo pequeno y cuantizado, se pueden procesar grandes volumenes de registros en local con latencia baja y sin enviar datos a terceros.
- Prototipado de pipelines RAG: sirve como generador de respuestas en un sistema de recuperacion para pruebas de integracion antes de escalar a un modelo mayor.
- Educacion e investigacion: permite estudiar el efecto de la cuantizacion 4-bit frente a 8-bit con las metricas KL y top-1 publicadas, sin necesidad de infraestructura de GPU.
- Generacion de codigo auxiliar en editores locales: para autocompletado y explicaciones de fragmentos, siempre que se acepte la perdida de precision frente al modelo BF16.
- Filtrado y preprocesado de datos: tareas de limpieza, normalizacion y generacion de metadatos en un pipeline de datos que corre integramente en el portatil del desarrollador.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles:

| Metrica | MLX 4-bit OBS | MLX 8-bit | Referencia |
|---|---:|---:|---|
| Tamano | 1,85 GB | 3,41 GB | no disponible |
| WikiText-2 KL | 0,035929 | 0,0010349 | BF16 |
| WikiText-2 top-1 | 90,18% | 97,68% | BF16 |
| Held-out KL | 0,036630 | 0,0010924 | BF16 |
| Held-out top-1 | 88,92% | 97,64% | BF16 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: 1,85 GB de pesos en 4-bit; con overhead de runtime MLX, el modelo cabe holgadamente en 16 GB.
- Equipos validados en la model card: MacBook Air, Mac mini, MacBook Pro y Mac Studio con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada, todos con contexto de 32K.
- No esta pensado para GPU NVIDIA ni CUDA: el formato es MLX y requiere Apple Silicon.
- Despliegue: `mlx_lm.generate` y la libreria `mlx-lm`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-MLX-4bit | 3,21B | 32K | MLX safetensors 4-bit | Llama 3.2 Community | Hugging Face, 101 descargas |
| Xylolabs/Llama-3.2-3B-MLX-8bit | 3,21B | 32K | MLX safetensors 8-bit | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-3B | 3,21B | 128K (modelo base) | safetensors BF16 | Llama 3.2 Community | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base porque la model card no incluye referencias a otros modelos. Frente al original BF16, esta version reduce el peso de 6,4 GB aproximados a 1,85 GB a costa de un top-1 del 90,18% en WikiText-2. Frente a la variante 8-bit del mismo autor, sacrifica precision (KL 0,0359 frente a 0,0010) a cambio de casi la mitad de tamano.

## Limitaciones y advertencias

- Perdida de fidelidad medible: el top-1 del 90,18% en WikiText-2 implica que aproximadamente 1 de cada 10 predicciones de token difiere de la referencia BF16; en tareas sensibles a la precision (codigo, matematicas) el impacto puede ser mayor.
- Solo Apple Silicon: el formato MLX no es portable a CUDA ni a CPU x86 sin conversion previa.
- Idiomas: la model card no declara la lista de idiomas soportados; se hereda la del modelo base, sin verificacion especifica en esta cuantizacion.
- Riesgo de alucinacion: inherente a un modelo de 3B parametros, agravado por la cuantizacion; no debe usarse en produccion sin validacion humana en dominios factuales.
- Sesgos: no se documentan evaluaciones de sesgo en la model card; se heredan los del modelo base Llama 3.2.
- Licencia: Llama 3.2 Community License con Acceptable Use Policy; el uso comercial esta permitido bajo los terminos de dicha licencia, que incluyen obligaciones de atribucion ("Built with Llama") y restricciones de uso recogidas en `USE_POLICY.md`.
- Contexto: los 32K tokens declarados son inferiores a los 128K del modelo base; conviene verificar el comportamiento en ventanas largas, ya que la cuantizacion puede degradar la atencion a larga distancia.
- Repositorio con muy poca traccion (101 descargas, 0 likes): no hay evidencia de uso en produccion ni comunidad que valide los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-4bit/blob/main/LICENSE.txt
- Acceptable Use Policy: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-4bit/blob/main/USE_POLICY.md
