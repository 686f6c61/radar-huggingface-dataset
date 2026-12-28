# Xylolabs/gemma-4-E2B-MLX-8bit

## Resumen

`Xylolabs/gemma-4-E2B-MLX-8bit` es una cuantizacion a 8 bits en formato MLX del modelo `google/gemma-4-E2B`, realizada por Xylolabs para su uso con `mlx-lm` en hardware Apple Silicon. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, una familia multimodal (texto, imagen, video y audio en los tamanos E2B, E4B y 12B) disponible en variantes densas y Mixture-of-Experts, con ventanas de contexto de 128K tokens en los modelos pequenos y 256K en los medianos.

Esta publicacion concreta es text-only y esta pensada para inferencia local en Mac: los pesos en 8 bits ocupan 4,918 GB y alcanzan un 97,6 % de acuerdo Top-1 con la version MLX BF16 del modelo base sobre WikiText-2, con una divergencia KL media de 0,0025. Es relevante porque permite ejecutar un modelo de la generacion Gemma 4 en portatiles y equipos de sobremesa con Apple Silicon sin renunciar practicamente a la fidelidad numerica del modelo original.

El repo tiene 348 descargas y 0 likes en el momento de la consulta, con licencia Apache 2.0 y pesos en safetensors dentro del formato MLX. La model card no documenta idiomas soportados de forma explicita para esta cuantizacion, aunque el modelo base declara soporte en mas de 140 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (sliding window local intercalada con atencion global completa; la ultima capa siempre es global) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (modelo base E2B, segun la model card de Gemma 4) |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible en esta ficha; el modelo base declara mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx-lm (version recomendada 0.32.2) |
| Tamano del repo | 5,0 GB (archivo de pesos de 4,918 GB) |
| Modelo base | google/gemma-4-E2B |
| Modalidad | text-only en esta cuantizacion (el base es multimodal) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B emplea un mecanismo de atencion hibrido que intercala atencion local de ventana deslizante con atencion global completa, garantizando que la capa final sea siempre global. Este diseno busca combinar el bajo coste de memoria y la velocidad de procesamiento de un modelo ligero con la capacidad de manejar tareas de contexto largo. La familia Gemma 4 incluye variantes densas y MoE, y los modelos pequenos (E2B y E4B) estan optimizados para ejecucion en dispositivos locales como portatiles y moviles.

La model card del modelo base indica que Gemma 4 se distribuye en variantes pre-entrenadas y ajustadas por instrucciones, con modos de razonamiento configurables (etiquetas think), soporte nativo del rol `system` y capacidades mejoradas de codigo y agentes con function calling nativo. No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO.

La cuantizacion de Xylolabs es una conversion a MLX con cuantizacion a 8 bits. El autor reporta que los archivos de 3 y 4 bits quedan por debajo de 4,5 bits por peso. No se detalla en la informacion disponible el metodo exacto de cuantizacion empleado (por ejemplo, si es grupo simetrico, GPTQ o similar), aunque el repositorio de la organizacion se denomina `tensix-bfp-gptq`.

## Capacidades

- Generacion de texto en modo text-only (esta cuantizacion no incluye las torres de vision ni audio del modelo base).
- Razonamiento con modos de pensamiento configurables (etiquetas think), heredados del modelo base.
- Generacion de codigo y tareas de programacion, con mejoras reportadas por Google en benchmarks de codigo para la familia Gemma 4.
- Function calling y tool calling nativo en el modelo base, orientado a flujos agenticos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingues del modelo base (mas de 140 idiomas), aunque no verificadas especificamente para esta cuantizacion.
- Contexto largo de hasta 128K tokens en el modelo E2B.
- Inferencia local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente local en macOS: ejecutar el modelo con `mlx_lm.generate` o mediante la API de `mlx-lm` para tareas de generacion de texto en un Mac con Apple Silicon, aprovechando que los pesos de 8 bits ocupan menos de 5 GB y caben en memoria unificada de equipos consumer.
- Generacion de codigo en editor local: integrar el modelo como backend de autocompletado o chat de codigo en un IDE sobre macOS, con contexto de hasta 128K tokens para incluir archivos completos del proyecto.
- Agentes de un solo paso con function calling: usar el soporte nativo de tool calling del modelo base para construir agentes que invoquen herramientas locales (ficheros, shell, APIs) en un entorno de desarrollo personal.
- Procesamiento de documentos largos: resumir o extraer informacion de contratos, informes o articulos de hasta 128K tokens en local, sin enviar datos a servicios en la nube.
- Prototipado de pipelines de IA en portatiles: validar prompts, cadenas de razonamiento y flujos agenticos en local antes de desplegar en infraestructura mayor, gracias al 97,6 % de acuerdo Top-1 con BF16.
- Chat multilingue sin conexion: atender conversaciones en varios idiomas en entornos sin conectividad, apoyandose en el soporte multilingue declarado del modelo base.
- Evaluacion comparativa de cuantizaciones: usar las variantes de 3, 4, 6 y 8 bits del mismo autor para medir el compromiso entre tamano y fidelidad (KL y Top-1) en tareas propias antes de elegir una configuracion de produccion.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a MLX BF16 sobre WikiText-2 (divergencia KL media y acuerdo Top-1 medio):

| Archivo | Tamano (GB) | KL media | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs 3-bit | 2,542 | 0,1766 | 81,0 % |
| Xylolabs 4-bit | 3,160 | 0,0272 | 92,6 % |
| Xylolabs 6-bit | 3,886 | 0,0046 | 96,5 % |
| Xylolabs 8-bit | 4,918 | 0,0025 | 97,6 % |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion concreta ni para el modelo base E2B.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos de 8 bits ocupan 4,918 GB; con overhead de KV cache y runtime, se recomienda al menos 8 GB de memoria unificada en Apple Silicon para contextos moderados, y mas para contextos cercanos a 128K tokens.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es compatible con CUDA de forma nativa, ya que el formato es MLX.
- Cabe en GPU consumer: si, en equipos Mac con memoria unificada de 8 GB o superior; el modelo base es de tamano E2B, orientado explicitamente a ejecucion en portatiles y dispositivos moviles.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 recomendada por el autor), con `mlx_lm.generate` para pruebas rapidas y la API de Python de `mlx-lm` para integracion. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-MLX-8bit | no disponible (base E2B) | 128K | MLX safetensors 8-bit | Apache 2.0 | 97,6 % Top-1 vs BF16; 4,918 GB |
| Xylolabs/gemma-4-E2B-MLX-6bit | no disponible (base E2B) | 128K | MLX safetensors 6-bit | Apache 2.0 | 96,5 % Top-1; 3,886 GB |
| Xylolabs/gemma-4-E2B-MLX-4bit | no disponible (base E2B) | 128K | MLX safetensors 4-bit | Apache 2.0 | 92,6 % Top-1; 3,160 GB; por debajo de 4,5 bits por peso |
| google/gemma-4-E2B | no disponible | 128K | safetensors (BF16) | Apache 2.0 | Modelo base multimodal; referencia de fidelidad |

No se dispone en la informacion proporcionada de comparativas con modelos de otros fabricantes de tamano equivalente.

## Limitaciones y advertencias

- Esta cuantizacion es text-only: no incluye las capacidades de vision, video ni audio del modelo base Gemma 4 E2B.
- La cuantizacion a 8 bits introduce una divergencia respecto a BF16 (KL media de 0,0025 y 97,6 % de Top-1 en WikiText-2); en tareas sensibles puede haber degradacion adicional no medida en la model card.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente usable en GPUs NVIDIA o en servidores x86 con CUDA.
- No se documentan sesgos conocidos especificos en la informacion disponible; al ser un modelo de lenguaje, existe riesgo de alucinacion y de sesgos heredados de los datos de entrenamiento del modelo base.
- La model card no detalla los idiomas efectivamente soportados tras la cuantizacion; el soporte multilingue se hereda del modelo base pero no se verifica aqui.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero NOTICE del repositorio, que documenta la conversion y cuantizacion MLX, y la licencia del modelo base.
- El recuento de parametros no esta verificado en la informacion de Hugging Face; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- El modelo tiene un numero bajo de descargas (348) y 0 likes, por lo que la validacion comunitaria de esta cuantizacion concreta es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Variantes del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit , https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit , https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-6bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e2b-mlx-8bit/
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
