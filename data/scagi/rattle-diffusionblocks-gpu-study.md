# ScAGI/rattle-diffusionblocks-gpu-study

## Resumen

Rattle DiffusionBlocks GPU study (K4) es un experimento de investigacion publicado por ScAGI en Hugging Face que compara cuatro arquitecturas de modelos de lenguaje causales a nivel de byte sobre una GPU GTX 1650 real. El estudio entrena 24 ejecuciones completas (cuatro arquitecturas, tres semillas, dos protocolos emparejados) con modelos diminutos de entre 25.792 y 50.752 parametros, usando los splits de documentos originales de WikiText-2, un vocabulario de 256 bytes UTF-8, contexto de 32 tokens, batch de 2 y cuatro cabezas de atencion.

El objetivo no es ofrecer un modelo utilizable en produccion, sino medir de forma reproducible el compromiso entre calidad (bits por byte en test) y tiempo real de entrenamiento en GPU para una arquitectura de difusion local de una sola pasada frente a un transformer estandar, un modelo recurrente con BPTT y un baseline estandar ajustado en parametros. El repositorio incluye codigo de entrenamiento, bindings nativos de CUDA Driver via ctypes, PTX emitido por Rattle, 24 pesos en safetensors, resultados JSON por brazo y manifiestos de verificacion.

Su relevancia es metodologica: aporta mediciones reales de tiempo y VRAM (unos 65-66 MiB asignados en los modelos diminutos, con un pico de placa observado de 196 MiB) y un indice de mejora de perdida por segundo de entrenamiento, en lugar de estimaciones sinteticas de velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal a nivel de byte (variantes: estandar, recurrente con BPTT, difusion local de una pasada y baseline ajustado en parametros) |
| Parametros totales | 25.792 a 50.752 segun variante |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 bytes |
| Tipos de cuantizacion | no disponible (pesos exportados en precision original del checkpoint) |
| Idiomas soportados | no disponible (modelo a nivel de byte sobre WikiText-2 en ingles) |
| Licencia | other (license_name: see-notice) |
| Formato de pesos | safetensors (24 ficheros weights-only) |

## Arquitectura y entrenamiento

El estudio compara cuatro brazos con la misma tokenizacion a nivel de byte (vocabulario de 256), cuatro cabezas de atencion y contexto de 32: un transformer estandar con cuatro bloques distintos (W32/FF64, 50.752 parametros), un modelo recurrente con retropropagacion a traves del tiempo (BPTT) con K4 y pesos atados (25.792 parametros), una difusion local de una pasada (25.792 parametros) y un transformer estandar ajustado en parametros (W20/FF51, 25.800 parametros). La innovacion principal es el objetivo de difusion local, que realiza una sola pasada de bloque compartido en lugar de cuatro pasadas atadas por actualizacion de entrenamiento.

El entrenamiento se ejecuto en una GTX 1650 (sm75) con CUDA driver 595.91.07, PyTorch 2.14.1+cu132, algoritmos deterministas activados, sin TF32, un solo hilo de CPU y AdamW con learning rate 3e-4 y weight decay 0.01. Los datos provienen de los splits de documentos originales de WikiText-2, con vocabulario UTF-8 de 256 bytes y semillas 6201, 6202 y 6203. No se menciona RLHF ni DPO. Los resultados se miden con dos protocolos emparejados: igual numero de bytes objetivo (160 actualizaciones, 10.240 bytes) e igual presupuesto de FLOPs de matriz modelados (unos 3,02G).

## Capacidades

- Generacion de texto a nivel de byte con continuaciones greedy independientes del objetivo.
- Modelado de lenguaje causal para evaluacion en bits por byte sobre WikiText-2.
- Comparacion controlada de arquitecturas (transformer estandar, recurrente con BPTT, difusion local y baseline ajustado).
- Exportacion de pesos en safetensors verificados tensor a tensor con comprobacion independiente de mascara causal.
- Ejecucion nativa en GPU mediante bindings de CUDA Driver con ctypes y PTX emitido por Rattle.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues declaradas.

## Casos de uso

- Estudio de arquitecturas de difusion para LM: permite reproducir en una GPU consumer la comparacion entre difusion local de una pasada y BPTT con pesos atados bajo protocolos emparejados de tokens y de FLOPs.
- Analisis de eficiencia por segundo de entrenamiento: el indice raw = (8 - test bpb) / segundos reales de entrenamiento facilita evaluar que arquitectura ofrece mayor mejora de perdida por unidad de tiempo en hardware modesto.
- Validacion de toolchains CUDA personalizadas: el repositorio incluye emisor de PTX y bindings ctypes, util para verificar que el PTX emitido es byte-identico al de la herramienta nativa.
- Investigacion reproducible de bajo coste: el script `qualify.py` y `run_matched.sh` permiten reejecutar las 24 configuraciones con comprobaciones de no sobrescritura y guardas de admision conservadoras.
- Ensenanza de modelos de lenguaje a nivel de byte: con 25.000-50.000 parametros y contexto 32, el modelo ilustra conceptos de tokenizacion byte, BPTT y objetivos de difusion sin requerir clusteres.
- Auditoria de artefactos de ML: los manifiestos `receipts/WEIGHTS.json` y `data/manifest.json` sirven como ejemplo de trazabilidad de hashes de checkpoints, ficheros seguros y corpus sin redistribuir texto crudo.

## Benchmarks y rendimiento

Resultados medios de tres semillas en bits por byte (menor es mejor) y segundos reales de entrenamiento medidos (solo entrenamiento, excluyendo setup, validacion, test final y generacion). Protocolo de igual numero de bytes objetivo (160 actualizaciones, 10.240 bytes):

| Brazo | Parametros | Test bpb | Entrenamiento (s) | Indice |
|---|---:|---:|---:|---:|
| Transformer estandar W32/FF64, cuatro bloques | 50.752 | 5,239680 | 6,3505 | 100,00 |
| Recurrente con BPTT K4 W32/FF64 | 25.792 | 5,331953 | 6,2969 | 97,42 |
| Difusion local de una pasada K4 W32/FF64 | 25.792 | 6,925618 | 3,2665 | 75,45 |
| Estandar ajustado en parametros W20/FF51 | 25.800 | 5,971155 | 6,3187 | 73,76 |

Protocolo de igual presupuesto de FLOPs de matriz modelados (unos 3,02G, con distinto numero de actualizaciones):

| Brazo | Actualizaciones | Bytes objetivo | Test bpb | Entrenamiento (s) | Indice |
|---|---:|---:|---:|---:|---:|
| Estandar | 160 | 10.240 | 5,239680 | 6,2855 | 100,00 |
| Recurrente con BPTT | 73 | 4.672 | 6,692961 | 2,9855 | 99,73 |
| Difusion local de una pasada | 240 | 15.360 | 6,229601 | 4,7079 | 85,73 |
| Estandar ajustado en parametros | 317 | 20.288 | 4,949237 | 12,6148 | 55,07 |

Segun la model card, la difusion local fue aproximadamente 1,93 veces mas rapida que BPTT en el experimento de igual numero de tokens, pero con peor calidad; en el protocolo de igual presupuesto de FLOPs mejoro el bpb frente a BPTT, aunque tardo mas segundos reales y no supero a los baselines estandar en bpb. Los FLOPs modelados cuentan MACs de proyeccion matricial y atencion densa en forward y backward multiplicadas por 2, excluyendo operaciones escalares y optimizador.

## Requisitos de hardware

- VRAM asignada observada en los modelos diminutos: aproximadamente 65-66 MiB; pico de placa observado de 196 MiB.
- GPU utilizada en el experimento original: NVIDIA GTX 1650 (sm75).
- Software del entorno de reproduccion: CUDA driver 595.91.07, PyTorch 2.14.1+cu132, Python3 con PyTorch, PyArrow y safetensors, Linux, un solo hilo de CPU, algoritmos deterministas y sin TF32.
- No hay fallback a CPU: `qualify.py` exige una fase de cualificacion en GPU antes del entrenamiento real.
- Opciones de despliegue contempladas: ejecucion directa con PyTorch y bindings nativos de CUDA Driver; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como metricas de inferencia; solo se reportan tiempos de entrenamiento por brazo (entre 2,9855 y 12,6148 segundos) y el indice de mejora por segundo.

## Comparativa con modelos similares

No se han publicado comparaciones externas con modelos de la misma categoria, dado que se trata de un estudio interno con modelos de 25.000-50.752 parametros sobre WikiText-2. La comparativa relevante es entre los cuatro brazos del propio estudio:

| Criterio | Transformer estandar | BPTT K4 | Difusion local K4 | Estandar ajustado |
|---|---|---|---|---|
| Parametros | 50.752 | 25.792 | 25.792 | 25.800 |
| Test bpb (iguales tokens) | 5,239680 | 5,331953 | 6,925618 | 5,971155 |
| Test bpb (iguales FLOPs) | 5,239680 | 6,692961 | 6,229601 | 4,949237 |
| Tiempo de entrenamiento | 6,3505 s | 6,2969 s | 3,2665 s | 6,3187 s |
| Licencia | other (see-notice) | other (see-notice) | other (see-notice) | other (see-notice) |

## Limitaciones y advertencias

- Los modelos tienen 25.792-50.752 parametros y contexto de 32 bytes: no son chatbots ni sirven para tareas practicas de generacion; las continuaciones greedy muestran repeticiones frecuentes y calidad no practical, segun la model card.
- El estudio no es una reproduccion fiel a escala completa de Huginn ni un benchmark de inteligencia general; el indice mide mejora de perdida por segundo de entrenamiento, no accuracy, calibracion ni eficiencia total de reloj.
- Los resultados de los dos protocolos no son comparables entre si: las comparaciones de iguales FLOPs usan distinto numero de actualizaciones y se ordenan por separado.
- Los FLOPs modelados no son mediciones de FLOPs de hardware.
- El modelo no declara idiomas soportados y los datos de entrenamiento son textos en ingles de WikiText-2.
- La licencia es `other` con nombre `see-notice`; hay que revisar el fichero NOTICE para conocer las condiciones de uso comercial y la atribucion del dataset.
- Los pesos distribuidos son de inferencia, no checkpoints exactos de reanudacion de entrenamiento: no incluyen optimizador, RNG ni corpus crudo.
- Las guardas de admision son conservadoras y pueden rechazar hosts de menor capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScAGI/rattle-diffusionblocks-gpu-study
- Dataset referenciado (no redistribuido en el repositorio): https://huggingface.co/datasets/Salesforce/wikitext
- Repositorio de codigo, pesos y resultados: directorios `code/`, `weights/`, `results/`, `data/` y `receipts/` dentro del propio repositorio de Hugging Face
- No se han encontrado otros enlaces relevantes (papers, blogs, demos) en la informacion proporcionada.
