# scottlowry/Qwen3.6-35B-A3B-oQ4e-mtp

## Resumen

Qwen3.6-35B-A3B-oQ4e-mtp es una cuantizacion mixta de precisión del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario scottlowry. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado en formato MLX (Apple Silicon) generado con la herramienta oQ de oMLX v0.7.4.dev1. El objetivo es permitir la ejecucion del modelo base en hardware de Apple con un consumo de memoria reducido: el checkpoint completo ocupa 20,614 GiB, con una media efectiva de 4,925 bits por peso.

El modelo base pertenece a la familia Qwen3.6 con arquitectura MoE (mezcla de expertos), 35.951.822.704 parametros totales y un subconjunto activo por token (segun la nomenclatura A3B, del orden de miles de millones de parametros activos, aunque el dato exacto no esta disponible en la informacion proporcionada). Incluye modulos de vision (0,447B de parametros) y una cabeza MTP (multi-token prediction, 0,845B), lo que sugiere capacidades multimodales y decodificacion especulativa.

La relevancia de esta publicacion es practica: ofrece una via para ejecutar un modelo MoE de ~36B en equipos con memoria unificada limitada mediante cuantizacion selectiva, manteniendo en 8 bits o BF16 las capas mas sensibles (6,474% en 8-bit grupo 64, 1,329% en BF16) y comprimiendo el grueso del modelo a 4 bits. La ficha se centra en lo que se puede afirmar con los datos disponibles; muchos metadatos del modelo base (licencia, idiomas, benchmarks) no estan publicados en esta pagina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen3_5_moe) con modulo de vision y cabeza MTP |
| Parametros totales | 35.951.822.704 (35,952B) |
| Parametros activos | no disponible (nomenclatura A3B sugiere subconjunto activo reducido; cifra exacta no publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64 (91,838%), affine 8-bit grupo 64 (6,474%), affine 8-bit grupo 128 (0,359%), BF16 (1,329%); media efectiva 4,925 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), libreria mlx; repo de 22,1 GB |
| Desglose de almacenamiento | LM: 34,661B / 19,313 GiB; vision: 0,447B / 0,832 GiB; MTP: 0,845B / 0,468 GiB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un entrenamiento nuevo. El modelo base Qwen3.6-35B-A3B emplea una arquitectura de mezcla de expertos (etiqueta qwen3_5_moe) con 35,952B de parametros totales, de los cuales una fraccion se activa por token. La nomenclatura A3B indica un regimen de activacion reducido, pero la cifra concreta de parametros activos no esta publicada en la informacion disponible. El checkpoint incorpora ademas un modulo de vision de 0,447B de parametros, lo que apunta a capacidades de comprension de imagenes, y una cabeza MTP de 0,845B orientada a prediccion multi-token.

La cuantizacion se realizo con oQ (oMLX v0.7.4.dev1) en modo de precision mixta: el 91,838% de los pesos logicos se almacena en affine 4-bit con grupo 64 (4,50 bits efectivos), mientras que un 6,474% se mantiene en affine 8-bit grupo 64 (8,50 bits efectivos), un 0,359% en 8-bit grupo 128 (8,25 bits) y un 1,329% en BF16 (16 bits). Esta asignacion selectiva preserva en mayor precision las capas presumiblemente mas sensibles a la cuantizacion. El resultado es un checkpoint de 20,614 GiB con media de 4,925 bits/peso. El autor indica que el modelo fue recuantizado el 2026-11-11 y recomienda volver a descargarlo si se tenia una copia anterior. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.6-35B-A3B, si bien no se detallan en la model card.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0,447B de parametros, lo que indica soporte de entrada multimodal (imagenes).
- Prediccion multi-token (MTP): la cabeza MTP de 0,845B permite decodificacion especulativa o generacion de varios tokens por paso, con la mejora de latencia correspondiente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint en formato MLX esta pensado para ejecutarse con la libreria mlx en equipos Mac con memoria unificada; sus 20,614 GiB de almacenamiento permiten cargarlo en configuraciones de 32 GB o superiores, algo inviable con el modelo en BF16.
- Prototipado de asistentes multimodales en local: gracias al modulo de vision, se puede construir un asistente que reciba imagenes y texto sin enviar datos a la nube, util para entornos con requisitos de privacidad.
- Evaluacion de modelos MoE de gran tamano sin infraestructura GPU: investigadores que quieran estudiar el comportamiento de un MoE de ~36B pueden hacerlo en un portatil o estacion de trabajo Mac, reduciendo el coste de experimentacion.
- Generacion de texto con decodificacion especulativa: la cabeza MTP incluida permite experimentar con tecnicas de prediccion multi-token para reducir la latencia por token generado en comparacion con decodificacion autoregresiva estandar.
- Desarrollo y depuracion de pipelines MLX: el checkpoint sirve como caso de prueba realista para validar herramientas de cuantizacion, carga de safetensors y ejecucion de modelos MoE en el ecosistema MLX.
- Fines educativos y de investigacion sobre cuantizacion mixta: la distribucion de bits publicada (4/8/BF16 por capas) permite analizar el impacto de la precision selectiva en la calidad de salida y en el uso de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 22,1 GB de repositorio; el checkpoint cargado ocupa 20,614 GiB (19,313 GiB del LM, 0,832 GiB de vision, 0,468 GiB de MTP).
- Memoria para inferencia: se necesita al menos la huella del checkpoint mas el espacio de activaciones y cache KV; con 20,614 GiB de pesos, un equipo con 32 GB de memoria unificada es el minimo razonable, y 48-64 GB dan margen para contextos largos.
- GPU: el formato MLX esta orientado a Apple Silicon (series M1/M2/M3/M4); no es directamente compatible con CUDA. Para GPU NVIDIA (A100, H100, RTX 4090) habria que reconvertir el modelo a otro formato, lo que no se cubre en esta publicacion.
- Consumer GPU: no aplica en el sentido habitual; el equivalente consumer es un Mac con memoria unificada de 32 GB o mas.
- Opciones de despliegue: libreria mlx (mlx-lm) en macOS; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Formato | Licencia |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-oQ4e-mtp (este) | 35,952B | no disponible | Mixta 4/8/BF16, 4,925 bits/peso | MLX safetensors | no disponible |
| Qwen/Qwen3.6-35B-A3B (base) | 35,952B | no disponible | BF16 (presumible) | safetensors | no disponible |
| Alternativas de ~30-40B en MLX | no disponible | no disponible | no disponible | MLX | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de contexto para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo original: la calidad de salida puede degradarse respecto al modelo base en BF16, especialmente en tareas sensibles a la precision numerica (matematicas, codigo).
- La cuantizacion mixta preserva solo el 1,329% de los pesos en BF16 y el 6,474% en 8-bit; el resto (91,838%) esta en 4 bits, lo que puede afectar a capas no identificadas publicamente.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base Qwen/Qwen3.6-35B-A3B antes de cualquier despliegue en produccion.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- Dependencia de Apple Silicon: el formato MLX limita su uso a hardware Apple; no es portable directamente a CUDA.
- Versionado: el autor recomienda volver a descargar el modelo si se tenia una copia anterior al 2026-11-11; las copias antiguas pueden diferir en calidad.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en esta publicacion.
- Sesgos: no documentados en la informacion disponible.
- Contexto maximo no publicado: planificar el despliegue sin asumir una ventana concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scottlowry/Qwen3.6-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
