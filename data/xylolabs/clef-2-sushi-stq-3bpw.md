# Xylolabs/clef-2-Sushi-STQ-3bpw

## Resumen

clef-2-Sushi-STQ-3bpw es una version cuantizada del modelo Cloudflare/clef-2, desarrollada por Xylolabs y publicada en diciembre de 2026. Se trata de una cuantizacion trellis STQ de 3 bits por peso (3bpw) generada con el framework Sushi, que comprime los pesos expertos del modelo original a 12,24 GB mientras mantiene el total de pesos en 56,98 GB, con el resto de componentes (torre de vision, `joint_head` y fragmentos PLE n-gram) en BF16 sin modificar.

El modelo es un image-text-to-text basado en la arquitectura Qwen4 MoE y orientado a tareas de decision (los tags incluyen `decision-model`, `cloudflare` y `clef-2`), con una cabeza de decision `JointSchemaHead` que responde a preguntas de opcion multiple, `noul` y `score`. Su relevancia radica en que permite desplegar un modelo multimodal de gran tamano con calidad casi identica al BF16 original: una tasa de acuerdo del 100% en las 49 preguntas de decision evaluadas y un KL medio de 0,12 en texto.

La ficha no dispone de informacion del autor sobre numero de parametros, contexto, idiomas ni datos de entrenamiento; esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (segun tags `qwen4_moe`, `qwen4`); multimodal image-text-to-text con `joint_head` de decision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ trellis a 3 bits por peso (3bpw) en capas expertas; BF16 en torre de vision, `joint_head` y PLE n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (LICENSE de upstream incluido sin cambios; NOTICE con modificaciones) |
| Formato de pesos | safetensors (repo de 18,8 GB; total de pesos 56,98 GB) |

## Arquitectura y entrenamiento

El modelo base es Cloudflare/clef-2, una arquitectura MoE Qwen4 de tipo image-text-to-text con una cabeza de decision adicional (`joint_head`, 218,4 MB en BF16) y modulos PLE n-gram almacenados en fragmentos separados (`ngram-00000..00009` no incluidos en este repo) mas `mtp-0.safetensors`. La cuantizacion ha sido aplicada exclusivamente a las capas expertas mediante Sushi STQ trellis y el framework `tensix-bfp-gptq` de Xylolabs; no hay un proceso de entrenamiento propio, es una transformacion post-entrenamiento del checkpoint `0fe0dd34811c`.

La evaluacion del autor se realizo en una NVIDIA H200 con PyTorch y decodificacion STQ trellis exacta, comparando contra el BF16 de upstream en WikiText-2, chat, texto reservado y 20 registros de decision deterministicos de Clef-2 (49 preguntas de tipo `choice`, `noul` y `score`) usando la cabeza BF16 sin modificar. No se proporciona informacion sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO.

## Capacidades

- Generacion de texto en un modelo MoE multimodal (tags `image-text-to-text`, `qwen4_moe`).
- Tareas de decision estructurada mediante `JointSchemaHead`: preguntas de `choice` (opcion multiple), `noul` y `score`.
- Entrada de imagen y texto (pipeline image-text-to-text).
- Mecanismo MTP (multi-token prediction) presente en el checkpoint (`mtp-0.safetensors`).
- Componente PLE n-gram para prediccion asistida por n-gramas.
- No hay evidencia en la informacion proporcionada de soporte de tool calling, agentes o modos de razonamiento adicionales.

## Casos de uso

- Enrutamiento y clasificacion de decisiones: el `joint_head` permite emitir decisiones estructuradas (`choice`, `noul`, `score`) con un KL medio de 0,001135 frente al BF16, adecuado para pipelines de enrutamiento automatico que requieren respuestas cerradas y verificables.
- Inferencia multimodal de bajo coste de memoria: con los pesos expertos en 12,24 GB, se puede servir el modelo en GPUs de 24-48 GB reduciendo la huella respecto al BF16 completo (56,98 GB de pesos totales).
- Evaluacion de calidad de cuantizacion en modelos MoE: el repo publica KL medio, Top-1 y acuerdo de decision, por lo que sirve como baseline reproducido para comparar otras cuantizaciones trellis.
- Servicio de texto y chat con degradacion controlada: el acuerdo Top-1 del 85,80% y KL medio de 0,120941 en WikiText-2, chat y texto reservado permiten usar el modelo en tareas generativas donde un 3bpw es aceptable.
- Investigacion sobre prediccion multi-token y n-gramas: el checkpoint incluye `mtp-0.safetensors` y el mecanismo PLE n-gram, util para experimentos de decodificacion especulativa o aceleracion por n-gramas.
- Despliegue en entornos con licencia permisiva: al conservar Apache-2.0, se puede integrar en productos propietarios manteniendo el NOTICE de modificaciones.

## Benchmarks y rendimiento

Resultados publicados por el autor (medidos en NVIDIA H200, PyTorch, decodificacion STQ trellis exacta contra BF16 de upstream):

| Variante | Capas expertas | Pesos totales | Mean KL | Mean Top-1 | Decision agree (49 Q) | Decision KL |
|---|---:|---:|---:|---:|---:|---:|
| `Sushi-STQ-3bpw` | 12,24 GB | 56,98 GB | 0,120941 | 85,80% | 49/49 (100,00%) | 0,001135 |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El desglose por split esta en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia dimensional, el repo ocupa 18,8 GB y las capas expertas cuantizadas suman 12,24 GB; los pesos totales del modelo base son 56,98 GB.
- GPU recomendadas: NVIDIA H200 para la evaluacion publicada con decodificacion trellis exacta; no se especifican otras GPU.
- GPU de consumo: no confirmado. El tamano del repo (18,8 GB) y los 12,24 GB de expertos sugieren que no cabe en GPUs de 8-12 GB, pero el autor no da una estimacion de VRAM de inferencia.
- Opciones de despliegue: no se enumeran frameworks de servido (vLLM, llama.cpp, Ollama o TGI no aparecen en la informacion). El repo incluye `joint_schema_model.py` y la guia de ejecucion de Model Zoo.
- Latencia y throughput: no disponibles.
- Nota operativa: es necesario descargar y renombrar los fragmentos `ngram-00000..00009` desde Cloudflare/clef-2 en la revision `0fe0dd34811ce7402715d7f37ea48ae3147394df` y verificar los SHA-256 antes de usar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-2-Sushi-STQ-3bpw | no disponible (expertos 12,24 GB; total 56,98 GB) | no disponible | Mean KL 0,120941; Top-1 85,80%; decision 49/49; KL 0,001135 | Apache-2.0 | Hugging Face, 128 descargas |
| Cloudflare/clef-2 (BF16 original) | no disponible (pesos totales 56,98 GB) | no disponible | Referencia de evaluacion (BF16) | Apache-2.0 | Hugging Face |
| Otras cuantizaciones STQ del mismo base | no disponible | no disponible | el grafico del repo compara KL medio y Top-1 por tamano de cuantizacion, sin cifras en texto | Apache-2.0 | no disponible |

No hay disponibilidad de datos de otros modelos comparables dentro de la informacion proporcionada.

## Limitaciones y advertencias

- La informacion del autor no detalla tamano de parametros, contexto, idiomas ni sesgos; cualquier uso en produccion debe validarse contra esos huecos.
- La cuantizacion introduce degradacion medible: Mean KL de 0,120941 y Top-1 de 85,80%, lo que implica un 14,20% de no coincidencia a nivel de top-1 en texto.
- La evaluacion de decision se limita a 49 preguntas y 20 registros; es una muestra pequena para garantizar comportamiento en dominios diferentes.
- El repo no es autocontenido: faltan los fragmentos `ngram-00000..00009`, que deben descargarse de Cloudflare/clef-2 y renombrarse; sin ellos el modelo no funciona correctamente.
- Licencia Apache-2.0 con obligacion de conservar LICENSE y NOTICE de modificaciones; revisar el aviso antes de redistribuir.
- No se documentan limitaciones de contexto, idioma, alucinacion o seguridad; se recomienda evaluar antes de exponerlo a usuarios finales.
- Existe riesgo de alucinacion propio de los modelos generativos, no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-2-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-sushi-stq-3bpw/
- Framework Sushi: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks por split: https://huggingface.co/Xylolabs/clef-2-Sushi-STQ-3bpw/blob/main/BENCHMARKS.md
