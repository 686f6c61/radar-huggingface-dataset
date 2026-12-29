# Xylolabs/Ling-3.3-flash-NVFP4

## Resumen

Ling-3.3-flash-NVFP4 es una cuantizacion en NVFP4 (punto flotante de 4 bits definido por NVIDIA, gestionado con el toolkit ModelOpt) del modelo inclusionAI/Ling-3.3-flash, publicada por Xylolabs para su despliegue en vLLM. Ling-3.3-flash es un modelo nativo multimodal de tipo mixture-of-experts (MoE) con 560B parametros totales y 25B activos por token, desarrollado por inclusionAI, que acepta entradas de texto, imagen y video en una ventana de contexto de 1M de tokens.

La relevancia de esta revision radica en el ahorro de memoria: el repositorio ocupa 341,8 GB frente a los aproximadamente 566,7 GB de la version FP8 original (una reduccion de 224,9 GB), manteniendo una divergencia KL de 0,0259 a 0,0554 respecto al modelo FP8 en cuatro textos de referencia y un acuerdo Top-1 del 92,7% en chat. El resultado practico es que el modelo completo cabe en cuatro GPU H100/H200 de 96 GB con 81,6 GiB por GPU en configuracion tensor-parallel de 4.

La ficha se centra en esta cuantizacion concreta, cuya licencia es MIT (hereda la del modelo original) y cuyo formato de pesos es safetensors con codigo remoto personalizado para vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE nativo multimodal (tipo `bailing_moe_v3_vl`) |
| Parametros totales | 560B (Ling-3.3-flash) |
| Parametros activos | 25B por token |
| Longitud de contexto | 1M de tokens en el modelo base; la configuracion de ejemplo limita `--max-model-len` a 131072 (y 32768 en cuatro GPU de 96 GB) |
| Tipos de cuantizacion | NVFP4 (4 bits, formato FP4 de NVIDIA) via ModelOpt; tags indican `8-bit` y `modelopt_fp4`; no se documentan otros formatos |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (shards `experts-*.safetensors`, entre otros) con `custom_code`; libreria `vllm` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con vision y lenguaje integrados. La model card de inclusionAI describe 560B parametros totales con 25B activos por token, aceptando texto, imagen y video en una ventana de 1M de tokens. Es heredero directo de Ling-3.2-flash (mismo presupuesto de parametros), y las mejoras documentadas se evaluaron con los indices artificiales de analisis: Artificial Analysis Intelligence Index v5.1.1, Terminal-Bench-Science 0.1, HLE Diamond, AutomationBench-AA, GDP.pdf y AA-Omniscience.

Esta cuantizacion de Xylolabs se obtiene calibrando con ModelOpt a precision FP4 y partiendo del modelo FP8. No hay publicacion en BF16. El proceso se reajusto el 27 de diciembre de 2026 reemplazando `experts-04.safetensors` a `experts-71.safetensors` con una calibracion con mas conversacion: la KL en chat bajo de 0,1123 a 0,0990 en una prueba de 160 ventanas, mientras que en los otros tres textos el valor subio ligeramente. El modelo dispone de un drafter dspark (modelo de decodificacion especulativa) de inclusionAI, revisado en el commit `75169994ab632375fed7c84011b090390ab04abc`, que se integra en vLLM via `--speculative-config`.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni el detalle de la arquitectura interna del bloque multimodal en la documentacion de esta cuantizacion.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas, con parser de razonamiento dedicado (`--reasoning-parser ling3`) y modo thinking activable/desactivable por peticion mediante `chat_template_kwargs.enable_thinking`.
- Entrada multimodal de imagen (pipeline `image-text-to-text`) y de video, segun la descripcion de la model card ("text, images and video").
- Soporte de tool calling y function calling nativo con `--tool-call-parser ling3` y `--enable-auto-tool-choice`.
- Automatizacion de flujos multi-paso, evidenciada por AutomationBench-AA (78,7 frente a 64,4 en Ling-3.2-flash).
- Comprension de documentos profesionales (GDP.pdf, 38,0% de tareas cumplidas frente a 24,8%).
- Reduccion de alucinacion medida en AA-Omniscience: la tasa de alucinacion pasa de 34,7% a 20,8% y la tasa de acierto sube de 31,8% a 34,0%.
- Multilingue limitado al ingles y al chino.
- Razonamiento cientifico reforzado: Terminal-Bench-Science 0.1 sube de 19,1% a 39,0% y HLE Diamond de 18,5 a 37,1.
- Decodificacion especulativa con el drafter dspark (hasta 5 tokens especulados).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto largo gracias a la ventana de 1M de tokens del modelo base (limitada a 131072 en la configuracion de referencia) y a un parser de razonamiento y de tool calling compatibles con los formatos de vLLM. La reduccion de alucinacion del 40% en AA-Omniscience resulta directamente relevante para respuestas factuales ante usuarios.
- Generacion de codigo en produccion: soporte de tool calling y function calling en vLLM, con mejoras documentadas en ProgramBench y FrontierCode-AA 2.0; puede integrarse en pipelines de CI/CD para revision de codigo o generacion de parches. Con el drafter dspark, el throughput de codigo alcanza 354,1 tok/s en cuatro H200 (3,68x sobre los 96,3 tok/s sin drafter).
- Analisis de documentos profesionales con imagen: tareas sobre documentos con tablas y graficos (como en la evaluacion GDP.pdf, donde cumple todos los requisitos en el 38% de las tareas). Los documentos se pasan como imagenes junto con indicaciones textuales.
- Automatizacion de flujos de trabajo multi-paso: la puntuacion de AutomationBench-AA (78,7) indica capacidad para orquestar secuencias de llamadas a herramientas dentro de un agente.
- Razonamiento cientifico y resolucion de problemas complejos: Terminal-Bench-Science 0.1 y HLE Diamond muestran un nivel adecuado para asistencia en investigacion, revisando codigo experimental y datos de laboratorio.
- Procesado de video: la modalidad de video del modelo permite extraer resumenes, transcripciones y preguntas sobre segmentos de video; util para analisis de grabaciones o control de calidad audiovisual.
- Despliegue en regiones o entornos con chino e ingles: el modelo nativo de inclusionAI esta desarrollado por un laboratorio chino, con capacidades relevantes para aplicaciones bilingues en castellano solo en la parte generica de traduccion si se usa como traductor (no declarado explicitamente).

## Benchmarks y rendimiento

| Benchmark | Ling-3.3-flash | Ling-3.2-flash | Nota |
|---|---:|---:|---|
| Artificial Analysis Intelligence Index v5.1.1 | 41 | 30 | +11 puntos |
| Terminal-Bench-Science 0.1 | 39,0% | 19,1% | - |
| HLE Diamond | 37,1 | 18,5 | - |
| AutomationBench-AA | 78,7 | 64,4 | - |
| GDP.pdf (tareas completas) | 38,0% | 24,8% | - |
| AA-Omniscience (alucinacion) | 20,8% | 34,7% | Menor es mejor; reduccion del 40% |
| AA-Omniscience (exactitud) | 34,0% | 31,8% | - |

Rendimiento de la cuantizacion NVFP4 frente al modelo FP8 (medido en H200):

| Metrica | Valor |
|---|---:|
| Tamano del repositorio | 341,8 GB (224,9 GB menor que FP8) |
| KL, chat | 0,0554 |
| KL, WikiText-2 | 0,0345 |
| KL, held-out | 0,0259 |
| KL, 32K tokens | 0,0305 |
| Top-1, chat | 92,7% |

Throughput con drafter dspark en cuatro GPU H200 y 5 tokens especulados:

| Texto | Peticiones | Sin drafter (tok/s) | Con drafter (tok/s) | Ganancia |
|---|---:|---:|---:|---:|
| chat | 1 | 96,3 | 222,2 | 2,31x |
| code | 1 | 96,3 | 354,1 | 3,68x |
| math | 1 | 95,9 | 357,1 | 3,72x |
| mixed | 16 | 927,1 | 1.328,8 | 1,43x |

Benchmarks adicionales mencionados pero sin valores completos en la informacion proporcionada: ProgramBench v1.2.5 (200 tareas) y FrontierCode-AA 2.0.

## Requisitos de hardware

- VRAM estimada: 81,6 GiB por GPU en cuatro GPU con tensor-parallel 4 (total 326,4 GiB de peso distribuido). El repositorio completo ocupa 341,8 GB en disco.
- GPU recomendadas: cuatro NVIDIA H100 o H200 de 96 GB para la longitud de 131072 tokens; con `--max-model-len 32768` caben en cuatro GPU de 96 GB con holgura.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) por el tamano del modelo: 560B parametros en 4 bits requieren del orden de 340 GB de memoria.
- Opciones de despliegue: vLLM exclusivamente por ahora, en una version concreta: `vllm==0.36.0rc1.dev872+g999a4e760` desde el indice `https://wheels.vllm.ai/999a4e760afe903c0e887dbf1969166fb621f077` (v0.36.0 estable no carga el modelo segun el PR #77379). Requiere driver NVIDIA 595 o superior y CUDA 13.2. Se recomienda `--moe-backend marlin` en H100/H200 (el kernel por defecto recorta activaciones).
- Latencia y throughput: 96,3 tok/s de salida sin drafter y 222,2 a 357,1 tok/s con drafter dspark segun tipo de texto, medido en cuatro H200 con peticiones individuales; 927,1 a 1.328,8 tok/s con 16 peticiones.
- No se documentan opciones para llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Available |
|---|---|---|---|---|
| Ling-3.3-flash (FP8, inclusionAI) | 560B / 25B activos | 1M | MIT | Oficial; no hay version BF16 |
| Ling-3.3-flash-NVFP4 (Xylolabs) | 560B / 25B activos | 1M (limitado a 131072 en vLLM) | MIT | Repositorio de 341,8 GB para vLLM |
| Ling-3.2-flash | Mismo orden de parametros | no disponible | no disponible | Repositorio publico; referencia en las metricas |
| Ling-3.3-flash-Strata (Xylolabs) | no disponible | no disponible | no disponible | Variante cuantizada alternativa del mismo modelo |

No hay datos comparativos con modelos de otros laboratorios en la informacion disponible; las comparaciones proporcionadas son contra el modelo base FP8 y contra Ling-3.2-flash.

## Limitaciones y advertencias

- La cuantizacion NVFP4 pierde precision frente al FP8 original: KL de 0,0259 a 0,0554 y Top-1 en chat del 92,7%. No hay version BF16 de referencia.
- El archivo de calibracion cambio el 27 de diciembre de 2026; si se descargo antes, conviene descargar de nuevo `experts-04.safetensors` a `experts-71.safetensors`.
- Requiere una version concreta de vLLM (build rc1.dev) y driver NVIDIA 595 o superior con CUDA 13.2. La version estable v0.36.0 de vLLM no lo carga.
- En H100/H200 hay que usar `--moe-backend marlin`; el kernel por defecto de vLLM recorta activaciones.
- El parser de razonamiento emite etiquetas think: si no se desactiva el thinking con `chat_template_kwargs.enable_thinking=false`, el modelo consume tokens en ese bloque y puede afectar al formato de respuesta.
- Solo admite ingles y chino, por lo que el uso en castellano no esta garantizado como idioma entrenado.
- El propio modelo declara una tasa de alucinacion del 20,8% en AA-Omniscience: conviene validar las respuestas factuales en produccion.
- Despliegue costoso: exige un nodo de cuatro GPU H100/H200 y 81,6 GiB por GPU; no apto para entornos con memoria reducida.
- La licencia MIT permite uso comercial, pero se recomienda revisar NOTICE y LICENSE del repositorio por los avisos heredados de inclusionAI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.3-flash-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Variante alternativa Strata: https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/ling-3.3-flash-nvfp4/
- Drafter inclusionAI: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- PR de vLLM: https://github.com/vllm-project/vllm/pull/77379
- Documentacion de benchmarks del repositorio: `BENCHMARKS.md` y `accuracy-kl-dark.png` (rutas relativas a la model card)
- Repositorio de inclusionAI en ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
- Organizacion inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
