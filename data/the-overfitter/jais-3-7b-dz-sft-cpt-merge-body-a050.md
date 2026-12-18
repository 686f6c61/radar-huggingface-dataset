# The-Overfitter/jais-3-7b-dz-sft-cpt-merge-body-a050

## Resumen

Zawali-1-7B (publicado en el repositorio `The-Overfitter/jais-3-7b-dz-sft-cpt-merge-body-a050`) es un modelo de chat experimental orientado al darija argelino, construido sobre Jais-3-7B de Inception42 mediante una fusión en el espacio de pesos. El autor combina el checkpoint SFT de Jais-3 (`main`) con el delta de un entrenamiento continuado (CPT) sobre darija argelino, frances, arabe, ingles y texto medico, aplicando la formula `θ = main + 0.5 · (CPT − Cooldown)` y dejando sin fusionar los embeddings y la `lm_head` (alcance "body").

El objetivo declarado es servir de base para un asistente de cesacion tabaquica para usuarios en Argelia que invoca una herramienta RAG. Se trata de un artefacto de investigacion temprana: el autor indica explicitamente que no existe evaluacion humana ni por modelo juez de la calidad de las respuestas, y que no se ha ejecutado ningun benchmark sobre el modelo fusionado. La evidencia disponible se limita a la perdida de validacion en texto bruto y una comprobacion heuristica de 34 prompts.

Los metadatos del Hub declaran 8.999.178.240 parametros de pesos completos (es decir, un 7B en nomenclatura comercial) y un tamano de repositorio de 18,0 GB. La licencia es `research-use-only` (etiqueta `other`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Jais-3 (etiqueta `k2_horizon` en el Hub); detalles internos de capas no disponibles |
| Parametros totales | 8.999.178.240 (~9,0B segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento CPT; contexto maximo de inferencia no disponible |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en safetensors (bf16) |
| Idiomas soportados | Arabe (ar), darija argelino (arq), frances (fr), ingles (en); el autor menciona tambien arabizi |
| Licencia | `research-use-only` (campo `license: other`, `license_name: research-use-only`) |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |
| Modelo base | `inception42/Jais-3-7B` (SFT) y `The-Overfitter/Zawali-Base-7B` (CPT), relacion `merge` |
| Tamano del repositorio | 18,0 GB |
| Descargas / likes | 414 descargas, 2 likes |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Jais-3-7B, un transformer decoder-only. No se documentan en la informacion disponible innovaciones de atencion, decodificacion especulativa ni mecanismos híbridos especificos de esta variante.

El proceso de construccion tiene tres etapas. Primero, un entrenamiento continuado (CPT) de parametros completos, sin LoRA, sobre el checkpoint Jais-3-7B *Cooldown*: pesos en bf16, AdamW de 8 bits con redondeo estocastico, tasa de aprendizaje constante de 1e-5 con decaimiento lineal hasta 1e-6 en los ultimos 100 pasos, 262.144 tokens por paso, longitud de secuencia 4.096 y una pasada unica sobre aproximadamente 393M tokens (95.852 secuencias empaquetadas con formato `[BOS] texto [EOS]`, sin plantillas de chat ni de tool calling). La composicion realizada fue: darija argelino 36,7% (~144M tokens, de `algerian-nlp/algerian-darja-corpus` y `nasrellahkharroubi/DarijaDz`), arabe estandar moderno 25,3% (~100M), frances 11,3% (~44M), ingles 10,5% (~40M), medico 14,3% (~56M, con PubMed, PARCOMED y corpus medicos arabes) y cesacion tabaquica ~1,9% (~7-12M, con guias WHO 2024, NICE NG209 y HAS repetidas 4 veces).

Segundo, la fusion: el delta `CPT − Cooldown` se redondea a bf16 antes de escalarlo, se suma a los pesos SFT con α = 0,5 y el resultado se redondea a bf16; embeddings y `lm_head` no se fusionan. Tercero, una comprobacion de procedencia: la distancia L2 relativa entre el checkpoint SFT y Cooldown es 0,056 (ejecuciones no relacionadas se situan cerca de 1,4), lo que respalda la premisa de que el modelo SFT desciende de Cooldown. El autor senala que aplicar ambos componentes a fuerza completa degradaba el modelo, de ahi el factor 0,5.

## Capacidades

- Generacion de texto conversacional en arabe, darija argelino (incluido arabizi), frances e ingles, con soporte de cambio de codigo.
- Modo de razonamiento opcional y plantilla de chat heredados de Jais-3, con etiquetas think.
- Soporte de tool calling / function calling en el formato de Jais-3, pensado para invocar una herramienta RAG.
- Conocimiento de dominio medico y de cesacion tabaquica adquirido en el CPT (guia WHO, NICE, HAS y literatura PubMed).
- Uso en agentes multi-paso: no verificado; el autor no reporta evaluaciones de razonamiento multi-paso.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de cesacion tabaquica con RAG en Argelia: el modelo esta disenado para responder consultas en darija o frances e invocar una herramienta de recuperacion sobre guias clinicas (WHO, NICE, HAS) antes de contestar, gracias a su formato de tool calling y al 14,3% de texto medico del CPT.
- Atencion al paciente en lengua materna: conversaciones multi-turno en darija argelino escrito en caracteres arabes o arabizi, un registro poco cubierto por modelos generalistas, con la ventana de 4.096 tokens del entrenamiento como limite practico.
- Traduccion y normalizacion darija-frances-arabe: el corpus CPT incluye un 36,7% de darija y un 11,3% de frances, lo que permite tareas de reformulacion entre registros, siempre con validacion humana por tratarse de un artefacto de investigacion.
- Clasificacion y triaje de mensajes de salud: etiquetado de consultas entrantes (sintomas, consumo de tabaco, peticiones de informacion) en flujos de atencion primaria, usando el modelo como componente de un pipeline con salida estructurada.
- Generacion de material divulgativo sanitario: borradores de folletos o respuestas frecuentes en darija y frances a partir de las guias incluidas en el entrenamiento, con revision clinica obligatoria.
- Investigacion sobre fusion de pesos: el repositorio documenta una metodologia reproducible (delta CPT, α = 0,5, alcance "body", comprobacion de procedencia con distancia L2) util para estudiar tecnicas de model merging en modelos multilingues.
- Evaluacion comparativa de adaptacion dialectal: como punto de partida para medir hasta que punto un CPT de ~393M tokens mejora el darija frente al Jais-3 SFT original, dado que el autor publica una variante con α = 0,35.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay evaluacion humana ni por modelo juez de la calidad de las respuestas, y que no se ha ejecutado ningun benchmark sobre el modelo fusionado; la unica evidencia reportada es la perdida de validacion en texto bruto y una comprobacion heuristica de 34 prompts.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18 GB solo para pesos (8,999B parametros), mas memoria para la cache KV; en la practica se recomienda al menos 24 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 9-10 GB de pesos; en 4 bits, alrededor de 5-6 GB, siempre que la arquitectura `custom_code` sea compatible con el motor de cuantizacion elegido.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin restricciones; RTX 4090 (24 GB) para bf16 con secuencias moderadas o para cuantizacion de 8 bits.
- GPU de consumo: cabe en RTX 3090/4090 en cuantizacion de 8 o 4 bits; en tarjetas de 12 GB solo con cuantizacion de 4 bits y contexto reducido.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el repositorio usa `custom_code`); vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zawali-1-7B (`jais-3-7b-dz-sft-cpt-merge-body-a050`) | ~9,0B | 4.096 (entrenamiento) | Chat + darija argelino + medico, fusion de pesos | research-use-only | Hugging Face, 414 descargas |
| `inception42/Jais-3-7B` | ~7B (no confirmado en la informacion) | No disponible | Base SFT de Jais-3, arabe/ingles | No disponible | Hugging Face, modelo base |
| `The-Overfitter/Zawali-Base-7B` | No disponible | 4.096 (entrenamiento CPT) | Checkpoint CPT sin ajuste de chat ni herramientas | No disponible | Hugging Face, modelo base |
| `The-Overfitter/jais-3-7b-dz-sft-cpt-merge-body-a035` | No disponible | 4.096 (entrenamiento) | Misma fusion con α = 0,35 | No disponible | Hugging Face, variante del autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion temprana: sin evaluacion humana, sin modelo juez y sin benchmarks; no debe desplegarse en produccion sin una evaluacion propia.
- Licencia `research-use-only`: el uso comercial no esta permitido segun la declaracion del autor; ademas, el corpus CPT incluye fuentes con licencias restrictivas (TheArabicPile_Medical CC-BY-NC, WHO CC BY-NC-SA 3.0 IGO), lo que anade incertidumbre sobre la redistribucion y el uso.
- Riesgo de alucinacion en dominio medico: el modelo puede generar afirmaciones clinicas incorrectas; el diseno previsto exige una herramienta RAG y supervision profesional.
- Cobertura dialectal desigual: el darija se entreno con ~144M tokens de comentarios y transcripciones, con calidad variable y posible ruido; el arabe estandar y el frances se incluyeron en parte para evitar regresiones.
- Contexto limitado a 4.096 tokens en el entrenamiento; el comportamiento mas alla de esa longitud no esta documentado.
- La fusion con α = 0,5 degradaba el modelo a fuerza completa segun el autor, lo que sugiere sensibilidad al coeficiente y posibles interferencias entre el comportamiento de chat y el conocimiento del CPT.
- Requiere `trust_remote_code=True` en transformers por el uso de `custom_code`, con el riesgo de seguridad que implica ejecutar codigo del repositorio.
- Idiomas declarados: ar, arq, fr y en; el rendimiento fuera de esos idiomas no esta medido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/The-Overfitter/jais-3-7b-dz-sft-cpt-merge-body-a050
- Modelo base SFT: https://huggingface.co/inception42/Jais-3-7B
- Checkpoint CPT del autor: https://huggingface.co/The-Overfitter/Zawali-Base-7B
- Variante con α = 0,35: https://huggingface.co/The-Overfitter/jais-3-7b-dz-sft-cpt-merge-body-a035
- Dataset darija argelino: https://huggingface.co/datasets/algerian-nlp/algerian-darja-corpus
- Dataset DarijaDz: https://huggingface.co/datasets/nasrellahkharroubi/DarijaDz
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- PubMed Abstracts Subset: https://huggingface.co/datasets/slinusc/PubMedAbstractsSubset
- PARCOMED: https://huggingface.co/datasets/HealthDataHub/PARCOMED
- Shifaa Arabic Medical Consultations: https://huggingface.co/datasets/Ahmed-Selem/Shifaa_Arabic_Medical_Consultations
- Referencia arXiv citada en los tags: arxiv:2611.10224 (no verificada en la informacion disponible)
