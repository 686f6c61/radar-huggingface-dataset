# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base, desarrollado por NVIDIA, emplea una arquitectura Nemotron-H (hibrida) con 31.577.935.872 parametros totales y un esquema de activacion tipo MoE (la nomenclatura A3B indica aproximadamente 3.000 millones de parametros activos por token). Esta version cuantizada reduce el peso del repositorio a 18,9 GB, lo que permite ejecutarlo en equipos con memoria unificada de 36 GB en adelante.

La relevancia de esta ficha reside en que traslada un modelo de gran tamano al ecosistema local de Apple mediante cuantizacion mixta (4/6/8 bits con calibracion Hessian OBS), manteniendo una fidelidad alta respecto a la referencia BF16: divergencia KL media de 0,019470 y 94,25% de acuerdo top-1 en WikiText-2, y 0,019010 de KL con 94,65% top-1 en prosa reservada. Frente a la variante de 8 bits del mismo autor, la de 4 bits ocupa un 44% menos de disco (18,87 GB frente a 33,56 GB) a costa de una perdida medible pero contenida de fidelidad.

El modelo esta pensado para generacion de texto y conversacion, con licencia "other" (no estandar) y sin idiomas declarados en la model card. Es una opcion practica para desarrolladores que quieran desplegar localmente un modelo de ~30B con activacion dispersa en MacBook Pro o Mac Studio, sin depender de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida, tag `nemotron_h`), con activacion tipo MoE |
| Parametros totales | 31.577.935.872 |
| Parametros activos | no disponible con precision (la nomenclatura A3B sugiere ~3.000 millones activos) |
| Longitud de contexto | 32K segun tabla de hardware de la model card |
| Tipos de cuantizacion | MLX 4-bit mixta (4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16, calibracion Hessian OBS); existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other (no estandar; consultar terminos del modelo base de NVIDIA) |
| Formato de pesos | safetensors (MLX, libreria `mlx`) |
| Tamano del repositorio | 18,9 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (revision `a9904d24`) |

## Arquitectura y entrenamiento

El modelo base es un Nemotron-H, una arquitectura hibrida identificada por el tag `nemotron_h`, que combina mecanismos de atencion con componentes de estado (SSM/hibridos) y un esquema de mezcla de expertos con aproximadamente 3.000 millones de parametros activos por token sobre 31.577.935.872 totales. Esta dispersion permite un coste de computo por token muy inferior al de un modelo denso del mismo tamano.

Esta publicacion concreta no entrena el modelo: es una cuantizacion post-entrenamiento. Xylolabs aplica cuantizacion mixta de 4/6/8 bits con granularidad de grupo affine g=64, manteniendo normas, escalas y sesgos en BF16, y calibra los pesos mediante el metodo Hessian OBS (Optimal Brain Surgeon). La evaluacion de fidelidad se realiza por divergencia KL y acuerdo top-1 contra la referencia BF16 en WikiText-2 y en prosa reservada. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones heredados del modelo base NVIDIA.
- Capacidad de activacion dispersa (MoE) que reduce el coste computacional por token.
- Contexto de hasta 32K tokens segun la tabla de hardware del autor.
- Ejecucion nativa en Apple Silicon mediante la libreria MLX.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener dialogos multi-turno con hasta 32K tokens de contexto en un MacBook Pro de 36 GB, sin enviar datos a la nube.
- Prototipado de aplicaciones de texto en Apple Silicon: usar `mlx_lm.generate` para integrar generacion de texto en herramientas de escritorio o scripts de investigacion con una huella de 18,87 GB.
- Procesamiento de documentos largos: con 32K de contexto se pueden resumir o extraer informacion de informes, contratos o articulos sin trocear en exceso.
- Evaluacion de cuantizacion: sirve como referencia practica para comparar fidelidad 4-bit frente a 8-bit (KL 0,019470 frente a 0,004752 en WikiText-2) en estudios de compresion de modelos.
- Despliegue en equipos con memoria unificada limitada: encaja en Mac mini o MacBook Pro de 48 GB y 64 GB, y escala hasta Mac Studio de 128 GB y 256 GB.
- Investigacion sobre arquitecturas hibridas MoE: permite experimentar con un Nemotron-H de ~30B en hardware de consumo profesional sin GPU dedicada.
- Generacion de contenido y borradores: redaccion asistida y iteracion de textos en local con baja dependencia de infraestructura.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval):

| Metrica | MLX 4-bit OBS (18,87 GB) | MLX 8-bit (33,56 GB) |
|---|---:|---:|
| WikiText-2 KL | 0,019470 | 0,004752 |
| WikiText-2 top-1 | 94,25% | 97,17% |
| Held-out KL | 0,019010 | 0,005568 |
| Held-out top-1 | 94,65% | 97,06% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,87 GB de pesos; se recomienda al menos 36 GB de memoria unificada para margen de contexto y cache.
- Equipos compatibles segun el autor: MacBook Pro 36 GB, MacBook Pro / Mac mini 48 GB, MacBook Pro / Mac Studio 64 GB, Mac Studio 128 GB y Mac Studio Ultra 256 GB, todos con contexto de 32K.
- No esta pensado para GPU NVIDIA/AMD: es un formato MLX para Apple Silicon.
- Despliegue: `mlx_lm.generate --model Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit --prompt "Hello"`; tambien utilizable con la libreria MLX en Python.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Fidelidad / notas |
|---|---|---:|---|---|---|
| Xylolabs Nemotron 3.5 Lightning 30B-A3B MLX 4-bit | 31,58B totales (~3B activos) | 32K | MLX safetensors, 18,87 GB | other | KL 0,019470; top-1 94,25% (WikiText-2) |
| Xylolabs Nemotron 3.5 Lightning 30B-A3B MLX 8-bit | 31,58B totales (~3B activos) | 32K | MLX safetensors, 33,56 GB | other | KL 0,004752; top-1 97,17% (WikiText-2) |
| nvidia Nemotron 3.5 Lightning 30B-A3B BF16 (base) | 31,58B totales (~3B activos) | no disponible | BF16 safetensors | other | Referencia de fidelidad |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otros fabricantes; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de fidelidad: 94,25% de acuerdo top-1 frente a BF16 en WikiText-2, inferior al 97,17% de la variante 8-bit.
- Licencia "other": es necesario revisar los terminos del modelo base de NVIDIA antes de un uso comercial; no se garantiza permiso explicito para produccion.
- No se declaran idiomas soportados; el rendimiento multilingue es incierto.
- Riesgo de alucinacion inherente a los modelos generativos; no hay datos especificos de mitigacion en la model card.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Contexto limitado a 32K segun el autor; superarlo puede degradar la calidad o fallar.
- Solo compatible con Apple Silicon via MLX; no es portable a CUDA sin conversion adicional.
- Repositorio con pocas descargas (56) y un "like": ecosistema de validacion reducido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
