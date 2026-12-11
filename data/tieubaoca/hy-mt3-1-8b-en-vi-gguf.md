# tieubaoca/Hy-MT3-1.8B-en-vi-GGUF

## Resumen

Hy-MT3-1.8B-en-vi-GGUF es la distribucion en formato GGUF del modelo tieubaoca/Hy-MT3-1.8B-en-vi, un ajuste fino bidireccional ingles-vietnamita del modelo base tencent/Hy-MT3-1.8B. Lo publica el usuario tieubaoca en Hugging Face bajo licencia Apache 2.0. El modelo resuelve un problema concreto: la traduccion automatica de alta calidad entre ingles y vietnamita en entornos de inferencia local, sin dependencia de servicios en la nube.

La arquitectura subyacente es HunYuanDenseV1ForCausalLM, un transformer denso de 1.791.080.448 parametros (aproximadamente 1,8 mil millones). El ajuste se realizo mediante LoRA SFT sobre el modelo base de Tencent, con 38.797.312 parametros entrenables (2,12 % del total). El resultado es un modelo especializado exclusivamente en traduccion EN<->VI, con un formato de prompt de instruccion simple y sin system prompt.

Este repositorio GGUF es relevante porque empaqueta el modelo en cuantizaciones listas para llama.cpp y Ollama (Q8_0, F16 y BF16), lo que permite desplegarlo en hardware modesto. El modelo base completo en safetensors ocupa 3,42 GB en BF16; la version Q8_0 reduce el peso a 1,82 GB. Es una opcion practica para pipelines de traduccion autoalojados con requisitos de privacidad o latencia estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HunYuanDenseV1ForCausalLM (transformer denso, decoder-only) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (1,82 GB), F16 (3,42 GB), BF16 (3,42 GB) |
| Idiomas soportados | en, vi |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio); safetensors BF16 + adaptador PEFT en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer denso decoder-only de la familia HunYuan, con 1,8 mil millones de parametros. Sobre el modelo base tencent/Hy-MT3-1.8B se aplico un ajuste fino supervisado con LoRA de rango 32 y alpha 64, dropout 0,05, dirigido a las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Esto supone 38.797.312 parametros entrenables, un 2,12 % del total. El entrenamiento uso enmascaramiento de perdida solo en el turno del asistente (desde el token 120007 hasta el EOS 120020), ignorando el prompt y los tokens de plantilla finales. Se ejecuto en FP16 con SDPA y gradient checkpointing sobre una unica NVIDIA Tesla T4 de 15 GB, con 1.000 pasos, batch efectivo de 32, learning rate 1e-4 con schedule coseno y max_seq_length de 384.

El corpus de entrenamiento consta de 50.000 pares limpios expandidos a 100.000 ejemplos SFT bidireccionales. La composicion es: 30.000 pares de TED2020 (60 %), 12.500 de OPUS-100 (25 %) y 7.500 de OpenSubtitles 2018 (15 %). El filtrado incluyo html.unescape, normalizacion Unicode NFC, deduplicacion, limites de longitud (20 a 1.200 caracteres) y ratio de longitud maximo de 2,3, ademas de eliminacion del prefijo de subtitulo. Se reservaron 1.000 pares de validacion y 1.000 de test antes de la expansion bidireccional, sin solapamiento con el entrenamiento. La perdida de entrenamiento final fue 1,2346, con una evolucion monotona de la eval_loss de 1,224 a 1,1295 y un pico de VRAM de 8,45 GB.

## Capacidades

- Traduccion bidireccional ingles-vietnamita y vietnamita-ingles con un unico modelo.
- Generacion de texto condicionada por instruccion de traduccion, con salida limitada al resultado traducido.
- Traduccion sensible al contexto en parrafos y frases largas, gracias al ajuste sobre corpus conversacionales y de subtitulos.
- Manejo de registro coloquial y natural en vietnamita, segun los ejemplos cualitativos de la model card.
- Inferencia local mediante llama.cpp y Ollama con las builds GGUF incluidas.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Cobertura multilingue limitada a ingles y vietnamita.

## Casos de uso

- Traduccion de documentacion tecnica EN->VI: el modelo recibe parrafos de manuales o guias y devuelve la traduccion con el prompt de instruccion estandar, adecuado para pipelines por lotes donde no se requiere conexion a APIs externas.
- Localizacion de subtitulos y contenido audiovisual: el ajuste incluye 7.500 pares de OpenSubtitles 2018 con limpieza de prefijos, lo que lo hace apropiado para traducir dialogos con registro coloquial en ambas direcciones.
- Atencion al cliente en vietnamita: se puede integrar como capa de traduccion en un sistema de soporte que reciba mensajes en vietnamita y los traduzca al ingles para agentes o modelos posteriores, y viceversa, con despliegue local en Ollama.
- Traduccion de articulos y contenido editorial: el corpus TED2020 aporta 30.000 pares de discurso divulgativo, util para textos expositivos y conferencias.
- Procesamiento por lotes con requisitos de privacidad: al ejecutarse en llama.cpp sobre hardware propio, los textos no salen de la infraestructura, lo que encaja en entornos con datos sensibles.
- Prototipado rapido de sistemas de traduccion: la cuantizacion Q8_0 de 1,82 GB permite levantar un servidor de traduccion en una maquina de desarrollo sin GPU dedicada de gran capacidad.
- Generacion de datos sinteticos bilingues: el modelo puede producir pares EN-VI para aumento de datos en proyectos de NLP, dado su caracter bidireccional.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un split de test curado de 400 frases (200 EN->VI y 200 VI->EN) extraidas de TED2020 y OPUS-100, sin solapamiento con entrenamiento. Evaluacion greedy con do_sample=False y max_new_tokens=384. Metricas calculadas con sacrebleu (tokenizer intl para EN->VI, 13a para VI->EN, chrF++ con word_order=2).

| Direccion | Muestras | BLEU base | BLEU ajustado | Delta BLEU | chrF++ base | chrF++ ajustado | Delta chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|
| EN -> VI | 200 | 26,58 | 29,40 | +2,82 | 49,28 | 50,48 | +1,20 |
| VI -> EN | 200 | 24,62 | 28,80 | +4,18 | 49,29 | 51,65 | +2,36 |
| Media | 400 | 25,60 | 29,10 | +3,50 | 49,28 | 51,06 | +1,78 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de traduccion EN-VI de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB con Q8_0 y unos 3,5 GB con F16/BF16, mas el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q8_0; para F16 se recomienda 6 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes. El entrenamiento original se hizo en una Tesla T4 de 15 GB con un pico de 8,45 GB, pero la inferencia cuantizada requiere mucha menos memoria.
- Opciones de despliegue: llama.cpp, Ollama (con los Modelfile incluidos en el repositorio), y transformers >= 5.6.0 para el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| tieubaoca/Hy-MT3-1.8B-en-vi-GGUF | 1,79 B | no disponible | Traduccion EN<->VI especializada | apache-2.0 | GGUF |
| tencent/Hy-MT3-1.8B (base) | 1,83 B | no disponible | Traduccion multilingue general | no disponible en la informacion | safetensors |
| tieubaoca/Hy-MT3-1.8B-en-vi | 1,79 B | no disponible | Traduccion EN<->VI especializada | apache-2.0 | safetensors BF16 + PEFT |

No se dispone de datos de benchmarks de modelos alternativos de traduccion EN-VI en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo solo cubre ingles y vietnamita; no es util para otros pares de idiomas.
- Es un modelo especializado en traduccion: no soporta tool calling, agentes, vision ni razonamiento multi-paso.
- Los benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index).
- La metrica de evaluacion se limita a 400 frases de TED2020 y OPUS-100; el rendimiento en dominios muy distintos (juridico, medico, tecnico especializado) no esta medido.
- Riesgo de alucinacion y de omitir o inventar contenido en textos largos, comun en modelos de traduccion de este tamano; conviene validar en produccion con revision humana o metricas automaticas.
- La longitud de contexto no se especifica en la informacion disponible, lo que limita la planificacion de cargas con documentos extensos.
- El modelo base puede arrastrar sesgos presentes en TED2020, OPUS-100 y OpenSubtitles; no se documenta ninguna evaluacion de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo ni sobre los datos de entrenamiento de terceros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tieubaoca/Hy-MT3-1.8B-en-vi-GGUF
- Modelo base ajustado (safetensors + LoRA): https://huggingface.co/tieubaoca/Hy-MT3-1.8B-en-vi
- Modelo original de Tencent: https://huggingface.co/tencent/Hy-MT3-1.8B
- Referencia arXiv citada en los tags: arxiv:2611.27673 (no se dispone de URL directa en la informacion proporcionada)
