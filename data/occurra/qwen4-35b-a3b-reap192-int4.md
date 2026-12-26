# occurra/Qwen4-35B-A3B-REAP192-int4

## Resumen

occurra/Qwen4-35B-A3B-REAP192-int4 es una variante cuantizada y podada del modelo Qwen4-35B-A3B (MoE de la familia Qwen), creada por el usuario occurra mediante la herramienta `build_reap_model.py` de Occurra VMS. La modificacion aplica tecnicas de reduccion de expertos enrutados (REAP, 192 expertos por capa MoE) junto con cuantizacion compresiva: los expertos enrutados pasan a `int4` y las proyecciones de atencion y los expertos compartidos a `int8`, empleando el formato `compressed-tensors`.

El objetivo de la variante es reducir el peso en disco y en memoria para permitir su carga en vLLM con un modelo base cuyos pesos completos resultarian mas costosos. Se trata de un modelo muy reciente (26 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta, y el autor no documenta licencia, idiomas nin resultados de benchmarks en la model card. Su relevancia reside principalmente como ejemplo de flujo de compresion MoE util para desarrolladores que necesitan desplegar modelos de esta familia en infraestructura con memoria restringida.

La informacion disponible es muy limitada: no hay datos sobre contexto, parametros activos, dataset de entrenamiento, licencia ni idiomas en la model card ni en los metadatos de Hugging Face. Esta ficha recoge fielmente lo disponible y marca el resto como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) base; variante REAP con 192 expertos enrutados por capa |
| Parametros totales | no disponible (el tamano del repo es de 39.2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 en expertos enrutados; int8 en proyecciones de atencion y expertos compartidos; formato compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors) |
| Modelos base | Qwen/Qwen4-35B-A3B y Qwen/Qwen4-35B-A3B-FP8 |
| Repo size | 39.2 GB |

## Arquitectura y entrenamiento

No se disponible informacion detallada sobre la arquitectura interna del modelo base Qwen4-35B-A3B ni sobre su entrenamiento (tokens, composicion del dataset, RLHF/DPO, etc.). Por la nomenclatura del repo (`qwen4_moe`) y las referencias a expertos enrutados y expertos compartidos, se infiere que el modelo base es una arquitectura Mixture of Experts (MoE) con expertos compartidos y expertos enrutados por capa; sin embargo, no hay confirmacion de esto en la informacion proporcionada.

La innovacion de esta variante concreta es la combinacion de poda REAP con cuantizacion mixta: los expertos enrutados se almacenan en int4 (mayor reduccion) mientras que las proyecciones de atencion y los expertos compartidos permanecen en int8 para preservar precision en las partes mas sensibles del modelo. El script `build_reap_model.py` de Occurra VMS se encarga de construir el modelo de modo que sea carga­ble por vLLM. No se dispone de informacion sobre decodificacion especulativa, atencion lineal ni otras tecnicas.

## Capacidades

No se han documentado capacidades especificas del modelo en la informacion disponible. Por tratarse de una derivacion de Qwen4-35B-A3B, se espera que herede las capacidades del modelo base, pero no se detallan:

- Generacion de texto: no disponible (se espera que si, como modelo base)
- Razonamiento y matematicas: no disponible
- Generacion de codigo: no disponible
- Vision: no disponible
- Tool calling / function calling: no disponible
- Soporte de agentes: no disponible
- Capacidades multilingues: no disponible (idiomas no disponibles)
- Modo de razonamiento extendido: no disponible

## Casos de uso

Al no existir documentacion de capacidades ni benchmarks, los casos de uso se plantean como escenarios genericos compatibles con un modelo MoE de esta familia y con su soporte declarado en vLLM:

- Despliegue en vLLM: el modelo esta construido explicitamente para cargarse en vLLM, por lo que el escenario mas claro es servirlo mediante vLLM en entornos donde la version FP8 del base excede la memoria disponible.
- Inferencia con memoria GPU limitada: la combinacion int4/int8 y la poda REAP reducen el peso monoclonal del repo (39.2 GB) respecto a las variantes FP8 y BF16 del base, permitiendo su uso en GPUs con menos memoria.
- Prototipado e investigacion sobre tecnicas de compresion MoE: como ejemplo reproducible de flujo REAP + cuantizacion mixta, puede servir a investigadores que evaluan trade-offs de precision entre expertos enrutados y compartidos.
- Servicio de generacion de texto multiusuario: si se confirma que hereda las capacidades del base Qwen4-35B-A3B, podria emplearse como backend de chat o asistente en produccion mediante vLLM (el contexto maximo concreto no esta disponible).
- Integracion en pipelines internos de evaluacion: util para comparar contra Qwen4-35B-A3B-FP8 y medir el impacto de la cuantizacion en tareas internas (no hay datos publicos de dicho impacto).
- Pruebas de cuantizacion en CI/CD: el hecho de que el modelo se construya mediante script (`build_reap_model.py`) facilita integrarlo en procesos reproducibles de generacion y validacion de variantes comprimidas.

No se recomienda emplear el modelo en tareas de produccion documentadas como criticas hasta que exista una model card con benchmarks, licencia e idiomas declarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma publicada. El tamano del repo es de 39.2 GB, lo que sirve como cota superior para el almacenamiento de pesos; la VRAM real depende del formato en carga, del contexto configurado y del framework (vLLM), datos no disponibles.
- GPU recomendadas: no disponible. El modelo se construye para vLLM, por lo que se espera compatibilidad con GPUs NVIDIA con soporte de int4/int8 (Ampere y posteriores, p. ej. A100, H100, RTX 4090), pero no hay confirmacion en la informacion proporcionada.
- Cabida en GPU consumer: no disponible; habria que verificar la VRAM real ocupada en vLLM con el contexto deseado.
- Opciones de despliegue: vLLM (declarado por el autor). No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado de documentacion |
|---|---|---|---|---|---|
| occurra/Qwen4-35B-A3B-REAP192-int4 | no disponible (repo 39.2 GB) | no disponible | no disponible | safetensors (compressed-tensors, int4/int8) | Model card minima; 0 descargas |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | safetensors | Base oficial (referenciado por el modelo) |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | no disponible | no disponible | FP8 | Variante FP8 del base (referenciada) |

La comparativa se limita a estos tres modelos por ser los unicos relacionados que aparecen en la informacion proporcionada. No hay datos de parametros, contexto, rendimiento ni licencia para ninguno de ellos.

## Limitaciones y advertencias

- Licencia: no declarada en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido o bajo que terminos. Se debe consultar la licencia del modelo base Qwen4-35B-A3B antes de cualquier uso en produccion.
- Idiomas: no disponibles; no se puede garantizar el comportamiento en castellano ni en otros idiomas concretos.
- Longitud de contexto: no disponible; no se recomienda asumir el contexto del base sin verificarlo.
- Podado y cuantizado: al haberse aplicado poda REAP y cuantizacion mixta int4/int8, es previsible una degradacion respecto al modelo base FP8/BF16; no hay benchmarks publicados para cuantificar dicha degradacion.
- Fiabilidad del repo: creado y actualizado el 26 de diciembre de 2026, con 0 descargas y 0 likes; no hay evidencia publica de validacion ni de uso por terceros.
- Reproducibilidad: la model card indica que el modelo se genera mediante `build_reap_model.py` de Occurra VMS, pero no se proporciona enlace publico al script ni a la version concreta.
- Riesgo de alucinacion: no evaluado; como cualquier modelo de lenguaje, no hay garantia de que los datos generados sean correctos.
- Soporte limitado: el autor solo documenta que se construye para que lo cargue vLLM; otros runtimes no estan soportados de forma declarada.

## Enlaces

- Modelo: https://huggingface.co/occurra/Qwen4-35B-A3B-REAP192-int4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Herramienta de construccion: `build_reap_model.py` de Occurra VMS (sin enlace publico disponible)
- Paper REAP: no disponible
