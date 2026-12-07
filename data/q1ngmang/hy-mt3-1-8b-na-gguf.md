# Q1ngMang/Hy-MT3-1.8B-Na-GGUF

## Resumen

Hy-MT3-1.8B-Na-GGUF es una cuantizacion en formato GGUF del modelo de traduccion automatica tencent/Hy-MT3-1.8B, desarrollado originalmente por Tencent y redistribuido por el usuario Q1ngMang. El modelo base es un transformer de 1.800 millones de parametros especializado en traduccion multilingue, con soporte declarado para mas de 90 idiomas, incluidos pares de baja representacion como camboyano, birmano, tibetano, mongol, cantonés o uigur. Esta version concreta emplea una tecnica de cuantizacion no estandar denominada "NaSCryst" (publicada en el repositorio lingxingmiao/NaSCryst) que produce un unico archivo de aproximadamente 663 MiB, frente a los 1.286 MiB de un Q4_K_M convencional.

La relevancia de esta ficha radica en dos factores. Por un lado, el modelo base cubre un espectro idiomatico muy amplio con un tamano reducido, lo que lo hace atractivo para despliegues en entornos con recursos limitados. Por otro, la cuantizacion "Na" busca reducir aun mas el peso del archivo manteniendo una divergencia KL declarada de 0,2984, un valor notablemente superior al 0,028 de Q4_K_M pero muy inferior al 1,074 de Q2_K. Es, por tanto, una alternativa intermedia orientada a minimizar el espacio en disco y la RAM a costa de cierta perdida de fidelidad respecto al modelo original.

Conviene senalar que la model card es extremadamente escueta: no documenta arquitectura interna, datos de entrenamiento, benchmarks ni instrucciones de uso mas alla de las tablas de tamano y KL. Toda la informacion tecnica adicional que aparece en esta ficha procede del identificador del modelo base y de los metadatos de Hugging Face, no de documentacion oficial del autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base tencent/Hy-MT3-1.8B; detalles internos no disponibles) |
| Parametros totales | 1.800 millones (1,8B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con esquema propietario "NaSCryst" (archivo unico de 663 MiB); se mencionan como referencia Q4_K_M (1.286 MiB) y Q2_K (741 MiB) del modelo original |
| Idiomas soportados | Mas de 90 idiomas, entre ellos zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, vi, th, tr, nl, pl, uk, y lenguas de bajos recursos como km, my, bo, mn, yue, kk, ug, el, cy, si, ckb, ps, gd, ne, entre otras |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base tencent/Hy-MT3-1.8B en la documentacion proporcionada. Por el nombre y el tamano (1,8B parametros) y por el pipeline declarado (translation), se trata de un transformer decoder-only orientado a traduccion automatica neuronal, pero no se confirman detalles como numero de capas, dimension oculta, mecanismo de atencion ni tokenizador.

Respecto al entrenamiento, la model card no aporta datos sobre volumen de tokens, composicion del corpus, uso de RLHF/DPO ni tecnicas de alineacion. La unica innovacion tecnica documentada es la propia cuantizacion "NaSCryst", aplicada por Q1ngMang mediante la herramienta lingxingmiao/NaSCryst, que genera un artefacto de 663 MiB con una divergencia KL de 0,2984 respecto al modelo de referencia. No se especifica que metrica de calibracion, dataset ni metodologia se emplearon para calcular ese KL.

## Capacidades

- Traduccion automatica multilingue entre mas de 90 idiomas, con enfasis declarado en pares que incluyen lenguas de bajos recursos (camboyano, birmano, tibetano, mongol, cantonés, uigur, cingales, nepalí, pashto, kurdo sorani, gaelico escoces, etc.).
- Traduccion bidireccional hacia y desde el chino, el ingles y el espanol, segun la lista de idiomas del pipeline.
- Generacion de texto en el idioma de destino como parte del proceso de traduccion (el modelo es decoder-only).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue amplia pero sin evaluacion publicada de calidad por par idiomatico.

## Casos de uso

- Traduccion de documentacion tecnica a idiomas de bajos recursos: el modelo cubre lenguas como camboyano, birmano o tibetano que rara vez aparecen en modelos de traduccion de este tamano, lo que permite localizar manuales y guias para comunidades con poca cobertura comercial.
- Traduccion en dispositivos con recursos limitados: al ocupar 663 MiB en disco, el archivo puede ejecutarse en portatiles modestos o en entornos edge mediante llama.cpp, sin necesidad de GPU dedicada.
- Preprocesado multilingue en pipelines de datos: util para normalizar o traducir corpus multilingues antes de alimentar modelos mayores, gracias a su bajo coste de inferencia y a la cobertura de mas de 90 idiomas.
- Atencion al cliente en mercados emergentes: permite ofrecer respuestas en el idioma del usuario (por ejemplo, cingales, nepalí o pashto) traduciendo desde una base en ingles o espanol, con un modelo que cabe en un contenedor ligero.
- Traduccion de contenido para plataformas de comercio electronico: descripciones de producto y resenas entre pares como espanol-camboyano o ingles-birmano, donde los modelos comerciales suelen tener poca cobertura.
- Investigacion en traduccion de bajos recursos: el modelo sirve como linea base ligera para experimentos academicos sobre pares idiomaticos poco estudiados, con la ventaja de una licencia Apache 2.0 permisiva.
- Prototipado rapido de servicios de traduccion: al ser un GGUF compatible con llama.cpp, se puede integrar en un servidor local en minutos y sustituir por una version mayor si la calidad no basta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica objetiva que aparece en la model card es la divergencia KL de la cuantizacion:

| Version | Tamano | KL |
|---|---|---|
| NaSCryst (esta ficha) | 663 MiB | 0,2984 |
| Q4_K_M (referencia) | 1.286 MiB | 0,028 |
| Q2_K (referencia) | 741 MiB | 1,074 |

No se aportan resultados de BLEU, COMET, chrF ni de tareas como MMLU o HumanEval, que ademas no son propias de un modelo de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un GGUF de 663 MiB, la inferencia completa en GPU requiere aproximadamente 1-2 GB de VRAM, incluyendo overhead de contexto y cache KV (el contexto no esta documentado, por lo que la cifra es orientativa).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, etc.). En GPU de datacenter como A100 o H100 el modelo queda sobredimensionado y no aprovecha su capacidad.
- Cabe holgadamente en GPU consumer y tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (previa conversion o importacion del GGUF), y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. No se documenta soporte nativo en vLLM ni TGI para este artefacto concreto.
- Latencia y throughput estimados: no disponibles. Al ser un modelo de 1,8B en 663 MiB, se espera una latencia baja en CPU moderna y muy baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-Na-GGUF (esta ficha) | 1,8B | no disponible | >90 | Apache 2.0 | GGUF (663 MiB) |
| tencent/Hy-MT3-1.8B (original) | 1,8B | no disponible | >90 | Apache 2.0 | safetensors |
| Q4_K_M del mismo modelo base | 1,8B | no disponible | >90 | Apache 2.0 | GGUF (1.286 MiB) |
| Q2_K del mismo modelo base | 1,8B | no disponible | >90 | Apache 2.0 | GGUF (741 MiB) |

No se dispone de informacion sobre otros modelos de traduccion comparables (por ejemplo, NLLB, M2M-100 o MADLAD) en la documentacion proporcionada, por lo que la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al ser un modelo entrenado sobre corpus web es probable que herede sesgos de genero, etnicos y culturales; no hay evaluacion publicada al respecto.
- Riesgo de alucinacion en traduccion: como todo modelo decoder-only, puede generar contenido no presente en el texto fuente, especialmente en pares idiomaticos de bajos recursos con poca cobertura.
- La cuantizacion NaSCryst presenta un KL de 0,2984, muy superior al 0,028 de Q4_K_M; esto implica una perdida de fidelidad notable respecto al modelo original que puede manifestarse en peor calidad de traduccion, sobre todo en idiomas minoritarios.
- El esquema de cuantizacion "NaSCryst" es propietario y no estandar; puede no ser compatible con todas las versiones de llama.cpp ni con todas las herramientas del ecosistema GGUF.
- No se documenta la longitud de contexto, lo que impide planificar el troceado de documentos largos con garantias.
- La model card contiene lenguaje informal y comentarios ajenos al contenido tecnico; conviene tratar la documentacion con cautela y verificar el comportamiento del modelo antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la cuantizacion no ofrece garantias ni soporte.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/Q1ngMang/Hy-MT3-1.8B-Na-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Herramienta de cuantizacion NaSCryst: https://github.com/lingxingmiao/NaSCryst
