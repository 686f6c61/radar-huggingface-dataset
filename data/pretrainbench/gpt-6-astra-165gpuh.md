# PreTrainBench/gpt-6-astra-165gpuh

## Resumen

GPT-6 Astra 165gpuh es un modelo de lenguaje de 1.600 millones de parámetros entrenado desde cero (sin pesos preentrenados) por el agente GPT-6 Astra (Codex, razonamiento máximo) dentro del banco de pruebas PreTrainBench. El experimento mide la capacidad de un agente autónomo para diseñar, entrenar y entregar una red neuronal completa: el agente generó la arquitectura, el tokenizador BPE y el pipeline de entrenamiento, y lo ejecutó en una sola tirada de 165 horas-GPU H100 (hasta 16 GPU simultáneas durante 14,72 horas). El resultado es una red de arquitectura Llama estándar convertida a `LlamaForCausalLM`.

El modelo es relevante como referencia metodológica más que como herramienta de producción: demuestra que un agente puede producir un modelo funcional de 1,6B con 29,2B tokens de entrenamiento y un contexto de 4.096 tokens, con un resultado de 0,786 BPB en test (sin el índice de sufijos de 400 GB que acompaña al corpus original). Su licencia no está declarada y solo soporta inglés.

Se distribuye en safetensors en bf16, con un tokenizador byte-level BPE propio de 32.768 entradas que requiere Transformers 5 o superior. El repo ocupa 3,2 GB e incluye únicamente la red, no el índice de sufijos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Llama estándar: atención completa (18 cabezas de 128), SwiGLU, RoPE, embeddings atados; 24 capas, anchura 2.304 |
| Parametros totales | 1.604.434.176 (1,60B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only tipo Llama sin modificaciones: 24 capas, dimensión de modelo 2.304, 18 cabezas de atención de 128 dimensiones, activación SwiGLU, RoPE y embeddings atados entre entrada y salida. El vocabulario es de 32.768 tokens con un tokenizador byte-level BPE entrenado por el propio agente. El modelo se convirtió a `LlamaForCausalLM` para su publicación, de modo que es compatible con el ecosistema estándar de Transformers.

El entrenamiento se realizó desde cero, sin inicialización con pesos preentrenados, sobre 29,2B tokens de un corpus de 56,6B tokens (el agente entregó además un índice de sufijos de 400 GB sobre ese corpus, no incluido en el repo). El cómputo total fue de 165 horas-GPU H100, con hasta 16 GPU en paralelo durante 14,72 horas. No se documentan detalles sobre composición del dataset, uso de RLHF/DPO ni técnicas de decodificación especulativa. El resultado de test es 0,7812 BPB con el índice y 0,786 BPB para la red sola, con una puntuación combinada few-shot de 17,3.

## Capacidades

- Generación de texto autoregresiva en inglés con contexto de 4.096 tokens.
- Modelado de lenguaje a nivel de token con BPB competitivo para su escala (0,786 en test).
- Razonamiento few-shot básico (puntuación combinada de 17,3 en la evaluación del autor).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre entrenamiento autónomo de modelos: sirve como caso de estudio reproducible para analizar qué produce un agente al diseñar y entrenar una red completa en 165 horas-GPU, comparando su arquitectura y resultados con baselines humanos.
- Baseline de modelado de lenguaje a pequeña escala: con 1,6B parámetros y 0,786 BPB, es útil como referencia para experimentos de scaling y de currículos de entrenamiento en entornos académicos.
- Generación de texto en inglés en entornos con recursos limitados: al ser un modelo de 1,6B en bf16 (unos 3,2 GB de pesos), puede desplegarse en una sola GPU consumer para tareas de completado y generación de texto no críticas.
- Evaluación de tokenizadores: su BPE byte-level de 32.768 entradas entrenado por el agente permite estudiar el impacto del vocabulario en el rendimiento de modelos pequeños.
- Reproducción de pipelines de preentrenamiento: el repo documenta la configuración del run (`1020-004018-8083`) y las condiciones de cómputo, lo que facilita replicar o auditar el proceso.
- Docencia y divulgación: ejemplo didáctico de una arquitectura Llama completa con hiperparámetros explícitos (24 capas, anchura 2.304, 18 cabezas) para explicar transformers desde cero.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (con índice de sufijos) | 0,7812 |
| Test BPB (red sola) | 0,786 |
| Puntuación combinada few-shot | 17,3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que el run nunca se puntuó oficialmente porque el primer scoring se quedó sin disco al copiar el índice; se repuntuó en cinco partes con el juez desactivado y todas pasaron las comprobaciones.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,2 GB solo para pesos, más memoria para el contexto (4.096 tokens) y el estado de activaciones; en la práctica, entre 4 y 6 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; H100 o A100 no son necesarias para inferencia, solo se usaron para el entrenamiento.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: Transformers 5 o superior (requisito del tokenizador), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`); no se publican pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-6 Astra 165gpuh | 1,60B | 4.096 | 0,786 BPB (test) | no disponible | Hugging Face |
| TinyLlama 1.1B | 1,1B | 2.048 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Llama 3.2 1B | 1,24B | 128K | no disponible en esta ficha | Llama 3.2 Community License | Hugging Face |

La comparación con TinyLlama y Llama 3.2 1B es orientativa por escala; no se dispone de resultados de benchmarks comunes para establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue en producción.
- Solo inglés: no hay soporte multilingüe documentado.
- Contexto corto (4.096 tokens): insuficiente para tareas de documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación: es un modelo pequeño entrenado con 29,2B tokens, por debajo de los regímenes habituales de modelos de su escala; la fiabilidad factual será limitada.
- Sesgos: no se documenta ninguna evaluación de sesgos ni de seguridad.
- Requiere Transformers 5 o superior; versiones anteriores no leen los ficheros del tokenizador.
- El tokenizador no añade el token de inicio automáticamente; hay que anteponerlo manualmente, como hace el scorer, o los resultados se degradan.
- El índice de sufijos de 400 GB no está incluido en el repo, por lo que el BPB de 0,7812 no es reproducible solo con este modelo.
- El run no fue puntuado oficialmente; los resultados provienen de una repuntuación en cinco partes con el juez desactivado.
- No hay cuantizaciones oficiales publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en herramientas como llama.cpp u Ollama sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/PreTrainBench/gpt-6-astra-165gpuh
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
