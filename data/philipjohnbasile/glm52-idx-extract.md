# philipjohnbasile/glm52-idx-extract

## Resumen

`glm52-idx-extract` es un artefacto de extraccion publicado por Wisp Science Lab (cuenta de Hugging Face `philipjohnbasile`) que contiene unicamente los tensores del indexador de atencion dispersa (DSA, *sparse attention*) del modelo `zai-org/GLM-5.2` de Z.ai. No es un modelo de lenguaje: es un componente de 197,2 MB (0,20 GB) pensado para motores de inferencia que implementan la ruta DSA de GLM-5.2, de modo que no sea necesario descargar los shards completos del checkpoint original para conservar ese pequeno conjunto de pesos.

El modelo base, GLM-5.2, es un transformer de tipo mezcla de expertos (MoE) con 743B parametros totales y 39B activos, licencia MIT, cuya atencion usa un indexador aprendido para seleccionar un subconjunto top-k de tokens pasados cuando el contexto supera `index_topk`, en lugar de atender de forma densa sobre toda la secuencia. Los tensores extraidos son los pesos de ese indexador, copiados sin modificacion desde el checkpoint fuente.

La relevancia del artefacto es practica: sirve como pieza intermedia para flujos de conversion y despliegue en Apple Silicon mediante el motor `iliria`, que ejecuta GLM-5.2 desde SSD haciendo streaming de expertos desde disco. El convertidor de `iliria` admite `--keep-idx` para generar exactamente este artefacto, por lo que el repositorio ahorra ese paso. No incluye evaluacion independiente ni puede generar texto por si mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Componente de indexador DSA (atencion dispersa) extraido de un transformer MoE `GlmMoeDsaForCausalLM` |
| Parametros totales | No aplica al artefacto (el modelo base GLM-5.2 tiene 743B) |
| Parametros activos | No aplica al artefacto (el modelo base tiene 39B activos) |
| Longitud de contexto | No disponible (depende del modelo base y de `index_topk`) |
| Tipos de cuantizacion | No disponible; los tensores del indexador no estan cuantizados y se conservan con valores sin modificar (tag `fp8` en el repositorio) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`out-idx-*.safetensors`), mas `config.json` y `generation_config.json`; `_meta/` con ficheros de tokenizer |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es una extraccion pura. Los tensores corresponden al indexador aprendido que GLM-5.2 emplea en su ruta de atencion dispersa. Cuando la longitud de contexto supera el umbral `index_topk`, el indexador selecciona un subconjunto top-k de tokens pasados sobre los que atender, en lugar de calcular atencion densa sobre toda la ventana. Esto reduce el coste computacional y de memoria en contextos largos, a cambio de un pequeno modulo adicional de parametros que decide que tokens entran en el top-k.

El repositorio incluye el `config.json` de GLM-5.2, que identifica la arquitectura de origen (`GlmMoeDsaForCausalLM`) pero no implica que el artefacto sea autosuficiente. La extraccion se realizo con el convertidor del motor `iliria` (opcion `--keep-idx`), que ejecuta GLM-5.2 en Apple Silicon haciendo streaming de los expertos desde SSD. No hay reentrenamiento, ajuste fino, RLHF ni cuantizacion de los tensores del indexador: los valores son los del checkpoint original de Z.ai.

## Capacidades

- No genera texto: es un componente, no un modelo de lenguaje completo.
- Proporciona los pesos del indexador de atencion dispersa necesarios para activar la ruta DSA de GLM-5.2 en motores compatibles.
- Permite reconstruir un contenedor de inferencia de GLM-5.2 sin descargar los shards completos solo para conservar el indexador.
- Util para flujos de conversion y empaquetado (`--keep-idx` en `iliria`).
- No soporta tool calling, agentes, vision ni audio por si mismo; esas capacidades pertenecen al modelo base.
- Capacidades multilingues: no disponibles en este artefacto.

## Casos de uso

- Despliegue de GLM-5.2 en Apple Silicon: se combina este artefacto con el resto del checkpoint en un contenedor gestionado por `iliria`, que hace streaming de expertos desde SSD y activa la ruta DSA cuando el contexto supera `index_topk`.
- Conversion de checkpoints: el convertidor de `iliria` puede generar este mismo artefacto con `--keep-idx`; descargarlo evita repetir la extraccion desde los shards originales.
- Investigacion sobre atencion dispersa: permite aislar y estudiar los tensores del indexador de GLM-5.2 sin manejar un checkpoint de 743B parametros.
- Desarrollo de motores de inferencia: sirve como material de prueba para implementar o validar la ruta DSA (seleccion top-k de tokens pasados) en un runtime propio.
- Auditoria de pesos: al ser valores sin modificar extraidos del checkpoint MIT, facilita comparaciones y verificaciones de integridad frente al modelo original.
- Empaquetado ligero para distribucion: un contenedor de inferencia puede incluir este payload de 197 MB en lugar de arrastrar shards grandes solo por el indexador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el artefacto no ha sido evaluado de forma independiente en el repositorio.

## Requisitos de hardware

- VRAM estimada: no aplica al artefacto por separado; el consumo depende del checkpoint completo de GLM-5.2 (743B totales, 39B activos) que se cargue junto a estos tensores.
- Tamano en disco del artefacto: 0,20 GB (0,18 GiB), con unos 197,2 MB en ficheros `.safetensors` de la raiz en esta revision.
- GPU recomendadas: no disponibles para el artefacto; el modelo base requiere hardware de gran capacidad (A100, H100 u equivalentes) o, alternativamente, el flujo de streaming desde SSD de `iliria` en Apple Silicon.
- Cabe en GPU de consumo: el artefacto por si solo si; el modelo completo, no en su forma original.
- Opciones de despliegue: motores que implementen la ruta DSA de GLM-5.2; el flujo documentado es `iliria` (streaming de expertos desde SSD en Apple Silicon). Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no estan documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada artefactos comparables de extraccion del indexador DSA de GLM-5.2. La comparacion natural seria con el checkpoint completo `zai-org/GLM-5.2` (743B totales / 39B activos, MIT), del que este repositorio es un subconjunto de pesos.

## Limitaciones y advertencias

- Componente unicamente: no es un modelo de lenguaje completo y no puede generar por si mismo.
- Solo es util para motores que implementan la ruta DSA de GLM-5.2; fuera de ese contexto carece de funcion.
- No hay evaluacion independiente publicada en el repositorio.
- El `config.json` incluido describe la arquitectura de origen, no la completitud autonoma del artefacto.
- Los terminos de licencia del modelo original (MIT) aplican a los pesos subyacentes; el credito de los pesos corresponde a los desarrolladores de GLM-5.2.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma propias, al no tratarse de un modelo generativo.
- El tamano indicado (0,20 GB) es un total de tamano de ficheros, no el pico de RAM necesario en ejecucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/philipjohnbasile/glm52-idx-extract
- Modelo base: https://huggingface.co/zai-org/GLM-5.2
- Wisp Science Lab: https://wisp.science/
- Registro de modelos: https://wisp.science/models/
- Guia de IA local: https://huggingface.co/spaces/philipjohnbasile/local-ai-guide
- Otros trabajos publicos: https://huggingface.co/philipjohnbasile
- Motor iliria: https://github.com/PhilipJohnBasile/iliria
