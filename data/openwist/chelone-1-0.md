# Openwist/Chelone-1.0

## Resumen

Chelone 1.0 es un modelo de lenguaje causal de aproximadamente 1.200 millones de parametros (1.170.340.608 segun los pesos en safetensors) desarrollado por Openwist y especializado en ingenieria y matematicas avanzadas. Se obtiene mediante un ajuste fino con LoRA (r=16, alpha=32) sobre LiquidAI/LFM2.5-1.2B-Instruct, cuyos pesos se fusionan en un unico modelo publicado. El objetivo es ofrecer razonamiento paso a paso con llamadas a herramientas de calculo (calculadora, conversion de unidades y ejecucion de Python) en entornos donde un modelo pequeno se ejecuta localmente.

El modelo hereda la arquitectura LFM2 del modelo base de LiquidAI, con una ventana de contexto declarada de 128K tokens, aunque el ajuste fino se realizo sobre secuencias de hasta 2.048 tokens y el comportamiento en contexto largo no fue evaluado. Su idioma principal es el ingles y se distribuye bajo la LFM Open License v1.0, con pesos en formato Transformers y una variante GGUF Q8_0 en un repositorio separado.

Su relevancia practica reside en el nicho: calculos de diseno preliminar en ingenieria (dimensionado de baterias y trenes de potencia de vehiculos electricos, actuacion y energia de robots humanoides) con trazabilidad de unidades y supuestos, manteniendo el formato de tool calling del modelo base. En la comparativa publicada por el propio autor queda en cuarta posicion entre los modelos de la clase 1.2B evaluados, por detras de Glaux 1.0, Aletheia 1.0 y Logistes 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal basado en LFM2 (modelo base LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.170.340.608 (~1,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens en el modelo base; ajuste fino sobre secuencias de hasta 2.048 tokens; comportamiento en contexto largo no evaluado |
| Tipos de cuantizacion | GGUF Q8_0 publicado; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (principal) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | safetensors (Transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

Chelone 1.0 parte de LiquidAI/LFM2.5-1.2B-Instruct, un modelo causal de la familia LFM2, y se ajusta mediante LoRA con rango 16 y alpha 32, fusionando despues los adaptadores en los pesos base para publicar un unico checkpoint. El entrenamiento se centra en tareas de ingenieria y matematicas con razonamiento explicito: reformulacion del problema, eleccion de metodo, calculo paso a paso y verificacion del resultado (unidades, orden de magnitud, sustitucion). El modelo aprende a delegar calculos en tres herramientas: `python_exec`, `calculator` y `convert_units`, en lugar de estimar resultados largos a mano.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO adicionales sobre el modelo base. El ajuste se realizo sobre secuencias de hasta 2.048 tokens, muy por debajo de la ventana de 128K del modelo base, y no se evaluo el comportamiento en contexto largo. Se conserva el formato de tool calling nativo del modelo base, con llamadas delimitadas por etiquetas especiales de herramienta.

## Capacidades

- Razonamiento paso a paso en problemas de ingenieria y matematicas, con supuestos y unidades explicitos.
- Llamada a herramientas `calculator`, `convert_units` y `python_exec` para calculos y simulaciones.
- Cobertura de dominios concretos: tren de potencia y dimensionado de baterias de vehiculos electricos, actuacion y energia de robots humanoides, y codigo de ingenieria general.
- Conserva la capacidad de seguir instrucciones y el formato de tool calling del modelo base.
- Generacion de codigo orientada a calculo y simulacion mediante ejecucion de Python.
- Conversacion multi-turno con rol de sistema definido por el desarrollador.
- Capacidades multilingues limitadas: el modelo esta entrenado y orientado principalmente al ingles.

## Casos de uso

- Dimensionado preliminar de baterias y trenes de potencia de vehiculos electricos: el modelo plantea el problema, aplica formulas y usa `calculator` o `python_exec` para obtener cifras con unidades, lo que permite iterar rapidamente sobre escenarios de diseno sin salir de un portatil.
- Calculo de actuacion y energia en robots humanoides: estimacion de pares, velocidades y consumo energetico por articulacion, con verificacion de orden de magnitud mediante herramientas.
- Asistente de ingenieria en local para equipos con requisitos de privacidad: al ser un modelo de 1,2B, puede desplegarse en estaciones de trabajo sin enviar datos de diseno a la nube.
- Conversion y comprobacion de unidades en pipelines de calculo: el uso de `convert_units` reduce errores dimensionales en cadenas de calculo repetitivas.
- Generacion y ejecucion de scripts de calculo en Python: el modelo produce codigo y lo ejecuta mediante `python_exec` para validar resultados numericos antes de incorporarlos a un informe.
- Apoyo a la docencia tecnica: explicaciones paso a paso de problemas de ingenieria con supuestos visibles, utiles como material de estudio o para revision de ejercicios.
- Preprocesado en pipelines de documentacion tecnica: redaccion de memorias de calculo preliminares que despues revisa un ingeniero cualificado.

## Benchmarks y rendimiento

Resultados publicados por el autor en Openwist Models Benchmark v1 (nueve tareas):

| Tarea | Chelone 1.0 | Modelo base (LFM2.5-1.2B-Instruct) | Referencia |
|---|---|---|---|
| Calculos de ingenieria | 72,5% | Igual dentro del error de muestreo | Qwen3-1.7B: 85,0% |
| Resto de tareas (conjunto de nueve) | Mejora en 6, empata en 1, ligeramente inferior en 2 | Referencia | No disponible por tarea |
| Media global | Sexta de nueve modelos evaluados; cuarta entre los de clase 1.2B | No disponible | Glaux 1.0, Aletheia 1.0 y Logistes 1.0 por delante en la clase 1.2B |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 2,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 3-4 GB.
- VRAM estimada en GGUF Q8_0: aproximadamente 1,3 GB para pesos, con margen adicional para contexto.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo, RTX 3050, RTX 4060, RTX 4090); tambien es viable en CPU mediante llama.cpp u Ollama.
- GPU recomendadas para mayor throughput: A100, H100 o L40S para servir en lote; RTX 4090 para uso individual de baja latencia.
- Opciones de despliegue: Transformers (repositorio principal), llama.cpp u Ollama con la variante GGUF Q8_0, y servidores compatibles con la API de endpoints (tag `endpoints_compatible`). vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea de ingenieria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chelone 1.0 | ~1,2B | 128K (base); ajuste a 2.048 tokens | 72,5% | LFM Open License v1.0 | Hugging Face, GGUF, Ollama |
| LFM2.5-1.2B-Instruct (base) | ~1,2B | 128K | Igual dentro del error de muestreo | LFM Open License v1.0 | Hugging Face |
| Qwen3-1.7B | ~1,7B | No disponible | 85,0% | No disponible en la informacion | Hugging Face |
| Glaux 1.0, Aletheia 1.0, Logistes 1.0 | Clase 1.2B | No disponible | Por delante de Chelone en la media del benchmark | No disponible | Hugging Face |

## Limitaciones y advertencias

- El ajuste fino se realizo sobre secuencias de hasta 2.048 tokens; el comportamiento en contexto largo no fue evaluado y no debe asumirse el rendimiento a 128K del modelo base.
- El modelo es ligeramente inferior a su base en dos tareas del benchmark (calculos de ingenieria y tool calling), aunque las diferencias son pequenas respecto al error de muestreo.
- Idioma principal ingles; el rendimiento en castellano no esta evaluado ni declarado.
- Riesgo de alucinacion en calculos y supuestos: el modelo puede omitir verificaciones o asumir datos de entrada no proporcionados; el prompt de sistema recomienda pedir los datos faltantes, pero no lo garantiza.
- Uso fuera de alcance declarado: decisiones de ingenieria criticas para la seguridad sin revision cualificada, y presentaciones para certificacion o cumplimiento normativo.
- Los resultados son estimaciones de diseno preliminar, no aprobaciones tecnicas.
- Licencia LFM Open License v1.0: revisar las condiciones antes de uso comercial; no es una licencia de codigo abierto estandar.
- No se han publicado datos sobre sesgos, composicion del dataset de ajuste ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Openwist/Chelone-1.0
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Variante GGUF: https://huggingface.co/Openwist/Chelone-1.0-GGUF
- Dataset de benchmarks: https://huggingface.co/datasets/Openwist/openwist-models-benchmark
- Web del desarrollador: https://openwist.com
- Plataforma: https://platform.openwist.com
- Ollama: https://ollama.com/Openwist/chelone
- Perfil del autor: https://huggingface.co/Openwist
