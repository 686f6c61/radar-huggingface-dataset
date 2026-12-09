# nextgenaimx/osadia-1.5b-edge

## Resumen

OSADÍA 1.5B Edge es un modelo de generación de texto de 1.258 millones de parámetros desarrollado por Next Gen AI Mexico (The Data Factory México), presentado como un entrenamiento desde cero sin pesos base de terceros. Se construye sobre la que el autor denomina arquitectura Axiom de cinco pilares (`OSADIAForCausalLM`), con mecanismos propios de posición temporal, memoria ortogonal, retrieval latente, mezcla de expertos y un bucle de razonamiento reflexivo previo a la salida. El modelo se posiciona explícitamente como una alternativa de "IA soberana" orientada al español mexicano y a Latinoamérica.

La propuesta diferencial es la independencia de arquitecturas establecidas (Qwen, Llama, Gemma) y la incorporación de un vocabulario de 65.536 tokens con cobertura declarada de dialectos regionales mexicanos. Sin embargo, la ventana de contexto es reducida (2048 tokens) y el modelo requiere `trust_remote_code=True` con código propio, lo que limita su portabilidad a motores de inferencia genéricos.

Es relevante ahora por su enfoque en soberanía lingüística y por su licencia comunitaria propia (SOCL-1.0), aunque su adopción real es todavía muy limitada (25 descargas, 0 likes en el momento de la consulta).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | OSADIA Axiom 5-Pillar (`OSADIAForCausalLM`), transformer causal con mecanismos propietarios (TPW, OMS, SRE, DEC, RRL) |
| Parámetros totales | 1.258.409.544 (1,26 mil millones) |
| Parámetros activos | no disponible (el autor menciona mezcla de expertos, pero no publica el recuento de parámetros activos) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | no disponible (el repo incluye pesos en formato nativo; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | es (con foco en español mexicano), en |
| Licencia | sovereign-open-community-license-1.0 (SOCL-1.0) |
| Formato de pesos | safetensors / pesos PyTorch con `custom_code` (requiere `trust_remote_code=True`) |

Dimensiones adicionales declaradas: dimensión oculta 1536, 24 capas, 12 cabezas de consulta y 4 de clave/valor (GQA), dimensión FFN intermedia 4096, vocabulario de 65.536 tokens.

## Arquitectura y entrenamiento

El modelo se basa en una pila transformer causal con cinco mecanismos propietarios: Temporal Positional Weave (modulación dinámica de RoPE para expansión de contexto), Orthogonal Memory Stream (separación de memoria episódica, semántica y procedimental), Structural Retrieval Embeddings (retrieval latente integrado en las matrices query-key), Dynamic Expert Coherence (mezcla de expertos con firmas de afinidad y regularización) y Reflective Reasoning Loop (pasada de verificación de confianza antes de emitir la salida). El autor advierte que ejecutar los pesos en motores causales genéricos sin las capas Axiom nativas degrada la inferencia.

El entrenamiento se declara como pretraining desde cero sobre el corpus "The Data Factory Cleanroom Corpus", con 7,004 billones de tokens certificados según la model card. No se documentan detalles sobre composición del dataset, mezcla de idiomas, uso de RLHF/DPO, ni hiperparámetros de entrenamiento. Tampoco se publican datos sobre el proceso de alineación ni evaluaciones de seguridad.

## Capacidades

- Generación de texto causal en español (con foco en español mexicano) e inglés.
- Razonamiento de un solo turno con ventana de 2048 tokens.
- Cobertura de vocabulario ampliada (65.536 tokens) con declaración de dialectos regionales mexicanos.
- Mecanismo interno de verificación de confianza (Reflective Reasoning Loop) orientado a suprimir alucinaciones, según el autor.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible.

## Casos de uso

- Generación de texto en español mexicano para contenidos editoriales y marketing local: el vocabulario ampliado y la cobertura dialectal declarada permiten producir textos con registro regional, dentro del límite de 2048 tokens por generación.
- Asistentes conversacionales de dominio acotado: al tener contexto corto, encaja en flujos de respuesta breve (atención al cliente FAQ, respuestas de soporte de primer nivel) donde no se requiere memoria larga.
- Experimentación en investigación sobre arquitecturas alternativas: útil para estudiar los mecanismos Axiom (TPW, OMS, SRE, DEC, RRL) en un modelo pequeño y desplegable en una sola GPU.
- Prototipado de "IA soberana" para administraciones o empresas latinoamericanas que priorizan licencia y procedencia local frente a modelos de grandes laboratorios.
- Clasificación y etiquetado de texto en español dentro de pipelines de datos: generación de resúmenes cortos, extracción de entidades o reescritura de fragmentos.
- Fine-tuning ligero sobre dominio específico: con 1,26 B de parámetros es viable ajustar en una GPU de 24 GB con cuantización o LoRA, aunque la arquitectura propietaria exige mantener el código nativo.
- Educación y demos locales: despliegue en estaciones de trabajo sin dependencia de la nube, dado el tamaño reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 2,5 GB solo de pesos; en fp32, unos 5 GB. El repo ocupa 5,1 GB, coherente con pesos en precisión alta.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; RTX 3060/4060, RTX 4090, A10, L4 o superiores.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y GPUs equivalentes con 8 GB o más.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (obligatorio por el código nativo). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el autor advierte que motores causales genéricos pueden producir inferencia incorrecta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OSADÍA 1.5B Edge | 1,26 B | 2048 | SOCL-1.0 (propietaria) | Hugging Face, requiere código nativo |
| Qwen2.5-1.5B | 1,54 B | 32.768 | Apache 2.0 | Hugging Face, amplio ecosistema |
| SmolLM2-1.7B | 1,7 B | 8192 | Apache 2.0 | Hugging Face, compatible con llama.cpp/vLLM |
| Gemma 2 2B | 2,6 B | 8192 | Gemma Terms of Use | Hugging Face, ecosistema amplio |

No se dispone de datos de rendimiento comparativo para OSADÍA 1.5B Edge; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Ventana de contexto muy corta (2048 tokens) frente a alternativas contemporáneas de tamaño similar (8K-32K), lo que limita tareas de documento largo y conversaciones multi-turno extensas.
- Dependencia de `trust_remote_code=True` y de código propietario: no es ejecutable en motores estándar (llama.cpp, vLLM, TGI) sin adaptación, lo que encarece el despliegue en producción.
- Ausencia total de benchmarks publicados; no hay evidencia independiente de calidad, razonamiento ni robustez.
- Riesgo de alucinación no cuantificado: el autor declara un bucle de verificación (RRL), pero no aporta métricas.
- Sesgos potenciales no documentados: el entrenamiento se centra en español mexicano, lo que puede infrarepresentar otras variantes del español y reducir calidad en registro formal o técnico.
- Licencia SOCL-1.0 propietaria: las condiciones de uso comercial no están resumidas en la información disponible; es necesario revisar `LICENSE.md` antes de integrar en producto.
- Adopción muy baja (25 descargas, 0 likes) y ecosistema inexistente: sin comunidad, sin herramientas de terceros, sin soporte más allá del autor.
- Afirmaciones del autor no verificables de forma independiente (entrenamiento desde cero, 7,004 T tokens, mecanismos novedosos) que deben tomarse con cautela hasta que existan evaluaciones externas.

## Enlaces

- Hugging Face: https://huggingface.co/nextgenaimx/osadia-1.5b-edge
- Dataset declarado: https://huggingface.co/datasets/NextGenAiMX/The-Data-Factory-Cleanroom-Corpus
- Licencia (referenciada en la model card): LICENSE.md dentro del repositorio del modelo
- Paper, blog o repositorio adicional: no disponible en la información proporcionada
