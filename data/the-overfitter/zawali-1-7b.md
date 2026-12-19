# The-Overfitter/Zawali-1-7B

## Resumen

Zawali-1-7B es un modelo de chat experimental orientado al dariya argelino, desarrollado por The-Overfitter sobre Jais-3-7B (de inception42). Se trata de un merge en espacio de pesos entre el modelo SFT de Jais-3 y el delta de un entrenamiento continuo (CPT) sobre dariya argelino, frances, arabe, ingles y texto medico, con la formula `theta = main + 0.5 * (CPT - Cooldown)` y sin fusionar embeddings ni `lm_head`.

El objetivo declarado es servir de base para un asistente de cesacion tabaquica en Argelia con llamada a una herramienta RAG. El autor lo presenta explicitamente como un artefacto de investigacion temprana, no como un producto acabado: solo hay evidencia de perdida de validacion en texto crudo y una comprobacion heuristica de 34 prompts, sin evaluacion humana ni de modelo juez.

Es relevante por su enfoque poco comun: adaptar un modelo arabe de 9.000 millones de parametros al registro dialectal argelino (incluyendo arabizi y code-switching frances/arabe) mediante CPT completo y aritmetica de pesos, manteniendo las capacidades de chat, razonamiento y tool calling heredadas de Jais-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Jais-3-7B; detalles internos no disponibles) |
| Parametros totales | 8.999.178.240 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia usada en CPT; no se especifica el maximo de inferencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (ar), dariya argelino (arq), frances (fr), ingles (en) |
| Licencia | Otra: research-use-only |
| Formato de pesos | safetensors |
| Tamano del repositorio | 18,0 GB |
| Modelo base | inception42/Jais-3-7B, The-Overfitter/Zawali-Base-7B (relacion: merge) |
| Libreria / pipeline | transformers / text-generation |
| Requiere codigo personalizado | Si (custom_code) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Jais-3-7B, un transformer de aproximadamente 9.000 millones de parametros. El proceso de construccion tuvo dos fases. Primero, un CPT de parametros completos (sin LoRA) partiendo del checkpoint Cooldown de Jais-3-7B: pesos en bf16, AdamW de 8 bits con redondeo estocastico, tasa de aprendizaje constante de 1e-5 con decaimiento lineal hasta 1e-6 en los ultimos 100 pasos, 262.144 tokens por paso, secuencia de 4.096 y una sola pasada sobre unos 393 millones de tokens (95.852 secuencias empaquetadas con formato `[BOS] texto [EOS]`, sin plantillas de chat ni de tool calling). Segundo, un merge en espacio de pesos que suma el delta `CPT - Cooldown` al modelo SFT de Jais-3 con alpha = 0,5, redondeando el delta a bf16 antes del escalado; embeddings y `lm_head` quedan intactos (ambito "body"). Como comprobacion de procedencia, la distancia L2 relativa entre el checkpoint SFT y Cooldown es de 0,056, frente a valores cercanos a 1,4 en ejecuciones no relacionadas.

La mezcla real del corpus fue: dariya argelino 36,7 % (unos 144 millones de tokens, de `algerian-nlp/algerian-darja-corpus` y `nasrellahkharroubi/DarijaDz`, con transcripciones de podcasts y comentarios de YouTube/TikTok, equilibrados entre escritura arabe, arabizi y code-switching); arabe estandar moderno 25,3 % (unos 100 millones, de `fineweb-2` y Wikipedia arabe); frances general 11,3 % (unos 44 millones); ingles general 10,5 % (unos 40 millones, de `fineweb-edu`); texto medico 14,3 % (unos 56 millones, de `PubMedAbstractsSubset`, `PARCOMED` y `Shifaa_Arabic_Medical_Consultations` mas `TheArabicPile_Medical`); y cesacion tabaquica cerca del 1,9 % (unos 7-12 millones, con guias de la OMS, NICE NG209 y HAS, repetidas cuatro veces, mas literatura de PubMed). El autor indica que anadir ambas componentes a plena intensidad danaba el modelo, de ahi el alpha de 0,5.

## Capacidades

- Generacion de texto conversacional en arabe, dariya argelino, frances e ingles, con soporte de code-switching.
- Modo de razonamiento opcional y formato de tool calling heredados de la plantilla de chat de Jais-3.
- Uso de herramientas (tool use) segun el formato de Jais-3; pensado para llamar a una herramienta RAG.
- Conocimiento de texto medico en ingles, frances y arabe, y de guias clinicas sobre tabaquismo.
- Comprension de arabizi (arabe escrito con caracteres latinos) y de dariya en escritura arabe.
- Capacidades multilingues limitadas a los cuatro idiomas del corpus de entrenamiento.
- No se documentan capacidades de vision, audio ni agentes multi-paso verificadas.

## Casos de uso

- Asistente de cesacion tabaquica con RAG: el modelo fue construido para este proposito y puede invocar una herramienta de recuperacion con guias de la OMS, NICE y HAS incluidas en el CPT; su utilidad real en produccion esta pendiente de evaluacion.
- Chat en dariya argelino para atencion al ciudadano: puede responder en registro dialectal y en arabizi, lo que cubre un hueco que los modelos entrenados solo en arabe estandar no resuelven.
- Clasificacion y resumen de comentarios de redes sociales argelinas: el CPT incluyo comentarios de YouTube y TikTok filtrados, por lo que el modelo esta expuesto al registro informal de esas plataformas.
- Traduccion informal dariya-frances-ingles: el corpus mezcla las tres lenguas con code-switching, util para normalizar texto dialectal.
- Prototipado de asistentes medicos en frances y arabe: el 14,3 % del corpus es texto medico, aunque el modelo no esta validado clinicamente.
- Investigacion sobre aritmetica de pesos: el repo documenta formula de merge, alpha, ambito "body" y distancia L2 de procedencia, lo que sirve como caso de estudio reproducible.
- Generacion de respuestas con llamada a herramienta en pipelines de transformers: mantiene el formato de tool calling de Jais-3 y se carga con la libreria transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la unica evidencia es la perdida de validacion en texto crudo y una comprobacion heuristica de 34 prompts, sin evaluacion humana ni de modelo juez.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18 GB solo de pesos (8.999.178.240 parametros), mas cache KV; el repositorio ocupa 18,0 GB.
- En cuantizacion de 8 bits cabria en torno a 9-10 GB y en 4 bits en torno a 5-6 GB, aunque el autor no publica cuantizaciones y no se confirma compatibilidad con llama.cpp.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin cuantizar; en consumer, RTX 4090 (24 GB) es la opcion realista en bf16; GPUs de 12-16 GB requeririan cuantizacion no publicada.
- Opciones de despliegue: transformers (requiere custom_code), vLLM o TGI si aceptan el codigo personalizado; llama.cpp, Ollama y LM Studio no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Zawali-1-7B | 9.000 M | 4.096 (CPT) | ar, arq, fr, en | research-use-only | Merge CPT+SFT, sin benchmarks |
| Jais-3-7B (inception42) | ~9.000 M | No disponible | ar, en | No disponible | Modelo base; chat, razonamiento y tool calling |
| Zawali-Base-7B (The-Overfitter) | ~9.000 M | 4.096 (CPT) | ar, arq, fr, en | No disponible | Checkpoint CPT sin ajuste de chat |
| jais-3-7b-dz-sft-cpt-merge-body-a035 | ~9.000 M | 4.096 (CPT) | ar, arq, fr, en | No disponible | Mismo merge con alpha = 0,35 |

## Limitaciones y advertencias

- Artefacto de investigacion temprana: sin evaluacion humana, sin modelo juez y sin benchmarks; la calidad de respuesta no esta medida.
- Licencia research-use-only: restringe el uso comercial; revisar condiciones antes de cualquier despliegue.
- Riesgo de alucinacion elevado en ambito medico: el modelo no esta validado clinicamente y no debe usarse como sustituto de consejo profesional.
- Contexto efectivo de 4.096 tokens en el entrenamiento; no se documenta soporte para contextos mayores.
- Idiomas limitados a ar, arq, fr y en; el resto de dialectos arabes no esta cubierto.
- El merge con alpha = 0,5 se eligio porque la suma completa danaba el modelo; es esperable cierta degradacion respecto al SFT original en tareas generales.
- El corpus medico incluye `TheArabicPile_Medical` con licencia CC-BY-NC, lo que anade restricciones sobre los datos de entrenamiento.
- Requiere `custom_code` en transformers, lo que complica la portabilidad a otros runtimes.
- Sesgos conocidos: no documentados por el autor; el corpus de redes sociales puede introducir sesgos de registro informal.

## Enlaces

- Hugging Face: https://huggingface.co/The-Overfitter/Zawali-1-7B
- Modelo base Jais-3-7B: https://huggingface.co/inception42/Jais-3-7B
- Checkpoint CPT: https://huggingface.co/The-Overfitter/Zawali-Base-7B
- Variante alpha 0,35: https://huggingface.co/The-Overfitter/jais-3-7b-dz-sft-cpt-merge-body-a035
- Dataset dariya: https://huggingface.co/datasets/algerian-nlp/algerian-darja-corpus
- Dataset dariya (comentarios): https://huggingface.co/datasets/nasrellahkharroubi/DarijaDz
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset PubMed: https://huggingface.co/datasets/slinusc/PubMedAbstractsSubset
- Dataset PARCOMED: https://huggingface.co/datasets/HealthDataHub/PARCOMED
- Dataset Shifaa: https://huggingface.co/datasets/Ahmed-Selem/Shifaa_Arabic_Medical_Consultations
- Referencia arXiv citada en los tags: arxiv:2611.10224
