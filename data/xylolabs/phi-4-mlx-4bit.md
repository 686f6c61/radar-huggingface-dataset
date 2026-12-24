# Xylolabs/phi-4-MLX-4bit

## Resumen

phi-4-MLX-4bit es una cuantizacion a 4 bits del modelo microsoft/phi-4, publicada por Xylolabs para su uso con el framework MLX de Apple en chips Apple Silicon. Se distribuye en formato safetensors compatible con la libreria mlx y la herramienta ml-explore/mlx-lm, con un tamano de repositorio de 8,6 GB. El modelo base phi-4 es un transformer denso de la familia phi-3 orientado a generacion de texto, conversacion y razonamiento.

La relevancia de esta distribucion radica en que permite ejecutar phi-4 en equipos de consumo de Apple con memoria unificada desde 16 GB, reduciendo el peso de los pesos de aproximadamente 15,6 GB (en su variante MLX de 8 bits) a unos 8,57 GB, a cambio de una perdida medible de fidelidad frente a la referencia BF16: divergencia KL media de 0,022090 en WikiText-2 y una tasa de acuerdo top-1 del 92,37 %. La model card documenta explicitamente esa relacion entre compresion y degradacion, lo que facilita decisiones de despliegue.

El modelo se publica bajo licencia MIT, lo que simplifica su uso en productos y pipelines, y esta acompanado por una variante MLX de 8 bits del mismo autor para escenarios donde la fidelidad numerica prioriza sobre el ahorro de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia phi-3, segun etiquetas del repo); detalles internos no disponibles |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8K en equipos de 16 GB de memoria unificada; 32K desde 24 GB (segun la model card) |
| Tipos de cuantizacion | 4 bits con cuantizacion mixta 4/6/8 bits, affine g=64, OBS; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base: solo indica que deriva de microsoft/phi-4 (tag phi3) y que es un modelo de generacion de texto conversacional. Tampoco se documentan los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset ni fases de RLHF o DPO), por lo que esos datos deben consultarse en la ficha de microsoft/phi-4.

La innovacion tecnica de esta distribucion esta en el proceso de cuantizacion: se aplica una cuantizacion mixta con precisiones de 4, 6 y 8 bits asignadas con criterio OBS (Optimal Brain Surgeon, correccion de errores por importancia de pesos), con grupos affine de 64 elementos y manteniendo las normas, escalas y sesgos en BF16. El resultado son 8,57 GB de pesos que, segun la medicion del autor frente a la referencia BF16, conservan una divergencia KL de 0,011095 y un acuerdo top-1 del 95,12 % en prosa reservada (held-out), y 0,022090 y 92,37 % respectivamente en WikiText-2. La variante de 8 bits del mismo autor alcanza una divergencia KL de 0,000678 en WikiText-2 y 97,91 % de acuerdo top-1 con 15,58 GB de pesos.

## Capacidades

- Generacion de texto conversacional multi-turno en pipeline text-generation.
- Razonamiento y resolucion de problemas por la herencia de phi-4 como modelo base (sin datos especificos publicados por el cuantizador).
- Ejecucion local en Apple Silicon mediante MLX y mlx-lm, con ventana de contexto de 8K a 32K segun la memoria disponible.
- Muestreo e inferencia con la CLI mlx_lm.generate y la API de ml-explore/mlx-lm.
- Cualquier capacidad adicional del modelo base (codigo, matematicas, tool calling, agentes) no esta documentada en la informacion disponible para esta cuantizacion.

## Casos de uso

- Asistente conversacional local en MacBook Air o Mac mini de 16 GB: el modelo cabe en 8,57 GB de pesos y permite conversaciones multi-turno con hasta 8K tokens de contexto sin depender de servicios en la nube.
- Procesamiento de documentos medios en MacBook Pro de 24 GB o mas: con 32K tokens de contexto se pueden resumir o extraer informacion de contratos, informes o articulos sin salir del equipo, lo que es util en entornos con requisitos de privacidad.
- Prototipado y evaluacion de aplicaciones de IA en desarrollo: la licencia MIT y la disponibilidad de una variante de 8 bits permiten integrar el modelo en pruebas unitarias y comparar fidelidad frente a memoria consumida.
- Generacion de texto offline en entornos sin conectividad o con restricciones de red, como trabajo de campo, auditorias o entornos aislados, usando la CLI de mlx-lm.
- Investigacion sobre cuantizacion: las cifras de KL y acuerdo top-1 frente a BF16 en WikiText-2 y prosa reservada sirven de referencia reproducida para comparar esquemas de cuantizacion mixta OBS con otras tecnicas.
- Automatizacion de tareas de redaccion y clasificacion de textos en lotes sobre macOS: el formato MLX aprovecha la memoria unificada del chip y evita la gestion manual de VRAM, lo que simplifica scripts de procesamiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente reporta metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (esta) | 8,57 GB | 0,022090 | 92,37 % | 0,011095 | 95,12 % |
| Xylolabs MLX 8-bit | 15,58 GB | 0,000678 | 97,91 % | 0,000487 | 98,37 % |

## Requisitos de hardware

- Memoria unificada para inferencia: los pesos ocupan 8,57 GB; con 16 GB el modelo entra con contexto de 8K, y desde 24 GB admite 32K.
- Equipos documentados por el autor: MacBook Air y Mac mini (16 GB), MacBook Pro y Mac mini (24, 36, 48 y 64 GB), Mac Studio (64 y 128 GB) y Mac Studio Ultra (256 GB).
- No se documenta soporte de GPU NVIDIA ni AMD: el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: MLX y ml-explore/mlx-lm (CLI mlx_lm.generate y API). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / precision | Tamano | Contexto | Licencia |
|---|---|---|---|---|---|
| Xylolabs/phi-4-MLX-4bit | no disponible | MLX, cuantizacion mixta 4/6/8 bits | 8,57 GB | 8K-32K | MIT |
| Xylolabs/phi-4-MLX-8bit | no disponible | MLX, 8 bits | 15,58 GB | 8K-32K | MIT (segun el repositorio hermano) |
| microsoft/phi-4 | no disponible en esta informacion | BF16 (referencia) | no disponible | no disponible | MIT (segun la ficha del modelo base) |

No hay datos disponibles para comparar el rendimiento de estas variantes con alternativas de otros formatos de cuantizacion, como GGUF o AWQ, ya que la model card solo compara contra la variante MLX de 8 bits del mismo autor y contra la referencia BF16 en metricas de KL y acuerdo top-1.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una degradacion medible frente a BF16: divergencia KL de 0,022090 en WikiText-2 y acuerdo top-1 del 92,37 %, por lo que se espera un aumento de errores en tareas sensibles a la precision numerica.
- El formato MLX solo es ejecutable en Apple Silicon; no sirve directamente en GPU NVIDIA, CPU Linux o GPUs de escritorio.
- La ventana de contexto efectiva depende de la memoria del equipo: queda limitada a 8K en configuraciones de 16 GB de memoria unificada.
- El recuento de parametros no esta verificado y no debe inferirse el tamano real del modelo a partir del metadata del repositorio.
- No se documentan sesgos, idiomas soportados ni restricciones de uso especificas; la licencia MIT no impone restricciones comerciales, pero conviene revisar las condiciones del modelo base microsoft/phi-4.
- El repositorio tiene 262 descargas y 0 likes, y una unica version publicada por un autor tercero; no existe validacion independiente de las metricas reportadas ni un conjunto de pruebas de calidad de tarea publico.
- Riesgo de alucinacion no evaluado en esta distribucion; al provenir de phi-4, hereda las limitaciones del modelo base, no documentadas aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/phi-4-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/phi-4
- Variante 8 bits del mismo autor: https://huggingface.co/Xylolabs/phi-4-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/phi-4-mlx-4bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
