# viksit/Dhir-2B-Plus-MLX-8bit

## Resumen

Dhir-2B-Plus-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Dhir-2B-Plus, un ajuste post-entrenamiento del modelo base zenteiq-ai/Dhir-2B (2,03B parametros, vocabulario indic de 131k tokens, contexto de 16.384 tokens). Lo publica el usuario viksit sobre la arquitectura Qwen3, y esta orientado a ejecucion en Apple Silicon mediante la libreria MLX. El modelo base lo desarrolla ZenteiQ AiTech Innovations bajo licencia Apache 2.0.

El problema que aborda es la perdida de calidad en instrucciones estrictas en lenguas indias cuando se aplica cuantizacion uniforme de 4 bits: segun la model card, esa cuantizacion provoca una caida de unos 20 puntos en instrucciones estrictas en hindi y otras lenguas indicas, tanto en Dhir-2B-Plus como en Qwen3.5-2B. La version 8-bit MLX recupera, segun el autor, el 100% de la calidad en FP16 en tareas indias con aproximadamente la mitad del tamano (2,0 GB frente a 3,8 GB en FP16).

Su relevancia radica en que ofrece un modelo conversacional de ~2B con soporte de tool calling y seis idiomas (ingles, hindi, bengali, telugu, tamil y maruti) en un paquete de 2,2 GB de repositorio, ejecutable en portatiles con chip Apple Silicon sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (model_type: "qwen3") |
| Parametros totales | 2,03B (modelo base zenteiq-ai/Dhir-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | 8-bit affine, group-size 64 (MLX); el modelo base dispone de FP16 |
| Idiomas soportados | en, hi, bn, te, ta, mr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 2,2 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de la familia Qwen3 con 2,03B parametros y un tokenizador indico de 131k tokens, lo que reduce el coste de tokenizacion en lenguas indias frente a tokenizadores de vocabulario menor. La version publicada en este repositorio es una cuantizacion MLX de 8 bits con group-size 64 y esquema affine, pensada para el framework MLX de Apple. Segun la model card, el modelo base dispone de una ventana de contexto de 16.384 tokens.

El ajuste post-entrenamiento de Dhir-2B-Plus se evaluo con protocolos de lm-eval, benchmarks de matematicas y codigo, y conjuntos anti-overfitting de industrias no vistas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La innovacion destacable es la propia cuantizacion 8-bit MLX: el autor afirma que preserva la calidad FP16 en tareas indias, mientras que la cuantizacion uniforme de 4 bits degrada unos 20 puntos en instrucciones estrictas.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento matematico: GSM8K, MATH-500 y MGSM-250 en varios idiomas.
- Generacion de codigo: HumanEval y HumanEval+ con resultados publicados.
- Comprension lectora multilingue: XQuAD-HI y Belebele EN/HI.
- Tool calling / function calling: canario de 40 items en EN/HI/Hinglish con 97,5% de acierto, sin caida respecto al modelo base.
- Cumplimiento estricto de instrucciones en hindi, bengali, telugu y hindi romanizado (IndicIFEval).
- Capacidades multilingues en seis idiomas: ingles, hindi, bengali, telugu, tamil y maruti.
- Soporte de modo sin razonamiento explicito en las comparativas con Qwen3.5-2B (no-think); la model card no detalla un modo de razonamiento extendido para este modelo.
- No se mencionan capacidades de vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente en hindi y otras lenguas indias: el modelo gestiona conversaciones multi-turno con 16.384 tokens de contexto y un tokenizador indico de 131k tokens, lo que reduce el coste de codificar texto devanagari y otras escrituras.
- Asistentes locales en Mac con Apple Silicon: al ocupar 2,0 GB en MLX 8-bit, puede ejecutarse con `mlx_lm.generate` en portatiles sin GPU dedicada, ideal para prototipos y demos offline.
- Generacion de codigo asistida: con 57,3% pass@1 en HumanEval y soporte de tool calling, puede integrarse en asistentes de programacion que invocan funciones o APIs.
- Resolucion de problemas matematicos en contextos educativos multilingues: los resultados en MGSM-250 (72,0% en ingles, 58,4% en hindi, 54,8% en bengali) lo hacen adecuado para tutoria en varios idiomas.
- Cumplimiento de instrucciones con formato estricto en hindi y bengali: IndicIFEval con 44,0% en hindi y 49,6% en bengali en modo estricto lo situa por delante de Qwen3.5-2B en esas tareas, util para generacion de formularios o respuestas estructuradas.
- Clasificacion y extraccion de informacion en hindi romanizado (Hinglish): el modelo muestra 29,5% estricto y 52,3% laxo en hi_roman, por encima de Qwen3.5-2B (12,3%), adecuado para procesar mensajes de usuarios en redes sociales o chats.
- Evaluacion de reglas de negocio en industrias nuevas: en el conjunto sellado de 50 items de 5 industrias no vistas, el modelo MLX 8-bit obtiene 48,0% de aprobacion estricta frente a 4,0% del modelo base, lo que permite desplegarlo en flujos de validacion de normativa interna.

## Benchmarks y rendimiento

Resultados publicados en la model card (modelo FP16 salvo indicacion):

| Benchmark | Split / Protocolo | Stock Dhir-2B | Dhir-2B-Plus (FP16) | Delta |
|---|---|---:|---:|---:|
| GSM8K | 1.319 items, lm-eval 5-shot | 60,7% | 68,8% | +8,1 |
| HumanEval | 164 items, pass@1 | 49,4% | 57,3% | +7,9 |
| HumanEval+ | 164 items, pass@1 | 46,3% | 53,7% | +7,3 |
| MATH-500 | 100 items, zero-shot | 42,0% | 45,0% | +3,0 |
| XQuAD-HI | 1.190 items, prompt emparejado | 9,8% EM | 54,5% EM (72,4% F1) | +44,7 EM |
| XQuAD-HI | 1.190 items, lm-eval 5-shot | 42,9% EM | 51,3% EM | +8,4 EM |
| Belebele EN / HI | 900 + 900, lm-eval 5-shot | 69,4% / 55,9% | 70,2% / 56,7% | +0,8 / +0,8 |
| Tool Calling | 40 items EN/HI/Hinglish | 97,5% | 97,5% | 0,0 |

MGSM-250 (250 items por idioma): ingles 72,0% (+3,2), hindi 58,4% (+6,0), Hinglish 50,4% (+16,8), bengali 54,8% estricto (+20,4), telugu 51,2% estricto (+36,8).

IndicIFEval (1.698 prompts, precision estricta y laxa entre parentesis):

| Modelo | hi | bn | te | hi_roman |
|---|---:|---:|---:|---:|
| Dhir-2B-Plus (FP16) | 44,0% (52,3%) | 49,6% (58,9%) | 40,8% (52,5%) | 29,5% (52,3%) |
| Qwen3.5-2B (BF16, no-think) | 23,9% | 31,3% | 18,9% | 12,3% |

Conjunto sellado de 50 items, 5 industrias, reglas puras en hindi (aprobacion estricta):

| Modelo | Aprobacion estricta |
|---|---:|
| Dhir-2B-Plus (FP16) | 52,0% |
| Dhir-2B-Plus (MLX 8-bit) | 48,0% |
| Sarvam-M (24B, 4-bit) | 38,0% |
| Krutrim-2 (12B, 4-bit) | 32,0% |
| Qwen3.5-9B (4-bit) | 24,0% |
| Qwen3.5-2B (BF16) | 18,0% |
| Stock zenteiq-ai/Dhir-2B | 4,0% |

## Requisitos de hardware

- VRAM/RAM: 2,0 GB para los pesos en MLX 8-bit (repositorio de 2,2 GB); 3,8 GB en FP16.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; para la version FP16, GPU NVIDIA con CUDA o Apple Silicon con MPS.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon con al menos 8 GB de memoria unificada; en NVIDIA, una RTX 3060 de 12 GB o superior es suficiente para FP16.
- Opciones de despliegue: `mlx_lm.generate` para MLX; `transformers` con `trust_remote_code=True` para la version FP16; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IndicIFEval hi (estricto) | Conjunto sellado 50 items | Licencia |
|---|---|---:|---:|---:|---|
| Dhir-2B-Plus-MLX-8bit | 2,03B | 16.384 | 44,0% (FP16) | 48,0% | Apache 2.0 |
| Qwen3.5-2B | ~2B | no disponible | 23,9% | 18,0% | no disponible |
| Sarvam-M | 24B | no disponible | no disponible | 38,0% | no disponible |
| Krutrim-2 | 12B | no disponible | no disponible | 32,0% | no disponible |

Dhir-2B-Plus supera a Qwen3.5-2B en cumplimiento estricto de instrucciones en las cuatro lenguas evaluadas y en el conjunto sellado de 50 items, y supera a modelos de mayor tamano como Sarvam-M (24B) y Krutrim-2 (12B) en ese mismo conjunto, segun los datos de la model card.

## Limitaciones y advertencias

- La cuantizacion uniforme de 4 bits degrada unos 20 puntos las instrucciones estrictas en lenguas indias; el autor recomienda usar 8-bit MLX y no 4-bit.
- En el conjunto sellado de 50 items, la version MLX 8-bit obtiene 48,0% frente al 52,0% de FP16, dentro de la banda de paridad declarada por el autor pero con 4 puntos de diferencia.
- En MGSM-250 telugu, la precision bruta de ultimo numero baja de 56,4% a 51,2% respecto al modelo base, aunque la precision estricta de formato mejora.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni restricciones adicionales de licencia; la licencia Apache 2.0 permite uso comercial con atribucion.
- La model card no detalla el proceso de entrenamiento (tokens, dataset, RLHF/DPO), lo que limita la evaluacion de riesgos de contaminacion de benchmarks.
- Al ser un modelo de ~2B, su rendimiento en tareas complejas de razonamiento y codigo es inferior al de modelos de mayor tamano; los benchmarks publicados corresponden a tareas acotadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- La model card esta truncada en la seccion de limitaciones ("This 8-bit MLX build restore..."), por lo que puede haber advertencias adicionales no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/viksit/Dhir-2B-Plus-MLX-8bit
- Modelo FP16 relacionado: https://huggingface.co/viksit/Dhir-2B-Plus
- Modelo base: https://huggingface.co/zenteiq-ai/Dhir-2B
- Sitio del desarrollador del modelo base: https://www.zenteiq.ai
- Auditoria de erratas del dataset Belebele Hindi: https://github.com/viksit/belebele-hi-errata
