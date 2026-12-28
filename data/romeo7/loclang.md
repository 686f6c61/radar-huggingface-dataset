# romeo7/LocLang

## Resumen

LocLang es un adaptador LoRA publicado por el usuario romeo7 sobre el modelo base `ai4bharat/indictrans2-en-indic-1B`, orientado a traduccion de ingles a cinco lenguas indicas: tamil (`ta`), hindi (`hi`), telugu (`te`), malayo (`ml`) y kannada (`kn`). El proposito declarado es producir traducciones con registro coloquial y natural, corrigiendo modismos y saludos que el modelo base tiende a traducir de forma literal.

El adaptador se entrena con un conjunto mixto que combina 196 filas paralelas en ingles multiplicadas por cinco idiomas, refuerzo triple de correcciones de modismos y saludos, y 3.000 frases en ingles destiladas del propio modelo (1.000 de registro informal y 2.000 de frases limpias). El ajuste final busca un registro hablado con terminos familiares y equivalentes nativos, con una perdida final reportada de 0,2773.

El modelo se distribuye como adaptador PEFT en formato safetensors y requiere cargar el modelo base con `trust_remote_code=True`. El repositorio ocupa 4,3 GB, tiene 17 descargas y 0 likes en el momento de la consulta, y no declara licencia ni lista de idiomas en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2Seq transformer (modelo base IndicTrans2) con adaptador LoRA |
| Parametros totales | No disponible (el recuento de parametros del adaptador no esta verificado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles a tamil, hindi, telugu, malayo y kannada (segun la model card); metadatos de Hugging Face sin idiomas declarados |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base `ai4bharat/indictrans2-en-indic-1B` |

## Arquitectura y entrenamiento

LocLang no es un modelo independiente, sino un adaptador LoRA acoplado a `ai4bharat/indictrans2-en-indic-1B`, un modelo seq2seq de traduccion automatica neuronal de la familia IndicTrans2. La arquitectura subyacente es un transformer encoder-decoder con atencion completa, entrenado originalmente por AI4Bharat para traduccion entre ingles y lenguas indicas. El adaptador se carga mediante la libreria PEFT y modifica un subconjunto de pesos del modelo base sin reentrenarlo por completo.

El entrenamiento descrito en la model card combina: un conjunto paralelo base de 196 filas en ingles por cada uno de los cinco idiomas; correcciones dirigidas de modismos y saludos reforzadas tres veces; 1.000 frases coloquiales autodestiladas del dataset `dalageo/random-english-sentences`; y 2.000 frases limpias autodestiladas de `agentlans/high-quality-english-sentences`. El preprocesamiento incluye transliteracion a devanagari mediante `IndicProcessor`, eliminando prefijos de etiqueta de idioma al inicio. La fase final de microajuste para registro hablado alcanza una perdida de 0,2773. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Traduccion de ingles a cinco lenguas indicas: tamil, hindi, telugu, malayo y kannada.
- Enfoque en registro coloquial y natural: terminos familiares, verbos de mesa y equivalentes nativos.
- Correccion especifica de modismos y saludos que el modelo base traduce de forma literal.
- Traduccion de frases cotidianas y de registro hablado, segun los datasets de ajuste.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte de vision, audio ni modo de pensamiento.
- No se documenta capacidad multilingue mas alla de las cinco lenguas indicas objetivo.

## Casos de uso

- Localizacion de interfaces y textos de producto al registro coloquial de cinco lenguas indicas: el adaptador prioriza equivalencias nativas y terminos familiares, adecuado para cadenas de UI y microcopys.
- Traduccion de conversaciones de atencion al cliente: el ajuste sobre frases coloquiales y saludos lo hace util para respuestas de registro hablado en hindi, tamil, telugu, malayo y kannada.
- Generacion de subtitulos y dialogos para contenido audiovisual: el enfasis en registro hablado y modismos encaja con guiones y dialogos informales.
- Traduccion de mensajes de aplicaciones de mensajeria: frases cortas y cotidianas donde las traducciones literales del modelo base resultan rigidas.
- Normalizacion de textos en ingles informal a lengua indicas para analitica de opinion: permite procesar resenas y comentarios con expresiones coloquiales.
- Prototipado de pipelines de traduccion con PEFT: al ser un adaptador ligero sobre IndicTrans2, se puede integrar en el flujo existente del modelo base sin cambiar la arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida final del microajuste de registro hablado (0,2773), que no es comparable con benchmarks estandar como BLEU, chrF, MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra verificada; depende del modelo base IndicTrans2-1B (aproximadamente 1.000 millones de parametros segun su nombre) y no se ha publicado una estimacion para el adaptador.
- GPU recomendadas: no disponibles. El modelo base de ~1B de parametros es desplegable en GPU de consumo, pero no se documenta configuracion concreta.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: carga via `transformers` con `AutoModelForSeq2SeqLM` y `AutoTokenizer` (con `trust_remote_code=True`) mas `peft.PeftModel.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocLang (romeo7) | Adaptador LoRA sobre base de ~1B (no verificado) | No disponible | Ingles a 5 lenguas indicas, registro coloquial | No disponible | Hugging Face, 17 descargas |
| IndicTrans2-1B (AI4Bharat) | ~1B segun nombre | No disponible | Traduccion ingles-indicas multilingue | No disponible en la informacion | Modelo base publico |
| Modelos de traduccion genericos multilingues | No disponible | No disponible | Traduccion general | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento entre LocLang y alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un riesgo relevante antes de produccion.
- Los metadatos de Hugging Face no declaran idiomas soportados; la lista de cinco lenguas proviene solo de la model card.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- El adaptador esta entrenado sobre un conjunto pequeno (196 filas paralelas mas 3.000 frases destiladas); la cobertura de dominios tecnicos, legales o medicos es previsiblemente limitada.
- Riesgo de alucinacion y de traducciones imprecisas fuera del registro coloquial para el que se ajusto.
- Dependencia de `trust_remote_code=True` al cargar el modelo base, lo que implica ejecutar codigo remoto.
- No hay benchmarks publicados que respalden mejoras medibles frente al modelo base.
- El modelo es solo de traduccion; no soporta otras tareas documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/romeo7/LocLang
- Demo Space: https://huggingface.co/spaces/romeo7/LocLang-Demo
- Modelo base: https://huggingface.co/ai4bharat/indictrans2-en-indic-1B
- Dataset de frases informales: https://huggingface.co/datasets/dalageo/random-english-sentences
- Dataset de frases limpias: https://huggingface.co/datasets/agentlans/high-quality-english-sentences
- Paper de IndicTrans2: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
