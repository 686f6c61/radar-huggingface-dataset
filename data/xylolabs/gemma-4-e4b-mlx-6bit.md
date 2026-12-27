# Xylolabs/gemma-4-E4B-MLX-6bit

## Resumen

Xylolabs/gemma-4-E4B-MLX-6bit es una version cuantizada a 6 bits del modelo multimodal google/gemma-4-E4B de Google DeepMind, convertida y empaquetada por Xylolabs para su ejecucion con la libreria MLX de Apple (SoC Apple Silicon). El modelo base pertenece a la familia Gemma 4, que procesa texto, imagen, video y audio (audio nativo en los tamanos E2B, E4B y 12B) y genera texto, con soporte de mas de 140 idiomas y modos de razonamiento configurables. El peso total del repositorio es de 6,4 GB y la cuantizacion emplea precision mixta: 8 bits en embeddings, proyecciones de atencion y proyecciones per-layer, 6 bits en las proyecciones del fiMLP y BF16 en las normas.

Xylolabs aplica un esquema propio denominado OBS/GPTQ (basado en el repositorio tensix-bfp-gptq) con grupos de cuantizacion de 64 y tecnicas de clipping L2-MSE y ALS en las capas de embedding por capa. El resultado es un fichero de 6,400 GB que, segun la propia medicion del autor con mlx-lm sobre WikiText-2 (80x512) y prosa reservada (40x512), mantiene una divergencia KL de 0,008834 y un 95,50 % de acuerdo top-1 frente a la referencia BF16, con una superacion de 7/7 en comprobaciones de respuesta generativa.

La relevancia actual radica en que permite ejecutar un modelo de la familia Gemma 4 en portatiles Mac con memoria unificada, sin GPU dedicada, con una perdida de calidad muy contenida (KL por debajo de 0,01) y una licencia Apache 2.0 sin restricciones de uso comercial. El modelo base cuenta con 128K tokens de contexto en el tamano E4B, soporte nativo de function calling y system prompts, y esta disenado por Google para inferencia en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Gemma 4 (variante E4B del modelo base); incluye mecanismo de embeddings por capa (`embed_tokens_per_layer` y proyecciones por capa) |
| Parametros totales | No disponible (el recuento del Hub no esta verificado y el autor no publica cifra de parametros) |
| Parametros activos | No disponible (no se indica si E4B es MoE o denso en la informacion disponible) |
| Longitud de contexto | 128K tokens (dato del modelo base Gemma 4 para modelos pequenos) |
| Tipos de cuantizacion | 6 bits mixta (pesos del repo: 8-bit affine en embeddings y atencion, 6-bit affine en MLP, BF16 en RMSNorm y layer_scalar), group_size=64; existen variantes 3-bit, 4-bit y 8-bit del mismo autor |
| Idiomas soportados | Mas de 140 idiomas (modelo base Gemma 4); no se enumeran en la ficha del repo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); libreria `mlx`, `mlx-lm==0.32.2` |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B es un transformer multimodal de Google DeepMind que acepta texto, imagen (con soporte de relacion de aspecto y resolucion variable), video y audio, y produce texto. La arquitectura incluye un esquema de embeddings por capa (`language_model.model.embed_tokens_per_layer`, `per_layer_model_projection`, `per_layer_input_gate` y `per_layer_projection`) ademas de las proyecciones estandar de atencion (`q,k,v,o_proj`) y del MLP (`gate,up,down_proj`). La cabecera lm_head esta atada (tied) a los embeddings de tokens. El modelo incorpora modos de razonamiento configurables (etiquetas `think`) y soporte nativo de system prompt.

La cuantizacion de Xylolabs se aplica sobre los pesos BF16 del modelo base y sigue un mapa de precision por capas: embeddings y proyecciones de atencion en 8 bits affine, proyecciones MLP en 6 bits affine y parametros normalizantes en BF16. Para las capas de embedding por capa se aplica clipping L2-MSE y ALS, una tecnica de ajuste de escalas de cuantizacion orientada a minimizar el error cuadratico medio de las activaciones. El grupo de cuantizacion es 64 en todas las capas cuantizadas. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; esos datos corresponden a la documentacion de Google del modelo base y no figuran en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en mas de 140 idiomas (modelo base).
- Razonamiento con modos configurables de pensamiento (etiquetas `think` en el modelo base).
- Procesamiento multimodal de entrada: imagen con relacion de aspecto y resolucion variable, video y audio (audio soportado nativamente en E2B, E4B y 12B).
- Salida exclusivamente de texto.
- Function calling y tool calling nativos en el modelo base, orientados a flujos agenticos.
- Soporte de system prompt nativo, introducido en la familia Gemma 4.
- Capacidades de codigo y razonamiento matematico mejoradas respecto a la generacion anterior, segun la documentacion de Google.
- Inferencia local en MLX sobre Apple Silicon, compatible con `mlx-lm`.

## Casos de uso

- Asistente local en portatil Mac: gracias a los 6,4 GB de pesos y a la integracion con MLX, el modelo se ejecuta sin GPU dedicada y responde con memoria unificada de 8-16 GB. Adecuado para desarrollo y prototipado offline con privacidad de datos.
- Atencion al cliente automatizada: el modelo base admite conversaciones multi-turno con hasta 128K tokens de contexto, lo que permite adjuntar historiales largos, politicas de empresa y catalogo de productos sin truncar el contexto.
- Generacion de codigo asistida en el editor: el modelo base soporta function calling y razonamiento, por lo que puede integrarse como backend de asistentes de codigo tipo autocompletado con herramientas (ejecucion de tests, lectura de ficheros) en entornos locales.
- Agentes autonomos multi-paso: el soporte nativo de function calling del modelo base, junto a los modos de razonamiento, permite construir agentes que planifican y llaman APIs en varios pasos.
- Procesamiento de documentos con imagen y audio: al aceptar entradas de imagen y audio (E4B admite audio nativo), sirve para transcribir y resumir grabaciones o extraer informacion de capturas y PDF escaneados.
- Clasificacion y analisis multilingue: con soporte sobre 140 idiomas, es util para clasificar tickets, resenas o incidencias en distintos idiomas sin modelos adicionales.
- Evaluacion comparativa rapida de cuantizaciones: el repo incluye tablas de calidad frente a BF16 y variantes 3/4/8 bits, lo que permite al desarrollador elegir el compromiso entre tamano y fidelidad antes de desplegar.
- Prototipado de pipelines RAG locales: la ventana de 128K tokens y la ejecucion local lo hacen apto para responder sobre corpus extensos sin enviar datos a la nube.

## Benchmarks y rendimiento

La informacion disponible incluye la tabla de calidad de cuantizacion publicada por Xylolabs, medida en `mlx-lm` frente a la referencia BF16 (`bos=2`) sobre WikiText-2 (80x512) y prosa reservada (40x512), con decodificacion greedy en comprobaciones de respuesta:

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,400 | 0,008834 | 95,50 % | 0,007882 | 95,87 % | 7/7 |
| Xylolabs MLX 8-bit | 7,930 | 0,007998 | 95,64 % | 0,007503 | 95,92 % | no indicado |
| Xylolabs MLX 4-bit | 5,282 | 0,029642 | 92,34 % | 0,023972 | 93,23 % | 7/7 |
| Xylolabs MLX 3-bit | 3,715 | 0,126246 | 84,71 % | 0,106294 | 85,57 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 6,4 GB en pesos safetensors; la inferencia real requiere adicionalmente espacio para el contexto (KV cache) y activaciones. Para la ventana completa de 128K tokens el consumo de KV cache puede exceder ampliamente el de los pesos; con contextos de 4K-8K el total ronda los 7-8 GB.
- Plataforma: exclusivamente Apple Silicon (MLX requiere SoC de Apple con Neural Engine/GPU integrada); el formato safetensors de MLX no se carga en CUDA ni en vLLM estandar.
- GPUs recomendadas: no aplicable en el sentido convencional; se recomienda Mac con chip M-series de al menos 16 GB de memoria unificada para el contexto completo, y 8 GB para contextos moderados.
- ¿Cabe en GPU de consumo? Si, en cualquier Mac con GPU integrada Apple Silicon; no esta pensado para GPUs NVIDIA/AMD de consumo ni de datacenter.
- Despliegue: `mlx-lm==0.32.2` (comando de arranque en la ficha del autor). No se mencionan soportes de llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano (GB) | Cuantizacion | WikiText-2 KL | Top-1 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Xylolabs/gemma-4-E4B-MLX-6bit | 6,400 | 6 bits mixta | 0,008834 | 95,50 % | Apache 2.0 | Hugging Face, libreria MLX |
| Xylolabs/gemma-4-E4B-MLX-8bit | 7,930 | 8 bits | 0,007998 | 95,64 % | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-E4B-MLX-4bit | 5,282 | 4 bits | 0,029642 | 92,34 % | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-E4B-MLX-3bit | 3,715 | 3 bits | 0,126246 | 84,71 % | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B (BF16) | no disponible | BF16 | referencia | referencia | Apache 2.0 | Hugging Face |

No hay modelos comparables de otras familias con datos en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de terceros, no oficial de Google; los resultados de calidad publicados son del autor y pueden no replicarse con otras versiones de `mlx-lm`.
- La varianza de la cuantizacion se nota en el salto de 3 a 4 bits: la variante 3-bit pierde mas de 10 puntos de top-1; incluso 6-bit puede introducir diferencias sutiles frente a BF16 (KL ~0,0088).
- El peso de 6,4 GB y la ventana de 128K implican un consumo de memoria elevado para contextos largos en Mac con 8 GB; puede producirse swap.
- Dependencia estricta de MLX y de versiones concretas (`mlx-lm==0.32.2`); el formato no es portable a CUDA, llama.cpp ni vLLM sin reconversion.
- El modelo base no es verificado en esta ficha: los datos de entrenamiento, sesgos y alucinaciones heredan los del modelo google/gemma-4-E4B y no se detallan en la informacion disponible.
- Soporte multilingue elevado pero sin lista de idiomas en el repo; no hay garantias de calidad homogenea en los 140 idiomas.
- La licencia Apache 2.0 permite uso comercial sin restricciones conocidas, pero conviene verificar los terminos del modelo base de Google por si existiesen condiciones adicionales no recogidas aqui.
- El recuento de descargas (527) y de likes (0) indica un modelo poco contrastado por la comunidad; no hay evaluaciones independientes.
- Los numeros de benchmark de cuantizacion miden divergencia KL respecto a una referencia, no rendimiento en tareas (no hay MMLU/HumanEval); no deben interpretarse como capacidades absolutas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/gemma-4-e4b-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub Google Gemma: https://github.com/google-gemma
- Launch blog de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
