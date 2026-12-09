# nextgenaimx/osadia-7b-pro

## Resumen

OSADÍA 7B Pro es un modelo de lenguaje de 6.812 millones de parámetros desarrollado por Next Gen AI Mexico (The Data Factory México), presentado como un entrenamiento desde cero ("ground-up pretraining") sin pesos base externos. El modelo se construye sobre una arquitectura propietaria denominada "Axiom 5-Pillar Neural Core", implementada en el módulo `osadia_core.py` y expuesta a través de la clase `OSADIAForCausalLM`. Está orientado explícitamente al español mexicano y a contextos de Latinoamérica, con un tokenizador de 65.536 entradas que el autor declara cubrir dialectos regionales.

La propuesta diferencial del modelo es la "soberanía" tecnológica: pesos nativos, licencia comunitaria propia (SOCL-1.0) y un corpus de entrenamiento certificado de 7,004 billones de tokens (The Data Factory Cleanroom Corpus). La arquitectura incorpora cinco mecanismos declarados por el autor: modulación temporal de RoPE (TPW), separación de memoria en tres carriles (OMS), retrieval latente integrado en las matrices query-key (SRE), un esquema de mezcla de expertos con firmas de afinidad (DEC) y un bucle de verificación previo a la salida (RRL).

Es relevante para quienes evalúan modelos de dominio hispanohablante con despliegue controlado y para investigadores interesados en arquitecturas alternativas a la familia Llama/Qwen. Sin embargo, el modelo exige `trust_remote_code=True` y no es compatible con kernels de inferencia genéricos, lo que condiciona fuertemente su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OSADIAForCausalLM (Axiom 5-Pillar Neural Core): transformer causal con TPW, OMS, SRE, DEC y RRL |
| Parametros totales | 6.812.459.008 (6,81 mil millones) |
| Parametros activos | no disponible (el autor describe DEC como esquema de mezcla de expertos, pero no publica el número de parámetros activos) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (la model card no especifica formatos ni métodos soportados) |
| Idiomas soportados | es (con foco en español mexicano), en |
| Licencia | sovereign-open-community-license-1.0 (SOCL-1.0) |
| Formato de pesos | no disponible (la model card solo muestra carga vía `transformers` con `trust_remote_code=True`; no se confirma safetensors ni GGUF) |

Dimensiones adicionales declaradas: hidden dimension 4096, 32 capas, 32 cabezas de query y 8 de key/value, dimensión intermedia de FFN 14336, vocabulario de 65.536 tokens.

## Arquitectura y entrenamiento

El modelo se basa en un transformer causal con atención multi-cabeza (32 Q / 8 KV, lo que implica grouped-query attention) y FFN de 14336. Sobre esa base, el autor superpone cinco mecanismos: TPW (modulación dinámica de RoPE dependiente del tiempo para expandir contexto sin degradación), OMS (tres carriles de memoria episódica, semántica y procedimental), SRE (retrieval latente integrado en las matrices de atención query-key), DEC (mezcla de expertos con firmas de afinidad aprendidas y regularización) y RRL (pasada de verificación de confianza antes de emitir la salida, orientada a suprimir alucinaciones). La model card no detalla la formulación matemática de ninguno de estos mecanismos ni publica código más allá de la referencia a `osadia_core.py`.

El entrenamiento se declara como pretraining nativo desde cero sobre The Data Factory Cleanroom Corpus, con 7,004 billones de tokens certificados. No se especifica la composición del dataset, la mezcla de idiomas, ni si hubo fases de SFT, RLHF o DPO. Tampoco se documentan el número de GPUs, las horas de cómputo ni la estrategia de paralelización. La información sobre innovaciones técnicas (decodificación especulativa, atención lineal, etc.) no está disponible más allá de los cinco pilares citados.

## Capacidades

- Generación de texto causal en español (con énfasis en español mexicano) e inglés.
- Razonamiento multi-paso declarado mediante el bucle de razonamiento reflexivo (RRL), que actúa como verificación previa a la salida.
- Manejo de contexto largo: ventana de 32.768 tokens soportada por la modulación temporal de RoPE (TPW).
- Memoria estructurada en tres carriles (episódica, semántica, procedimental) según el diseño OMS, orientada a preservar permanencia factual.
- Retrieval latente nativo a través de SRE, integrado en la atención en lugar de un módulo externo.
- Mezcla de expertos (DEC) con firmas de afinidad, lo que en teoría permite especialización por dominio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no documentadas más allá del RRL.
- Visión, audio o modalidades adicionales: no disponibles.
- Modo "thinking" explícito: no disponible.

## Casos de uso

- Atención al cliente en español mexicano: el tokenizador de 65.536 entradas y el foco declarado en dialectos regionales permiten gestionar conversaciones multi-turno con 32.768 tokens de contexto, útil para historiales largos de soporte.
- Procesamiento de documentos legales o administrativos en Latinoamérica: la ventana de contexto larga y la memoria semántica (OMS) facilitan el resumen y la extracción de cláusulas en contratos extensos.
- Asistentes de dominio público con despliegue soberano: la licencia SOCL-1.0 y los pesos nativos permiten a organizaciones que exigen control total sobre la cadena de custodia del modelo desplegarlo sin dependencias de terceros.
- Generación de contenido localizado: redacción de textos con variantes dialectales mexicanas para marketing, medios o educación, aprovechando el vocabulario Unicode completo declarado.
- Investigación en arquitecturas alternativas: el Axiom Core sirve como banco de pruebas para estudiar TPW, SRE o DEC frente a transformers estándar, siempre que se acepte el coste de mantener kernels propios.
- Sistemas de recuperación aumentada (RAG) con retrieval nativo: SRE integra la recuperación en la atención, lo que puede reducir la latencia frente a pipelines RAG con vector store externo, aunque requiere validación empírica.
- Moderación o verificación factual asistida: el bucle RRL está diseñado para suprimir alucinaciones, lo que lo hace candidato a tareas de revisión, siempre con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 13,6 GB solo para pesos (6,81 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16-24 GB.
- Cuantización: no se documentan formatos soportados (GGUF, AWQ, GPTQ, bitsandbytes). Al requerir `trust_remote_code` y kernels nativos, la cuantización estándar puede no ser directamente aplicable.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, una RTX 4090 (24 GB) o A100/H100 serían candidatas en BF16, pero la compatibilidad con kernels genéricos no está garantizada.
- Cabe en GPU de consumo: probablemente en una RTX 4090 o RTX 3090 (24 GB) en BF16, siempre que los kernels nativos funcionen; no confirmado por el autor.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es el único método documentado. vLLM, llama.cpp, Ollama y TGI no están confirmados y, según el aviso del autor, los motores externos genéricos "estropearán la inferencia" al no poder ejecutar TPW, RRL ni los tensores de afinidad de expertos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| OSADÍA 7B Pro | 6,81 B | 32.768 | SOCL-1.0 (propietaria comunitaria) | Solo `transformers` con código remoto | Arquitectura nativa, sin benchmarks publicados |
| Llama 3.1 8B | 8 B | 128.000 | Llama 3.1 Community License | vLLM, llama.cpp, Ollama, TGI | Ecosistema amplio, benchmarks públicos |
| Qwen2.5 7B | 7,6 B | 32.768 (128K en variantes) | Apache 2.0 | vLLM, llama.cpp, Ollama, TGI | Fuerte en multilingüe y código |
| Mistral 7B v0.3 | 7,2 B | 32.768 | Apache 2.0 | vLLM, llama.cpp, Ollama, TGI | Referencia eficiente en su clase |

La comparación directa de rendimiento no es posible: OSADÍA 7B Pro no publica resultados de MMLU, HumanEval, GSM8K ni evaluaciones multilingües. Frente a las alternativas, su principal desventaja es la ausencia de soporte en motores de inferencia estándar y de benchmarks verificables; su ventaja declarada es el control soberano y la especialización en español mexicano.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia empírica de calidad, razonamiento o fidelidad factual frente a modelos comparables.
- Compatibilidad restringida: el autor advierte que ejecutar los pesos en kernels causales genéricos "estropeará la inferencia"; solo `transformers` con `trust_remote_code=True` está soportado, lo que limita vLLM, llama.cpp, Ollama y TGI.
- Riesgo de seguridad por código remoto: `trust_remote_code=True` ejecuta código arbitrario del repositorio; conviene auditar `osadia_core.py` antes de usarlo en producción.
- Licencia SOCL-1.0: es una licencia propia ("other") cuyos términos no se detallan en la información disponible; es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial.
- Sesgos: no documentados. El foco en español mexicano puede introducir sesgo dialectal y menor cobertura de otras variantes del español.
- Alucinación: el autor declara que RRL la suprime, pero no aporta métricas; debe asumirse riesgo estándar y validar con evaluación propia.
- Idiomas: solo es y en declarados; sin datos de rendimiento en otras lenguas.
- Contexto: 32.768 tokens declarados, sin evaluación publicada de degradación en el extremo de la ventana.
- Madurez: 24 descargas y 0 likes en el momento de la ficha; ecosistema y comunidad prácticamente inexistentes, lo que reduce el soporte y la validación independiente.
- Procedencia del entrenamiento: se declaran 7,004 billones de tokens "certificados", pero no se publica composición, filtrado ni procedencia detallada del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nextgenaimx/osadia-7b-pro
- Dataset declarado: https://huggingface.co/datasets/NextGenAiMX/The-Data-Factory-Cleanroom-Corpus
- Licencia (referenciada en la model card): LICENSE.md dentro del repositorio del modelo
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada
