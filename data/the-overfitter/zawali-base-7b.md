# The-Overfitter/Zawali-Base-7B

## Resumen

Zawali-Base-7B es un modelo de lenguaje base de tipo causal (text-generation) derivado de inception42/Jais-3-7B mediante continued pre-training (CPT) a partir del checkpoint de cooldown del modelo original. Lo desarrolla el usuario The-Overfitter y su objetivo es adaptar el modelo a dariya argelina (en escritura árabe, arabizi y situaciones de code-switching árabe/francés), manteniendo al mismo tiempo competencias en árabe estándar moderno (MSA), francés e inglés, y añadiendo texto médico (EN/FR/AR) y contenido sobre cese tabáquico.

El modelo cuenta con 8.999.178.240 parámetros totales (aproximadamente 9B) en pesos bf16 y una longitud de secuencia de entrenamiento de 4096 tokens. Se entrenó durante 1497 pasos (unos 393M tokens en una pasada) con una mezcla planificada de aproximadamente 37% dariya, 25% MSA, 11% francés, 10% inglés, 14% médico y 2% relacionado con tabaco. Es un modelo de estilo base, sin ajuste para chat ni para tool calling; el comportamiento conversacional de Jais-3 reside en su checkpoint SFT.

La relevancia actual reside en que la dariya argelina está muy poco representada en los modelos abiertos multilingües, y este modelo muestra mejoras notables en pérdida de validación sobre ese dominio (por ejemplo, de 3.458 a 2.260 nats/token en darija_podcast). No obstante, se distribuye con licencia "other", uso declarado solo para investigación, y el propio autor advierte de que la licencia de modelos derivados de Jais-3 no ha sido verificada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), derivada de Jais-3-7B |
| Parametros totales | 8.999.178.240 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se documentan cuantizaciones GGUF/4-bit) |
| Idiomas soportados | Árabe (incluye dariya argelina), francés, inglés |
| Licencia | other (uso declarado solo para investigación; licencia de derivados de Jais-3 no verificada) |
| Formato de pesos | safetensors (librería transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only heredado de Jais-3-7B, con aproximadamente 9B parámetros en bf16. El ajuste consistió en un continued pre-training de parámetros completos con AdamW de 8 bits y redondeo estocástico, learning rate constante de 1e-5 con decaimiento lineal hasta 1e-6 en los últimos 100 pasos, 262.144 tokens por paso y longitud de secuencia de 4096. Se realizaron 1497 pasos, lo que supone aproximadamente 393M tokens en una única pasada, con empaquetado de documentos `[BOS] doc [EOS]`.

La mezcla de datos planificada fue: dariya ~37% (comentarios de YouTube y transcripciones de pódcast), MSA ~25%, francés ~11%, inglés ~10%, médico ~14% (PubMed, médico francés y médico árabe) y contenido relacionado con tabaco ~2% (incluyendo guías de WHO, NICE y HAS). El autor indica que no todas las licencias de los datos de entrenamiento fueron verificadas. No se documenta el uso de RLHF ni DPO; el modelo es de estilo base.

## Capacidades

- Generación de texto autoregresiva en árabe (incluida dariya argelina en escritura árabe y arabizi), francés e inglés.
- Manejo de code-switching árabe/francés, habitual en entornos argelinos.
- Mejora en modelado de lenguaje médico en inglés, francés y árabe (pérdida de validación reducida en los conjuntos med_en, med_fr y med_ar).
- Mejora en modelado de texto relacionado con cese tabáquico (pérdida de 1.833 a 1.794 en el conjunto smoking).
- Modelo base: no incluye ajuste para chat, ni tool calling, ni function calling, ni modo de razonamiento explícito.
- No se documentan capacidades de visión, audio ni agentes multi-paso.
- Capacidad multilingüe limitada a ar, fr y en según la model card.

## Casos de uso

- Investigación en procesamiento de dariya argelina: el modelo sirve como base para experimentos de modelado de lenguaje y fine-tuning sobre un dialecto con escasa cobertura en modelos abiertos, gracias a la mejora de pérdida de validación en darija_podcast (3.458 a 2.260) y darija_youtube (4.839 a 3.921).
- Fine-tuning posterior para asistentes conversacionales en dariya: al ser un modelo base, puede adaptarse con SFT sobre diálogos para construir un chatbot en dariya o en code-switching árabe/francés.
- Procesamiento de contenido médico multilingüe en investigación: la inclusión de ~14% de datos médicos en EN/FR/AR permite experimentar con generación y análisis de texto médico en esos idiomas, siempre con supervisión experta y sin uso clínico.
- Análisis de comentarios y transcripciones de pódcast en dariya: el modelo puede emplearse para tareas de continuación de texto o scoring de lenguaje sobre contenido informal argelino (YouTube, pódcast) en investigación lingüística.
- Generación de texto sobre cese tabáquico en contextos de investigación en salud pública: los ~2% de datos sobre tabaco (guías WHO/NICE/HAS) permiten explorar generación de material informativo, con validación humana obligatoria.
- Evaluación comparativa de modelos multilingües: puede usarse como referencia en estudios sobre transferencia de idiomas de alto recurso (árabe, francés, inglés) a dialectos de bajo recurso.
- Experimentos de continued pre-training y ablaciones de mezcla de datos: el autor documenta la mezcla y los pasos, lo que facilita reproducir o extender el entrenamiento en entornos de investigación.

## Benchmarks y rendimiento

El autor publica pérdidas de validación en conjuntos pequeños dentro de la distribución, comparando el inicio del cooldown (línea base piloto) con este modelo:

| Conjunto | Inicio cooldown (nats/token) | Este modelo (nats/token) |
|---|---|---|
| darija_podcast | 3.458 | 2.260 |
| darija_youtube | 4.839 | 3.921 |
| msa | 2.825 | 2.585 |
| fr | 2.700 | 2.347 |
| en | 2.428 | 2.310 |
| med_en | 2.072 | 2.005 |
| med_fr | 1.734 | 1.610 |
| med_ar | 3.285 | 2.547 |
| smoking | 1.833 | 1.794 |

En cuanto a benchmarks downstream, solo se midieron Belebele (ar/fr/en) y ArabicMMLU en un paso intermedio (754): ArabicMMLU sin cambios respecto al cooldown, Belebele-árabe aproximadamente 2,6 puntos por debajo (calificado de borderline por el autor) y Belebele fr/en sin cambios. El checkpoint final no ha sido evaluado en benchmarks downstream.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 18 GB solo para pesos (el repositorio ocupa 18,0 GB), más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto completo de 4096 tokens.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para inferencia en bf16 con comodidad; en consumer, RTX 4090 (24 GB) puede ajustar el modelo en bf16 con margen limitado, y GPUs de 16 GB requerirían cuantización no documentada por el autor.
- No cabrá en GPUs consumer de 8-12 GB sin cuantización adicional, que el autor no ha publicado.
- Opciones de despliegue: transformers con `trust_remote_code=True` (método documentado por el autor, con `device_map="auto"` y `dtype=torch.bfloat16`). No se documentan recetas para vLLM, TGI, llama.cpp ni Ollama, y al requerir código personalizado (`custom_code`) la compatibilidad con esos motores no está garantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Zawali-Base-7B | ~9B | 4096 | ar (dariya), fr, en | other (solo investigación) | CPT de Jais-3-7B hacia dariya; sin benchmarks downstream finales |
| inception42/Jais-3-7B (modelo base) | ~7B (según nombre) | No disponible en la información | ar, fr, en | No disponible en la información | Modelo original; el autor indica que el comportamiento chat reside en su checkpoint SFT |
| Jais-3 (checkpoint SFT) | No disponible en la información | No disponible en la información | ar, fr, en | No disponible en la información | Incluye ajuste conversacional; Zawali-Base no |
| Otros modelos árabes abiertos (p. ej. familia Jais) | No disponible en la información | No disponible en la información | ar, en (según familia) | No disponible en la información | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia "other" con uso declarado solo para investigación; el autor no ha verificado la licencia de modelos derivados de Jais-3, por lo que debe tratarse como no comercial y comprobar la licencia del modelo base antes de compartir o redistribuir.
- Parte de los datos de entrenamiento son CC-BY-NC y no todas las licencias de datos fueron verificadas.
- Es un modelo base sin ajuste de chat ni tool calling; no debe esperarse comportamiento conversacional ni uso de herramientas.
- Riesgo de alucinación inherente a un modelo de lenguaje base; no es un dispositivo médico y sus salidas pueden ser incorrectas, por lo que no debe sustituir el consejo de un profesional sanitario.
- El checkpoint final no ha sido evaluado en benchmarks downstream; solo hay mediciones intermedias (paso 754) de Belebele y ArabicMMLU, con una caída de ~2,6 puntos en Belebele-árabe.
- La cobertura de dariya se basa en datos de YouTube y pódcast, lo que puede introducir sesgos de dominio y de registro informal.
- Contexto limitado a 4096 tokens, insuficiente para tareas de contexto largo.
- Solo se soportan ar, fr y en; no hay soporte documentado para otros idiomas.
- El modelo requiere `trust_remote_code=True` y código personalizado (`custom_code`), lo que implica revisar el código antes de ejecutarlo en producción.
- El repositorio tiene solo 4 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/The-Overfitter/Zawali-Base-7B
- Modelo base: https://huggingface.co/inception42/Jais-3-7B
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
