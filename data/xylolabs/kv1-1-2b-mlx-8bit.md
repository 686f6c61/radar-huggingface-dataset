# Xylolabs/KV1-1.2B-MLX-8bit

## Resumen

KV1-1.2B-MLX-8bit es una cuantización en 8 bits para el framework MLX del modelo KV1-1.2B, un modelo de generación de texto de 1.200 millones de parámetros derivado a su vez de LiquidAI/LFM2.5-1.2B-Instruct. Lo publica el usuario Xylolabs, que aplica su propio pipeline de cuantización (tensix-bfp-gptq) sobre los pesos originales de klein-ml/KV1-1.2B. Su relevancia radica en ofrecer una versión de muy baja huella de memoria (1,244 GB en disco) que conserva una fidelidad casi total frente al modelo en BF16: 0,0012 de divergencia KL media en WikiText-2 y un 98,0 % de coincidencia top-1.

El modelo está pensado para ejecutarse en Apple Silicon mediante `mlx-lm >= 0.32.2`, aunque también hay soporte experimental para CUDA 12 en Linux. Su tamaño reducido y su contexto de hasta 32K tokens lo hacen adecuado para despliegues en portátiles y equipos de sobremesa con poca memoria, manteniendo capacidades conversacionales y de generación de texto.

La licencia es LFM Open License v1.0 de Liquid AI, que permite uso comercial solo si los ingresos anuales de la organización son inferiores a 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2, tags `lfm2`) |
| Parametros totales | 1.2B (según nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K tokens (según model card) |
| Tipos de cuantizacion | 8-bit (MLX); existe también versión 4-bit y builds GGUF |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (uso comercial con ingresos anuales < 10 M USD) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

KV1-1.2B-MLX-8bit es una cuantización post-entrenamiento en 8 bits del modelo KV1-1.2B de klein-ml, que a su vez deriva de LiquidAI/LFM2.5-1.2B-Instruct. La arquitectura subyacente pertenece a la familia LFM2 de Liquid AI, un transformer de 1.200 millones de parámetros orientado a generación de texto y conversación. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica destacable es el propio proceso de cuantización: Xylolabs aplica su pipeline tensix-bfp-gptq para producir pesos MLX de 8 bits con una degradación mínima frente al modelo en BF16. La model card indica además que el checkpoint incluye una caché KV de 2 bits propia, aunque `mlx-lm` estándar utiliza su propia caché KV en lugar de la del checkpoint. La cuantización se evalúa con divergencia KL media y coincidencia top-1 sobre fragmentos de 512 tokens de WikiText-2, datos de chat y texto reservado.

## Capacidades

- Generación de texto en modo conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones heredados del modelo base LFM2.5-1.2B-Instruct.
- Soporte de contexto largo de hasta 32K tokens.
- Ejecución nativa en Apple Silicon vía MLX y soporte experimental en Linux con CUDA 12.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües: no disponibles en la model card.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo cabe en cualquier Apple Silicon con 2 GB o más de memoria y puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto, sin depender de la nube.
- Generación de texto en portátiles con recursos limitados: al ocupar 1,244 GB en disco, es viable en equipos de 8 GB de RAM unificada, útil para prototipos y demos offline.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir o extraer información de contratos, informes o artículos sin trocear en exceso.
- Integración en aplicaciones macOS nativas: mediante `mlx-lm` se puede incrustar el modelo en apps de escritorio para autocompletado, redacción asistida o chatbots internos.
- Evaluación de cuantizaciones: sirve como referencia para comparar fidelidad entre 8 bits, 4 bits y GGUF en tareas de generación, gracias a las métricas KL y top-1 publicadas.
- Filtrado y clasificación de texto en pipelines de datos: su bajo coste de inferencia permite etiquetar o depurar grandes volúmenes de texto en local antes de pasarlos a modelos mayores.
- Investigación sobre cuantización post-entrenamiento: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv, útiles para estudiar el compromiso tamaño-fidelidad en modelos de 1.2B.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente al modelo en BF16 (divergencia KL media y coincidencia top-1 sobre fragmentos de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1.244 GB | 0.001219 | 98.020% | 0.000999 | 98.618% | 0.001056 | 98.137% |
| Xylolabs MLX 4-bit | 0.658540 GB | 0.104739 | 82.402% | 0.067397 | 88.000% | 0.099935 | 82.941% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,3 GB para los pesos en 8 bits; la model card indica que cabe en cualquier Apple Silicon o GPU con 2 GB o más de memoria a 32K de contexto.
- GPU recomendadas: Apple Silicon (M1 en adelante) como plataforma principal; GPUs con CUDA 12 en Linux mediante `mlx-lm[cuda12]`.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más de VRAM; también en Mac con memoria unificada de 8 GB.
- Opciones de despliegue: `mlx-lm >= 0.32.2` (comando `mlx_lm.generate`); existen builds GGUF en Xylolabs/KV1-1.2B-GGUF para llama.cpp y derivados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/KV1-1.2B-MLX-8bit | 1.2B | 32K | 8-bit MLX | LFM Open License v1.0 | Hugging Face (135 descargas) |
| Xylolabs/KV1-1.2B-MLX-4bit | 1.2B | 32K | 4-bit MLX | LFM Open License v1.0 | Hugging Face |
| klein-ml/KV1-1.2B | 1.2B | 32K | BF16 (original) | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM2.5-1.2B-Instruct | 1.2B | No disponible | BF16 | LFM Open License v1.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia; no se dispone de datos de rendimiento de modelos externos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de LFM2.5-1.2B-Instruct hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: propio de un modelo de 1.2B; no se han publicado evaluaciones de factualidad.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; el contexto máximo es de 32K tokens.
- Restricciones de licencia: LFM Open License v1.0 solo permite uso comercial si los ingresos anuales son inferiores a 10 millones de dólares; revisar LICENSE y NOTICE antes de desplegar en producción.
- La cuantización en 8 bits introduce una divergencia mínima pero no nula frente a BF16 (KL ~0,001); para tareas sensibles a la fidelidad exacta conviene validar con datos propios.
- `mlx-lm` estándar no usa la caché KV de 2 bits incluida en el checkpoint, por lo que el consumo de memoria en contexto largo puede ser mayor que el sugerido por el tamaño de los pesos.
- El recuento de parámetros de 1.2B no está verificado oficialmente; no debe usarse para inferir VRAM exacta.
- Soporte CUDA 12 en Linux marcado como experimental; la plataforma principal es Apple Silicon.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo original: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Versión 4-bit: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit
- Builds GGUF: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit/blob/main/accuracy-by-size.csv
