# shefowl/Dory1.0-4B-Polish-GGUF

## Resumen

Dory1.0-4B-Polish-GGUF es la distribucion en formato GGUF del modelo Dory1.0-4B-Polish, una adaptacion al polaco del modelo NVIDIA Nemotron-Labs Dory1.0-4B. El modelo base ha sido ajustado para tareas conversacionales y de generacion de texto en polaco e ingles, y esta publicado por el usuario shefowl, sin afiliacion oficial con NVIDIA. Con 3.975.229.440 parametros (aproximadamente 4B), se posiciona como una opcion compacta para despliegue local en hardware de consumo.

La relevancia de esta publicacion radica en que ofrece cuantizaciones optimizadas con importance matrix calculada sobre texto polaco, lo que permite ejecutar el modelo en tarjetas graficas de 4-6 GB o incluso en CPU y telefonos, manteniendo una calidad razonable en polaco. Incluye cuatro niveles de cuantizacion (Q8_0, Q6_K, Q5_K_M y Q4_K_M) con metricas de divergencia KL y acuerdo de token superior frente a la conversion BF16.

Un caveat importante: el modelo requiere una bifurcacion (fork) especifica de llama.cpp mantenida por NVIDIA, ya que la version principal de llama.cpp aun no soporta la arquitectura Dory (PR #30306 abierto). Herramientas como Ollama o LM Studio no podran cargarlo hasta que el soporte se integre en la rama principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory (adaptacion de NVIDIA Nemotron-Labs Dory1.0-4B); detalles de capas no disponibles |
| Parametros totales | 3.975.229.440 (aproximadamente 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (valor usado en los ejemplos de la model card; maximo nativo no disponible) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (con importance matrix en polaco) |
| Idiomas soportados | pl (polaco), en (ingles) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base mas alla de identificarlo como una adaptacion polaca de NVIDIA Nemotron-Labs Dory1.0-4B. El modelo incorpora un mecanismo denominado "loops" (bucles), con dos bucles almacenados por defecto en el archivo GGUF y un rango configurable de 1 a 4 mediante el parametro `dory.num_loops`. El modelo fue ajustado y evaluado con 2 bucles y con el modo de razonamiento desactivado, por lo que se recomienda su uso en esa configuracion.

El proceso de cuantizacion utilizo una importance matrix calculada exclusivamente sobre texto polaco, lo que explica que las metricas de calidad sean mejores en polaco que en ingles a igual tamano de cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en polaco e ingles.
- Razonamiento multi-turno (modelo etiquetado como conversacional).
- Capacidad de "thinking" o razonamiento extendido, aunque la model card recomienda desactivarlo (`--reasoning off`) porque el modelo fue ajustado y evaluado sin el.
- Configuracion de bucles internos ajustable (1-4) para modificar el comportamiento de inferencia.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni codigo especializado.
- Soporte multilingue limitado a polaco e ingles.

## Casos de uso

- Asistente conversacional en polaco para atencion al cliente: el modelo puede gestionar dialogos multi-turno con un contexto de 4096 tokens, adecuado para conversaciones de soporte de longitud media en empresas que operan en Polonia.
- Generacion de texto en polaco en dispositivos de gama baja: con la cuantizacion Q4_K_M (2,4 GB) puede ejecutarse en telefonos y CPUs, lo que permite integrar generacion de texto en aplicaciones moviles sin conexion.
- Traduccion asistida polaco-ingles: al estar entrenado en ambos idiomas y mantener buena calidad en Q8_0 (KLD 0.002 en polaco, 0.001 en ingles), sirve para tareas de traduccion o parafraseo bilingue.
- Prototipado rapido de aplicaciones NLP en polaco: desarrolladores que necesiten un modelo local para pruebas de concepto pueden desplegarlo con llama.cpp en una GPU de 4-6 GB usando Q5_K_M o Q6_K.
- Procesamiento por lotes de documentos en polaco: con Q8_0 (4,2 GB) y contexto de 4096 tokens se pueden resumir o clasificar documentos de longitud moderada en un servidor con GPU modesta.
- Investigacion sobre cuantizacion: las metricas KLD y acuerdo de token superior publicadas por nivel de cuantizacion permiten estudiar el impacto de la importance matrix en polaco frente a ingles, util para trabajos academicos sobre compresion de modelos.
- Despliegue en entornos con requisitos de licencia abierta: la licencia OpenMDW-1.1 permite uso comercial bajo sus terminos, lo que facilita su integracion en productos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente proporciona metricas de calidad de cuantizacion frente a la conversion BF16 (contexto 2048):

| Archivo | Tamano | KLD pl | Mismo token superior pl | KLD en |
|---|---:|---:|---:|---:|
| Dory1.0-4B-Polish-Q8_0.gguf | 4,2 GB | 0,002 | 97,6% | 0,001 |
| Dory1.0-4B-Polish-Q6_K.gguf | 3,3 GB | 0,014 | 93,6% | 0,008 |
| Dory1.0-4B-Polish-Q5_K_M.gguf | 2,8 GB | 0,017 | 92,9% | 0,010 |
| Dory1.0-4B-Polish-Q4_K_M.gguf | 2,4 GB | 0,036 | 89,7% | 0,022 |

Segun la model card, Q4_K_M incrementa la perplejidad en polaco un 1,9%. El polaco pierde mas calidad que el ingles en todos los tamanos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB (Q4_K_M), 2,8 GB (Q5_K_M), 3,3 GB (Q6_K) y 4,2 GB (Q8_0), mas overhead de contexto y KV cache.
- GPU recomendadas: tarjetas de 4 GB o mas para Q5_K_M y Q6_K; 6 GB o mas para Q8_0; el modelo cabe en GPUs de consumo como RTX 3050, RTX 4060, RTX 3060 de 12 GB, RTX 4090, y en A100/H100 para despliegues de mayor escala.
- Cabe en GPU de consumo: si, desde 4 GB para Q5_K_M; Q4_K_M tambien puede ejecutarse en CPU y telefonos.
- Opciones de despliegue: exclusivamente la bifurcacion `brianchmielNV/llama.cpp` en el commit `98a74c97ea09ac72f6ceda1559808fc0a2f447ce` (con soporte CUDA, HIP para AMD o CPU). La rama principal de llama.cpp, Ollama y LM Studio no cargan estos archivos hasta que se integre el PR #30306.
- Latencia y throughput: no disponibles. La model card recomienda decodificacion greedy (`--temp 0`), `--flash-attn off` y `--reasoning off`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo que permitan una comparacion cuantitativa fiable con alternativas de la misma categoria. A continuacion se comparan caracteristicas estructurales con modelos de tamano similar orientados a texto:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Soporte llama.cpp principal |
|---|---|---|---|---|---|
| Dory1.0-4B-Polish | aproximadamente 4B | 4096 (uso recomendado) | OpenMDW-1.1 | Si | No (requiere fork) |
| Alternativas de aproximadamente 4B en polaco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables con datos verificables de rendimiento.

## Limitaciones y advertencias

- El modelo no es oficial de NVIDIA; es una adaptacion no afiliada publicada por shefowl.
- Requiere una bifurcacion especifica de llama.cpp; no funciona en la rama principal ni en Ollama o LM Studio hasta que se integre el soporte (PR #30306 abierto).
- El polaco pierde mas calidad que el ingles en todas las cuantizaciones; en Q4_K_M la perplejidad en polaco sube un 1,9%.
- El modelo fue ajustado y evaluado con el razonamiento desactivado y 2 bucles; usarlo con otros valores puede degradar la calidad.
- Idiomas limitados a polaco e ingles; no se documenta soporte para castellano ni otros idiomas.
- Riesgo de alucinacion inherente a modelos de 4B; no se publican evaluaciones de fidelidad factual.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia OpenMDW-1.1 permite uso comercial bajo sus terminos, pero es responsabilidad del usuario revisar las condiciones completas en el enlace oficial.
- No se dispone de informacion sobre el dataset de entrenamiento, lo que limita la evaluacion de riesgos de contaminacion o sesgo.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/shefowl/Dory1.0-4B-Polish-GGUF
- Modelo base: https://huggingface.co/shefowl/Dory1.0-4B-Polish
- Bifurcacion de llama.cpp requerida: https://github.com/brianchmielNV/llama.cpp
- PR de soporte en llama.cpp principal: https://github.com/ggml-org/llama.cpp/pull/30306
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
