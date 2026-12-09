# nextgenaimx/osadia-12b-master

## Resumen

OSADÍA 12B Master es un modelo de lenguaje de 11.850 millones de parámetros desarrollado por Next GenAi Mexico S.A. de C.V., presentado como un entrenamiento desde cero (sin pesos base externos) bajo una arquitectura propia denominada OSADIA Axiom 5-Pillar. El modelo está orientado a lo que el autor llama "IA soberana", con foco declarado en español mexicano y dialectos regionales de Latinoamérica, además de inglés. Se distribuye con pesos en formato PyTorch y requiere código personalizado (`trust_remote_code=True`) para cargarse mediante `transformers`.

La propuesta técnica se articula en cinco mecanismos propietarios: modulación dinámica de RoPE (Temporal Positional Weave), separación de memoria en tres carriles (Orthogonal Memory Stream), recuperación latente integrada en las matrices de atención (Structural Retrieval Embeddings), mezcla de expertos con firmas de afinidad (Dynamic Expert Coherence) y una pasada de verificación de confianza previa a la salida (Reflective Reasoning Loop). El modelo declara una ventana de contexto de 65.536 tokens y un vocabulario de 65.536 entradas.

Su relevancia actual es limitada pero reseñable: es un ejemplo de modelo "ground-up" con licencia comunitaria propia (SOCL-1.0), no estándar, y con un corpus de entrenamiento declarado de 7,004 billones de tokens. La información pública es escasa y no se han publicado resultados de benchmarks, por lo que cualquier evaluación de calidad debe realizarse de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | OSADIAForCausalLM (Axiom Core, transformer con mecanismos propietarios: TPW, OMS, SRE, DEC, RRL) |
| Parámetros totales | 11.847.124.992 (11,85 mil millones) |
| Parámetros activos | no disponible (el autor describe DEC como mezcla de expertos, pero no publica el número de expertos ni los parámetros activos) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | español (con cobertura declarada de dialectos regionales mexicanos) e inglés |
| Licencia | sovereign-open-community-license-1.0 (SOCL-1.0, licencia propia, no estándar) |
| Formato de pesos | PyTorch (`pytorch`), con código personalizado (`custom_code`) |
| Dimensión oculta | 5.120 |
| Capas | 40 |
| Cabezas de atención | 40 query / 8 key-value (GQA) |
| Dimensión intermedia FFN | 16.384 |
| Tamaño de vocabulario | 65.536 tokens |
| Modelo base | native-osadia-axiom-ground-up (entrenamiento desde cero) |
| Corpus declarado | The Data Factory Cleanroom Corpus (7,004 billones de tokens) |

## Arquitectura y entrenamiento

El modelo se presenta como un transformer causal con cinco innovaciones propietarias agrupadas bajo el nombre "Axiom 5-Pillar". La Temporal Positional Weave (TPW) es una modulación dinámica de RoPE orientada a extender el contexto sin degradación; la Orthogonal Memory Stream (OMS) separa la memoria en tres carriles (episódica, semántica y procedimental) para preservar información factual; la Structural Retrieval Embeddings (SRE) integra recuperación latente en las matrices query-key; la Dynamic Expert Coherence (DEC) introduce mezcla de expertos con regularización de afinidad; y la Reflective Reasoning Loop (RRL) añade una pasada de verificación de confianza antes de emitir la salida. La dimensión oculta es 5.120, con 40 capas, 40 cabezas de consulta y 8 de clave-valor (atención con GQA), y una FFN de 16.384.

El autor declara un preentrenamiento desde cero sobre el corpus The Data Factory Cleanroom Corpus, con 7,004 billones de tokens, y niega explícitamente que el modelo sea un fine-tune o derivado de Qwen, Llama o Gemma. No se especifican en la información disponible la composición del dataset, la proporción de tokens por idioma, ni si se aplicaron etapas de RLHF, DPO o ajuste por instrucciones. Tampoco se detallan hiperparámetros de entrenamiento, número de GPUs, duración ni estrategia de empaquetado de secuencias. La model card advierte que los kernels genéricos de modelos causales estándar no ejecutan correctamente las capas nativas (TPW, RRL, tensores de afinidad de expertos), por lo que es obligatorio usar el motor `OSADIAForCausalLM` con `trust_remote_code=True`.

## Capacidades

- Generación de texto en español (con foco declarado en español mexicano y dialectos regionales) e inglés.
- Razonamiento multi-paso con pasada de verificación previa a la salida (Reflective Reasoning Loop), orientada según el autor a la supresión de alucinaciones.
- Separación de memoria episódica, semántica y procedimental (OMS), pensada para preservar información factual a lo largo de conversaciones largas.
- Recuperación latente integrada en la atención (SRE), que según el autor permite recuperar información del contexto sin un módulo RAG externo.
- Ventana de contexto de 65.536 tokens para conversaciones y documentos extensos.
- Mezcla de expertos con firmas de afinidad (DEC), aunque no se publican detalles de enrutamiento ni número de expertos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso orquestado: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo thinking explícito: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente en español latinoamericano: el modelo declara cobertura de dialectos regionales mexicanos y una ventana de 65.536 tokens, lo que permite gestionar conversaciones multi-turno con historial extenso y terminología local. Requiere validación previa de calidad, ya que no hay benchmarks publicados.
- Procesamiento de documentación legal o administrativa en español: con 65.536 tokens de contexto puede ingerir contratos, expedientes o normativa extensa en una sola pasada, y la separación de memoria semántica (OMS) está diseñada para preservar referencias factuales entre secciones.
- Asistentes conversacionales para mercado mexicano: el vocabulario de 65.536 entradas con cobertura Unicode y dialectos regionales busca reducir la tokenización ineficiente de expresiones locales, lo que puede traducirse en menor coste por token en producción.
- Generación de contenido editorial y marketing en español de México: adecuado para redacción de textos con registro local, siempre que se revise la salida por el riesgo de alucinación inherente a modelos sin benchmarks públicos.
- Investigación sobre arquitecturas alternativas: el modelo es un caso de estudio para investigadores interesados en mecanismos como RoPE dinámico, memoria separada por carriles o mezcla de expertos con regularización de afinidad, todos descritos pero no evaluados públicamente.
- Despliegue en entornos con requisitos de soberanía de datos: la licencia SOCL-1.0 y el discurso de "IA soberana" apuntan a organizaciones que quieren evitar dependencias de proveedores extranjeros, aunque la licencia debe revisarse jurídicamente antes de cualquier uso comercial.
- Experimentación con recuperación latente sin RAG: el mecanismo SRE podría interesar a equipos que quieran reducir la infraestructura de recuperación externa, si bien su eficacia real no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 24 GB solo para pesos (11,85 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 32-40 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 12-14 GB para pesos; en 4 bits, alrededor de 7-8 GB, aunque no se confirman formatos de cuantización soportados.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para despliegue en producción con contexto completo de 65.536 tokens; RTX 4090 (24 GB) podría alojar el modelo en cuantización de 8 o 4 bits, no en FP16 con contexto largo.
- Cabe en GPU de consumo: sí, en principio, en RTX 3090/4090 o equivalentes con 24 GB, únicamente con cuantización y contexto reducido; no hay confirmación de soporte de GGUF ni de llama.cpp.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es el único camino documentado. No hay evidencia de soporte en vLLM, TGI, llama.cpp, Ollama ni motores de inferencia estándar, y el autor advierte que los kernels genéricos producen inferencia incorrecta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OSADÍA 12B Master | 11,85 B | 65.536 | SOCL-1.0 (propia) | Hugging Face, requiere código custom | Sin benchmarks publicados; arquitectura propietaria |
| Qwen2.5-14B | 14,7 B | 32.768 (ampliable) | Apache 2.0 | Hugging Face, amplio ecosistema | Benchmarks públicos, soporte en vLLM, llama.cpp y Ollama |
| Llama 3.1 8B | 8,03 B | 131.072 | Llama 3.1 Community License | Hugging Face, ecosistema amplio | Benchmarks públicos, soporte en la mayoría de motores |
| Mistral Nemo 12B | 12,2 B | 131.072 | Apache 2.0 | Hugging Face, ecosistema amplio | Benchmarks públicos, buen soporte multilingüe |

La comparación es estructural: OSADÍA 12B Master compite en tamaño con Mistral Nemo 12B y Qwen2.5-14B, pero carece de benchmarks, de soporte en motores estándar y de una licencia reconocida por la OSI, lo que dificulta una comparación de rendimiento objetiva.

## Limitaciones y advertencias

- Ausencia total de benchmarks públicos: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones multilingües que permitan estimar la calidad real del modelo.
- Riesgo de alucinación no cuantificado: el autor declara que el Reflective Reasoning Loop suprime alucinaciones, pero no aporta métricas que lo respalden.
- Dependencia de código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor en el entorno de inferencia; debe auditarse antes de usarlo en producción.
- Incompatibilidad con motores estándar: el propio autor advierte que vLLM, llama.cpp, TGI u Ollama no ejecutan correctamente las capas nativas, lo que limita el despliegue escalable y el throughput.
- Licencia no estándar: la SOCL-1.0 es una licencia propia no revisada por la OSI; las condiciones de uso comercial, redistribución y modificación deben verificarse con asesoría jurídica antes de adoptarla.
- Idiomas limitados a español e inglés: no se declara soporte para otras lenguas, lo que restringe su uso en entornos multilingües amplios.
- Sesgos desconocidos: al estar entrenado supuestamente desde cero sobre un corpus no descrito, no se pueden evaluar sesgos de dominio, género o geopolíticos.
- Trazabilidad del entrenamiento limitada: no se detalla la composición del corpus de 7,004 billones de tokens, ni los procesos de filtrado, deduplicación o ajuste por instrucciones.
- Madurez del proyecto: 23 descargas y 0 likes en el momento de la consulta, con un único autor y sin comunidad verificable; tratar como modelo experimental.
- Fechas de creación y actualización (noviembre de 2026) posteriores a la fecha habitual de referencia; verificar la vigencia de los artefactos antes de integrarlos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/nextgenaimx/osadia-12b-master)
- [Dataset declarado: NextGenAiMX/The-Data-Factory-Cleanroom-Corpus](https://huggingface.co/datasets/NextGenAiMX/The-Data-Factory-Cleanroom-Corpus)
- [Licencia SOCL-1.0 (LICENSE.md en el repositorio)](https://huggingface.co/nextgenaimx/osadia-12b-master/blob/main/LICENSE.md)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
