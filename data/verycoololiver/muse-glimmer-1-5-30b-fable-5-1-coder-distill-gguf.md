# verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF

## Resumen

Muse Glimmer 1.5 30B · Fable 5.1 Coder Distill (GGUF) es una versión cuantizada y fusionada del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, ajustado por el usuario `verycoololiver` sobre trazas de razonamiento y programación agéntica generadas con Claude Fable 5.1 Max. El objetivo es ofrecer un modelo de programación con capacidades de razonamiento y visión listo para usar en LM Studio, Ollama y `llama.cpp` sin necesidad de aplicar adaptadores LoRA.

La relevancia de esta versión radica en la fusión completa a FP32 de los adaptadores LoRA (416 proyecciones lineales repartidas en 52 capas) antes de la cuantización, con calibración mediante imatrix. Según la model card del autor, la pérdida en trazas de programación held-out cae un 40,2% y el `pass@1` de EvalPlus sube de 87,5% a 89,6%.

El modelo conserva el pipeline `image-text-to-text` y se distribuye bajo licencia Apache-2.0, con un tamaño de repositorio de 123,2 GB y un total de parámetros declarado de 27.854.794.240 (~27,9B) según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 en el ejemplo base; el autor menciona contextos de 64K–131K para agentes |
| Tipos de cuantizacion | IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix-calibrated) + mmproj BF16/Q8_0 para visión |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Datasets de destilación | MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x, DSFFGFG456/fable-5-coding-and-debugging-traces |
| Parametros de generación sugeridos | temp 1.0, top-p 0.95, top-k 64 |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal cuyo backbone de texto ha sido ajustado mediante destilación sobre trazas de razonamiento y depuración de código del modelo Fable 5.1 (Claude Fable 5.1 Max). El ajuste se realizó con LoRA PEFT y posteriormente se fusionó a precisión completa FP32 sobre los pesos BF16 originales antes de cuantizar. La model card indica que solo se actualizó el backbone de texto, por lo que la capacidad de visión se mantiene intacta mediante los ficheros `mmproj` incluidos.

La cuantización está calibrada con imatrix y cubre varios niveles (IQ3_M a Q8_0). El autor reporta que la fusión se aplicó a 416 proyecciones lineales en 52 capas, con una diferencia media `|ΔW|` de 6,45e-06 y máxima de 0,0002, sin NaN ni Inf. Se menciona además la compatibilidad con un drafter `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` para decodificación especulativa, que según el autor acelera la decodificación entre 2 y 3 veces. No se detallan en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo configurable (`reasoning_effort`: low, medium, high, xhigh).
- Programación y depuración de código, orientado a flujos agénticos multi-paso.
- Soporte de visión (pipeline `image-text-to-text`) mediante `mmproj`, incluyendo entrada de vídeo según la model card.
- Integración con herramientas de programación agéntica: OpenCode, Cline y Roo Code vía endpoint compatible con OpenAI.
- Conversación multi-turno con contexto largo (hasta 64K–131K según las recomendaciones del autor).
- Capacidad de razonamiento cerrado: el autor reporta un 100% de cierre limpio `to=self` en trazas de razonamiento, con trazas un 13,1% más cortas.
- No se indica soporte explícito de tool calling/function calling en la información disponible, aunque las herramientas listadas asumen integración vía API compatible con OpenAI.

## Casos de uso

- Programación agéntica local: desplegando `llama-server` con endpoint compatible con OpenAI y apuntando Cline, Roo Code u OpenCode a `http://127.0.0.1:8080/v1`, el modelo puede editar código y depurar de forma multi-paso sin salir de la máquina.
- Refactorización de múltiples ficheros: usando `reasoning_effort` en `high` o `xhigh` y contextos de 64K, el modelo mantiene el estado de varios ficheros durante la sesión.
- Asistente de depuración en terminal: integrado en flujos locales de CI o scripts, el modelo puede analizar trazas de error y proponer parches, aprovechando las trazas de depuración incluidas en el dataset de destilación.
- Análisis de capturas de pantalla o diagramas: gracias a los ficheros `mmproj` incluidos y al soporte `image-text-to-text`, el modelo puede describir o razonar sobre imágenes en local.
- Ejecución en equipos de 16 GB: con las cuantizaciones IQ3_M (11,94 GiB) o IQ4_XS (14,17 GiB), el modelo se ejecuta en GPUs de 16 GB o Macs de 24 GB con contexto moderado.
- Servidor de inferencia local con contexto extendido: usando `-ctk q4_1 -ctv q4_1` y caché SWA en f16, el autor indica que cabe un contexto de 64K–131K en 24 GB de VRAM.
- Experimentación con decodificación especulativa: combinando el GGUF principal con el drafter `dflash` mencionado, se puede evaluar el rendimiento de decodificación especulativa en `llama.cpp`.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Metrica | Base | Fine-tune | Variacion |
|---|---|---|---|
| Pérdida en trazas de código Fable 5.1 (held-out) | 0.6053 | 0.3619 | -40.2% |
| EvalPlus combinado `pass@1` | 87.5% | 89.6% (43/48) | +2.1 puntos |
| Longitud de trazas de razonamiento | referencia | -13.1% más cortas | reducción |
| Cierre `to=self` en razonamiento | no disponible | 100% | no disponible |

No se han publicado resultados de benchmarks de propósito general (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaño del fichero):
  - IQ3_M: 11,94 GiB — GPUs de 16 GB y Macs Apple Silicon de 16 GB.
  - IQ4_XS: 14,17 GiB — GPUs de 16 GB y Macs de 24 GB.
  - Q4_K_M: 15,77 GiB — recomendado para GPUs de 24 GB y Macs de 24–32 GB.
  - Q5_K_M: 18,45 GiB — GPUs de 24 GB y Macs de 32 GB.
  - Q6_K: 21,30 GiB — GPUs de 24 GB o superiores.
  - Q8_0: no se indica tamaño en la información disponible.
- GPUs recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090); el autor referencia GPUs de 16 GB y 24 GB.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB (IQ3_M, IQ4_XS) y 24 GB (Q4_K_M, Q5_K_M, Q6_K).
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, y como endpoint compatible con OpenAI para OpenCode, Cline y Roo Code.
- Latencia y throughput: no se proporcionan cifras exactas; el autor indica 2–3× de aceleración con el drafter `dflash` en decodificación especulativa.
- Nota de memoria: para contextos de 64K–131K en 24 GB de VRAM el autor recomienda `-ctk q4_1 -ctv q4_1 --cache-type-k-swa f16 --cache-type-v-swa f16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF (este modelo) | ~27,9B | hasta 64K–131K según configuración | GGUF (imatrix) | Apache-2.0 | Destilado en código agéntico; visión incluida |
| Muse-Glimmer-1.5-30B (base, Meta) | no disponible en la info | no disponible | BF16 (referenciado) | no disponible en la info | Modelo base oficial; no ajustado en código agéntico |
| Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF | ~27,9B | depende del base | GGUF + LoRA (~200 MB) | Apache-2.0 (según repo base) | Requiere flag `--lora`; complementario a este |
| Muse-Glimmer-1.5-30B-8GB-GGUF | ~27,9B | no disponible | GPTQ Block-256 | no disponible en la info | Orientado a GPUs de 6–8 GB; VRAM ~6,96 GiB |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo declara únicamente inglés (`en`); no se garantiza calidad en castellano ni en otros idiomas.
- Alucinación: como todo modelo destilado sobre trazas de razonamiento, puede generar explicaciones plausibles pero incorrectas; no hay datos de benchmarks de robustez en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets de destilación usados.
- Contexto: las cifras de 64K–131K dependen de configuración de caché KV (cuantización q4_1 y SWA en f16); sin esos ajustes el contexto efectivo se reduce.
- Visión: la model card indica que solo se ajustó el backbone de texto; la calidad de visión es la del modelo base y no hay métricas específicas en la información disponible.
- Plantillas Jinja: en LM Studio puede aparecer el error `Failed to parse Jinja template` por una incompatibilidad con `sameas`; el autor recomienda editar la plantilla y sustituir `is not sameas false` por `!= false` y `is sameas false` por `== false`.
- Despliegue: las herramientas agénticas (Cline, Roo Code, OpenCode) requieren endpoint compatible con OpenAI y pueden no respetar automáticamente todos los parámetros de generación recomendados.
- Sin garantía de reproducibilidad: no se han publicado detalles completos del dataset de entrenamiento ni hiperparámetros de destilación en la información disponible.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF
- Repo LoRA GGUF: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF
- Repo PEFT LoRA: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA
- Variante 8GB: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-8GB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset 1: https://huggingface.co/datasets/MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x
- Dataset 2: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
