# Xylolabs/KV1-1.2B-MLX-8bit

## Resumen

KV1-1.2B-MLX-8bit es una cuantizacion en 8 bits en formato MLX del modelo KV1-1.2B de klein-ml, un modelo de generacion de texto de 1.200 millones de parametros derivado a su vez de LiquidAI/LFM2.5-1.2B-Instruct. La arquitectura subyacente es LFM2 (familia de transformers hibridos de Liquid AI), y esta version concreta ha sido producida por Xylolabs con pesos MLX optimizados para ejecutarse en Apple Silicon y en GPUs con CUDA 12 mediante `mlx-lm`.

El modelo esta pensado para inferencia conversacional de baja latencia en hardware modesto: segun la model card, cabe en cualquier Mac con Apple Silicon o en cualquier GPU con 2 GB o mas de memoria a 32K de contexto. La cuantizacion 8-bit reduce el tamano del checkpoint a 1,244 GB manteniendo una divergencia KL media de 0,001219 y un 98,02% de acuerdo top-1 frente al modelo BF16 en WikiText-2, lo que lo hace util para despliegues locales sin sacrificar practicamente calidad.

Su relevancia actual radica en que demuestra que modelos conversacionales de ~1,2B pueden cuantizarse agresivamente con perdida minima de fidelidad y ejecutarse en portatiles, habilitando asistentes locales, clasificacion y generacion de texto sin depender de la nube. Requiere `mlx-lm >= 0.32.2` y esta publicado bajo la LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer hibrido, segun la familia base LFM2.5) |
| Parametros totales | 1,2B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.000 tokens (segun model card) |
| Tipos de cuantizacion | 8-bit MLX (tambien existe version 4-bit MLX y builds GGUF) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (uso comercial solo si ingresos anuales < 10 M USD) |
| Formato de pesos | safetensors en formato MLX; tamano de repo 1,2 GB |

## Arquitectura y entrenamiento

El modelo base es `klein-ml/KV1-1.2B`, que a su vez deriva de `LiquidAI/LFM2.5-1.2B-Instruct`. La etiqueta `lfm2` indica que la arquitectura pertenece a la familia LFM2 de Liquid AI, basada en bloques de atencion hibridos y convolucionales disenados para eficiencia computacional en contexto largo. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La contribucion tecnica de esta ficha es la cuantizacion: Xylolabs ha producido una version 8-bit con su pipeline `tensix-bfp-gptq`, manteniendo el checkpoint original con una cache KV de 2 bits propia. Es importante senalar que `mlx-lm` estandar utiliza su propia cache KV en lugar de la cache de 2 bits incluida en el checkpoint, por lo que el comportamiento real puede diferir ligeramente del modelo base. La cuantizacion a 8 bits conserva una divergencia KL media de 0,001219 frente a BF16 en WikiText-2 y un 98,02% de acuerdo top-1, mientras que la version 4-bit baja a 0,104739 de KL y 82,40% de top-1, lo que justifica elegir 8-bit cuando la memoria lo permite.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles (idiomas no declarados en la model card).
- Razonamiento basico y respuesta a instrucciones, heredado de la variante Instruct de LFM2.5.
- Generacion de codigo y matematicas a nivel de modelo pequeno, sin benchmarks publicados.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- No se documenta soporte de agentes o razonamiento multi-paso en la informacion disponible.
- Capacidad multilingue: no disponible (la model card no lista idiomas).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en cualquier Apple Silicon con 2 GB o mas de memoria a 32K de contexto, por lo que puede ejecutarse con `mlx_lm.generate` o `mlx_lm.server` como chat privado sin salida a la nube.
- Generacion de texto en portatiles con GPU modesta: con 1,244 GB de pesos en 8-bit, es viable en GPUs consumer de 4 GB o mas usando `mlx-lm[cuda12]` en Linux con CUDA 12.
- Clasificacion y etiquetado de texto: su bajo coste de inferencia y su fidelidad cercana a BF16 (98,02% top-1 en WikiText-2) lo hacen adecuado para tareas de etiquetado por lotes donde el throughput importa mas que el razonamiento complejo.
- Prototipado rapido de aplicaciones conversacionales: al ser un modelo de 1,2B con contexto de 32K, permite iterar en local sobre prompts de sistema, plantillas de chat y flujos multi-turno antes de pasar a modelos mayores.
- Generacion aumentada por recuperacion (RAG) en entornos con poca memoria: los 32K de contexto permiten incluir varios fragmentos recuperados y mantener coherencia en respuestas de dominio acotado.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, lo que lo convierte en una referencia practica para medir el impacto de 8-bit frente a 4-bit y GGUF en tareas reales de chat.
- Despliegue en dispositivos edge o entornos aislados: al no requerir GPU de datacenter, encaja en escenarios de inferencia offline donde la licencia LFM 1.0 lo permita (ingresos anuales inferiores a 10 M USD).

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de cuantizacion frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,244 GB | 0,001219 | 98,020% | 0,000999 | 98,618% | 0,001056 | 98,137% |
| Xylolabs MLX 4-bit | 0,658540 GB | 0,104739 | 82,402% | 0,067397 | 88,000% | 0,099935 | 82,941% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,25 GB de pesos en 8-bit mas overhead de cache KV; la model card indica que cabe en cualquier Mac con Apple Silicon o GPU con 2 GB o mas de memoria a 32K de contexto.
- GPU recomendadas: cualquier Apple Silicon (M1/M2/M3/M4) por MLX nativo; en Linux, GPUs con CUDA 12 y 2 GB o mas de VRAM usando `mlx-lm[cuda12]`.
- Cabe en GPU consumer: si, en GPUs con 2 GB o mas de VRAM; no se especifican modelos concretos (RTX 3060, 4060, etc.) en la informacion disponible.
- Opciones de despliegue: `mlx-lm >= 0.32.2` (CLI `mlx_lm.generate` y servidor `mlx_lm.server`); existen builds GGUF en `Xylolabs/KV1-1.2B-GGUF` para llama.cpp/Ollama, aunque la model card no detalla su rendimiento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/KV1-1.2B-MLX-8bit | 1,2B | 32K | MLX 8-bit safetensors | LFM Open License v1.0 | Cuantizacion 8-bit, KL 0,001219 vs BF16 |
| Xylolabs/KV1-1.2B-MLX-4bit | 1,2B | 32K | MLX 4-bit safetensors | LFM Open License v1.0 | 0,66 GB, KL 0,104739 vs BF16 |
| klein-ml/KV1-1.2B | 1,2B | 32K | safetensors (BF16) | LFM Open License v1.0 | Modelo base sin cuantizar |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | no disponible | safetensors | LFM Open License v1.0 | Modelo original de la familia LFM2.5 |

Las alternativas de la misma categoria (modelos conversacionales de ~1,2B) no se han podido comparar con benchmarks de tareas porque no se publican en la informacion disponible.

## Limitaciones y advertencias

- La model card no declara los idiomas soportados; no se puede asumir cobertura multilingue sin verificacion.
- El uso comercial de la licencia LFM Open License v1.0 esta restringido a empresas con ingresos anuales inferiores a 10 M USD; por encima de ese umbral se requiere licencia comercial aparte.
- Al ser un modelo de 1,2B, la tasa de alucinacion y la profundidad de razonamiento son limitadas en comparacion con modelos de mayor tamano; no apto para tareas de alta precision sin validacion.
- La cuantizacion 8-bit introduce una divergencia KL de 0,001219 frente a BF16; en aplicaciones sensibles conviene validar contra el modelo base.
- `mlx-lm` estandar ignora la cache KV de 2 bits del checkpoint y usa la suya propia, por lo que el consumo de memoria en contexto largo puede ser mayor que el implicado por el checkpoint.
- Requiere `mlx-lm >= 0.32.2`; versiones anteriores no son compatibles.
- No se documenta soporte de tool calling, agentes ni vision; no debe asumirse en produccion.
- No hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo original LFM2.5: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Version 4-bit MLX: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit
- Builds GGUF: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/kv1-1.2b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit/blob/main/NOTICE
- Benchmarks: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit/blob/main/BENCHMARKS.md
- Tabla de precision por tamano: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit/blob/main/accuracy-by-size.csv
