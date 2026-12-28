# qusaialtair/nemochonk-nano-95b

## Resumen

NemoChonk-Nano-95B-A7B es un modelo de mezcla de expertos (MoE) de Mistral AI con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token, que integra visión mediante Pixtral y decodificación especulativa nativa MTP. La ficha corresponde a `qusaialtair/nemochonk-nano-95b`, una cuantización comunitaria publicada el 18 de diciembre de 2026 por el usuario `qusaialtair`, derivada de `mistralai/NemoChonk-Nano-95B-A7B-Preview` y de la variante abliterada `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic`.

El problema que aborda es el despliegue de un modelo MoE de 95B en una única GPU de consumo de 16 GB. Para ello se distribuyen paquetes en formato `.basalt` con expertos cuantizados en EXL3 a 3,12 bits por peso (tipo 166, `relu²`) y soporte de motor Basalt v0.11+, con un pack recomendado de 41,84 GiB. Según las mediciones del autor, el modelo alcanza 524.288 tokens de contexto en KV `fp8` sin pérdida, con 182–280 tok/s de decodificación y 3.643–3.727 tok/s de prefill en una RTX 5080 de 16 GB con 64 GB de RAM DDR5.

Es relevante porque combina tres elementos poco habituales en un mismo paquete: contexto efectivo de medio millón de tokens, capacidades de visión y un presupuesto de VRAM de 16 GB, todo bajo la licencia Mistral 5 Ecosystem Open-Weight, que restringe el uso comercial a operadores de Model-as-a-Service y a organizaciones con ingresos superiores a 1.000 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Mistral 5 Nano, con torre de visión Pixtral y borrador MTP para decodificación especulativa |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | ~7B por token (variante A7B) |
| Longitud de contexto | Hasta 524.288 tokens con KV en `fp8` sin pérdida según el autor |
| Tipos de cuantizacion | EXL3 3,12 bpw (tipo 166, `relu²`); asimétrico `Q3_K` up / `Q2_K` down en el pack legacy; `fp8` para la caché KV |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`, `mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | `.basalt` (formato Basalt v0.11+ y fork legacy v0.8); repo de 181,5 GB en total |
| Tamaño del pack recomendado | 41,84 GiB (`Mistral-5-Nano-Heretic-EXL3.basalt`) |
| Modelo base | `mistralai/NemoChonk-Nano-95B-A7B-Preview`, `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic` |
| Libreria / motor | `basalt` (Basalt v0.11+, rama `mistral5-v011-exl3-nvfp4`) |
| Descargas / likes | 9.127 descargas, 1 like (a 28 de diciembre de 2026) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 95B de parámetros totales y alrededor de 7B activos por token, sobre el que se añade una torre de visión Pixtral y un borrador MTP (multi-token prediction) para decodificación especulativa. El pack de cuantización se construye con EXL3 de `turboderp` (cuantización trellis de ExLlamaV3) a 3,12 bits por peso y modulación `sc_3.12bpw` sobre los expertos; la variante recomendada incorpora además una ablación quirúrgica "Heretic" que sustituye 53 matrices densas de escritura.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO en el modelo base. La innovación técnica destacable de este paquete es la combinación de cuantización EXL3 de expertos con una planificación de memoria que mantiene residentes en GPU entre 3.724 y 4.640 expertos (26%–31% del total, 79,0% de hit rate en el preset Max iGPU) mientras el resto reside en RAM DDR5, sin streaming desde NVMe durante la decodificación. El autor documenta también una comparación con el borrador de difusión por bloques DFlash2 de TensorFold, que rinde 2,08 tok/rd greedy frente a los ~2,2–2,5 tok/rd del MTP nativo.

## Capacidades

- Generación de texto y razonamiento de propósito general con una ventana efectiva de hasta 524.288 tokens.
- Comprensión de imágenes mediante la torre de visión Pixtral, activada con el modo `--vision dynamic`; el autor reporta 1,30 s de codificación de imagen y 164,4 tok/s posteriores a la visión.
- Generación de código y matemáticas: los benchmarks del autor sitúan GSM8K en 98,0% y HumanEval pass@1 en torno al 90% para el pack EXL3.
- Decodificación especulativa nativa con borrador MTP (`--spec 4`), que multiplica el throughput en comparación con decodificación autoregresiva simple.
- Recuperación en contexto largo: prueba de aguja en 449.135 tokens con resultado encontrado y 145,5 tok/s de decodificación.
- El autor no documenta explícitamente soporte de tool calling, function calling, comportamiento de agente multi-paso ni capacidades multilingües; deben considerarse no verificadas en esta información.
- La variante recomendada aplica una ablación de rechazo ("Heretic") que modifica el comportamiento de negativa del modelo; no se detallan sus efectos cuantitativos.

## Casos de uso

- Análisis de repositorios y documentos extensos: con 524.288 tokens de contexto en KV `fp8` sin pérdida, el modelo puede ingerir un monorepo o un conjunto de contratos completo en una sola pasada; el autor reporta 121,8 s de ingesta para 449.135 tokens, lo que hace viable el análisis offline aunque no el interactivo sobre prompts gigantes.
- Asistente de código en estación de trabajo local: con HumanEval pass@1 en torno al 90% y 182–280 tok/s de decodificación en una RTX 5080 de 16 GB, es adecuado para autocompletado y refactorización asistida sin depender de la nube.
- Resolución de problemas matemáticos y verificación de cálculos: el 98,0% en GSM8K permite usarlo como componente de razonamiento en pipelines de corrección de ejercicios o validación de cálculos financieros, siempre con verificación externa.
- Procesamiento de documentación con imágenes: la torre Pixtral con 1,30 s de codificación por imagen permite extraer información de capturas, diagramas o escaneos dentro del mismo flujo que el texto, útil para triaje de tickets con adjuntos.
- Recuperación y preguntas sobre corpus muy grandes: la prueba de aguja en 449.135 tokens demuestra que puede localizar información enterrada en un corpus, lo que sirve para auditoría documental o búsqueda semántica con evidencia.
- Evaluación de cuantizaciones y motores de inferencia: el paquete incluye cuatro variantes (EXL3 Heretic, EXL3 Preview, EXL3 legacy y Q3_K/Q2_K legacy) con métricas de error en espacio de pesos (rel-L2 de 0,141–0,145 en up-projection y 0,158–0,209 en down-projection), lo que lo convierte en un caso de estudio para investigar el impacto de la cuantización en MoE.
- Servicio de inferencia con presupuesto de VRAM restringido: el preset Headless con `--vram-reserve-mib 192` deja 0 MiB de VRAM de escritorio y alcanza 280,6 tok/s greedy (pico de 292,9), adecuado para despliegues internos en máquinas con pantalla integrada que comparte memoria con la GPU.

## Benchmarks y rendimiento

El autor solo publica resultados de calidad para la comparación entre el pack EXL3 y el pack legacy `q3k2k`, y mediciones de throughput del pack EXL3 recomendado.

| Medida | `q3k2k` legacy | EXL3 |
|---|---:|---:|
| Error rel-L2 en up-projection de expertos | 0,148–0,149 | 0,141–0,145 |
| Error rel-L2 en down-projection de expertos | 0,307–0,338 | 0,158–0,209 |
| GSM8K (`n=200`) | 95,0% | 98,0% |
| HumanEval pass@1 (`n=164`) | 90,9% | paridad estadística (~90%) |

Rendimiento medido en RTX 5080 16 GB (360 W stock, PCIe 4.0 x16), Ryzen 9 9950X3D y 64 GB DDR5-6000, con contexto de 524.288 tokens en `fp8` y `spec: 4`:

| Preset | Expertos en GPU | Conv (T=1.0) | Struct (T=1.0) | Greedy (T=0.0) | Prefill |
|---|---:|---:|---:|---:|---:|
| Desktop (`vram-reserve-mib: 512`) | ~3.724 (26%) | 182,5 tok/s | 208,0 tok/s | 219,9 tok/s (pico 302) | 3.643–3.727 tok/s |
| Max iGPU / Headless (`vram-reserve-mib: 192`) | 4.640 (31%, 79,0% hit) | 215,4 tok/s | 240,0 tok/s | 280,6 tok/s (pico 292,9) | 3.643–3.727 tok/s |

Prueba de aguja en contexto profundo: 145,5 tok/s de decodificación con 449.135 tokens de prompt, aguja encontrada con 121,8 s de ingesta. El borrador DFlash2 de TensorFold obtiene 2,08 tok/rd greedy global (2,33 en JSON, 2,32 en Python, 1,75–1,85 en prosa) y 0,58 de solapamiento del primer token en modo estocástico, frente a ~2,2–2,5 tok/rd del MTP nativo.

No hay resultados comparativos con otros modelos del mismo tamaño (MMLU, MMLU-Pro, HumanEval de modelos externos) en la información disponible.

## Requisitos de hardware

- VRAM: el pack recomendado ocupa 41,84 GiB en disco y se planifica para 16 GB de VRAM; el resto de expertos reside en RAM del sistema. El presupuesto de RAM debe permitir hasta 64 GB DDR5-6000 según la configuración medida por el autor.
- GPU: las mediciones publicadas corresponden a una NVIDIA RTX 5080 de 16 GB con arquitectura CUDA 12.0 (`-DCMAKE_CUDA_ARCHITECTURES=120`). No hay mediciones para A100, H100 ni RTX 4090 en la información disponible.
- Cabe en una GPU de consumo de 16 GB; el autor recomienda 0 MiB de VRAM para escritorio (`--vram-reserve-mib 192`) para maximizar expertos residentes, y 512 MiB si la GPU también gestiona el escritorio.
- Opciones de despliegue: Basalt v0.11+ (rama `mistral5-v011-exl3-nvfp4` de `ouroborosofficial/basalt`, con objetivos `basalt` y `basalt-vision`), servido con `./bin/basalt serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible; el formato `.basalt` está ligado a este motor.
- Throughput: 182–280 tok/s de decodificación según preset, 3.643–3.727 tok/s de prefill, 145,5 tok/s de decodificación en contexto de 449K. Ingesta de 449.135 tokens en 121,8 s.
- Requisitos de CPU: el autor emplea AVX-512 VNNI (Ryzen 9 9950X3D); no se especifica si es obligatorio.
- Sistema: Windows 11 en las mediciones publicadas; no hay datos de Linux aunque el motor es CMake + CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B (este pack, EXL3 Heretic) | 95B totales / ~7B activos | 524.288 tokens (`fp8`) | `.basalt`, EXL3 3,12 bpw | Mistral 5 Ecosystem Open-Weight | GSM8K 98,0%, HumanEval ~90%, 182–280 tok/s en RTX 5080 16 GB |
| NemoChonk-Nano-95B-A7B Preview EXL3 | 95B / ~7B | 524.288 tokens (`fp8`) | `.basalt`, EXL3 3,12 bpw | Mistral 5 Ecosystem Open-Weight | GSM8K 98,0%; sin ablación Heretic |
| NemoChonk-Nano-95B-A7B (`q3k2k` legacy) | 95B / ~7B | no disponible | `.basalt` v0.8, `Q3_K` up / `Q2_K` down | Mistral 5 Ecosystem Open-Weight | GSM8K 95,0%, error rel-L2 de 0,307–0,338 en down-projection |
| `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic` | 95B / ~7B | no disponible | Pesos fuente de la ablación | no disponible | no disponible |

No hay datos en la información proporcionada sobre modelos de otros proveedores (Qwen, DeepSeek, Llama) que permitan una comparativa fuera de la familia.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; la variante recomendada aplica una ablación Heretic sobre 53 matrices densas que altera el comportamiento de rechazo respecto al modelo base, y sus efectos colaterales en calidad y sesgo no están cuantificados.
- Alucinación: el modelo es un MoE de 7B activos con cuantización de 3,12 bits por peso; los errores de cuantización medidos (rel-L2 de hasta 0,209 en down-projection) pueden degradar tareas sensibles. La prueba de aguja única en 449K no garantiza recuperación fiable en todos los casos.
- Contexto e idioma: la ventana de 524.288 tokens requiere KV en `fp8` y respaldo en RAM; con 449.135 tokens de prompt la ingesta tarda 121,8 s, lo que limita su uso interactivo en prompts de ese tamaño. No hay información sobre idiomas soportados, y el modelo está orientado presumiblemente al inglés sin datos que lo confirmen.
- Licencia: Mistral 5 Ecosystem Open-Weight. La redistribución exige atribución y el uso comercial está restringido para operadores de Model-as-a-Service y organizaciones con ingresos superiores a 1.000 millones de dólares, que requieren licencia comercial de Mistral AI. Debe revisarse `LICENSE.md` antes de cualquier despliegue comercial.
- Producción: el paquete depende de un motor de inferencia comunitario (Basalt v0.11+ y la rama `mistral5-v011-exl3-nvfp4`), con compilación manual y presets ajustados a una configuración concreta (RTX 5080 16 GB, 64 GB DDR5, Windows 11). No hay garantías de soporte, y el formato `.basalt` no es interoperable con vLLM, llama.cpp ni Ollama según la información disponible.
- El repositorio mezcla packs de distintas versiones de formato (v0.11+ y v0.8 legacy); usar el pack legacy con un motor v0.11+ puede no funcionar.
- El modelo base es una versión Preview; pueden existir cambios de licencia o de arquitectura en versiones posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qusaialtair/nemochonk-nano-95b
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pesos Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Heretic Basalt: https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- Rama Ouroboros EXL3 / NVFP4: https://github.com/ouroborosofficial/basalt/tree/mistral5-v011-exl3-nvfp4
- Receta de construcción para 16 GB: https://github.com/ouroborosofficial/basalt/blob/mistral5-v011-exl3-nvfp4/docs/mistral5-exl3-16gb-recipe.md
- Borrador DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Rama de evaluación DFlash2: https://github.com/ouroborosofficial/basalt/tree/mistral5-dflash2
- Licencia: `LICENSE.md` en el repositorio del modelo
