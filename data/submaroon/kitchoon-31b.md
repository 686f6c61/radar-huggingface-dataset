# SubMaroon/Kitchoon-31B

## Resumen

Kitchoon-31B es un ajuste fino de tipo roleplay/ERP construido sobre `coder3101/gemma-4-31B-it-heretic`, una version abliterada de Gemma 4 31B de Google. Lo desarrolla el usuario SubMaroon y su objetivo declarado es conservar la capacidad de razonamiento del modelo base reduciendo los patrones de estilo tipicos de Gemma ("slop") en contextos conversacionales de rol. El modelo tiene 31.273.086.512 parametros en formato safetensors y un repositorio de 62,6 GB.

La propuesta tecnica se articula en dos etapas. La primera es un SFT con LoRA sobre atencion y MLP denso, con funcion de perdida GEM y enmascaramiento de patrones de slop y plantillas. La segunda es un pase de "Auto-antislop + FTPO" (Final Token Preference Optimization) entrenado sobre las propias salidas del modelo, siguiendo el metodo publicado por Sam Paech et al. (arXiv:2510.15061). Es, por tanto, un modelo de nicho orientado a generacion conversacional de personajes, no a tareas generales de codigo o matematicas.

La relevancia es limitada fuera de su nicho: se publica con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada y solo con soporte declarado de ingles. Su interes tecnico esta en la aplicacion del pipeline FTPO sobre un modelo abliterado de 31B y en las metricas de diversidad entre swipes que reporta el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 31B, base abliterada) |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8192 durante el entrenamiento SFT; contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 62,6 GB |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 31B, un transformer denso, en la variante abliterada de coder3101 (`gemma-4-31B-it-heretic`). Sobre esa base se aplica un SFT con LoRA en dos componentes: atencion (`o_proj` y `v_proj`, capas 20-59, r=32, alpha=64) y MLP denso (capas 20-41, r=8, alpha=16). La perdida es GEM con beta 0,7, contexto de 8192 tokens, learning rate 2,5e-5 y una epoca. Los adaptadores se hornean en los pesos con factores OV 1.1 y MLP 1.1. Durante el SFT se enmascaran de la perdida frases de slop habituales, n-gramas frecuentes del dataset, construcciones de frase concretas, preguntas de cierre tipo "either-or", ecos de la linea del usuario, copia de la tarjeta de personaje y repeticion de respuestas previas del propio modelo.

La segunda etapa aplica Auto-antislop y FTPO. Se generan 1000 escenas de rol (excluyendo las de evaluacion) con dos pasadas: una de perfilado base y otra con unas 1480 palabras, frases y n-gramas prohibidos, muestreando con temperatura 0,85 y min-p 0,05 hasta 600 tokens nuevos. La metrica de repeticion del pipeline baja de 154,5 a 124,7 por 100k caracteres (-19%). Se recogen 5240 eventos de preferencia, de los que 1406 se usan para entrenar (los que tienen al menos tres alternativas de un solo token). El entrenamiento FTPO usa LoRA en `up_proj` y `down_proj` de las tres ultimas capas (57-59), r=512, alpha=256, learning rate 4,5e-5 con warmup del 10% y decaimiento lineal, batch efectivo 12, 117 pasos y una epoca. La perdida FTPO emplea margen de preferencia de 2 logits, tether MSE de 0,4 sobre el resto del vocabulario y 0,05 sobre los logits objetivo, con horneado a strength 1.0 y redondeo bf16 estocastico.

## Capacidades

- Generacion de texto conversacional orientada a roleplay y ERP en ingles.
- Reduccion de patrones de estilo repetitivos ("slop") respecto al modelo base, con enmascaramiento explicito durante el SFT.
- Mayor diversidad entre generaciones sucesivas (swipes): la proporcion de trigramas compartidos entre dos swipes baja de 0,097/0,085 en el base a 0,018/0,012 con strength 1.0.
- Mejora en tarjetas multicharacter: el orden de intervencion de los personajes varia entre swipes y los personajes secundarios reciben lineas propias.
- Capacidad multimodal heredada del pipeline image-text-to-text del base (entrada de imagen y texto), aunque el autor no documenta su uso.
- Soporte de tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, vision o audio especifico: no documentado mas alla de la herencia del base.

## Casos de uso

- Roleplay conversacional de un solo personaje: el modelo esta entrenado especificamente para mantener voz de personaje en conversaciones multi-turno, con enmascaramiento de ecos y copia de la tarjeta de personaje, lo que reduce la deriva de personaje en sesiones largas.
- Roleplay con multiples personajes: segun las pruebas del autor, a partir de strength 1.0 el orden de intervencion cambia entre swipes y los personajes secundarios reciben lineas propias, lo que lo hace adecuado para escenas de grupo.
- Generacion de ficcion interactiva y narrativa ramificada: la mayor diversidad entre swipes permite ofrecer al usuario alternativas de continuacion realmente distintas en lugar de variaciones de la misma respuesta.
- Prototipado de agentes conversacionales con personaje: util para evaluar pipelines de roleplay antes de invertir en un modelo mayor, dado que el contexto de 8192 tokens cubre escenas de tamano medio.
- Investigacion sobre reduccion de slop y preferencias a nivel de token: el modelo sirve como caso de estudio reproducible del pipeline Auto-antislop + FTPO sobre un base de 31B.
- Experimentacion con modelos abliterados: al partir de `gemma-4-31B-it-heretic`, permite estudiar el comportamiento de un base sin rechazos en tareas creativas y de rol.
- Evaluacion comparativa de tecnicas de alineacion: la publicacion de metricas de repeticion y de solapamiento entre swipes facilita reproducir la comparacion con el base.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). Solo reporta metricas internas del pipeline de entrenamiento y de diversidad entre swipes:

| Metrica | Base | Kitchoon-31B (strength 1.0) |
|---|---|---|
| Trigramas de palabra compartidos entre dos swipes (tarjeta 1) | 0,097 | 0,018 |
| Trigramas de palabra compartidos entre dos swipes (tarjeta 2) | 0,085 | 0,012 |
| Repeticion por 100k caracteres (pipeline, con sampler activo) | 154,5 | 124,7 (-19%) |
| Eventos de preferencia recogidos | no aplica | 5240 (1406 usados) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 62,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se necesitan 70-80 GB en configuracion de una sola GPU o reparto multi-GPU.
- GPU recomendadas: H100 80 GB, A100 80 GB, o configuraciones multi-GPU (por ejemplo, 2x A100 40 GB o 2x RTX 4090 24 GB con tensor parallelism y cuantizacion).
- Cabe en consumer GPU: no en bf16. Solo mediante cuantizacion agresiva (4 bits) en GPUs de 24 GB, con perdida de calidad no documentada por el autor.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan documentados por el autor y requeririan conversion a GGUF no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kitchoon-31B | 31,3B (denso) | 8192 (entrenamiento) | Roleplay/ERP con antislop + FTPO | no disponible | Hugging Face, 0 descargas |
| coder3101/gemma-4-31B-it-heretic (base) | 31B (denso) | no disponible | Gemma 4 abliterado | no disponible | Hugging Face |
| Gemma 4 31B IT (original) | 31B (denso) | no disponible | Modelo instructivo general | Gemma terms | Google / Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta evaluado.
- Ausencia de licencia explicita: no se puede asumir uso comercial permitido; ademas hereda las condiciones de Gemma 4 y del base abliterado, que deben verificarse por separado.
- Modelo abliterado: la eliminacion de rechazos puede producir contenido sensible sin filtros, con implicaciones legales y de seguridad en produccion.
- Orientado a roleplay/ERP: no es adecuado como modelo generalista de codigo, matematicas o tareas factuales; el entrenamiento puede degradar capacidades no relacionadas.
- Riesgo de alucinacion no cuantificado por el autor; el foco en estilo conversacional no garantiza fidelidad factual.
- El propio autor senala un error de configuracion en el muestreo del pipeline (min-p 0,05 en lugar de 0), lo que sugiere que las preferencias recogidas pueden estar sesgadas.
- El "reply skeleton" sigue siendo el de Gemma: el autor reconoce que el orden de beats dentro de una respuesta se mantiene cercano al base, lo que limita la sensacion de originalidad estructural.
- Contexto de entrenamiento de 8192 tokens: escenas muy largas pueden degradar la coherencia.
- Sin descargas ni validacion externa: no hay evidencia independiente de calidad mas alla de las pruebas del autor.
- Requiere ajustes de generacion especificos (temperatura 0,85, min-p 0,05, sin repetition penalty ni DRY, respuestas de al menos 900 tokens); usarlo con otros ajustes puede producir resultados pobres.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SubMaroon/Kitchoon-31B
- Modelo base: https://huggingface.co/coder3101/gemma-4-31B-it-heretic
- Paper Auto-antislop / FTPO: https://arxiv.org/abs/2510.15061
- Codigo Auto-antislop: https://github.com/sam-paech/auto-antislop
- Dataset de roleplay (credito): https://huggingface.co/Indexnusrefather
- Gemma 4 (Google): no disponible en la informacion proporcionada
