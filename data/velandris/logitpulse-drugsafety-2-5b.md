# Velandris/LogitPulse-DrugSafety-2.5B

## Resumen

LogitPulse-DrugSafety-2.5B es un modelo de lenguaje decoder-only de 2.463B parametros entrenado desde cero (sin modelo base) por el autor Velandris. Su proposito es recibir el nombre de un farmaco (por ejemplo `ibuprofen` o `Advil`) o una formula quimica (por ejemplo `H2O` o `C6H6`) y devolver un resumen estructurado de usos, advertencias, contraindicaciones, interacciones y datos de peligrosidad GHS. La arquitectura es de estilo Llama (RMSNorm, SwiGLU, RoPE) con 30 capas, hidden de 2560 y FFN de 6912, y se carga mediante `LlamaForCausalLM` de `transformers`.

El modelo se presenta explicitamente como un prototipo de investigacion. El propio autor advierte que fue entrenado con un presupuesto de computo de unos 20 dolares y solo 0.540B tokens, muy por debajo de lo que requiere un modelo de este tamano, y que frecuentemente produce hechos incorrectos: clases farmacologicas erroneas, advertencias inventadas y codigos de peligro equivocados. No debe usarse para dosificacion, prescripcion, toxicologia clinica ni decisiones de seguridad quimica.

La relevancia de esta ficha es fundamentalmente metodologica: documenta un experimento de entrenamiento desde cero con un pipeline reproducible (R-Build v4.2), un dataset propio y una licencia restrictiva con limitaciones territoriales. Es util como referencia de ingenieria de entrenamiento a bajo coste, no como herramienta de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-style decoder-only (RMSNorm, SwiGLU, RoPE), carga como `LlamaForCausalLM` |
| Parametros totales | 2.462.999.040 (2.463B base entrenados) + 167,8M de modulos R-Build (no entrenados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor no documenta cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | LogitPulse License 1.1 (license_name: logitpulse, license: other) con restricciones territoriales |
| Formato de pesos | safetensors (shards `model-0000N-of-0000M.safetensors` + `model-rbuild.safetensors`) |

Detalles adicionales de arquitectura: 30 capas, hidden size 2560, FFN 6912, 20 cabezas de atencion con 20 KV heads, tokenizer BPE byte-level de 32.768 tokens con separacion de digitos, precision bf16.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo Llama con normalizacion RMSNorm, activacion SwiGLU y embeddings posicionales rotatorios (RoPE). Sobre el checkpoint base se anaden los modulos R-Build v4.2 (panel critico, memoria de pesos rapidos con regla delta y una cabeza de accion CUA), que suman 167,8M parametros en 19 tensores almacenados bajo el prefijo `rbuild.`. Estos modulos estan inicializados de forma fresca y no entrenados, por lo que no alteran la salida de texto; `transformers` los reporta como claves inesperadas al cargar, lo cual es esperado y benigno segun el autor. Las comprobaciones de conversion indican que los logits base y los del modelo envuelto con R-Build son identicos bit a bit.

El entrenamiento se realizo desde cero en 8 GPU NVIDIA H100 SXM5 (spot, Spheron), en una unica ejecucion de unos 37 minutos y un coste aproximado de 16,89 dolares. Se procesaron 0.540B tokens en 1030 pasos con 524.288 tokens por paso y secuencia de 2048. Se uso AdamW con LR pico de 3e-4, 100 pasos de warmup, programacion WSD (constante y luego decaimiento lineal en el ultimo 20% del tiempo), FSDP2, autocast en bf16 y `torch.compile`. La mezcla de datos pasa de una fase estable a una de decaimiento: FineWeb-Edu del 35% al 15%, abstracts de farmacologia y toxicologia de PubMed del 20% al 10%, texto de etiquetas openFDA del 15% al 15%, Q&A de analisis de farmacos del 10% al 25% y Q&A quimico (GHS de PubChem) del 20% al 35%. La perdida de entrenamiento bajo de 10.927 en el paso 1 a 0.866 en el paso 1030.

## Capacidades

- Generacion de texto conversacional en formato de chat con plantilla `<|user|> ... <|assistant|> ... <|end|>`.
- Analisis de farmacos por nombre generico o de marca, devolviendo resumenes estilo etiqueta FDA (usos, advertencias, contraindicaciones, interacciones).
- Analisis de compuestos quimicos por formula o nombre, con datos de peligrosidad GHS cuando acierta.
- Capacidad de seguir un formato estructurado de salida en las respuestas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Modo thinking, vision o audio: no disponible.
- Los modulos R-Build (panel critico, memoria de pesos rapidos, cabeza de accion CUA) estan presentes pero sin entrenar, por lo que no aportan capacidades funcionales.

## Casos de uso

- Investigacion sobre entrenamiento desde cero a bajo coste: el modelo sirve como caso de estudio reproducible de un pipeline completo (tokenizer, mezcla de datos, FSDP2, WSD) con presupuesto minimo, util para comparar decisiones de ingenieria.
- Docencia sobre limitaciones de modelos pequeños: sus fallos documentados (H2O devolviendo una etiqueta de insulina, metanol devolviendo etanol) son un ejemplo didactico de por que el volumen de tokens importa.
- Pruebas de pipelines de inferencia: al cargarse con `transformers` y ser compatible con endpoints, permite validar integraciones de serving con contexto de 2048 tokens.
- Generacion de borradores de resumenes de farmacos para revision humana posterior, siempre que un farmaceutico verifique cada afirmacion contra la etiqueta oficial.
- Evaluacion de formatos de salida estructurada: sirve para probar parsers y validadores que consumen respuestas con secciones fijas.
- Benchmarking de alineacion y factualidad en dominios de alto riesgo: util para medir tasas de alucinacion en modelos pequeños entrenados con datos especializados.
- Prototipado de asistentes de quimica en entornos de investigacion cerrados, nunca para manipulacion real de sustancias.

## Benchmarks y rendimiento

El autor publica una evaluacion sobre filas de validacion reservadas de los conjuntos de analisis, con decodificacion greedy y maximo de 256 tokens nuevos, usando Token F1 (solapamiento de palabras con el resumen de referencia). El propio autor advierte que estas cifras sobrestiman la calidad porque muchos farmacos y compuestos aparecen en entrenamiento bajo otras formulaciones, por lo que miden principalmente recall y no generalizacion.

| Metrica | Valor |
|---|---|
| Token F1 (validacion, greedy, max 256 tokens) | no disponible en cifras numericas en la informacion proporcionada |
| Perdida de entrenamiento final (paso 1030) | 0.866 |
| Perdida de entrenamiento (paso 770) | 1.703 |
| Perdida de entrenamiento (paso 510) | 2.342 |

Cualitativamente, el autor documenta que farmacos comunes (ibuprofeno, warfarina, metformina, lisinopril, aspirina) producen resumenes plausibles copiados de una etiqueta FDA, mientras que compuestos simples fallan con frecuencia: `H2O` devuelve una etiqueta de insulina, `ethanol` devuelve oleato de etanolamina, `methanol` devuelve etanol con formula incorrecta y el hidroxido de sodio obtiene el codigo de peligro correcto.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5 GB para los pesos base (2.463B parametros) mas overhead de activaciones y cache KV; el repositorio completo ocupa 5,6 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,5-3 GB; en 4 bits, alrededor de 1,5-2 GB (estimaciones teoricas, no documentadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM en bf16; A100, H100 y RTX 4090 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en bf16; en GPUs de 8 GB requiere cuantizacion.
- Opciones de despliegue: `transformers` de forma nativa; para vLLM el autor indica servir una vista sin `model-rbuild.safetensors` y con las entradas `rbuild.*` eliminadas del `weight_map` del indice. Soporte de llama.cpp, Ollama o TGI no documentado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| LogitPulse-DrugSafety-2.5B | 2.463B | 2048 | LogitPulse 1.1 con restricciones territoriales | Farmacos y quimica, entrenado desde cero |
| Modelos medicos de ~2-3B basados en Llama o Qwen | ~2-3B | 4096-8192 tipicamente | variable (Llama, Apache 2.0, etc.) | Ajuste sobre base preentrenado |
| Modelos generalistas de ~3B (p. ej. familia Llama 3.2) | ~3B | 8192-128K | licencia comunitaria | Proposito general con contexto mayor |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada. La diferencia estructural clave frente a modelos medicos habituales es que este se entrena desde cero con 0.540B tokens, frente a los billones de tokens de preentrenamiento de las bases sobre las que se ajustan los competidores, lo que explica su menor factualidad.

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo afirma hechos incorrectos con frecuencia: clase farmacologica erronea, advertencias inventadas y codigos de peligro equivocados.
- Prohibido su uso para dosificacion, prescripcion, control de intoxicaciones, manipulacion de sustancias quimicas o cualquier decision de seguridad; debe consultarse la etiqueta oficial (DailyMed / FDA) o la ficha de datos de seguridad.
- Entrenado con solo 0.540B tokens, muy por debajo de lo necesario para su tamano; la perdida final de 0.866 refleja infraentrenamiento.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta ingles.
- Riesgo elevado de alucinacion en compuestos quimicos simples, con casos documentados de respuestas completamente erroneas.
- Licencia LogitPulse 1.1 con restriccion territorial (seccion 3): no se conceden derechos ni se permite el uso, despliegue o disponibilidad en Estados Unidos y sus territorios, Centroamerica, Sudamerica ni la Federacion Rusa.
- Los modulos R-Build estan sin entrenar y generan claves inesperadas al cargar con `transformers`; para vLLM hay que servir una vista sin esos tensores.
- El autor lo clasifica como prototipo de investigacion y no como producto; las cifras de evaluacion sobrestiman la calidad por solapamiento con entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Velandris/LogitPulse-DrugSafety-2.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/Velandris/LogitPulse-DrugSafety-Data
- Licencia LogitPulse: https://huggingface.co/Velandris/logitpulse-license/blob/main/LICENSE.md
- Repositorio R-Build Engine v4: https://github.com/hanmuyang1-collab/rbuild-engine/tree/v4
- Dataset MedRAG/pubmed: https://huggingface.co/datasets/MedRAG/pubmed
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
