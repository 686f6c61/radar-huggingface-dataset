# ytu-ce-cosmos/CulTURLU-Gemma3-1B

## Resumen

CulTURLU-Gemma3-1B es un ajuste fino del modelo google/gemma-3-1b-it desarrollado por ytu-ce-cosmos (autores H. Toprak Kesgin y M. Fatih Amasyali) dentro del proyecto CulTURLU: Learning Turkish Culture, Keeping General Skills. Su objetivo es reforzar el conocimiento de la cultura turca en un modelo pequeno de 1B parametros sin degradar sus capacidades generales, un equilibrio dificil en modelos de este tamano donde el ajuste en un dominio suele provocar olvido catastrofico.

El modelo parte de la arquitectura gemma3_text de Google (transformer denso, 999.885.952 parametros) y aplica una receta de preentrenamiento continuado (CPT) y ajuste supervisado (SFT) con ponderacion cultural, seguida de una fusion lineal con el modelo base con lambda = 0.4. El resultado es un modelo de 1B parametros, bilingue turco-ingles, pensado para ejecutarse en hardware local y con una mejora medible en pruebas de cultura turca (CulTURLU-Bench: 0.365 a 0.445) manteniendo o mejorando ligeramente la mayoria de benchmarks generales.

Su relevancia radica en que demuestra que es posible especializar modelos de 1B parametros en un dominio cultural concreto mediante datos verificados y una fusion controlada con el modelo original, sin sacrificar rendimiento general, lo que lo hace adecuado para despliegues en local con requisitos de privacidad o de coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (gemma3_text) |
| Parametros totales | 999.885.952 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Gemma Terms of Use (ai.google.dev/gemma/terms) |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-3-1b-it |
| Tamano del repo | 2.0 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del gemma-3-1b-it de Google, una arquitectura transformer densa de aproximadamente 1.000 millones de parametros. La receta de entrenamiento combina preentrenamiento continuado (CPT) y ajuste supervisado (SFT) con ponderacion cultural, seguida de una fusion lineal con el modelo base original con lambda = 0.4. Esta fusion actua como regularizador para preservar las capacidades generales adquiridas durante el entrenamiento original del modelo base.

Los datos de entrenamiento provienen del CulTURLU-Corpus, un conjunto de datos de cultura turca verificado y basado en fuentes, mezclado con datos generales en ingles y turco. La model card indica que parte de los datos se generaron automaticamente a partir de textos web y salidas de modelos Gemini. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con plantilla de chat compatible con el modelo base.
- Conocimiento reforzado de cultura turca (historia, tradiciones, personajes, geografia, etc.), medido con CulTURLU-Bench.
- Razonamiento general y resolucion de problemas matematicos basicos (GSM8K y GSM8K-TR evaluados).
- Comprension lectora y sentido comun (ARC-Challenge, ARC-TR, HellaSwag, HellaSwag-TR).
- Seguimiento de instrucciones (evaluado con un conjunto de 60 items).
- Capacidades multilingues limitadas a turco e ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente cultural turco en local: el modelo puede responder preguntas sobre cultura, historia y tradiciones turcas con un conocimiento reforzado respecto al base, ejecutandose en hardware de consumo gracias a sus 1B parametros.
- Chatbot de atencion al cliente en turco: puede gestionar conversaciones multi-turno en turco con la plantilla de chat de Gemma, adecuado para despliegues con requisitos de privacidad donde los datos no deben salir del entorno local.
- Generacion de contenido educativo en turco: redaccion de fichas, resumenes o preguntas de examen sobre temas culturales turcos, aprovechando el corpus verificado con el que se entreno.
- Clasificacion y respuesta a preguntas de opcion multiple en turco: el modelo ha sido evaluado especificamente con log-probabilidades de letras de respuesta, por lo que es util en pipelines de evaluacion o tutoria automatizada.
- Prototipado rapido de aplicaciones NLP bilingues turco-ingles: su tamano permite iterar en una GPU consumer y desplegar con transformers o TGI.
- Filtrado y enriquecimiento de contenidos culturales: puede usarse como primer filtro para detectar o etiquetar textos relacionados con cultura turca en corpus web.
- Investigacion sobre especializacion de modelos pequenos: sirve como referencia reproducible para estudiar tecnicas de CPT+SFT y fusion de pesos sin olvido catastrofico.

## Benchmarks y rendimiento

Los resultados publicados comparan el modelo con su base gemma-3-1b-it usando los mismos scripts y conjuntos de prueba. La prueba de cultura (CulTURLU-Bench, 1.000 preguntas, 5-shot) usa la plantilla de chat y log-probabilidades de letras de respuesta. El resto usa lm-evaluation-harness con token de inicio de secuencia; ARC y HellaSwag reportan precision normalizada por longitud.

| Benchmark | gemma-3-1b-it | CulTURLU-Gemma3-1B |
|---|---:|---:|
| CulTURLU-Bench (cultura turca, 1.000 preguntas, 5-shot) | 0.365 | 0.445 |
| TurkishMMLU (5-shot) | 0.247 | 0.259 |
| MMLU-TR (4-shot) | 0.336 | 0.331 |
| Seguimiento de instrucciones (items superados / 60) | 45 | 47 |
| GSM8K (5-shot) | 0.255 | 0.265 |
| GSM8K-TR (5-shot) | 0.098 | 0.090 |
| ARC-Challenge (25-shot) | 0.401 | 0.420 |
| ARC-TR (25-shot) | 0.311 | 0.328 |
| HellaSwag (10-shot) | 0.560 | 0.578 |
| HellaSwag-TR (10-shot) | 0.361 | 0.378 |

La mejora mas clara se da en CulTURLU-Bench (+0.080). En el resto de pruebas las variaciones son pequenas, con ligeros retrocesos en MMLU-TR (-0.005) y GSM8K-TR (-0.008).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 GB en bfloat16 (coincide con el tamano del repo de 2.0 GB); en cuantizacion de 8 bits aproximadamente 1 GB y en 4 bits alrededor de 0,6-0,8 GB, aunque el autor no publica cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para bfloat16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (ejemplo oficial en la model card), text-generation-inference (tag text-generation-inference y endpoints_compatible), y en principio llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta oficialmente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CulTURLU-Gemma3-1B | ~1B | no disponible | Cultura turca + general | Gemma Terms of Use | Hugging Face |
| google/gemma-3-1b-it | ~1B | no disponible | General, bilingue | Gemma Terms of Use | Hugging Face |
| Otros modelos turcos de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente a su modelo base, CulTURLU-Gemma3-1B mejora CulTURLU-Bench de 0.365 a 0.445 y mantiene o mejora ligeramente la mayoria de benchmarks generales, a costa de pequenos retrocesos en MMLU-TR y GSM8K-TR. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Puede producir hechos incorrectos; la model card recomienda verificar informacion importante.
- La evaluacion se basa principalmente en pruebas de opcion multiple, por lo que el rendimiento en generacion abierta puede diferir.
- Entrenado con datos generados automaticamente a partir de textos web y salidas de modelos Gemini, por lo que puede heredar errores, informacion incorrecta y sesgos.
- Cobertura linguistica limitada a turco e ingles; no se garantiza buen rendimiento en otros idiomas.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a los terminos de Google (ai.google.dev/gemma/terms), que incluyen obligaciones de uso aceptable.
- Longitud de contexto no documentada en la informacion disponible.
- No se documenta soporte de tool calling, agentes ni vision, lo que limita su uso en pipelines agenticos.
- El modelo tiene 0 descargas y 1 like en el Hub en el momento de la consulta, por lo que su validacion por la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma3-1B
- Dataset CulTURLU-Corpus: https://huggingface.co/datasets/ytu-ce-cosmos/CulTURLU-Corpus
- Dataset CulTURLU-Bench: https://huggingface.co/datasets/ytu-ce-cosmos/CulTURLU-Bench
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
