# Xylolabs/gemma-4-E4B-MLX-4bit

## Resumen

Xylolabs/gemma-4-E4B-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo google/gemma-4-E4B, un modelo de la familia Gemma 4 desarrollada por Google DeepMind. La cuantizacion la ha realizado Xylolabs para su uso con la libreria mlx-lm, orientada a la inferencia local en hardware de Apple Silicon.

El modelo base E4B forma parte de la gama compacta de Gemma 4 (junto a E2B), pensada para ejecucion en dispositivos locales como portatiles y moviles. Segun la model card del autor original, los modelos pequenos de la familia manejan una ventana de contexto de 128.000 tokens, soporte multilingue en mas de 140 idiomas y capacidades multimodales (texto, imagen, audio y video). Esta version concreta publica unicamente los pesos de texto en MLX, por lo que las capacidades multimodales del modelo base no estan disponibles en este repositorio.

Es relevante ahora porque permite ejecutar un modelo de la familia Gemma 4 con 4,5B de parametros efectivos en un portatil con Apple Silicon, manteniendo un 93,0% de acuerdo top-1 con los pesos BF16 originales segun las metricas publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (sliding window local intercalada con atencion global); familia Gemma 4 con variantes densas y MoE (esta es la variante densa) |
| Parametros totales | 4,5B efectivos (8B con embeddings) |
| Parametros activos | no disponible (variante densa) |
| Longitud de contexto | 128.000 tokens segun la documentacion de la familia Gemma 4 (modelos pequenos) |
| Tipos de cuantizacion | 4-bit (MLX); publicado tambien por el mismo autor en 8-bit |
| Idiomas soportados | no disponibles (el modelo base declara mas de 140 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (5,282 GB) |

## Arquitectura y entrenamiento

La arquitectura del modelo base Gemma 4 emplea un mecanismo de atencion hibrido que intercala atencion local con ventana deslizante y atencion global, asegurando que la ultima capa sea siempre global. Las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para optimizar la memoria en contextos largos. Los modelos pequenos de la familia (E2B y E4B) estan disenados para ejecucion en dispositivo y son variantes densas, no MoE.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO del modelo base, ya que la model card incluida se corta antes de esa seccion. Tampoco se detalla el proceso de cuantizacion. El modelo original declara soporte multimodal (texto, imagen, audio y video), pero esta version MLX solo contiene pesos de texto.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas segun el modelo base.
- Pensamiento configurable (modo de razonamiento) en la familia Gemma 4, con etiquetas think.
- Soporte nativo de function calling y flujos agenticos segun la documentacion del modelo base.
- Soporte nativo del rol de sistema en conversaciones.
- Multilingue: mas de 140 idiomas declarados para el modelo base (no verificados en esta cuantizacion).
- Multimodalidad del modelo base (texto, imagen, audio, video) no disponible en esta version: solo texto.
- Capacidades de agente y razonamiento multi-paso descritas en la familia Gemma 4.

## Casos de uso

- Inferencia local en Mac: ejecutar el modelo con mlx-lm en portatiles con Apple Silicon, aprovechando el formato MLX y los 5,282 GB de pesos cuantizados para trabajo de desarrollo offline.
- Asistente de codigo integrado en el editor: el modelo base soporta function calling y agentes; instalado como backend local via mlx-lm, sirve para autocompletado y generacion de codigo sin salir del entorno.
- Generacion de codigo en pipelines: con soporte de function calling del modelo base, puede integrarse en scripts y automatizaciones que llamen a herramientas.
- Prototipado de agentes: con la ventana de 128.000 tokens del modelo base y soporte multilingue, es adecuado para pruebas de agentes conversacionales en fases tempranas.
- Resumen y analisis de documentos largos: la ventana de 128K tokens permite procesar documentos extensos en un equipo local.
- Traduccion multilingue en local: los mas de 140 idiomas declarados del modelo base lo hacen adecuado para traduccion en entornos sin conexion.
- Docencia e investigacion: experimentos de cuantizacion y comparacion de calidad frente a BF16 y 8-bit usando las metricas publicadas por el autor.

## Benchmarks y rendimiento

Metricas publicadas por el autor de la cuantizacion, comparando con los pesos MLX BF16 del modelo base:

| Version | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5,282 GB | 0,026612 | 93,049% | 0,022053 | 93,833% |
| Xylolabs MLX 8-bit | 7,930153 GB | 0,007654 | 96,127% | 0,007133 | 96,196% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta cuantizacion concreta.

## Requisitos de hardware

- Tamanio de pesos: 5,282 GB en formato MLX 4-bit. La VRAM necesaria para inferencia es superior por el cache KV; para un contexto de 128.000 tokens el consumo puede crecer considerablemente, aunque el borrador de la model card se corta antes de detallar ajustes de memoria.
- Entorno objetivo: Apple Silicon (formato MLX) con mlx-lm 0.32.2.
- No se especifican GPU recomendadas ni compatible con CUDA/NVIDIA en la informacion disponible.
- Opciones de despliegue: mlx-lm (unica via documentada en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-MLX-4bit | 4,5B efectivos | 128.000 tokens | Apache 2.0 | MLX safetensors |
| google/gemma-4-E4B | 4,5B efectivos | 128.000 tokens | Apache 2.0 | safetensors (BF16) |
| Xylolabs/gemma-4-E4B-MLX-8bit | 4,5B efectivos | 128.000 tokens | Apache 2.0 | MLX safetensors |

La comparativa con modelos de otras familias no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de calidad medible: KL de 0,026612 frente a BF16 en WikiText-2 y 93,049% de acuerdo top-1, por debajo del 96,127% del 8-bit.
- Esta version elimina las capacidades multimodales del modelo base; solo procesa texto.
- Los idiomas no estan verificados en esta cuantizacion; la cifra de mas de 140 idiomas proviene del modelo base.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas en esta cuantizacion.
- Licencia Apache 2.0 (copiada en `LICENSE` segun la model card), sin restricciones comerciales adicionales indicadas en la informacion disponible.
- La model card del autor se corta antes de la seccion de datos de entrenamiento y benchmark estandar; cualquier eleccion en produccion deberia validarse con una evaluacion propia.
- Sesgos conocidos no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Version 8-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e4b-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Technical Report: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
