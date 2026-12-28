# Xylolabs/KORMo-Web-11B-MLX-4bit

## Resumen

KORMo-Web-11B-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo KORMo-VL/KORMo-Web-11B, un decoder de estilo Llama de 10,76 mil millones de parametros orientado a generacion de texto y conversacion en coreano e ingles. Lo publica Xylolabs, que actua como cuantizador del modelo base original de KORMo-VL, y esta pensado para ejecutarse con `mlx-lm` en hardware de Apple Silicon.

El modelo resuelve el problema de desplegar un LLM de ~11B de parametros en equipos con memoria unificada limitada: al reducir los pesos a 4 bits, el repositorio ocupa 6,6 GB frente a los 11,43 GB de la variante MLX 8-bit, lo que permite inferencia local en Macs de gama alta sin GPU dedicada. La cuantizacion conserva una fidelidad alta frente a BF16 (KL de 0,048 en WikiText-2 y 90,3 % de acuerdo top-1 segun la model card del autor).

Su relevancia actual radica en que amplia el ecosistema de modelos coreanos cuantizados para el stack MLX de Apple, un nicho con pocas alternativas de ~11B con licencia Apache 2.0. Es un modelo solo texto: aunque el modelo base pertenece a la familia KORMo-VL, esta variante no incluye pesos de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de estilo Llama (modelo base KORMo-VL/KORMo-Web-11B) |
| Parametros totales | 10,76 mil millones (10.76B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX quantized); existe variante 8-bit publicada por el mismo autor |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx, cuantizacion 4-bit) |

## Arquitectura y entrenamiento

El modelo es un decoder autoregresivo de estilo Llama con 10,76B de parametros, cuantizado a 4 bits para MLX. Esta ficha corresponde a la version cuantizada: Xylolabs no ha entrenado nuevos pesos, sino que ha transformado los pesos del modelo base KORMo-VL/KORMo-Web-11B a un formato compatible con `mlx-lm` 0.32.2. La model card no detalla datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion principal de esta publicacion es la cuantizacion misma: los pesos estan comprimidos a 4-bit con el esquema de MLX y el autor reporta comparativas de divergencia KL frente a BF16 para evaluar la perdida de calidad. La model card indica que los pesos 4-bit se reemplazaron el 2 de diciembre de 2026, por lo que las metricas publicadas corresponden a esa revision.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Modelo solo texto: esta variante MLX 4-bit no incluye capacidades de vision, pese a que el modelo base pertenece a la familia KORMo-VL.
- Uso mediante `mlx_lm.generate` y `mlx_lm.chat` en el ecosistema MLX.
- Capacidades de razonamiento y codigo: no documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y multi-step reasoning: no documentado.
- Capacidades multilingues: limitadas a coreano e ingles segun las etiquetas del repositorio.
- Capacidades especiales (thinking mode, audio, vision): no documentadas.

## Casos de uso

- Inferencia local en Mac: ejecucion interactiva con `mlx_lm.chat` para asistencia de conversacion en coreano e ingles en equipos Apple Silicon con memoria unificada de 16-32 GB, donde un modelo de 11B en BF16 no cabria en 4 bits sin cuantizar.
- Aplicaciones de escritorio y prototipado offline: integracion en herramientas locales de procesamiento de texto que primeran la confidencialidad de los datos sobre el rendimiento en la nube y no requieren GPU CUDA.
- Generacion de texto y resumenes en coreano: uso para tareas de redaccion, reescritura y clasificacion de texto en un modelo afinado para este idioma.
- Investigacion sobre cuantizacion: comparativa de la fidelidad 4-bit frente a 8-bit y BF16 usando las metricas KL y acuerdo top-1 publicadas por el autor, reproduciendo las curvas en un Mac.
- Despliegue de chatbot en entornos sin GPU: alternativa para servicios internos que necesitan un LLM de ~11B con licencia permisiva en servidores con Apple Silicon.
- Evaluacion de pipelines `mlx-lm`: validacion de compatibilidad de modelos cuantizados con cerrilera de inferencia en aplicaciones de agentes de codigo que ejecutan la receta de arranque rapido del autor.

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 publicadas en la model card del autor (no son benchmarks de tareas como MMLU o HumanEval):

| Version | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Texto largo KL | Texto largo top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 6,56 GB | 0,048169 | 90,309 % | 0,101587 | 90,059 % | 0,037632 | 91,113 % |
| Xylolabs MLX 8-bit | 11,429 GB | 0,000651 | 98,740 % | 0,001227 | 98,804 % | 0,000587 | 98,900 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada para inferencia: el repo ocupa 6,6 GB en pesos 4-bit; conviene reservar entre 8 y 10 GB de memoria unificada para pesos, KV cache y overhead de inferencia (estimacion orientativa, no publicada por el autor).
- Hardware objetivo: Apple Silicon (M-series), ya que los pesos son de formato MLX y la laptop requiere la libreria `mlx-lm`. Tambien puede ejecutarse en Macs con memoria unificada de 16 GB o superior.
- GPU CUDA (A100, H100, RTX 4090): los pesos MLX no son directamente compatibles con el ecosistema CUDA; no disponible para esas GPUs sin reconversion.
- Opciones de despliegue: `mlx-lm` 0.32.2 mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/KORMo-Web-11B-MLX-4bit | 10,76B | no disponible | MLX 4-bit | Apache 2.0 | 6,56 GB; fidelidad top-1 ~90 % frente a BF16 |
| Xylolabs/KORMo-Web-11B-MLX-8bit | 10,76B | no disponible | MLX 8-bit | Apache 2.0 (heredada del base) | 11,43 GB; fidelidad top-1 ~98,7-98,9 % |
| KORMo-VL/KORMo-Web-11B (base) | 10,76B | no disponible | BF16 (formato original) | Apache 2.0 | Modelo base sin cuantizar; referencia de calidad |

No se dispone en la informacion proporcionada de modelos comparables de ~11B para coreano en formato MLX mas alla de las variantes del mismo autor.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: el acuerdo top-1 frente a BF16 cae hasta aproximadamente el 90 % (y la KL sube a 0,048-0,102 segun el conjunto), por lo que para tareas sensibles a errores finos conviene evaluar la variante 8-bit (11,43 GB).
- Solo texto: esta variante no incluye capacidades de vision pese a que el modelo base es de la familia KORMo-VL.
- Idiomas limitados a coreano e ingles segun las etiquetas; no se documenta soporte para castellano.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a todo LLM autoregresivo.
- Licencia: Apache 2.0, permisiva para uso comercial; el autor indica que la `LICENSE` contiene el texto estandar de Apache 2.0 declarado en la model card original.
- Restricciones de plataforma: los pesos estan ligados al formato MLX y a la libreria `mlx-lm`, lo que limita su portabilidad a entornos CUDA o a servidores Linux sin reconversion de pesos.
- Contexto: la longitud de contexto no esta publicada en la informacion disponible.
- Model card sin datos de sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Repo con actualizaciones recientes (ultima actualizacion 26 de diciembre de 2026): verificar la version de pesos y la compatibilidad con `mlx-lm` 0.32.2 antes de fijar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/kormo-web-11b-mlx-4bit/
- mlx-lm (GitHub): https://github.com/ml-explore/mlx-lm
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
