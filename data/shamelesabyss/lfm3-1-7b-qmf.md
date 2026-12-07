# ShamelesAbyss/LFM3-1.7B-QMF

## Resumen

LFM3-1.7B-QMF es un artefacto derivado de LiquidAI/LFM3-1.7B, el modelo hibrido de 1.700 millones de parametros desarrollado por Liquid AI. En concreto, se trata de una cuantizacion en formato propietario Quantum Morph Format (QMF v1), producida por el autor independiente ShamelesAbyss bajo la etiqueta "Quantum Morph Laboratory / Project Chimera" (version 0.9.0). No es un modelo nuevo: es una reempaquetado comprimido del modelo base de Liquid AI, con pesos convertidos a un formato que solo puede ejecutarse mediante el runtime propio `qml-cli`, escrito en Rust y con soporte de ejecucion en GPU via WGPU.

La relevancia de esta publicacion es mas experimental que practica. El autor documenta mediciones de compresion agresiva (hasta 2,5 bits por parametro, con tamanos de fichero de unos 540 MB frente a los 3,46 GB del BF16 de referencia) y evalua el impacto en calidad mediante un conjunto propio llamado `titan-suite-v1`, ademas de ratios de perplejidad y acuerdo top-1. Los resultados muestran que la compresion por debajo de 3,25 bpp degrada severamente el rendimiento del modelo, especialmente en cadenas de razonamiento.

El repositorio tiene 1,9 GB, cero descargas y cero likes en el momento de la consulta. La licencia es LFM Open License v1.0, con el umbral de 10 millones de dolares de ingresos anuales que Liquid AI impone a sus derivados. No se dispone de informacion sobre pipeline, idiomas soportados ni benchmarks estandar (MMLU, HumanEval, GSM8K) en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (modelo base LiquidAI/LFM3-1.7B); el artefacto QMF es una cuantizacion propietaria sobre esa arquitectura |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QMF v1 con variantes: INT3 Hadamard (3,259 bpp), QMR-275 (2,750 bpp), QMR-250 (2,500 bpp); variantes QMR-225 y QMR-200-v2 evaluadas pero no distribuidas |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (derivado, con umbral de 10 M USD de ingresos anuales) |
| Formato de pesos | QMF v1 (Quantum Morph Format), ejecutable solo con `qml-cli` |

## Arquitectura y entrenamiento

El modelo base es LFM3-1.7B de Liquid AI, un modelo hibrido de 1.700 millones de parametros. La model card no detalla la composicion exacta de la arquitectura hibrida (proporcion de capas lineales frente a atencion clasica, tipo de mezclador de estado, etc.), por lo que ese dato no esta disponible. Tampoco se aportan datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO. El autor del artefacto QMF no ha realizado entrenamiento adicional: se limita a cuantizar los pesos del modelo base.

La innovacion tecnica del repositorio es el pipeline de compresion QMF, que combina transformadas de Hadamard con politicas de cuantizacion propietarias (QMR-275, QMR-250) y un runtime en Rust con ejecucion GPU via WGPU. El autor reporta que las 154 operaciones lineales y de embedding se ejecutan en GPU sin fallback a CPU, con cache KV en int8. El punto interesante es la ventana operativa documentada: en modelos hibridos con modo de razonamiento, la compresion por debajo de 2,750 bpp provoca bucles de repeticion en las cadenas de razonamiento (etiquetas think), por lo que el autor retiro las variantes QMR-225 y QMR-200-v2. Esto convierte al repositorio en una fuente util de datos empiricos sobre los limites de cuantizacion en modelos hibridos pequenos con thinking.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, heredado del modelo base LFM3-1.7B.
- Razonamiento matematico basico (el ejemplo de la model card es "Compute 17 * 24").
- Soporte de cadenas de razonamiento con etiquetas think, con stripping de la traza para validar la respuesta final.
- Capacidades hibridas propias de la arquitectura Liquid (no detalladas en la model card).
- Ejecucion en GPU via WGPU con cache KV en int8.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni multilingues en la informacion disponible.

## Casos de uso

- Evaluacion de limites de cuantizacion: el repositorio sirve como banco de pruebas para medir como degrada la compresion agresiva (de 16 bpp a 2,5 bpp) el rendimiento de un modelo hibrido con razonamiento. Util para investigadores que estudian tecnicas de cuantizacion post-entrenamiento.
- Despliegue en hardware muy limitado: la variante QMR-275 ocupa unos 565 MiB de VRAM para pesos, lo que permite ejecutar un modelo de 1,7B en GPUs integradas o portatiles modestas, a costa de una perdida de calidad significativa (ratio de perplejidad 1,978x frente a BF16).
- Prototipado de runtimes alternativos: el runtime `qml-cli` en Rust con WGPU puede integrarse en aplicaciones nativas que necesiten inferencia sin dependencias de Python, util para herramientas de escritorio o sistemas embebidos.
- Investigacion sobre bucles de repeticion: el autor documenta explicitamente que las variantes por debajo de 2,5 bpp entran en bucles de repeticion en las cadenas think (8 y 12 bucles respectivamente). Este material es util para estudiar el fenomeno en modelos con modo razonamiento.
- Reproduccion de mediciones de calidad: el conjunto `titan-suite-v1` (12 tareas) y las metricas de perplejidad, acuerdo top-1 y coseno final permiten reproducir experimentos de compresion comparando variantes.
- Pruebas de concepto de formatos propietarios: para equipos que evaluan formatos de pesos alternativos a GGUF o safetensors, el repositorio muestra un ejemplo completo de pipeline de conversion y ejecucion.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones internas del autor con `titan-suite-v1` (12 tareas), sobre NVIDIA GeForce RTX 4070 Laptop GPU, cache KV int8 y BOS `<|startoftext|>`:

| Artefacto | Tamano | bpp efectivos | VRAM pesos | titan-suite-v1 | Ratio perplejidad | Acuerdo top-1 | Coseno final |
|---|---:|---:|---:|---:|---:|---:|---:|
| Referencia BF16 | 3.458.425.926 B | 16,004 | 3.296,69 MiB | 9/12 (75,0%) | 1,000x (11,39) | 100,0% | 1,000 |
| int3_hadamard.qmf | 704.368.568 B | 3,259 | 670,19 MiB | 5/12 (41,7%) | 1,293x | 77,2% | 0,916 |
| qmr-275.qmf | 594.266.330 B | 2,750 | 565,19 MiB | 3/12 (25,0%) | 1,978x | 61,4% | 0,835 |
| qmr-250.qmf | 540.240.386 B | 2,500 | 513,66 MiB | 2/12 (16,7%) | 3,231x | 53,2% | 0,744 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 565 MiB (QMR-275), 514 MiB (QMR-250), 670 MiB (INT3 Hadamard) solo para pesos; hay que sumar cache KV y activaciones.
- GPU recomendadas: el autor ha validado en NVIDIA GeForce RTX 4070 Laptop GPU; el runtime usa WGPU, por lo que en teoria soporta cualquier GPU compatible con Vulkan, Metal o DX12.
- Cabe en GPU consumer practicamente cualquiera: portatiles con RTX 4050/4060, GPUs integradas modernas e incluso iGPUs con suficiente memoria compartida.
- Opciones de despliegue: exclusivamente `qml-cli` (runtime propio en Rust). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato QMF es propietario.
- Latencia y throughput: no disponibles. El autor solo reporta que las 154 operaciones lineales y de embedding son GPU-resident con 0 fallback a CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-1.7B-QMF (este) | 1,7B | no disponible | QMF v1 (2,5-3,26 bpp) | LFM Open v1.0 (umbral 10 M USD) | QMF propietario |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | BF16 original | LFM Open v1.0 | safetensors |
| Alternativas GGUF de 1,7B (p. ej. Qwen2.5-1.5B-Instruct) | ~1,5-1,7B | 32K (Qwen2.5) | GGUF Q4_K_M, Q5_K_M, etc. | Apache 2.0 (Qwen2.5) | GGUF estandar |

La comparativa con modelos de la misma categoria es limitada porque la model card no aporta contexto, idiomas ni benchmarks estandar. Frente a una cuantizacion GGUF convencional de un modelo de tamano similar, la ventaja de QMF es el menor tamano absoluto (540-594 MB frente a ~1 GB tipico en Q4), pero la desventaja es la perdida de calidad medida (ratio de perplejidad 1,98x-3,23x) y el encierro al runtime `qml-cli`. No hay datos para comparar rendimiento real en tareas estandar.

## Limitaciones y advertencias

- Perdida de calidad severa: la variante QMR-250 solo acierta 2 de 12 tareas del suite interno (16,7%) y multiplica por 3,23 la perplejidad respecto a BF16. No es apta para uso en produccion que requiera fiabilidad.
- Bucles de repeticion documentados: por debajo de 2,5 bpp las cadenas de razonamiento entran en bucles (8 y 12 repeticiones en QMR-225 y QMR-200-v2), motivo por el que el autor no las distribuye.
- Encierro tecnologico: el formato QMF solo se ejecuta con `qml-cli`, un runtime propietario en Rust. No hay soporte en ecosistemas estandar (vLLM, llama.cpp, Ollama, TGI, transformers).
- Licencia restrictiva: LFM Open License v1.0 impone condiciones, incluido un umbral de 10 millones de dolares de ingresos anuales para uso comercial. Hay que revisar `LICENSE` y `ATTRIBUTION.md` antes de cualquier despliegue.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de factualidad ni de sesgos. Al ser una cuantizacion agresiva de un modelo de 1,7B, el riesgo es alto y no cuantificado.
- Idiomas: no disponibles en la informacion proporcionada. No se puede asumir soporte multilingue.
- Repositorio sin traccion: cero descargas y cero likes; sin pipeline declarado; creado y actualizado el mismo dia (7 de diciembre de 2026). No hay evidencia de uso independiente ni validacion externa de las mediciones.
- El autor no aporta benchmarks estandar, por lo que no se puede comparar con el modelo base en tareas de referencia.
- El nombre "Quantum Morph" y las etiquetas "Project Chimera" son branding del autor; no implican computacion cuantica real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ShamelesAbyss/LFM3-1.7B-QMF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open v1.0: incluida en el repositorio como `LICENSE` (enlace directo no disponible en la informacion proporcionada)
- Atribucion: incluida en el repositorio como `ATTRIBUTION.md` (enlace directo no disponible en la informacion proporcionada)
- Paper, blog o repositorio del runtime `qml-cli`: no disponible en la informacion proporcionada
- Demos: no disponibles
