# stdlogits/rs-lenses-pythia

## Resumen

rs-lenses-pythia es un repositorio de lentes lineales (R-lens y S-lens) para la familia completa de modelos Pythia de EleutherAI, desde pythia-14m hasta pythia-6.9b. No es un modelo generativo en si, sino un conjunto de matrices de interpretabilidad que permiten leer vectores intermedios del flujo residual de cada modelo Pythia y traducirlos a una distribucion de probabilidad sobre tokens. Lo publica stdlogits con licencia MIT.

La R-lens lee que hace decir al modelo un vector del flujo residual en la capa L una vez que las capas posteriores han actuado sobre el, utilizando la norma final y la matriz de unembedding. La S-lens, complementaria, responde a la pregunta inversa: que entradas colocan un vector en la capa L, usando la matriz de embeddings. Todas las lentes se ajustan con un unico estimador sobre los mismos 1.000 documentos web.

Es relevante porque permite auditar mecanisticamente cada neurona MLP y cada cabeza de atencion de la suite Pythia de forma consistente entre tamanos, lo que facilita estudios de evolucion de representaciones internas, analisis de circuitos y deteccion de comportamiento por capas sin reentrenar modelos. El repositorio ocupa 15,2 GB y almacena los pesos de las lentes en fp32 organizados por capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices lineales por capa sobre modelos base GPT-NeoX (Pythia) |
| Parametros totales | No aplica (artefactos de interpretabilidad); modelos base de 14M a 6,9B |
| Parametros activos | No disponible |
| Longitud de contexto | Heredada del modelo base Pythia (no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible; lentes almacenadas en fp32, ajustadas en fp16 |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Ficheros `.pt` (PyTorch) con diccionarios de matrices `[d, d]` por capa |

## Arquitectura y entrenamiento

El repositorio contiene, para cada tamano de Pythia, cuatro tipos de ficheros: `r-lens/lens.pt` y `r-lens/mid.pt` (la transformacion R, `J[L]`, que proyecta la salida de la capa L o la entrada del MLP hacia la salida de la penultima capa), `s-lens/mid.pt` y `s-lens/out.pt` (la transformacion S, `K[L]`, que va de embeddings a la entrada del MLP o a la salida de la capa), y `scale.pt` con la escala por coordenada de la entrada de cada normalizacion. Cada matriz tiene dimension `[d, d]`, donde `d` es el ancho del modelo (de 128 en pythia-14m a 4.096 en pythia-6.9b).

Las reglas de lectura adaptan el esquema de `camilablank/workspace-lenses`. Para capas con LayerNorm se mantiene el rsqrt como en RMSNorm conservando el centrado (restar la media a la fila de lectura o escritura antes de leer, y centrar `J_L h` antes de la norma final). El MLP de Pythia es ungated, `W_out GELU(W_in x + b_in) + b_out`, de modo que cada neurona se lee mediante su fila de entrada. Las lentes se ajustaron en fp16, la misma precision de entrenamiento de la familia Pythia, y cada fichero registra en `provenance` el corpus, las reglas y la diferencia split-half por capa. El repositorio tambien publica el dataset derivado `stdlogits/neuron-lens-pythia` con las lecturas de cada neurona MLP y cabeza de atencion.

## Capacidades

- Lectura de vectores intermedios del flujo residual de cualquier capa de Pythia como distribucion de tokens (R-lens via `r-lens/`).
- Lectura inversa de que entradas producen un estado interno dado (S-lens via `s-lens/`).
- Analisis por capa de neuronas MLP y cabezas de atencion mediante el dataset `stdlogits/neuron-lens-pythia`.
- Escala por coordenada de las entradas de normalizacion (`scale.pt`) para normalizar lecturas.
- Compatible con el layout de `camilablank/workspace-lenses` (`J`, `n_prompts`, `source_layers`, `d_model`, `provenance`).
- Cobertura completa de la suite Pythia: 14m, 70m, 160m, 410m, 1b, 1.4b, 2.8b y 6.9b.
- No es un modelo generativo: no soporta tool calling, agentes, vision ni audio.

## Casos de uso

- Auditoria de representaciones internas: cargar `r-lens/lens.pt` de una capa concreta y proyectar el residuo hacia la salida del modelo para observar que tokens predice cada capa, util para detectar donde emerge una capacidad.
- Analisis de circuitos en neuronas MLP: usar `r-lens/mid.pt` y `s-lens/mid.pt` junto con las lecturas del dataset para identificar neuronas con comportamiento monotono y trazarlas hasta tokens de entrada concretos.
- Estudios de escalado entre tamanos: como toda la suite Pythia comparte orden de datos, comparar las lentes de 410m y 2.8b permite observar como cambian las representaciones al crecer el modelo sin confundir diferencias de datos.
- Interpretabilidad de atencion: leer la escritura de cada cabeza via `r-lens/lens.pt` y `s-lens/out.pt` para mapear cabezas a tokens objetivo en tareas especificas.
- Diagnostico de alucinacion a nivel de capa: proyectar el estado residual en distintas capas durante generacion para ver si un token erroneo aparece temprano o tarde respecto al logit final.
- Docencia y formacion en mecanistica: el bajo coste de pythia-14m/70m y las lentes ya ajustadas permiten practicas de logit lens y Jacobian lens en portatiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta unicamente diferencias split-half por capa como medida de fiabilidad. Por ejemplo, la R-lens (desde salidas y desde entradas MLP) tiene diferencias de 0,01-0,22 y 0,01-0,25 en pythia-1.4b, y de 0,00-0,41 / 0,00-0,43 en pythia-6.9b; la S-lens llega a 0,00-0,53 en pythia-2.8b.

## Requisitos de hardware

- VRAM estimada: las lentes de pythia-6.9b ocupam ~2,1 GB por fichero (67 MB por capa); el modelo base Pythia 6.9b en fp16 requiere ~14 GB. En conjunto, el repositorio completo (15,2 GB) no cabe en consumer GPU pero si en A100/H100 o discos NVMe con carga selectiva.
- GPU recomendadas: para las lentes y modelos empequenos (14m a 410m), cualquier GPU con >=8 GB; pythia-1.4b en fp16 cabe en RTX 4090 (24 GB) con holgura; pythia-6.9b en fp16 requiere A100 40 GB, H100 o RTX 4090 con cuantizacion.
- Despliegue: las lentes se cargan con PyTorch (`torch.load`) y el modelo base Pythia mediante transformers, vLLM, llama.cpp u Ollama (los Pythia pequenos tienen GGUF). Las lentes en si no se sirven via servidores de inferencia.
- Latencia y throughput: no disponibles; dependen del modelo base Pythia elegido.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/rs-lenses-pythia | Lentes R y S sobre Pythia | 14m a 6,9b | `.pt` | MIT | publico |
| camilablank/workspace-lenses | Lentes Jacobianas (layout de referencia) | Pythia | `.pt` | No disponible | publico |
| stdlogits/rs-lenses-qwen3 | Lentes R y S | Qwen3 | `.pt` | No disponible | publico |
| stdlogits/rs-lenses-olmo-3 | Lentes R y S | OLMo 3 7B | `.pt` | No disponible | publico |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde prompts; usarlo solo con un Pythia compatible cargado.
- Las diferencias split-half crecen con el tamano (hasta ~0,5 en pythia-2.8b), por lo que lecturas en capas intermedias pueden ser ruidosas en modelos grandes.
- Requiere aplicar las reglas de LayerNorm y centrado descritas en la model card; omitirlas produce lecturas sesgadas.
- El estimador se ajusto en fp16 y sobre 1.000 documentos web; distribuciones fuera de ese dominio estan peor cubiertas.
- La licencia MIT cubre las lentes, pero los modelos Pythia base tienen sus propias condiciones (no especificadas aqui).
- La model card no documenta idiomas ni contexto de los modelos base; heredan las limitaciones de Pythia (entrenado principalmente en ingles y con contexto limitado a 2.048 tokens).
- El fichero completo ocupa 15,2 GB y descargar pythia-6.9b implica ~8 ficheros de ~2,1 GB; conviene descargar solo las capas de interes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stdlogits/rs-lenses-pythia
- Dataset de lecturas por neurona: https://huggingface.co/datasets/stdlogits/neuron-lens-pythia
- Codigo y metodo en GitHub: https://github.com/stdlogits/neuron-lens
- Articulo: https://arxiv.org/abs/2508.21258
- Lentes para otras familias:
  - https://huggingface.co/stdlogits/rs-lenses-qwen3
  - https://huggingface.co/stdlogits/rs-lenses-qwen3.5
  - https://huggingface.co/stdlogits/rs-lenses-gemma-4
  - https://huggingface.co/stdlogits/rs-lenses-olmo-3
  - https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid
  - https://huggingface.co/stdlogits/rs-lenses-olmicro
- Layout de referencia: https://huggingface.co/camilablank/workspace-lenses
- Modelos Pythia base: https://huggingface.co/EleutherAI/pythia-14m, https://huggingface.co/EleutherAI/pythia-70m, https://huggingface.co/EleutherAI/pythia-160m, https://huggingface.co/EleutherAI/pythia-410m, https://huggingface.co/EleutherAI/pythia-1b, https://huggingface.co/EleutherAI/pythia-1.4b, https://huggingface.co/EleutherAI/pythia-2.8b, https://huggingface.co/EleutherAI/pythia-6.9b
