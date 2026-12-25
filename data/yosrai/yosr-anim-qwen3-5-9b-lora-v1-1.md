# YosrAI/yosr-anim-qwen3.5-9b-lora-v1.1

## Resumen

Yosr Anim LoRA v1.1 es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por YosrAI para la generacion automatica de escenas JSON del producto Yosr Anim. Dado un brief en lenguaje natural en ingles, arabe o bilingue ingles + arabe, el modelo produce un unico documento JSON de escena compatible con el contrato de escena `v0.5.1` del motor Yosr Anim, que despues puede validarse y renderizarse.

El repositorio distribuye el adaptador LoRA original (rango `r=32`, `alpha=64`) junto con dos builds GGUF del modelo fusionado (Q8_0 y Q4_K_M) generados con llama.cpp, un fichero `system_prompt.txt` de 153 tokens obligatorio y sumas de verificacion SHA-256. El modelo base tiene 9.000 millones de parametros; la model card no especifica la longitud de contexto nativa.

Su relevancia radica en la especializacion: frente al modelo base instruido con la referencia completa de autoría (11.117,5 tokens de prompt de media), la LoRA reduce el prompt a 219,5 tokens (98,0 % menos) y la latencia por escena de 24,62 s a 14,66 s en BF16 con vLLM, elevando el pase completo Tier 1-3 + localizacion del 0 % al 60 % sobre 50 prompts congelados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-9B) con adaptador LoRA PEFT (`r=32`, `alpha=64`); builds GGUF generados con llama.cpp |
| Parametros totales | 9.000 millones (modelo base Qwen3.5-9B; recuento sin verificar en el repo del adaptador) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (fusionado), Q8_0, Q4_K_M |
| Idiomas soportados | Ingles, arabe (RTL), bilingue ingles + arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (modelo fusionado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA del checkpoint `Qwen/Qwen3.5-9B` (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`, licencia Apache 2.0). El adaptador emplea rango 32 y `alpha=64`, con 1.350 ejemplos de entrenamiento segun la tabla comparativa de la model card (frente a 1.200 en v1). Las etiquetas del repositorio identifican la tarea como `scene-json` para el dominio `animation` y el formato de salida esperado es el contrato de escena Yosr Anim `v0.5.1`.

Los datos de entrenamiento proceden del dataset sintetico `YosrAI/yosr-anim-v1.1-sft`, publicado bajo CC-BY-4.0. El modelo se ha entrenado exclusivamente para generar el JSON de escena del motor, siempre con un system prompt exacto de 153 tokens que la model card exige usar. En la evaluacion se empleo decodificacion determinista (`temperature=0`, `seed=42`), thinking deshabilitado (etiquetas think sin activar) y cero reintentos de reparacion. Los builds GGUF se generaron desde el modelo fusionado en BF16 con llama.cpp (commit `b3c478156041f545dc4f36a036e1a283ccac62b2`) y se validaron en un Apple M4 con Metal y `llama-server`.

## Capacidades

- Generacion de documentos JSON de escena del contrato Yosr Anim `v0.5.1` a partir de briefs breves en lenguaje natural.
- Generacion en ingles, arabe (con disposicion RTL) y solicitudes bilingues en los dos idiomas.
- Produccion de geometria de layout, etiquetado y composicion visual con restricciones de malla aceptadas (Tier 2: solapamientos, geometria fuera de marco, colocacion de etiquetas).
- Escenas de tipo `math` (3/50 en el conjunto held-out), con aritmetica en arabe usando numeros occidentales.
- Soporte de diferentes formatos de aspecto y diseno responsive (16:9, 9:16 y variantes responsive en el desglose de slices).
- Pensamiento deshabilitado en la evaluacion oficial; no se publica informacion sobre tool calling ni function calling.
- Compatible con endpoints (`endpoints_compatible` en los tags del repositorio).
- Requiere obligatoriamente el system prompt de 153 tokens (`system_prompt.txt`) para replicar el comportamiento entrenado.

## Casos de uso

- Generacion masiva de escenas educativas: a partir de un breve en ingles o arabe, el modelo produce un JSON de escena renderizable por el motor Yosr Anim, reduciendo el prompt de 11.117,5 a 219,5 tokens respecto al enfoque con referencia completa. El slice K-12 alcanza 5/10 en Tier 1-3 + localizacion y 2/10 en Tier 4 Visual.
- Creacion de videos verticales 9:16 para redes sociales: el slice 9:16 obtiene 10/13 en Tier 1-3 + localizacion y 9/13 en Tier 4 Visual, lo que lo hace adecuado para generacion automatizada de contenido vertical a partir de briefs cortos.
- Documentacion de producto e interfaz de usuario animada: el slice product/UI logra 7/10 tanto en Tier 1-3 + localizacion como en Tier 4 Visual, util para generar explicaciones animadas de pantallas y flujos de producto.
- Visualizacion de datos y graficos: el slice data/charts obtiene 8/10 en Tier 1-3 + localizacion y 5/10 en Tier 4 Visual, permitiendo convertir descripciones de datos en escenas de diagramas y graficos.
- Diagramas de workflow y procesos: el slice workflows alcanza 8/10 en Tier 1-3 + localizacion y 5/10 en Tier 4 Visual, aplicable a la generacion de diagramas de flujo explicativos.
- Explicaciones bilingues ingles + arabe para mercados araboparlantes: el modelo cubre los slices `ar` (13/18 Tier 1-3 + localizacion, 12/18 Tier 4) y `bilingual` (5/12 y 3/12), con soporte RTL y aritmetica en numeros occidentales.
- Despliegue local en estacion de trabajo: los builds Q8_0 (9,528 GB) y Q4_K_M (5,681 GB) con llama.cpp permiten generacion offline en hardware moderado; en un Apple M4 el Q8_0 muestra 11,33 tokens/s de media y 5/5 en la comprobacion de Tier 1-3 + localizacion sobre 5 prompts held-out.

## Benchmarks y rendimiento

Evaluacion sobre 50 prompts congelados held-out (`heldout_eval_50`), BF16, `temperature=0`, `seed=42`, thinking deshabilitado y cero reintentos de reparacion. El "Base" es Qwen/Qwen3.5-9B sin modificar, prompteado con la referencia completa de autoría (`llms.txt`).

| Metrica | Base (`llms.txt`) | LoRA v1 (`r=16`, 1.2k) | LoRA v1.1 (`r=32`, 1.35k) |
|---|---:|---:|---:|
| JSON valido | 41/50 (82 %) | 46/50 (92 %) | 47/50 (94 %) |
| Tier 1 Schema Pass | 7/50 (14 %) | 35/50 (70 %) | 42/50 (84 %) |
| Tier 2 Layout Pass | 1/50 (2 %) | 30/50 (60 %) | 34/50 (68 %) |
| Tier 1-3 Render Pass | 1/50 (2 %) | 29/50 (58 %) | 32/50 (64 %) |
| Tier 1-3 + Localization Pass | 0/50 (0 %) | 29/50 (58 %) | 30/50 (60 %) |
| Tier 4 Visual Pass (sobre Tier 1-3) | 0/50 (0 %) | 17/50 (34 %) | 21/50 (42 %) |
| Tier 4 Visual Pass (sobre Tier 1-3 + Localizacion) | 0/50 (0 %) | 17/50 (34 %) | 20/50 (40 %) |
| Escenas con `type: "math"` | 0/50 | 0/50 | 3/50 |
| Tokens de prompt de media | 11.117,5 | 219,5 | 219,5 |
| Tokens de completion de media | 2.087,6 | 1.240,3 | 1.268,8 |
| Latencia media por escena (BF16, vLLM) | 24,62 s | 13,99 s | 14,66 s |

Slices destacados de la LoRA v1.1:

| Slice | Tier 1-3 + Localizacion | Tier 4 Visual |
|---|---:|---:|
| Arabe (n=18) | 13/18 (72 %) | 12/18 (67 %) |
| Vertical 9:16 (n=13) | 10/13 (77 %) | 9/13 (69 %) |
| Producto/UI (n=10) | 7/10 (70 %) | 7/10 (70 %) |
| Datos/graficos (n=10) | 8/10 (80 %) | 5/10 (50 %) |
| Workflows (n=10) | 8/10 (80 %) | 5/10 (50 %) |
| Ingles (n=20) | 12/20 (60 %) | 5/20 (25 %) |

Comparativa de builds GGUF (sanity check local en Apple M4 con Metal y `llama-server`, `temperature=0`, thinking deshabilitado, `system_prompt.txt` exacto):

| Fichero | Tamano | JSON valido | Tier 1-3 + Localizacion | Tokens/s medio (M4) |
|---|---:|---:|---:|---:|
| `yosr-anim-qwen3.5-9b-v1.1-Q8_0.gguf` | 9,528 GB (8,873 GiB) | 5/5 | 5/5 | 11,33 |
| `yosr-anim-qwen3.5-9b-v1.1-Q4_K_M.gguf` | 5,681 GB (5,291 GiB) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

No se han publicado resultados de los benchmarks estandar de uso general (MMLU, HumanEval, GSM8K) en la informacion disponible; toda la evaluacion se centra en las metricas del contrato de escena Yosr Anim.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de pesos, los builds GGUF ocupan 9,528 GB (Q8_0) y 5,681 GB (Q4_K_M); el adaptador LoRA puede cargarse sobre el modelo base Qwen3.5-9B en BF16.
- GPU recomendadas: no disponible. No se especifican GPU en la model card.
- Cabe en GPU de consumo: no confirmado. La validacion local se realizo en un Apple M4 con Metal y `llama-server`, que no es una GPU de consumo dedicada.
- Opciones de despliegue: vLLM (usado en la evaluacion BF16), llama.cpp / `llama-server` (usado en la validacion GGUF), PEFT sobre el modelo base. Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: 14,66 s de media por escena en BF16 con vLLM sobre `heldout_eval_50`; 11,33 tokens/s de media en Q8_0 sobre Apple M4 en los 5 prompts de sanity check. No se reportan latencias para Q4_K_M.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (adaptadores especializados en generacion de JSON de escena para motores de animacion). Se incluye como referencia la comparacion interna contra el modelo base y la version anterior del adaptador.

| Modelo | Parametros | Contexto | Tier 1-3 + Localizacion | Tier 4 Visual | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Yosr Anim LoRA v1.1 (Qwen3.5-9B) | 9B (base) | No disponible | 30/50 (60 %) | 20/50 (40 %) | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Yosr Anim LoRA v1 (`r=16`, 1.2k) | 9B (base) | No disponible | 29/50 (58 %) | 17/50 (34 %) | Apache 2.0 | No disponible como repo propio en la informacion proporcionada |
| Qwen/Qwen3.5-9B base con `llms.txt` | 9B | No disponible | 0/50 (0 %) | 0/50 (0 %) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado en el contrato de escena Yosr Anim `v0.5.1`; no es un asistente de proposito general ni se ha evaluado en tareas estandar de MMLU, HumanEval o GSM8K.
- Es obligatorio usar el `system_prompt.txt` de 153 tokens del repositorio; sin el, el comportamiento entrenado no esta garantizado.
- En evaluacion se detecto un riesgo de error estructural significativo: solo el 94 % (47/50) de las salidas son JSON valido y el 84 % (42/50) pasan el Tier 1 de esquema.
- El rendimiento es desigual segun idioma y dominio: ingles Tier 4 Visual 5/20 (25 %) frente a arabe 12/18 (67 %); los slices physics (2/12 Tier 4), STEM (1/10 Tier 4) y K-12 (2/10 Tier 4) tienen resultados bajos, sin datos de slices de idiomas distintos del ingles y el arabe.
- Solo se admiten ingles y arabe; no hay soporte declarado para otros idiomas ni para castellano.
- La licencia Apache 2.0 del adaptador y del modelo base permite uso comercial, pero el dataset de entrenamiento es sintetico y esta bajo CC-BY-4.0, por lo que se debe respetar la atribucion.
- Las etiquetas think aparecen en la model card como desactivadas durante la evaluacion (`thinking disabled`); no hay datos de rendimiento con thinking activado.
- La model card advierte que el recuento de parametros no ha sido verificado y que no se deben inferir el tamano de pesos ni la VRAM a partir de ese dato.
- El sanity check de los builds GGUF se realizo sobre 5 prompts y 5/5 en Tier 1-3 + localizacion para Q8_0; para Q4_K_M no se han publicado todos los resultados en la informacion disponible, por lo que su calidad no esta verificada completamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YosrAI/yosr-anim-qwen3.5-9b-lora-v1.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/YosrAI/yosr-anim-v1.1-sft
- Galeria de ejemplos pre-renderizados: https://huggingface.co/spaces/YosrAI/yosr-anim-lora-v1.1-gallery
- Producto Yosr Anim: https://anim.yosr.ai/
- Critico VLM usado en Tier 4: `deepseek-ai/DeepSeek-V4.1-Flash-1017` (sin URL proporcionada en la informacion disponible)
