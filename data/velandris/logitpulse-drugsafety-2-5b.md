# Velandris/LogitPulse-DrugSafety-2.5B

## Resumen

LogitPulse-DrugSafety-2.5B es un modelo de lenguaje decoder-only de 2.463B parametros entrenado desde cero (sin modelo base) por Velandris sobre la pila LogitPulse de Han Muyang. Su proposito es recibir el nombre de un farmaco (por ejemplo `ibuprofen` o `Advil`) o una formula quimica (`H2O`, `C6H6`) y devolver un resumen estructurado con usos, advertencias, contraindicaciones, interacciones y datos de peligrosidad GHS.

Arquitectura estilo Llama (RMSNorm, SwiGLU, RoPE) con 30 capas, dimension oculta de 2560, FFN de 6912 y 20 cabezas de atencion (20 KV heads), con una ventana de contexto de 2048 tokens y tokenizer BPE byte-level de 32.768 tokens. El checkpoint es un merge que anade 167.8M parametros de modulos R-Build v4.2 (panel critico, memoria fast-weight delta-rule y cabeza de accion CUA) que estan inicializados pero sin entrenar y no alteran la salida de texto.

Es relevante como ejemplo de prototipo de investigacion de bajo coste (~16,89 USD en 8x H100 SXM5 durante unos 37 minutos, 0.540B tokens) y por su licencia restrictiva territorial, pero el propio autor advierte de que el modelo produce con frecuencia hechos incorrectos y no debe usarse para decisiones de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-style decoder-only (RMSNorm, SwiGLU, RoPE), carga como `LlamaForCausalLM` |
| Parametros totales | 2.463B base (entrenados) + 167.8M modulos R-Build (sin entrenar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | logitpulse (LogitPulse License 1.1, `other`) |
| Formato de pesos | safetensors (shards `model-0000N-of-0000M.safetensors` + `model-rbuild.safetensors`) |

Datos adicionales de arquitectura: 30 capas, hidden 2560, FFN 6912, 20 cabezas de atencion y 20 KV heads. Tokenizer byte-level BPE de 32.768 tokens entrenado sobre la mezcla de datos, con separacion de digitos. Precision bf16.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estilo Llama entrenado desde cero, sin partir de un modelo base. Sobre el checkpoint base se anaden los modulos R-Build v4.2 (`RBuildAdaptedModel`, ruta no destructiva V4.1): un panel critico, memoria fast-weight con regla delta y una cabeza de accion CUA, con 167.8M parametros en 19 tensores almacenados bajo el prefijo `rbuild.` en `model-rbuild.safetensors`. Segun la model card, estos modulos estan recien inicializados y sin entrenar, no modifican la salida de texto y `transformers` los reporta como claves inesperadas al cargar (comportamiento esperado). El informe de conversion indica que la puerta de release paso (logits del base y del envuelto R-Build son bit-identicos).

El entrenamiento se realizo en 8x NVIDIA H100 SXM5 (spot, Spheron), una unica ejecucion de ~37 minutos y ~16,89 USD, con 0.540B tokens en 1030 pasos, 524.288 tokens por paso y secuencia de 2048. Optimizador AdamW con pico de LR 3e-4, 100 pasos de warmup, fase constante y decaimiento lineal en el ultimo 20% del tiempo (WSD), usando FSDP2, autocast bf16 y `torch.compile`. La mezcla de datos pasa de fase estable a fase de decaimiento: FineWeb-Edu 35% a 15%, abstracts de farmacologia/toxicologia de PubMed 20% a 10%, texto de etiquetas openFDA 15% a 15%, Q&A de analisis de farmacos 10% a 25% y Q&A quimica (PubChem GHS) 20% a 35%. La perdida de entrenamiento baja de 10.927 en el paso 1 (1M tokens) a 0.866 en el paso 1030 (540M tokens), pasando por 4.708 en el paso 100, 2.693 en el 250, 2.342 en el 510, 1.703 en el 770 y 0.982 en el 930.

## Capacidades

- Generacion de texto en ingles con formato estructurado tipo etiqueta de farmaco (usos, advertencias, contraindicaciones, interacciones, peligrosidad GHS).
- Analisis de farmacos por nombre generico o de marca (por ejemplo `ibuprofen`, `Advil`).
- Analisis de compuestos quimicos por formula (por ejemplo `H2O`, `C6H6`), aunque con fiabilidad baja segun el autor.
- Conversacion multi-turno mediante plantilla de chat con roles `user` y `assistant` y token de fin `<|end|>`.
- No dispone de tool calling, function calling, modo thinking, vision, audio ni capacidades de agente. Los modulos R-Build (panel critico, memoria fast-weight, cabeza CUA) existen en el checkpoint pero estan sin entrenar y no aportan capacidades funcionales.
- Multilingue: solo ingles (`en`).

## Casos de uso

- Prototipo de investigacion sobre modelos farmaco-toxicos de bajo coste: util para estudiar el efecto de mezclas de datos (openFDA, PubMed, PubChem GHS) en un modelo entrenado desde cero con presupuesto minimo, y para reproducir el pipeline de entrenamiento.
- Generacion de borradores de resumen de etiqueta para farmacos comunes en entornos de evaluacion interna: el modelo devuelve un texto con la estructura correcta (usos, advertencias, interacciones) que un revisor humano debe contrastar con DailyMed o FDA; no sirve como fuente de verdad.
- Pruebas de formato y plantilla de chat en pipelines de inferencia: permite validar integraciones con `transformers` y TGI usando el prompt `<|user|>\nAnalyze: <farmaco o formula>\n<|assistant|>\n` y el token `<|end|>`.
- Experimentos academicos sobre evaluacion de alucinacion en dominios regulados: el modelo es un caso claro de sistema que imita el formato de una etiqueta oficial pero falla en hechos (el autor documenta fallos como `H2O` devolviendo una etiqueta de insulina o `ethanol` devolviendo oleato de etanolamina).
- Banco de pruebas para comparar estrategias de cuantizacion o despliegue en GPU consumer: con 2.463B parametros en bf16 (~4,9 GB de pesos, coherente con un repo de 5,6 GB) cabe en tarjetas de gama alta.
- Estudio de licencias restrictivas y cumplimiento: sirve como caso practico para analizar restricciones territoriales de la LogitPulse License 1.1 en despliegues comerciales o de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta una evaluacion interna sobre filas de validacion reservadas de los conjuntos de analisis, con decodificacion greedy y maximo de 256 tokens nuevos, usando Token F1 (solapamiento de palabras con el resumen de referencia). El autor no incluye la cifra concreta de Token F1 y advierte explicitamente de que esas metricas sobrestiman la calidad porque muchos farmacos y compuestos aparecen en entrenamiento con otras formulaciones (nombre generico, marca, formula), por lo que miden sobre todo recall de los datos de entrenamiento y no generalizacion.

Perdida de entrenamiento reportada:

| Paso | Tokens | Perdida |
|---:|---:|---:|
| 1 | 1M | 10.927 |
| 100 | 52M | 4.708 |
| 250 | 131M | 2.693 |
| 510 | 267M | 2.342 |
| 770 | 404M | 1.703 |
| 930 | 488M | 0.982 |
| 1030 | 540M | 0.866 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,9 GB en bf16 solo para los pesos base (2.463B parametros), mas KV cache y overhead; en cuantizacion de 8 bits o 4 bits (no documentada por el autor) el peso baja a ~2,5 GB y ~1,3 GB respectivamente, aunque el modelo no publica ficheros GGUF.
- GPU recomendadas: cualquier GPU con al menos ~6-8 GB de VRAM en bf16/fp16; para entrenamiento el autor uso 8x NVIDIA H100 SXM5.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) en bf16 o fp16; en 4 GB solo con cuantizacion no oficial.
- Opciones de despliegue: `transformers` (carga directa), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`). Para vLLM la model card indica que hay que servir una vista sin `model-rbuild.safetensors` y con las entradas `rbuild.*` eliminadas del `weight_map` del indice. No se documenta soporte en llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas de tamano parecido orientadas a texto y dominio biomedico.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LogitPulse-DrugSafety-2.5B | 2.463B base + 167.8M R-Build | 2048 | LogitPulse 1.1 (restriccion territorial) | Hugging Face, safetensors | Entrenado desde cero, 0.540B tokens, dominio farmaco/quimica, ingles |
| Llama 3.2 3B | 3.2B | 128K | Llama 3.2 Community License | Hugging Face, safetensors/GGUF | Modelo generalista, multilingue, ampliamente desplegable |
| Qwen2.5 3B | 3.09B | 32K | Apache 2.0 | Hugging Face, safetensors/GGUF | Generalista, multilingue, tool calling |
| Gemma 2 2B | 2.6B | 8K | Gemma Terms of Use | Hugging Face, safetensors/GGUF | Generalista, ingles y otros idiomas |

La comparativa de rendimiento con estos modelos no esta disponible porque LogitPulse-DrugSafety-2.5B no publica resultados de benchmarks.

## Limitaciones y advertencias

- El autor declara explicitamente que es un prototipo de investigacion y no consejo medico: el modelo afirma con frecuencia hechos incorrectos (clase farmacologica equivocada, advertencias inventadas, codigos de peligro erroneos). No debe usarse para dosificacion, prescripcion, control de intoxicaciones, manipulacion de productos quimicos ni ninguna decision de seguridad.
- Entrenado con un presupuesto de computo de ~20 USD y 0.540B tokens, muy por debajo de lo que un modelo de este tamano necesita; la perdida final de 0.866 refleja sobreajuste a la mezcla de datos mas que generalizacion.
- Los modulos R-Build (167.8M parametros) estan sin entrenar y no aportan capacidades; `transformers` los reporta como claves inesperadas al cargar.
- Sesgos conocidos: no documentados por el autor; el modelo solo habla ingles y su cobertura se limita a farmacos y compuestos presentes en openFDA, PubMed y PubChem.
- Riesgo de alucinacion alto y documentado: fallos como `H2O` devolviendo una etiqueta de insulina, `ethanol` devolviendo oleato de etanolamina, `methanol` devolviendo etanol con formula incorrecta y resultados erroneos en hidroxido de sodio.
- Restriccion de licencia: la LogitPulse License 1.1 (seccion 3) no concede derechos ni permite el uso, despliegue o disponibilidad del modelo en o para personas de Estados Unidos y sus territorios, America Central, America del Sur o la Federacion Rusa. Revisar el texto completo de la licencia antes de cualquier uso comercial.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o historiales extensos.
- Requiere eliminar los tensores `rbuild.*` del indice para servir en vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/Velandris/LogitPulse-DrugSafety-2.5B
- Licencia: https://huggingface.co/Logitpulse/logitpulse-license/blob/main/LICENSE.md
- Repositorio R-Build engine: https://github.com/hanmuyang1-collab/rbuild-engine/tree/v4
- Dataset: https://huggingface.co/datasets/Logitpulse/LogitPulse-DrugSafety-Data
- Dataset PubMed: https://huggingface.co/datasets/MedRAG/pubmed
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
