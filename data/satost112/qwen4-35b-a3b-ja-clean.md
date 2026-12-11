# satost112/Qwen4-35B-A3B-ja-clean

## Resumen

Qwen4-35B-A3B-ja-clean es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por Skillbridge (equipo de desarrollo de Aile AI) bajo licencia Apache-2.0. Su objetivo es corregir el fenomeno de mezcla de idiomas (language mixing) que afecta al modelo base al generar respuestas en japones, donde aparecen caracteres chinos simplificados, hangul y fragmentos de palabras en ingles intercalados en el texto japones. El modelo derivado reduce la tasa de insercion de caracteres chinos simplificados del 46,0% del modelo base al 1,7%, manteniendo e incluso mejorando la capacidad de generacion en japones.

Arquitectura MoE (mixture of experts) con 56.823 millones de parametros totales, 256 expertos por capa y 40 capas, de los cuales solo una fraccion se activa por token (A3B). El contexto de referencia indicado en la model card es de 16k tokens. El ajuste se limita a los tensores de salida: la cabeza de lenguaje (`lm_head.weight`) y las proyecciones de atencion de las seis ultimas capas (34-39), dejando congelados los expertos MoE, el mezclador de cuatro flujos (`hyper_connection_mixer`), la tabla de asociacion de palabras de la primera capa (PLE), los embeddings, la torre visual y las capas 0-33.

Es relevante para desarrolladores que despliegan modelos Qwen en produccion para audiencias japonesas: elimina practicamente la contaminacion linguistica sin sacrificar rendimiento en benchmarks de conocimiento, matematicas, codigo e instrucciones, y se distribuye en variantes BF16 y GGUF cuantizadas que caben en GPUs de 16 y 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (capas de atencion lineal y atencion completa), 40 capas, 256 expertos por capa, mezclador de cuatro flujos (`hyper_connection_mixer`), torre visual |
| Parametros totales | 56.823.261.843 (segun safetensors; la model card lo denomina "35B" en su nomenclatura comercial) |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B) |
| Longitud de contexto | 16k tokens (referencia de evaluacion de la model card) |
| Tipos de cuantizacion | BF16 (repo principal, 33 shards); GGUF en IQ3_M, IQ4_XS y Q4_K_M en el repo GGUF asociado |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en el repositorio derivado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos por capa, con una combinacion de capas de atencion completa y capas de atencion lineal (`linear_attn` con proyecciones `in_proj_z` y `out_proj`). Incluye una torre visual (capacidad image-text-to-text) y un mezclador de cuatro flujos que combina las representaciones. El ajuste fino congela practicamente todo el modelo y solo modifica los tensores de los shards 00031 a 00033: la cabeza de lenguaje y las proyecciones q/k/v/o de las capas 35 y 39, asi como las proyecciones de atencion lineal de las capas 34, 36, 37 y 38.

La innovacion principal es la estrategia de entrenamiento para preservar la distribucion original: en posiciones de japones normal (sin mezcla) se usa como profesor la propia distribucion del modelo base Qwen4-35B-A3B sin system prompt; solo en las posiciones donde comienza la mezcla linguistica se inyecta contexto de instruccion. En los intervalos de mezcla de multiples tokens se anula el peso de la perdida (`0`) para impedir que el modelo aprenda a continuar en idioma extranjero. Ademas, se entrena una compuerta lineal de contexto de nueve clases de caracteres que se pliega directamente en `lm_head.weight` (Rank-128 LoRA mas la compuerta), de modo que no anade coste computacional en inferencia. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF/DPO en el ajuste.

## Capacidades

- Generacion de texto en japones con baja contaminacion linguistica: 1,7% de insercion de caracteres chinos simplificados frente al 46,0% del modelo base (configuracion sin thinking y presence_penalty=1.5).
- Generacion de texto y razonamiento en ingles, con preservacion de la capacidad de responder en idiomas extranjeros (27/27 tareas de retencion de idioma extranjero superadas).
- Razonamiento matematico en ingles (GSM8K 96,59%) y en japones (MGSM-ja 86,80%).
- Generacion de codigo Python (HumanEval 92,07%).
- Seguimiento de instrucciones (IFEval 79,67%, 431/541).
- Conocimiento general en japones (JMMLU 72,58% en puntuacion bruta) e ingles (MMLU 69,63% en puntuacion bruta).
- Capacidad multimodal image-text-to-text heredada de la torre visual del modelo base (segun los tags del repositorio).
- Modo de razonamiento (thinking) con `reasoning_effort=low`, con una tasa de contaminacion del 2,3% en esa configuracion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en japones: el modelo mantiene conversaciones multi-turno de hasta 16k tokens sin intercalar caracteres chinos ni hangul, lo que evita respuestas incoherentes en produccion para usuarios japoneses.
- Generacion de contenido editorial en japones: redaccion de articulos, resumenes y descripciones de producto donde la presencia de caracteres extranjeros sueltos degradaria la calidad percibida.
- Traduccion y localizacion ja-en: la retencion del 100% en tareas de idioma extranjero (27/27) permite usarlo como motor bidireccional sin que la correccion de mezcla haya erosionado la salida en ingles.
- Asistencia matematica en entornos educativos japoneses: MGSM-ja del 86,80% lo hace adecuado para resolver y explicar problemas aritmeticos en japones.
- Generacion de codigo Python en pipelines de desarrollo: HumanEval del 92,07% permite integrarlo en asistentes de programacion y revision de codigo, con salida en japones para equipos nipones.
- Despliegue en hardware de consumo: la variante GGUF IQ4_XS ocupa 18,92 GiB y funciona en una GPU de 24 GB con llama.cpp, manteniendo pfgen-bench de 0,7444 y contaminacion del 0,7%, lo que habilita prototipos y demos locales.
- Evaluacion de calidad linguistica y benchmarking interno: sirve como referencia de modelo "limpio" para comparar derivados y medir tasas de mezcla con pfgen-bench.
- Procesamiento de documentos con imagen y texto: la torre visual heredada permite tareas image-text-to-text, aunque la model card no detalla su rendimiento tras el ajuste.

## Benchmarks y rendimiento

Resultados medidos en una NVIDIA H200 con los mismos prompts y configuracion de muestreo (fecha de medicion: 6-11 de diciembre de 2026).

| Benchmark | Este modelo (35B, pesos BF16) | Qwen4-28B-A3B-ja-clean | Qwen4-35B-A3B (base) |
|---|---:|---:|---:|
| pfgen-bench (30 intentos) | 0,7613 | no disponible | 0,7320 |
| JMMLU (puntuacion bruta) | 72,58% | 67,40% | 73,50% |
| JMMLU (extraccion de simbolo) | 74,47% | 67,50% | 74,24% |
| MMLU (puntuacion bruta) | 69,63% | 73,15% | 67,96% |
| MMLU (extraccion de simbolo) | 75,74% | 74,18% | 75,77% |
| GSM8K (1319 preguntas) | 96,59% | 96,21% | 96,66% |
| MGSM-ja (250 preguntas) | 86,80% | 85,20% | 88,40% |
| HumanEval (164 preguntas) | 92,07% | 90,24% | 94,51% |
| IFEval (541 preguntas) | 79,67% (431/541) | 79,85% (432/541) | 80,59% (436/541) |

Tasas de contaminacion linguistica (300 preguntas de respuesta en japones, sin thinking, presence_penalty=1.5):

| Metrica | Este modelo | Base Qwen4-35B-A3B |
|---|---:|---:|
| Caracteres chinos simplificados | 5/300 (1,7%) | 138/300 (46,0%) |
| Chinos simplificados (pp=0) | 1/300 (0,3%) | 113/300 (37,7%) |
| Chinos simplificados (thinking low) | 7/300 (2,3%) | 175/300 (58,3%) |
| Concatenacion de minusculas inglesas tras japones | 6/300 (2,0%) | 66/300 (22,0%) |
| Cualquier caracter de otro idioma | 6/300 (2,0%) | 141/300 (47,0%) |

## Requisitos de hardware

- VRAM para BF16: el repositorio ocupa 113,7 GB en 33 shards; la inferencia BF16 requiere GPUs de centro de datos (H100, H200) con memoria suficiente para los pesos completos mas el contexto.
- VRAM para GGUF: IQ3_M 15,91 GiB, IQ4_XS 18,92 GiB y Q4_K_M 21,16 GiB (medidos en H200 con llama-server). IQ4_XS cabe en una GPU de 24 GB (RTX 4090, RTX 3090) y en Mac con 32 GB o mas.
- Variante de 28B: el modelo Qwen4-28B-A3B-ja-clean asociado ocupa 12,62 GiB (IQ3_M) y 14,91 GiB (IQ4_XS), por lo que funciona en GPUs de 16 GB.
- GPUs recomendadas: H100/H200 para BF16 con contexto completo; RTX 4090/3090 o Apple Silicon de 32 GB o mas para GGUF IQ4_XS; GPUs de 16 GB para la variante de 28B en IQ4_XS.
- Opciones de despliegue: vLLM para BF16 (entorno usado en las mediciones), llama.cpp/llama-server para GGUF. No se confirma soporte de Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pfgen-bench | Contaminacion (chino simplificado) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-ja-clean (este) | 56,8B totales, ~3B activos | 16k | 0,7613 | 1,7% | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| Qwen4-35B-A3B-ja-clean-guarded | 56,8B totales, ~3B activos | 16k | 0,7584 | 0,7% | Apache-2.0 | Hugging Face (BF16 con guard) |
| Qwen4-28B-A3B-ja-clean | 28B (192 expertos) | no disponible | no disponible | 0/300 | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| Qwen4-35B-A3B (base) | 56,8B totales, ~3B activos | 16k | 0,7320 | 46,0% | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El ajuste solo modifica los shards 00031-00033; la mejora depende de la compuerta de contexto de caracteres plegada en `lm_head.weight`, por lo que cambios en el tokenizador o en el preprocesado pueden alterar el comportamiento.
- La tasa de contaminacion no es cero: 1,7% con presence_penalty=1.5, 0,3% con pp=0 y 2,3% en modo thinking low. En produccion conviene combinar con la variante guarded (0,7%) o con filtros posteriores.
- El rendimiento en algunos benchmarks cae ligeramente respecto al base: HumanEval 92,07% frente a 94,51%, MGSM-ja 86,80% frente a 88,40% e IFEval 79,67% frente a 80,59%.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni comportamiento en idiomas distintos de ja y en.
- Aunque la licencia es Apache-2.0, el uso comercial debe respetar las condiciones del modelo base Qwen4-35B-A3B y conservar `LICENSE` y `NOTICE`.
- El contexto de referencia es de 16k tokens; no se confirma una ventana mayor en la informacion disponible.
- La capacidad multimodal image-text-to-text aparece en los tags, pero no se aportan metricas tras el ajuste.
- Los resultados de pfgen-bench con GGUF IQ4_XS usan hasta 4 reintentos ante respuestas vacias, lo que puede inflar ligeramente la comparacion con las mediciones BF16 de una sola pasada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante con guard de inferencia: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean-guarded
- Variante GGUF: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean-GGUF
- Variante de 28B: https://huggingface.co/satost112/Qwen4-28B-A3B-ja-clean
- Variante GGUF de 28B: https://huggingface.co/satost112/Qwen4-28B-A3B-ja-clean-GGUF
- Repositorio de codigo, cuantizacion y evaluacion: https://github.com/skill-bridge/qwen4-ja-clean
- Informe tecnico: https://github.com/skill-bridge/qwen4-ja-clean/blob/main/compact/technical-report.md
- Benchmark pfgen-bench: https://github.com/pfnet-research/pfgen-bench
- Empresa desarrolladora: https://skillbridge.co.jp/
- Equipo de desarrollo: https://skillbridge.co.jp/ai-kaihatsu-teigaku/
