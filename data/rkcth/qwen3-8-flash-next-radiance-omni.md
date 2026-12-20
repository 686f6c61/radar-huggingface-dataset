# rkcth/Qwen3.8-Flash-Next-Radiance-Omni

## Resumen

Qwen3.8-Flash-Next-Radiance-Omni es un paquete de un solo archivo (contenedor `.omni` v3.0.0) que empaqueta una cuantizacion IQR-V4 de 4 bits del modelo Qwen/Qwen3.8-Flash-Next, junto con la torre de vision en BF16 y una cabeza especulativa MTP nativa de profundidad 3. Lo publica el usuario rkcth sobre el motor Radiance Omni, derivado a su vez del motor upstream StillDeadcode/radiance. El objetivo es ofrecer un despliegue "plug-and-play" verificado por integridad, orientado a hardware AMD ROCm/RDNA4, con perfilado de vectores de control HATS embebidos.

El modelo base es un transformer MoE multimodal (pipeline image-text-to-text) con licencia qwen-community-1.0. El contenedor pesa 113,36 GiB y esta pensado para servir con tensor parallelism sobre dos GPU de 32 GB o, en modo expert-tiered, con una GPU de 16-32 GB y 128 GB o mas de RAM del sistema. Incluye dos modos de operacion integrados (normal y `auto_uncensored` por peticion) y valores por defecto de muestreo verificados (T=0.6, top_p=0.95, top_k=20).

Su relevancia radica en que combina cuantizacion de expertos en 4 bits con decodificacion especulativa MTP y un conjunto de perfiles de razonamiento que, segun los datos del autor, elevan los resultados en tareas de matematicas y codigo respecto al modelo sin perfilado, reduciendo ademas truncamientos y tokens totales de finalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), con cabeza especulativa MTP nativa (depth 3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 64K (usado en la evaluacion QualityBench); maximo nativo no disponible |
| Tipos de cuantizacion | IQR-V4: expertos enrutados en 4 bits trellis/codebook, tronco en int8/5 bits, torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiqueta `license: other`) |
| Formato de pesos | Contenedor `.omni` v1.0/v3.0.0 (archivo unico `qwen3.8-next-flash-iqr-v4-v2.omni`, 113,36 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura Mixture-of-Experts (MoE) multimodal. Esta distribucion conserva los expertos enrutados en una cuantizacion calibrada IQR-V4 de 4 bits mediante trellis/codebook, mantiene el tronco en int8 y 5 bits, y deja la torre de vision en BF16 para preservar la calidad visual. Ademas incorpora una cabeza especulativa MTP (Multi-Token Prediction) de profundidad 3, tomada del contenedor StillDeadcode/qwen3.8-next-flash-iqr-v4, que permite decodificacion especulativa nativa sin un modelo draft separado.

El contenedor anade perfiles de vectores de control HATS v3.0.0 embebidos: un perfil `auto` activo por defecto que enruta cada peticion por perfiles ajustados de razonamiento, codigo, matematicas y formato, y un perfil `auto_uncensored` con proyeccion estatica de rechazos (escala 1.0, capas 10 a 44) activable por peticion mediante el campo `control_vector`. Se indica tambien la disponibilidad de una cache KV i8 verificada y de valores por defecto de muestreo (T=0.6, top_p=0.95, top_k=20). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con perfilado automatico de cadenas de razonamiento para reducir bucles de "thinking" descontrolados.
- Razonamiento matematico avanzado (evaluado en AIME 2024+2025).
- Generacion de codigo de dificultad alta (BigCodeBench-Hard, LiveCodeBench v6).
- Uso de herramientas y function calling (evaluado en BFCL Tools).
- Cumplimiento estricto de instrucciones y formato (IFEval Strict).
- Capacidades multimodales de imagen-texto a texto mediante la torre de vision en BF16.
- Decodificacion especulativa nativa mediante cabeza MTP de profundidad 3.
- Modo sin censura por peticion (`control_vector: auto_uncensored`) y modo sin direccionamiento (`control_vector: false`).
- Suite de herramientas co-procesador offline `omni_5` (`omni_math`, `omni_sym`, `omni_lua`, `omni_kb_search`, `omni_kb_get`) mediante `radiance-omni-proxy`.

## Casos de uso

- Razonamiento matematico asistido: con el perfil `auto` y la cabeza MTP, el modelo alcanza el 95,00% en AIME 2024+2025 segun los datos del autor, lo que lo hace adecuado para tutoria matematica o verificacion de soluciones simbolicas en pipelines educativos.
- Generacion de codigo en produccion: soporta function calling (91,75% en BFCL Tools) y puede integrarse en pipelines de CI/CD para autocompletado, generacion de pruebas o revision de parches con contexto de 64K.
- Agentes multi-paso con herramientas: la combinacion de tool calling, MTP y perfiles de razonamiento permite orquestar agentes que encadenan llamadas a APIs y consultas a bases de conocimiento mediante `omni_kb_search` y `omni_kb_get`.
- Analisis de imagenes con instrucciones textuales: al ser un modelo image-text-to-text con torre de vision BF16, puede describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas tecnicos.
- Atencion al cliente automatizada: las conversaciones multi-turno con ventana de 64K y el cumplimiento estricto de formato (92,61% en IFEval Strict) permiten mantener historicos largos y respuestas estructuradas.
- Despliegue en infraestructura AMD: el contenedor esta optimizado para ROCm/RDNA4 (gfx1201) con imagen Docker `ghcr.io/rkcth/radiance-omni:latest`, pensado para entornos con GPU Radeon AI PRO R9700 o similares.
- Evaluacion de seguridad y red teaming: el modo `auto_uncensored` por peticion permite comparar respuestas con y sin proyeccion de rechazos sin reiniciar el servidor, util para auditorias de alineacion.

## Benchmarks y rendimiento

Evaluacion QualityBench v3.0.0 del autor sobre 2x AMD Radeon AI PRO R9700 (gfx1201), `tp: 2`, `c=6`, contexto de 64K, T=0.6, seed=42, max_tokens=16384, N=1.324:

| Benchmark (N) | Stock (`off`) | Radiance Omni v3.0.0 | Ganancia relativa |
|---|---:|---:|---:|
| AIME 2024+2025 (60) | 70,00% (42/60) | 95,00% (57/60) | +35,71% |
| BFCL Tools (400) | 90,25% (361/400) | 91,75% (367/400) | +1,66% |
| IFEval Strict (541) | 92,05% (498/541) | 92,61% (501/541) | +0,61% |
| BigCodeBench-Hard (148) | 10,14% (15/148) | 31,08% (46/148) | +206,51% |
| LiveCodeBench v6 (175) | 51,43% (90/175) | 72,00% (126/175) | +40,00% |
| 5-Suite Macro (1.324) | 62,77% | 76,49% | +21,86% |
| 5-Suite Micro (1.324) | 75,98% (1.006/1.324) | 82,85% (1.097/1.324) | +9,04% |
| Truncamientos a 16K | 213 | 40 | -81,22% |
| Tokens totales de finalizacion | 5.351.668 | 4.219.110 | -21,16% |
| Tiempo total (2x R9700) | 10.514 s | 9.347 s | -11,10% |

No se han publicado resultados de benchmarks del modelo base Qwen3.8-Flash-Next en la informacion disponible.

## Requisitos de hardware

- VRAM: el contenedor completo ocupa 113,36 GiB. Con `tp: 2` se recomiendan 2 GPU de 32 GB (por ejemplo, 2x Radeon AI PRO R9700) mas 128 GB o mas de RAM del sistema en modo expert-tiered.
- Modo de una sola GPU: con `tp: 1` y 128 GB o mas de RAM del sistema, puede servirse con una GPU de 16-32 GB en modo expert-tiered (los expertos se descargan a RAM).
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201) para el despliegue evaluado; el contenedor esta orientado a ROCm/RDNA4. No se confirma soporte para A100, H100 ni RTX 4090 en la informacion disponible.
- Despliegue: imagen Docker `ghcr.io/rkcth/radiance-omni:latest` o binario nativo `radiance --config radiance.yaml`. Opcionalmente, `radiance-omni-proxy` para exponer la suite `omni_5`.
- Latencia y throughput: no se publican cifras de tokens por segundo; el tiempo total de la evaluacion (9.347 s para 1.324 tareas y 4,22 millones de tokens de finalizacion en 2x R9700) da una referencia aproximada del orden de magnitud.
- Verificacion de integridad: `omni-cvec verify qwen3.8-next-flash-iqr-v4-v2.omni --full`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Radiance-Omni (este) | no disponible (MoE) | 64K | qwen-community-1.0 | `.omni` (113,36 GiB) | Cuantizacion IQR-V4 4 bits + MTP + HATS v3 |
| Qwen/Qwen3.8-Flash-Next | no disponible (MoE) | no disponible | qwen-community-1.0 | safetensors (base) | Modelo base sin cuantizar ni perfilado |
| StillDeadcode/qwen3.8-next-flash-iqr-v4 | no disponible | no disponible | no disponible | `.rad` | Contenedor IQR-V4 base del que deriva este paquete |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes en la misma categoria.

## Limitaciones y advertencias

- Licencia qwen-community-1.0: es una licencia "other" con terminos comunitarios; conviene revisar el archivo LICENSE antes de uso comercial.
- El modelo hereda los sesgos del modelo base Qwen3.8-Flash-Next, cuyos detalles no se documentan en la informacion disponible.
- Riesgo de alucinacion presente como en cualquier LLM; el perfilado HATS reduce bucles de razonamiento pero no elimina errores factuales.
- Idiomas soportados no documentados; no se garantiza calidad multilingue fuera de los idiomas del modelo base.
- El modo `auto_uncensored` desactiva proyecciones de rechazo por peticion; su uso en produccion puede exponer contenido no filtrado y requiere controles adicionales.
- Dependencia fuerte del ecosistema Radiance Omni y de hardware AMD ROCm/RDNA4; el soporte en CUDA no esta confirmado.
- El contenedor `.omni` requiere verificacion de integridad y un runtime especifico; no es directamente cargable en vLLM, llama.cpp u Ollama segun la informacion disponible.
- Los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/rkcth/Qwen3.8-Flash-Next-Radiance-Omni
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Contenedor IQR-V4 upstream: https://huggingface.co/StillDeadcode/qwen3.8-next-flash-iqr-v4
- Motor Radiance Omni: https://github.com/rkcth/radiance-omni
- Motor Radiance upstream: https://codeberg.org/StillDeadcode/radiance
