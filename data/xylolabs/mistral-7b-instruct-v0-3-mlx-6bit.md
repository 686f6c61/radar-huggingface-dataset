# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit

## Resumen

Mistral-7B-Instruct-v0.3-MLX-6bit es una cuantizacion en formato MLX affine de 6 bits del modelo instruct mistralai/Mistral-7B-Instruct-v0.3, publicada por Xylolabs. El objetivo es ejecutar un modelo de 7.000 millones de parametros en Apple Silicon con una huella de memoria reducida (5,957 GB de pesos, 6,57 bits por peso) manteniendo una fidelidad alta respecto al original en BF16.

La cuantizacion se ha realizado con OBS/GPTQ sobre el commit `c170c708c41d` del modelo base, con un mapa de precision mixto: proyecciones de atencion y MLP en 6 bits (grupo de 64), embeddings y LM head en 8 bits (grupo de 64) y RMSNorms en BF16. Incluye los ficheros `model-00001-of-00002.safetensors` y `model-00002-of-00002.safetensors`, y la libreria de referencia es `mlx`, por lo que esta pensada para el ecosistema mlx-lm en macOS.

Su relevancia Practica es que permite servir un instruct de Mistral con function calling en un Mac con memoria unificada, con una perdida de fidelidad medida de 0,001894 de divergencia KL en WikiText-2 y 97,90% de acuerdo top-1 frente al BF16. El repositorio acumula 986 descargas desde su creacion el 5 de diciembre de 2026 y su ultima actualizacion es del 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3), cuantizado en formato MLX affine |
| Parametros totales | 7B en el modelo base Mistral-7B-Instruct-v0.3 (recuento sin verificar por el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion del repositorio; el modelo base Mistral-7B-v0.3 declara 32K tokens |
| Tipos de cuantizacion | 6 bits MLX affine (grupo 64) en atencion y MLP; 8 bits (grupo 64) en embeddings y LM head; RMSNorms BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (sharded: `model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`) |

Datos adicionales relevantes del repositorio:

| Parametro | Valor |
|---|---|
| Tamano del repo | 6,0 GB |
| Tamano de pesos declarado | 5,957 GB (6,57 bpw) |
| Libreria | mlx |
| Pipeline | text-generation |
| Modelo base | mistralai/Mistral-7B-Instruct-v0.3 (commit `c170c708c41d`) |
| Variantes publicadas | 8-bit, 6-bit, 4-bit y 3-bit |
| Descargas / likes | 986 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-Instruct-v0.3, un transformer decoder-only de 7.000 millones de parametros derivado de Mistral-7B-v0.3. Respecto a v0.2, v0.3 amplia el vocabulario a 32.768 tokens, usa el tokenizador v3 y anade soporte de function calling. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si intervino RLHF o DPO en la fase instruct.

La innovacion tecnica de esta publicacion es la cuantizacion: se aplica un esquema OBS/GPTQ sobre el modelo en BF16 para generar pesos MLX affine de 6 bits con grupo de 64. El mapa de precision trata de forma mas conservadora los embeddings y el LM head (8 bits) y los RMSNorms (BF16), mientras que las proyecciones lineales de atencion (q/k/v/o_proj) y de MLP (gate/up/down_proj) se comprimen a 6 bits. El resultado son 5,957 GB de pesos a 6,57 bits por peso, frente a los 7,701 GB de la variante de 8 bits y los 4,203 GB de la de 4 bits.

## Capacidades

- Generacion de texto conversacional en un unico turno y en multi-turno.
- Seguimiento de instrucciones mediante el formato instruct del tokenizador v3 de Mistral.
- Function calling / tool calling nativo, heredado de Mistral-7B-Instruct-v0.3.
- Generacion de codigo y tareas de razonamiento textual generico, segun el modelo base (sin datos especificos de cuantizacion en la informacion disponible).
- Ejecucion en Apple Silicon mediante `mlx_lm.generate`, con soporte de prompts directos por linea de comandos.
- No se ha documentado en la informacion disponible capacidad de vision, audio ni modo de razonamiento explicito con etiquetas think.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistentes locales en macOS: ejecutar `mlx_lm.generate` con los pesos de 6 bits permite un asistente de chat en un Mac con memoria unificada, sin GPU dedicada ni conexion a la nube, gracias a unos pesos de 5,957 GB.
- Automatizacion de herramientas en escritorio: el soporte de function calling del modelo base permite invocar APIs locales o scripts desde un agente en un Mac, usando `mlx-lm` como runtime.
- Generacion de codigo en entornos de desarrollo para Apple Silicon: el modelo puede integrarse via `mlx-lm` en plugins o scripts de desarrollo para autocompletar y explicar fragmentos, manteniendo los pesos en el propio equipo.
- Procesamiento de documentos y resumenes en local: la ventana de contexto del modelo base (32K tokens segun la documentacion de Mistral, no confirmada en este repositorio) permite resumir y extraer datos de documentos sin enviar contenido a terceros.
- Prototipado de agentes multi-paso: al soportar tool calling, sirve para validar bucles de razonamiento con herramientas antes de migrar a un entorno de produccion con GPU, dado el bajo coste de despliegue en portatil.
- Evaluacion comparativa de cuantizaciones: los datos de fidelidad publicados (KL de 0,001894 frente a BF16) permiten usar esta variante como referencia intermedia frente a 8, 4 y 3 bits al estudiar el compromiso precision-memoria en MLX.
- Investigacion en inferencia local: el repo sirve como base reproducible para experimentos de bajada de precision (OBS/GPTQ) sobre modelos instruct de 7B en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad frente al modelo BF16:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,701 | 0,000540 | 98,60 | 0,000732 | 98,65 |
| Xylolabs MLX 6-bit | 5,957 | 0,001894 | 97,90 | 0,002579 | 97,77 |
| Xylolabs MLX 4-bit | 4,203 | 0,021049 | 93,50 | 0,025143 | 93,57 |
| Xylolabs MLX 3-bit | 3,390 | 0,102687 | 86,45 | 0,133357 | 84,07 |

Metodologia declarada: divergencia KL (menor es mejor) y acuerdo top-1 contra `mistralai/Mistral-7B-Instruct-v0.3` en BF16, con 80 chunks de 512 en WikiText-2 y 40 chunks de 512 en texto held-out, con token inicial ID 1 por chunk.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 5,957 GB en 6-bit; para decodificacion se necesita espacio adicional para la KV cache y el estado de calculo, por lo que el repo completo de 6,0 GB mas margen de trabajo puede suponer aproximadamente 8-10 GB de memoria unificada, aunque el autor no publica estimaciones formales de inferencia.
- GPU recomendadas: el formato MLX esta orientado a chips de Apple (familia M); no esta documentado su uso en A100, H100 ni RTX 4090, ya que `mlx` es un framework de Apple Silicon.
- Encaje en GPUs de consumo: si, en Mac con memoria unificada suficiente; los modelos de 8, 16, 32 y 64 GB no tienen las mismas posibilidades de ejecucion dentro del margen operativo. El modelo tambien puede ser menor a los 100 GB en memoria practica.
- Opciones de despliegue: `mlx_lm.generate` (libreria `mlx-lm`), pipeline `text-generation` de Hugging Face y, para otras plataformas, la publicacion original de Xylolabs es el unico formato MLX disponible. No hay GGUF publicado en esta informacion, por lo que llama.cpp u Ollama no son aplicables a este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Fidelidad medida |
|---|---:|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit | 7B (base) | no disponible | 6 bits MLX affine, OBS/GPTQ | apache-2.0 | safetensors + MLX | KL WikiText-2 0,001894; top-1 97,90% |
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit | 7B (base) | no disponible | 8 bits MLX affine | apache-2.0 | safetensors + MLX | KL 0,000540; top-1 98,60% |
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit | 7B (base) | no disponible | 4 bits MLX affine | apache-2.0 | safetensors + MLX | KL 0,021049; top-1 93,50% |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | 7B | 32K (documentacion del base) | sin cuantizar | apache-2.0 | safetensors | referencia (KL 0) |

No se ha comparado con rivales de otras casas en la informacion proporcionada; el autor indica que existe un `BENCHMARKS.md` en el repositorio con una comparativa frente a competidores de la comunidad, pero sus resultados no son parte de esta ficha.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del modelo base Mistral-7B-Instruct-v0.3; no hay una evaluacion de sesgos especifica publicada para esta cuantizacion.
- Alucinacion: no hay datos sobre un aumento de alucinacion por la cuantizacion, pero el protocolo de evaluacion (KL y acuerdo top-1) no captura factualidad; la perdida en 6 bits es de 0,001894 de KL y 2,1% de discrepancia top-1, lo que puede propagarse en tareas sensibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Mistral-7B-Instruct-v0.3 y del tokenizador v3 que la acompanan.
- Dependencia de plataforma: el formato MLX es especifico de Apple Silicon; no hay confirmacion de uso en GPUs CUDA ni de conversion a GGUF desde este repo.
- Encaje de contexto: la longitud de contexto no aparece documentada en este repo; no hay una estimacion de memoria de KV cache ni de maximo de contexto practico publicada.
- Dependencias externas: el repo se publica con la libreria `mlx-lm` y con un commit fijado del modelo base (`c170c708c41d`); cambios futuros en `mlx-lm` o en el modelo base pueden afectar a la reproduccion.
- Cuidado con la logica de agentes: el modelo se oferta con un prompt de quickstart para agentes, pero no se especifican tests de seguridad ni limites de uso en produccion.
- No se ha publicado informacion sobre idiomas soportados, lo que dificulta decidir su idoneidad fuera de ingles sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Variante 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-mlx-6bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio de inferencia de Mistral: https://github.com/mistralai/mistral-inference
