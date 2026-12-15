# The-Overfitter/jais-3-7b-dz-cpt

## Resumen

jais-3-7b-dz-cpt es un modelo de lenguaje de tipo base derivado de inception42/Jais-3-7B mediante preentrenamiento continuado (continued pre-training, CPT) orientado al darija argelino, en escritura arabe, arabizi y situaciones de code-switching frances-arabe. Lo desarrolla el usuario The-Overfitter y se publica en Hugging Face bajo la libreria transformers con pesos en safetensors.

El modelo conserva el conocimiento de arabe estandar moderno (MSA), frances e ingles del checkpoint original y anade texto medico en ingles, frances y arabe, ademas de contenido sobre cesacion tabaquica. Segun el autor, se trata de un checkpoint de tipo base sin ajuste para chat ni tool calling; el comportamiento conversacional de la familia Jais-3 reside en su checkpoint SFT.

El entrenamiento fue de parametros completos en bf16 con AdamW de 8 bits, aproximadamente 393 millones de tokens en una sola pasada y una longitud de secuencia de 4096. Es relevante porque cubre un hueco poco atendido: el darija argelino con mezcla de idiomas y dominios medicos, aunque su licencia y verificacion de datos presentan caveats importantes para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Jais-3, codigo personalizado k2_horizon) |
| Parametros totales | 8.999.178.240 (~9.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens durante el entrenamiento; no se especifica ventana extendida |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; cuantizacion GGUF/4-bit no documentada) |
| Idiomas soportados | Arabe (ar), frances (fr), ingles (en), con foco en darija argelino |
| Licencia | other (uso solo para investigacion; licencia derivada de Jais-3 no verificada por el autor) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 18,0 GB |
| Modelo base | inception42/Jais-3-7B |
| Libreria | transformers (requiere trust_remote_code) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Jais-3, un transformer decoder-only con codigo personalizado (etiqueta k2_horizon) que requiere trust_remote_code en transformers. El modelo base es inception42/Jais-3-7B, un checkpoint de 7B parametros nominales cuyo recuento real en el Hub asciende a unos 8,999 mil millones de parametros.

El entrenamiento consistio en preentrenamiento continuado de parametros completos en bf16, con AdamW de 8 bits y redondeo estocastico, tasa de aprendizaje constante de 1e-5 seguida de decaimiento lineal hasta 1e-6 en los ultimos 100 pasos, 262.144 tokens por paso y secuencia de 4096 tokens. Se ejecutaron 1497 pasos, en torno a 393 millones de tokens en una unica pasada, con empaquetado del tipo BOS doc EOS. La mezcla planificada de datos fue: darija aproximadamente 37% (comentarios de YouTube y transcripciones de podcasts), MSA 25%, frances 11%, ingles 10%, medico 14% (PubMed, medico frances, medico arabe) y contenido sobre tabaquismo 2% (incluidas guias de WHO, NICE y HAS). El autor advierte de que no todas las licencias de los datos de entrenamiento fueron verificadas.

## Capacidades

- Generacion de texto autoregresiva en arabe (incluido darija argelino), frances e ingles.
- Comprension y generacion de code-switching frances-arabe y de arabizi.
- Continuacion de texto de estilo base; no es un modelo conversacional ajustado por SFT.
- Conocimiento de dominio medico en ingles, frances y arabe, y de cesacion tabaquica.
- No dispone de tool calling ni function calling documentados.
- No dispone de soporte de agentes ni de razonamiento multi-paso entrenado.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigacion linguistica sobre darija argelino: el modelo permite estudiar modelado de lenguaje y perplejidad en un dialecto con escasa cobertura, gracias a la mezcla del 37% de darija en el entrenamiento.
- Generacion de texto en dominios medicos en arabe, frances e ingles: puede usarse como base para continuar el preentrenamiento o para tareas de completado en corpus medicos, dado el 14% de datos medicos en la mezcla.
- Material de cesacion tabaquica: el 2% de datos sobre tabaquismo permite generar borradores de contenido informativo, siempre con revision profesional.
- Normalizacion y traduccion exploratoria entre darija, MSA, frances e ingles: util para experimentos de preprocesamiento en pipelines multilingues.
- Base para ajuste fino (SFT) posterior: al ser un checkpoint base, sirve como punto de partida para tareas especificas de investigacion en dialectos magrebies.
- Evaluacion de code-switching: permite medir como modelos de 7B manejan mezcla de idiomas en tareas de generacion y perplexidad.
- Prototipado de asistentes locales en argelino con cuantizacion: si se generan pesos GGUF, podria ejecutarse en hardware de consumo para pruebas internas no comerciales.

## Benchmarks y rendimiento

El autor publica perdida de validacion (nats/token) en conjuntos internos de distribucion similar, comparando el inicio del cooldown (linea base piloto) con este modelo:

| Conjunto | Inicio cooldown | Este modelo |
|---|---|---|
| darija_podcast | 3,458 | 2,260 |
| darija_youtube | 4,839 | 3,921 |
| msa | 2,825 | 2,585 |
| fr | 2,700 | 2,347 |
| en | 2,428 | 2,310 |
| med_en | 2,072 | 2,005 |
| med_fr | 1,734 | 1,610 |
| med_ar | 3,285 | 2,547 |
| smoking | 1,833 | 1,794 |

En evaluacion downstream solo se midieron Belebele (ar/fr/en) y ArabicMMLU en un paso intermedio (paso 754): ArabicMMLU sin cambios frente al cooldown, Belebele-Arabic aproximadamente 2,6 puntos por debajo (considerado borderline) y Belebele fr/en sin cambios. El checkpoint final no ha sido evaluado en benchmarks downstream. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 18 GB solo para pesos, mas memoria para el contexto de 4096 tokens y overhead de activaciones.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para bf16 sin cuantizar.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos en bf16 de forma ajustada, pero con margen limitado para contexto largo; una RTX 3090/4090 con cuantizacion 8-bit o 4-bit seria mas holgada, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers con trust_remote_code y device_map="auto"; vLLM, llama.cpp, Ollama o TGI no estan documentados para este modelo y dependen de la compatibilidad del codigo personalizado k2_horizon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| jais-3-7b-dz-cpt | ~9B | 4096 (entrenamiento) | ar (darija), fr, en | other (solo investigacion) | Base, CPT hacia darija argelino; sin benchmark downstream final |
| inception42/Jais-3-7B | ~9B (mismo base) | no disponible en esta ficha | ar, fr, en | other | Modelo base de origen; menor adaptacion a darija |
| Jais-3-7B SFT (familia Jais-3) | ~7B nominales | no disponible en esta ficha | ar, fr, en | other | Checkpoint conversacional con SFT; no comparable en tarea base |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento numerico con alternativas como AceGPT, SILMA o modelos multilingues genericos.

## Limitaciones y advertencias

- Licencia restringida: el autor indica uso solo para investigacion y no ha verificado la licencia de modelos derivados de Jais-3; algunos datos de entrenamiento son CC-BY-NC, por lo que debe tratarse como no comercial.
- No es un modelo conversacional: carece de ajuste SFT, por lo que no se recomienda para chat directo sin ajuste previo.
- Riesgo de alucinacion: es un modelo base de 7B; las salidas pueden ser incorrectas, especialmente en dominios medicos.
- No es un dispositivo medico: el autor advierte explicitamente que las salidas no sustituyen consejo de profesionales sanitarios.
- Degradacion en arabe: Belebele-Arabic cae unos 2,6 puntos en el paso 754, lo que sugiere una posible perdida de rendimiento en arabe estandar tras el CPT.
- Evaluacion incompleta: el checkpoint final no tiene benchmarks downstream publicados.
- Sesgos: no se documentan analisis de sesgo; el corpus incluye comentarios de YouTube y podcasts, con sesgos potenciales de esas fuentes.
- Idiomas: el foco en darija argelino puede reducir el rendimiento en otras variantes de arabe.
- Codigo personalizado: requiere trust_remote_code, lo que implica revisar el codigo antes de ejecutarlo en entornos de produccion.
- Datos de entrenamiento con licencias no verificadas: riesgo legal para redistribucion.

## Enlaces

- Hugging Face: https://huggingface.co/The-Overfitter/jais-3-7b-dz-cpt
- Modelo base: https://huggingface.co/inception42/Jais-3-7B
