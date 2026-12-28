# stegsoph/llama3.1-8b-openwebtext-llama3-lora-rx9sap

## Resumen

`stegsoph/llama3.1-8b-openwebtext-llama3-lora-rx9sap` es un adaptador LoRA (PEFT) publicado por Sophie Steger y colaboradores sobre el modelo base `meta-llama/Llama-3.1-8B` de Meta. Forma parte de la investigación "Stochasticity in Tokenization Improves Robustness" (arXiv:2604.16037), cuyo objetivo es estudiar cómo la estocasticidad en la tokenización afecta a la robustez del modelo ante variaciones en la segmentación de tokens.

El adaptador se entrenó sobre OpenWebText utilizando la tokenización canónica de Llama 3, lo que lo convierte en una pieza de referencia (baseline) para comparar frente a variantes entrenadas con tokenizadores estocásticos. No es un modelo listo para producción, sino un artefacto de investigación para reproducir y evaluar los experimentos del paper.

El repositorio tiene apenas 0,1 GB, coherente con un adaptador LoRA y no con los pesos completos del modelo base (que el usuario debe descargar por separado). Dado que la ficha no documenta licencia, idiomas ni métricas, cualquier uso en producción requiere consultar primero el paper y la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Llama 3.1) con adaptador LoRA (PEFT) |
| Parametros totales | Adaptador LoRA sobre modelo base de 8B (tamaño exacto del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el repositorio del adaptador (el modelo base Llama 3.1 8B soporta 128K tokens) |
| Tipos de cuantizacion | No disponible (el código de ejemplo usa bfloat16/float16); el modelo base es cuantizable a 4 bits/8 bits con herramientas estándar |
| Idiomas soportados | No disponibles (no documentados para el adaptador) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (formato de adaptadores PEFT) |
| Libreria / pipeline | PEFT / transformers, text-generation |
| Repositorio | 0,1 GB |
| Modelo base | meta-llama/Llama-3.1-8B |
| Creado / actualizado | 2026-02-13 / 2026-12-28 |
| Descargas / likes | 8 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.1-8B`, un transformer decoder autorregresivo de 8.030 millones de parámetros con GQA, RoPE y tokenizador BPE de Llama 3 (vocabulario de 128.256 tokens). Los pesos del adaptador se almacenan en formato safetensors y se cargan mediante `peft.PeftModel.from_pretrained`, tal como se muestra en el código de la model card.

El entrenamiento se realizó sobre el corpus OpenWebText (aproximadamente 40 GB de texto web en inglés) con la tokenización canónica de Llama 3. El objetivo del paper es comparar este adaptador "canonical" frente a adaptadores entrenados con esquemas de tokenización estocásticos, para medir el impacto de esa variabilidad en la robustez. No se documentan en el repositorio los hiperparámetros de LoRA (rank, alpha, módulos objetivo), el número de tokens vistos durante el entrenamiento ni si se emplearon fases de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en inglés (heredada del diagnóstico OpenWebText).
- Reproducibilidad experimental: sirve como control canónico para comparar robustez frente a tokenizadores estocásticos.
- Carga como adaptador PEFT sobre el modelo base ya cargado, sin duplicar el 8B completo en disco.
- Combinable con técnicas estándar del ecosistema Hugging Face (cuantización, fusión de adaptador, inferencia con `transformers`).
- Soportadas por herencia del modelo base Llama 3.1 8B: razonamiento, código, matemáticas básicas, tool calling y contexto largo, y capacidades multilingües. No obstante, el adaptador no documenta evaluación al respecto.
- No dispone de modalities adicionales (visión, audio) ni se describe modo de razonamiento explícito.

## Casos de uso

- Reproducción del paper: cargar el adaptador sobre Llama 3.1 8B y reproducir las evaluaciones de robustez descritas en arXiv:2604.16037 como línea base canónica.
- Investigación sobre tokenización: comparar este adaptador frente a variantes estocásticas para cuantificar su efecto en perplejidad y robustez.
- Estudio de técnicas PEFT: servir de ejemplo real de LoRA sobre un modelo de 8B entrenado en OpenWebText para analizar cómo cambia el comportamiento con respecto al base.
- Generación de texto en inglés: uso experimental para generar texto estilo web (OpenWebText) con el adaptador activado, por ejemplo para analizar el estilo aprendido.
- Educación y formación en NLP: ejemplo didáctico de cómo combinar `transformers` y `peft` para aplicar un adaptador sin duplicar los 8.000 millones de pesos.
- Evaluación de riesgos de datos: al entrenarse en OpenWebText (web scrapeada sin filtrado extensivo), sirve para estudiar sesgos y toxicidad derivados de datos web brutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa ~0,1 GB; el grueso del requisito viene del modelo base Llama 3.1 8B.
- VRAM estimada para el modelo base: ~16 GB en bfloat16/float16 (p. ej. A100 40GB, H100, RTX 4090 24GB, L40S); ~8 GB con cuantización 8 bits y ~5-6 GB con cuantización 4 bits (AQLM/AWQ/QLoRA).
- Cabe en GPUs de consumo: RTX 3090/4090 (24 GB) en bfloat16/float16, y RTX 4080/4070 Ti (16 GB) o inferiores en cuantización 4 bits.
- Opciones de despliegue: `transformers` + `peft` (como en el ejemplo oficial); otras vías (vLLM, TGI, llama.cpp/Ollama) requieren fusionar antes el adaptador con el modelo base o convertir a GGUF.
- Latencia y throughput estimados: no disponibles para el adaptador; dependen del hardware y de si se sirve el modelo base fusionado.
- Para entornos sin GPU, es viable cargar el modelo base en cuantización 4 bits en CPU con `llama.cpp` tras fusionar el adaptador (no documentado por el autor).

## Comparativa con modelos similares

| Modelo | Paramed. | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| stegsoph/llama3.1-8b-openwebtext-llama3-lora-rx9sap | LoRA sobre 8B | No especificado (base 128K) | safetensors (PEFT) | No disponible | Adaptador de investigación para el paper de tokenización |
| meta-llama/Llama-3.1-8B | 8,03B | 128K tokens | safetensors nativo | Llama 3.1 Community License | Modelo base completo, instrucciones y tool calling |
| Otros LoRA de Llama 3.1 8B en HF (p. ej. adaptadores de instrucción o dominio) | LoRA sobre 8B | depende del base (128K) | safetensors (PEFT) | variable (a menudo Apache-2.0 o Llama) | Uso generalista; no orientados a este experimento |

No se han identificado en la información disponible adaptadores directamente comparables en propósito (misma investigación y mismo dataset); la comparación natural es frente al modelo base y frente a otros adaptadores LoRA genéricos sobre Llama 3.1 8B.

## Limitaciones y advertencias

- Licencia no declarada en el repo: aunque el modelo base usa la Llama 3.1 Community License, la ausencia de licencia explícita del adaptador genera ambigüedad legal para uso comercial.
- Modelo de investigación: no está orientado a producción ni se documenta su calidad en tareas estándar (razonamiento, código, seguridad).
- Sesgos de OpenWebText: el corpus procede de web scrapeada (enlaces de Reddit), sin garantías de filtrado; es esperable la presencia de sesgos, toxicidad y errores factuales.
- Alta probabilidad de alucinación por estar entrenado en texto crudo sin alineamiento (aunque no se documenta si se aplicó RLHF/DPO).
- Idiomas: solo se indica entrenamiento en OpenWebText (inglés); no hay evaluación multilingüe del adaptador.
- El adaptador no incluye los pesos del modelo base: hay que descargar `meta-llama/Llama-3.1-8B` aparte y aceptar su licencia.
- No se documentan hiperparámetros LoRA ni métricas; reproducir exactamente los resultados puede requerir consultar el repositorio de código del paper.
- El adaptador se ha de fusionar antes de servirlo en motores que no soportan PEFT nativamente (vLLM con LoRA sí lo soporta; TGI/llama.cpp requieren fusión o conversión).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stegsoph/llama3.1-8b-openwebtext-llama3-lora-rx9sap
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Paper (arXiv:2604.16037): https://arxiv.org/abs/2604.16037
- Código de entrenamiento y evaluación: https://github.com/stegsoph/stochastic-tokenisation-robustness
