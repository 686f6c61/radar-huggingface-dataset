# Omega-Factory/Muse-Glimmer-30B-Turbo-GGUF

## Resumen

Muse-Glimmer-30B-Turbo-GGUF es una compilacion de pesos cuantizados en formato GGUF del modelo denso multimodal Muse-Glimmer-30B, publicado por Omega-Factory bajo licencia Apache 2.0. El modelo base, desarrollado por meta-models, procesa texto e imagen (pipeline image-text-to-text) y cuenta con 26.852.672.512 parametros segun la model card, aunque el campo de parametros reales en safetensors del Hub indica 24.930.840.064, una discrepancia atribuible al pruning estructural aplicado sobre las capas feed-forward antes de la cuantizacion.

La relevancia de esta publicacion reside en su estrategia de compresion: parte de un footprint de 55,73 GB en BF16 y lo reduce a 16,87 GB con la variante Q4_K_M (un 69,7 % menos), manteniendo el rendimiento en benchmarks de razonamiento y matematicas dentro del margen de error estadistico respecto al modelo original. Incluye ademas las variantes Q8_0, Q2_K y Base-BF16, junto con el proyector multimodal en BF16 necesario para el procesamiento de imagenes.

El modelo esta pensado para despliegue local mediante llama.cpp, llama-server u Ollama, con soporte de offload completo en GPU y Flash Attention. Su ventana de contexto alcanza los 131.072 tokens, lo que lo situa en la gama alta de modelos densos de ~25-30B parametros orientados a inferencia eficiente en hardware de consumo y servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (dense), 52 capas, FFN width 19968 -> 17152 tras pruning |
| Parametros totales | 26.852.672.512 (model card) / 24.930.840.064 (safetensors del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Base-BF16, Q8_0, Q4_K_M (recomendada), Q2_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con un ancho de FFN que pasa de 19968 a 17152 neuronas tras el pruning estructural aplicado por Omega-Factory sobre las capas feed-forward. Esta compilacion no entrena pesos nuevos: parte de la revision `1297fd7dfeac` del modelo meta-models/Muse-Glimmer-30B, poda las capas FFN y posteriormente cuantiza el resultado. La model card aclara que el campo `base_model_relation` del Hub solo admite los valores adapter, finetune, merge y quantized, por lo que se ha etiquetado como `quantized` al no existir una categoria especifica para modelos podados.

La cuantizacion se ha realizado con imatrix, segun las etiquetas del repositorio, y se acompania de un proyector multimodal (`Muse-Glimmer-30B-Turbo-mmproj-BF16.gguf`) que habilita la entrada de imagenes. No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. Cada artefacto publicado esta vinculado a un hash SHA-256 y acompanado de evaluaciones pareadas en BF16 con pruebas de McNemar para medir la fidelidad de la compresion.

## Capacidades

- Generacion de texto conversacional en ingles con contexto largo de hasta 131.072 tokens.
- Procesamiento de imagen y texto (image-text-to-text) mediante el proyector multimodal incluido.
- Razonamiento matematico y resolucion de problemas tipo GSM8K y MATH-500.
- Razonamiento de sentido comun y preguntas de opcion multiple (ARC-Challenge).
- Inferencia local con llama.cpp, llama-server y Ollama.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de Flash Attention y offload completo de capas a GPU (`-ngl 99 -fa on`).
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener dialogos multi-turno con contexto de hasta 131.072 tokens, adecuado para sesiones largas de soporte o consultoria donde se acumula historial extenso sin truncar.
- Analisis de documentos con imagenes: gracias al proyector multimodal, permite describir fotografias, capturas o diagramas combinados con texto, util en tareas de accesibilidad o extraccion de informacion visual.
- Razonamiento matematico asistido: con un 93 % en GSM8K en Q4_K_M, es apto para tutoria de problemas aritmeticos y verificacion de calculos paso a paso en entornos educativos.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante Q4_K_M de 16,87 GB cabe en tarjetas de 24 GB (RTX 3090/4090) con offload parcial o total, permitiendo prototipado sin infraestructura de servidor.
- Evaluacion de robustez de cuantizaciones: los artefactos incluyen benchmarks pareados y flips de McNemar, utiles para investigadores que estudian el impacto de la compresion en modelos multimodales.
- Procesamiento por lotes en servidor: con llama-server y Flash Attention sobre 2x NVIDIA H200, segun el entorno evaluado por el autor, puede servir peticiones concurrentes de texto e imagen en pipelines internos.
- Generacion de descripciones de imagenes a escala: el par GGUF + mmproj permite automatizar el etiquetado de catalogos visuales en ingles.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre muestras pareadas de 200 preguntas por benchmark:

| Variante | ARC-MC | GSM8K | MATH-500 | Estado |
|---|---:|---:|---:|---|
| Base-BF16 | 97,00 % | 92,00 % | 48,00 % | Referencia |
| Q8_0 | 98,00 % (+1,00 pp) | 92,50 % (+0,50 pp) | 51,00 % (+3,00 pp) | Casi sin perdida |
| Q4_K_M | 98,00 % (+1,00 pp) | 93,00 % (+1,00 pp) | 48,50 % (+0,50 pp) | Recomendada |
| Q2_K | 95,00 % (-2,00 pp) | 90,50 % (-1,50 pp) | 40,00 % (-8,00 pp) | Edge restringido |

Intervalos de confianza al 95 % para Q4_K_M: ARC-MC [-0,96, 2,96], GSM8K [-0,96, 2,96], MATH-500 [-4,41, 5,41]. El autor advierte que los deltas positivos pequenos son varianza de evaluacion y no una mejora real sobre BF16. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el tamano en disco no equivale a VRAM; Q4_K_M ocupa 16,87 GB en disco y Q8_0 26,51 GB, a lo que hay que sumar la cache KV, que crece con el contexto (hasta 131.072 tokens).
- GPU recomendadas: el autor evaluo el modelo en 2x NVIDIA H200; para Q4_K_M son razonables RTX 4090/3090 (24 GB) con offload total o parcial, y A100/H100 para contexto completo.
- GPU de consumo: Q4_K_M cabe en tarjetas de 24 GB; Q2_K (11,84 GB) es viable en GPUs de 16 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), `llama-server`, Ollama y descarga via `huggingface-cli`.
- Parametros de ejecucion recomendados: `-ngl 99 -fa on` para offload completo con Flash Attention; temperatura 0.0 y seed 42 para evaluacion determinista; 0.6-0.7 con `min_p = 0.01` para chat interactivo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (densos multimodales de ~25-30B) con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion inherente a modelos generativos, sin datos especificos de mitigacion en la model card.
- La variante Q2_K degrada MATH-500 en 8 puntos porcentuales y no se recomienda para tareas matematicas exigentes.
- El modelo ha sido podado estructuralmente en las capas FFN, lo que puede alterar comportamientos no cubiertos por los tres benchmarks evaluados.
- Los benchmarks se basan en muestras de 200 preguntas; los intervalos de confianza cruzan cero en varios casos, por lo que no garantizan equivalencia con BF16 en todos los prompts.
- El tamano en disco no es una medida de VRAM: la cache KV con 131.072 tokens de contexto puede exceder la memoria de GPUs de consumo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base meta-models/Muse-Glimmer-30B.
- No se documenta soporte de tool calling, agentes o modo thinking; su uso en pipelines agenticos requeriria validacion adicional.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Muse-Glimmer-30B-Turbo-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Pagina de release y benchmarks: https://omega-factory.ai/models/muse-glimmer-30b-turbo-gguf-v1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
