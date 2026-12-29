# Xylolabs/Qwen2.5-7B-Instruct-GGUF

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-GGUF es un conjunto de cuantizaciones GGUF calibradas con imatrix del modelo Qwen/Qwen2.5-7B-Instruct, publicadas por Xylolabs Inc. (Jiyong Youn). El modelo base es un transformer decoder-only de 7.615.616.512 parámetros (~7,6B) desarrollado por Alibaba Qwen, orientado a generación de texto conversacional y a instrucciones. Esta variante GGUF permite ejecutar el modelo en llama.cpp con distintos niveles de compresión, desde IQ1_S (1,904 GB) hasta Q8_0 (8,082 GB), ofreciendo un abanico de compromisos entre tamaño y fidelidad numérica con el original.

El valor de esta publicación reside en la calibración con imatrix y en los datos de fidelidad frente a la referencia BF16/F16: divergencia KL y acuerdo top-1 medidos sobre WikiText-2 y un conjunto held-out. Hay 18 archivos cuantizados con calibraciones propias de llama.cpp (`IQ*` y `Q*`). El repositorio acumula 20.089 descargas y está bajo licencia Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales.

La relevancia práctica ahora es poder desplegar un 7B con calidad razonable en GPUs consumer de 8 a 12 GB (Q8_0 cabe en 12 GB con 32K de contexto, según la model card) y en CPU vía llama.cpp, con la posibilidad de integrarlo en pipelines locales o en endpoints compatibles con agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), modelo base Qwen/Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card indica que Q8_0 cabe en 12 GB con 32K de contexto, pero no especifica el contexto maximo del modelo) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (18 variantes) |
| Idiomas soportados | en, ko (segun etiquetas del hub y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2 (Qwen2.5-7B-Instruct) con ~7,6B parámetros, entrenado por Qwen para instrucciones y conversación. No se publica en la model card información sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base; esa información correspondería a la ficha original de Qwen/Qwen2.5-7B-Instruct y no se incluye en esta cuantización.

La innovación propia de esta publicación es el proceso de cuantización cuantizada GGUF con calibración imatrix (sidecar `Qwen2.5-7B-Instruct.chat2.imatrix`), realizado por Xylolabs. El autor facilita medidas de fidelidad frente a la referencia BF16/F16: divergencia KL y tasa de acuerdo top-1 sobre WikiText-2 (80 fragmentos) y un conjunto held-out (40 fragmentos). Por ejemplo, Q4_K_M obtiene KL 0,0218 y top-1 93,04% en WikiText-2, frente a Q8_0 con KL 0,0018 y top-1 97,62%.

## Capacidades

- Generación de texto conversacional en inglés y coreano (idiomas declarados).
- Instrucciones y chat multi-turno; compatible con la plantilla jinja de Qwen (`--jinja`).
- Razonamiento básico y resolución de problemas textuales, acorde a las capacidades del modelo base Qwen2.5-7B-Instruct.
- No se documentan capacidades multimodales (visión, audio) en la información disponible.
- No se documenta tool calling ni uso de agentes de forma explícita en la model card de esta cuantización.
- Compatibilidad declarada con endpoints (`endpoints_compatible`) y con llama.cpp.
- Ejecución local en CPU y GPU mediante llama.cpp.
- Cuantizaciones extremas (IQ1/IQ2) orientadas a entornos con muy poca memoria, con caída notable de fidelidad.

## Casos de uso

- Asistente de chat local en inglés o coreano: se ejecuta con `llama-cli -hf Xylolabs/Qwen2.5-7B-Instruct-GGUF:Q4_K_M --jinja -ngl 99` en máquinas con 8–12 GB de VRAM, usando la cuantización Q4_K_M (4,683 GB) para un equilibrio razonable entre tamaño y fidelidad.
- Despliegue en portátiles consumer: variantes Q4_K_S (4,449 GB) o IQ4_XS (4,212 GB) caben en GPUs de 6–8 GB o incluso en CPU con llama.cpp, manteniendo top-1 superior al 91% en fidelidad frente al original.
- Inferencia en servidores con GPU de 12 GB: Q8_0 (8,082 GB) cabe en una GPU de 12 GB con 32K de contexto según la model card, ideal para aplicaciones que requieren la máxima fidelidad disponible en GGUF.
- Experimentación con cuantizaciones extremas: las variantes IQ1_S (1,904 GB) e IQ2_XXS (2,273 GB) sirven para escenarios con restricciones de memoria severas, aunque con fidelidad top-1 baja (48,30% e 65,43%, respectivamente).
- Evaluación y benchmarking de cuantizaciones: el autor publica tablas de KL y top-1 por tamaño, útiles como referencia para comparar cuantizaciones propias o de otros repositorios sobre el mismo modelo base.
- Generación de texto por lotes en CPU: usando llama.cpp sin GPU (`-ngl 0`), con Q4_K_M o inferior, para tareas no interactivas donde la latencia no es crítica.
- Integración en pipelines CI/CD o automatizaciones locales mediante el binario llama-cli y la compatibilidad con endpoints declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada. El autor publica, en cambio, métricas de fidelidad de cuantización frente a la referencia BF16/F16 (divergencia KL y acuerdo top-1) sobre WikiText-2 y un conjunto held-out:

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,082 GB | 0,0018 | 97,62% | 0,0016 | 98,01% |
| Q6_K | 6,245 GB | 0,0044 | 96,50% | 0,0038 | 96,72% |
| Q5_K_M | 5,436 GB | 0,0091 | 95,16% | 0,0070 | 95,86% |
| Q4_K_M | 4,683 GB | 0,0218 | 93,04% | 0,0148 | 93,97% |
| Q4_K_S | 4,449 GB | 0,0293 | 92,03% | 0,0232 | 92,96% |
| IQ4_NL | 4,438 GB | 0,0333 | 91,61% | 0,0274 | 92,38% |
| IQ4_XS | 4,212 GB | 0,0346 | 91,69% | 0,0283 | 92,49% |
| Q3_K_M | 3,800 GB | 0,0832 | 87,35% | 0,0656 | 88,86% |
| IQ3_M | 3,572 GB | 0,1037 | 85,94% | 0,0827 | 87,65% |
| IQ3_S | 3,499 GB | 0,1068 | 85,75% | 0,0831 | 87,89% |
| IQ3_XXS | 3,115 GB | 0,1675 | 81,77% | 0,1386 | 83,40% |
| Q2_K | 3,013 GB | 0,2576 | 77,00% | 0,2320 | 78,42% |
| IQ2_M | 2,777 GB | 0,2916 | 76,75% | 0,2671 | 77,33% |
| IQ2_S | 2,596 GB | 0,3856 | 73,42% | 0,3560 | 74,67% |
| IQ2_XS | 2,469 GB | 0,4345 | 72,45% | 0,4222 | 72,04% |
| IQ2_XXS | 2,273 GB | 0,7028 | 65,43% | 0,7106 | 64,78% |
| IQ1_M | 2,042 GB | 1,0481 | 56,58% | 1,1805 | 53,89% |
| IQ1_S | 1,904 GB | 1,5850 | 48,30% | 1,7358 | 43,77% |

Medición según la model card: `-ngl 99 -c 512`, WikiText-2 con 80 fragmentos y 40 fragmentos held-out.

## Requisitos de hardware

- VRAM estimada según cuantización: IQ1_S ~2 GB, IQ2 series 2,3–2,8 GB, Q3 series 3,0–3,8 GB, Q4 series 4,2–4,7 GB, Q5_K_M 5,4 GB, Q6_K 6,2 GB, Q8_0 8,1 GB (más overhead de contexto y KV cache).
- GPU recomendadas: según la model card, Q8_0 cabe en una GPU de 12 GB con contexto de 32K. Las variantes Q4_K_M (~4,7 GB) son adecuadas para GPUs consumer de 8 GB (RTX 3070/4060 Ti) y caben en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) con amplio margen. Para cuantizaciones Q8_0 con contextos largos se recomienda una GPU de 16 GB o superior (RTX 4090, A100, H100); no hay datos específicos del autor sobre rendimiento en A100/H100.
- Cabe en consumer GPU: sí, todas las cuantizaciones hasta Q8_0 caben en GPUs de 8–12 GB; las series Q4/IQ4 son las opciones más habituales para 6–8 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), cualquier frontend compatible con GGUF (Ollama, LM Studio, kobold.cpp, text-generation-webui). No se indica soporte TGI ni vLLM en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-GGUF | ~7,6B | No disponible (Q8_0 con 32K en 12 GB según model card) | GGUF, Apache 2.0 | Cuantizaciones imatrix calibradas, 18 variantes IQ1_S–Q8_0 |
| Qwen/Qwen2.5-7B-Instruct (original) | ~7,6B | No disponible en la información proporcionada | safetensors, Apache 2.0 | Pesos BF16/P16 de referencia para las cuantizaciones |
| Otras cuantizaciones GGUF de Qwen2.5-7B-Instruct | ~7,6B | Depende del fork | GGUF, Apache 2.0 | El autor incluye comparativas en `BENCHMARKS.md` y `accuracy-by-size.csv` |

Comparativa en detalle de rendimiento con modelos como Mistral-7B-Instruct o Llama 3.1 8B: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo cuantizado: la fidelidad máxima está acotada por el archivo GGUF. En Q8_0 la pérdida frente a BF16 es pequeña (KL 0,0018), pero en cuantizaciones HQ/IQ de baja precisión (IQ2, IQ1) la caída es severa (top-1 del 48% en IQ1_S), con riesgo alto de respuestas degradadas o incoherentes.
- Idiomas: solo se declaran en y ko en la metadata y model card; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación: como en cualquier modelo de 7B, existe riesgo de generación de información incorrecta; no se han publicado mecanismos de mitigación específicos.
- Sesgos: no se han documentado sesgos conocidos en la información disponible; el modelo base Qwen2.5-7B-Instruct mantiene los sesgos propios del dataset de entrenamiento original.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero recuerda que el modelo base debe mantener su atribución (Qwen/Qwen2.5-7B-Instruct).
- La model card no documenta tool calling, uso de agentes ni longitudes de contexto máximas; no asumas estas capacidades sin verificar contra la ficha original de Qwen2.5-7B-Instruct.
- Requiere `--jinja` en llama.cpp para el formato de chat correcto; sin esa opción la plantilla de conversación puede no aplicarse bien.
- Tamaño del repositorio elevado (68,6 GB) por incluir las 18 cuantizaciones; descarga selectiva de archivos si se trabaja con memoria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y accuracy-by-size.csv: enlazados en la model card como archivos del propio repositorio
