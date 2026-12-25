# sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF

## Resumen

Tess-Qwen4-35B-A3B-FLE-GGUF es una cuantizacion GGUF del modelo Qwen/Qwen4-35B-A3B realizada por el usuario sirfyyn. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.896.231.808 parametros totales, pensado para ejecutarse en tarjetas graficas de 32, 24 o 16 GB mediante la engine FLE (FastLocalExperts), desarrollada por el propio autor.

La caracteristica principal del modelo es que esta "abliterated": la direccion de rechazo se elimina de los pesos antes de cuantizar, con lo que el modelo deja de rechazar peticiones que el original rechazaba por motivos de seguridad. Ademas, incluye una cabeza MTP (Multi-Token Prediction) propia entrenada sobre las salidas de Tess, que acelera la decodificacion especulativa entre un 15% y un 26% respecto a la MTP original de Qwen. Soporta vision en todos los tamanos y se distribuye bajo licencia Apache-2.0.

Su relevancia actual radica en que demuestra una via de cuantizacion ajustada a hardware de consumo (hasta 16 GB de VRAM con cache de expertos) manteniendo una divergencia KL de 0,0370 frente al modelo original en BF16, cifra ligeramente mejor que la del quant de unsloth del mismo tamano en la GPU (0,0439).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre base Qwen4; soporte MTP y vision; cuantizacion llama.cpp |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 64k (configuracion medida en 32 GB y 24 GB); 40k en 16 GB |
| Tipos de cuantizacion | `mix-ramp-g23-hc16` (22.9 GiB, para 32 GB), `mix-iq4xs-hc16` (19.6 GiB, para 24/16 GB), MTP Q8_0, tabla PLE BF16, proyector vision BF16 |
| Idiomas soportados | no disponibles (el autor menciona aleman e ingles en los textos de evaluacion) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros auxiliares mmproj y MTP |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35.896.231.808 parametros totales. Incluye una tabla de n-gramas PLE (Probabilistic Language Expert / Phrase-Level Expert, segun la terminologia del autor) de gran tamano: 38,1 GiB en BF16 que se cargan desde disco via mmap y no se mantienen en la tarjeta. El soporte de Qwen4 en llama.cpp proviene de los PR upstream #33380 y #33626, y los interruptores de optimizacion estan en la engine FLE del autor (release v1.5.0).

El proceso de creacion tiene dos etapas: primero se aplica abliteration (eliminacion de la direccion de rechazo en los pesos), y despues se cuantizan los pesos. La cabeza MTP propia (MTP v2, Q8_0, 1,9 GiB) se entreno sobre las propias salidas de Tess y se usa para decodificacion especulativa con tres tokens draft. Existe tambien una MTP v3 pensada para Tess v2 con FLE 2.1.0 o superior, no compatible con Tess v1. No se dispone de informacion sobre el volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y tareas de agente con prompts largos (8k a 33k tokens medidos en las pruebas de velocidad).
- Vision: pipeline `image-text-to-text`, con proyector BF16 (mmproj) funcional en todos los tamanos.
- Decodificacion especulativa mediante cabeza MTP propia (MTP v2 para Tess v1, MTP v3 para Tess v2).
- Comportamiento sin rechazos por seguridad (modelo abliterated).
- Capacidades multilingues: el autor evalua sobre documentacion en aleman e ingles; el conjunto completo de idiomas no esta disponible.
- Compatibilidad con endpoints (`endpoints_compatible`) y libreria GGUF/llama.cpp.

## Casos de uso

- Despliegue local en workstation con RTX PRO 4500 (32 GB): ejecucion de agentes con contexto de 64k a 239,5 tok/s de decodificacion, adecuado para pipelines de automatizacion donde la latencia importa.
- Inferencia en GPUs de consumo de 24 GB (RTX 4090 y equivalentes): la variante `24GB-16GB` cabe con el proyector de vision en CPU y rinde 244,0 tok/s en tareas de agente.
- Equipos con 16 GB de VRAM (RTX PRO 2000 u similares): la variante de 16 GB con expertos en memoria del sistema y cache de 9,5 GB en GPU alcanza 76,1 tok/s, suficiente para asistentes interactivos locales.
- Analisis de documentos e imagenes: el soporte image-text-to-text permite extraer informacion de capturas y diagramas combinado con contexto largo para procesar documentos extensos.
- Generacion y refactorizacion de codigo en entornos sin restricciones de contenido: el modelo abliterated no aplica filtros de rechazo que puedan bloquear tareas tecnicas legitimas.
- Investigacion sobre cuantizacion y decodificacion especulativa: el conjunto de ficheros (MTP propia, tabla PLE BF16, proyector) sirve para reproducir los experimentos de divergencia KL y velocidad del autor sobre hardware acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de calidad (divergencia KL) y velocidad de decodificacion:

| Metrica | Resultado |
|---|---|
| KL divergence Tess 32 GB (de los pesos, sin abliteration) | 0,0370 |
| KL divergence Tess 32 GB con tabla PLE de unsloth | 0,0433 |
| KL divergence unsloth UD-Q4_K_XL | 0,0439 |
| Decodificacion, 32 GB (RTX PRO 4500, 64k) | 239,5 tok/s (+26,4% frente a MTP de Qwen) |
| Decodificacion, 24 GB simulados (64k) | 244,0 tok/s (+25,4%) |
| Decodificacion, 16 GB (RTX PRO 2000, 40k, expertos en RAM) | 76,1 tok/s (+15,4%) |

Las pruebas se hicieron con 24 tareas de agente reales, prompt de 8k a 33k tokens, temperatura 1.0 y ejecuciones pareadas A-B-B-A.

## Requisitos de hardware

- VRAM para inferencia: 22,9 GiB de pesos en tarjeta (variante 32 GB) o 19,6 GiB (variante 24/16 GB); la tabla PLE BF16 (38,1 GiB) se lee desde disco NVMe, no ocupa VRAM.
- GPUs recomendadas: RTX PRO 4500 (32 GB) para la variante completa; RTX 4090 (24 GB) o equivalentes para la variante `24GB-16GB` (medido con pico de 23,7 GB); RTX PRO 2000 (16 GB) con expertos en memoria del sistema.
- Cabe en consumer GPU de 24 GB y 16 GB con las cuantizaciones correspondientes; no disponible el detalle de GPUs de 8-12 GB.
- Opciones de despliegue: engine FLE (recomendada por el autor, release v1.5.0), FLE Link (instalador y servidor), llama.cpp upstream compatible con Qwen4. Requiere disco rapido (NVMe) por la tabla PLE.
- Latencia y throughput medidos: 239,5 tok/s (32 GB), 244,0 tok/s (24 GB simulados), 76,1 tok/s (16 GB) en tareas de agente; cuatro tokens draft solo dan una mejora del 1,4% no significativa, por lo que se recomienda configurar tres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs BF16) | Licencia | Formato |
|---|---|---|---|---|---|
| Tess-Qwen4-35B-A3B-FLE (32 GB) | 35,9B | 64k | 0,0370 | Apache-2.0 | GGUF |
| unsloth UD-Q4_K_XL (Qwen4-35B-A3B) | 35,9B | no disponible | 0,0439 | Apache-2.0 (base) | GGUF |
| bartowski Qwen4-35B-A3B-GGUF | 35,9B | no disponible | no disponible | Apache-2.0 (base) | GGUF |
| Tess v2 SpedUp (32/24/16 GB) | 35,9B | no disponible | no disponible | Apache-2.0 | GGUF + FLE 2.0 |

Tess se diferencia de unsloth y bartowski por la abliteration opcional, la MTP propia y la tabla PLE sin cuantizar; Tess v2 SpedUp es la evolucion del propio autor orientada a agentes.

## Limitaciones y advertencias

- Cuantizacion con perdida y abliteration: el modelo no es el BF16 original; la direccion de rechazo se elimino antes de cuantizar, con la divergencia KL indicada en las tablas.
- Sin rechazos por seguridad: el modelo responde a peticiones que el original rechazaba; la responsabilidad de uso recae en quien lo despliega.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser una cuantizacion agresiva a 4 bits, la degradacion en tareas fuera del dominio evaluado (Python docs, Wikipedia alemana, Kubernetes, transcripciones de agente) no esta medida.
- La tabla PLE en BF16 ocupa 38,1 GiB en disco y requiere almacenamiento rapido; sin ella la ventaja de calidad frente a unsloth desaparece (0,0433 frente a 0,0439).
- MTP v3 solo es compatible con Tess v2 y FLE 2.1.0 o superior; Tess v1 usa MTP v2.
- El proyector de vision no es obra del autor: proviene de bartowski (Apache-2.0).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la eliminacion de filtros de seguridad puede incumplir politicas de plataforma o requisitos regulatorios en entornos de produccion.
- El proyecto se describe como "privado, publicado tal cual"; conviene validar compatibilidad de la engine FLE antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tess v2 SpedUp: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp
- Tess v2 SpedUp Abliterated: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp-Abliterated
- Proyector de vision (bartowski): https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
- Engine FLE: https://github.com/sirfyyn/FastLocalExperts/releases/tag/v2.0.0
- FLE Link: https://flelink.run
- Video explicativo: https://youtu.be/ebNRToIBq8o
