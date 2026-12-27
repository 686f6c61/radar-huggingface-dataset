# Noblistic/DeepSeek-V4.1-Flash-1214-Profundus-RAD

## Resumen

DeepSeek-V4.1-Flash-1214-Profundus-RAD es un contenedor nativo en formato RAD2 del checkpoint oficial `deepseek-ai/DeepSeek-V4.1-Flash-1214`, preparado por Noblistic para el motor de inferencia C++/HIP Radiance sobre GPU AMD RDNA4 (`gfx1201`). No se trata de una re-cuantización: los pesos se sirven tal como los almacena el checkpoint original (FP8 E4M3 en el tronco denso y atención, MXFP4 en los expertos enrutados), con solo dos reglas de conversión destinadas a derivar dos compuertas Engram como productos f32 exactos.

El modelo base es un transformer MoE de 763.000 millones de parámetros totales con aproximadamente 32.000 millones activos, 40 capas con MLA dispersa, 384 expertos por capa (top-6 enrutados más 1 compartido), tabla Engram, drafter DSpark de 3 capas con tamaño de bloque 5 y torre de visión nativa. La ventana de contexto alcanza hasta 512.000 tokens con YaRN×16 ya incorporado en los pesos.

Su relevancia es de nicho pero muy concreta: permite ejecutar un modelo de escala 763B en hardware AMD consumer/workstation RDNA4 (Radeon AI PRO R9700 de 32 GB) mediante reparto tensor-parallel sobre 4 o 2 GPU y descarga por niveles (VRAM + RAM fijada + NVMe local). El contenedor ocupa 475,25 GiB (510.299.095.040 bytes) y la licencia es MIT, heredada del modelo base, mientras que el motor Radiance se distribuye bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA dispersa (40 capas), tabla Engram, drafter DSpark y torre de vision nativa |
| Parametros totales | 763B (aprox.) |
| Parametros activos | 32B (aprox.); 384 expertos por capa, top-6 enrutados + 1 compartido |
| Longitud de contexto | Hasta 512.000 tokens (YaRN x16 incorporado); config de referencia con `max-model-len: 500000` |
| Tipos de cuantizacion | Nativa del checkpoint: FP8 E4M3 con escalas E8M0 (bloques 32x32) en tronco/atencion/expertos compartidos; MXFP4 (`fp4_e2m1` con escalas E8M0 de grupo 32) en expertos enrutados; BF16/F32 en embeddings, head, norms, router, indexer y compresor; KV cache FP8 E4M3 |
| Idiomas soportados | no disponible |
| Licencia | MIT (contenedor y modelo base); motor Radiance Apache-2.0 |
| Formato de pesos | RAD2 contenedor nativo (`Profundus-v1-native.rad`), 510.299.095.040 bytes (475,25 GiB); SHA-256 `3e736c8c4e00b3c7b274d2ceae5be65c826db983d61543a62af4d29d2be26af7` |

## Arquitectura y entrenamiento

La arquitectura combina atención con MLA dispersa en 40 capas con un MoE de 384 expertos por capa (top-6 más un experto compartido), lo que da 763B de parámetros totales con unos 32B activos por token. Se añaden tres componentes singulares: una tabla Engram de códigos E4M3 con escalas E8M0 de grupo 32 que suma 188,83 GiB (196.613.849.600 bytes de códigos más 6.144.182.800 bytes de escalas, en 768.022.850 filas de 256 dimensiones) y que se transmite desde NVMe local sin cuantizar; un drafter DSpark nativo de 3 capas con tamaño de bloque 5, 128 expertos MXFP4 enrutados top-3 y rango Markov 256, con profundidad acoplada 5, verificación por traversal y profundidad adaptativa entre 1 y 2; y una torre de visión nativa en BF16 de 0,90 GiB que se coloca en RAM de host.

El contenedor no altera los datos del checkpoint: 33.008 de 33.010 pesos se mantienen tal cual, y las dos únicas reglas de conversión (`blk.1.engram_gate.weight` y `blk.14.engram_gate.weight` casteadas a f32) derivan el producto exacto de dos factores BF16. No hay re-cuantización IQ1, q6_K ni IQ8R. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. El build 303 beta del motor incorpora Radiance 2.12.0 + 2.12.1, la rama de optimización DSpark opt3 y una corrección de ordenación del cuantizador de entrada de expertos MXFP4 (`47036393f`), con 237/237 tests de host superados. El contenedor permanece idéntico al del build 300.

## Capacidades

- Generación de texto y razonamiento de largo alcance gracias a una ventana de hasta 512.000 tokens con YaRN×16 incorporado.
- Procesamiento multimodal imagen-texto: pipeline `image-text-to-text` con torre de visión nativa en BF16.
- Razonamiento sobre documentos extensos y repositorios completos sin truncado agresivo.
- Especialización en código y matemáticas implícita en la familia DeepSeek-V4.1, si bien la model card no detalla benchmarks concretos.
- Decodificación especulativa acelerada mediante el drafter DSpark (bloque 5, profundidad adaptativa 1-2).
- Ejecución de MoE nativo con kernels de grupo 32 sobre AMD RDNA4 (`gfx1201`), sin capas de emulación.
- KV cache en FP8 E4M3 limitado por arquitectura para DeepSeek-V4.1.
- No se documenta soporte explícito de tool calling o function calling en la información disponible; los agentes multi-paso no se mencionan.

## Casos de uso

- Atención sobre contratos o expedientes legales de cientos de miles de tokens: la ventana de 512.000 tokens permite introducir libros completos de normativa más el caso concreto y razonar sobre ambos en una sola pasada.
- Análisis de repositorios de código de gran tamaño: con ~32B activos y contexto de 500.000 tokens es viable cargar un monorepo y hacer preguntas de arquitectura o búsqueda semántica.
- Investigación científica con tablas y figuras: la torre de visión nativa y el pipeline `image-text-to-text` habilitan extraer datos de gráficas y tablas escaneadas junto a texto largo.
- Despliegue soberano en centros de datos con hardware AMD: al ejecutarse sobre RDNA4 `gfx1201` con ROCm y motor HIP, encaja en entornos que exigen evitar CUDA y GPUs NVIDIA.
- Prototipado con cuantización nativa de bajo coste: el checkpoint ya viene en FP8/MXFP4, por lo que no se necesita cuantizar tras la descarga y se ahorra el paso de calibración.
- Evaluación comparativa de decodificación especulativa: el drafter DSpark integrado permite medir ganancias reales de throughput frente a inferencia autoregresiva pura en cargas de generación larga.
- Inferencia en nodos con almacenamiento NVMe rápido: la tabla Engram (188,83 GiB) se transmite desde disco, lo que permite servir el modelo con menos VRAM de la estrictamente necesaria si se acepta latencia extra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona únicamente que el apartado de estimaciones de rendimiento para TP2 se apoya en la referencia Pearce BetterBench 0.6.1 sobre 2× R9700 a 210 W, pero el texto disponible está truncado antes de ofrecer cifras concretas.

## Requisitos de hardware

- VRAM mínima: 128 GB en configuración TP4 (4× AMD Radeon AI PRO R9700 de 32 GB, `gfx1201`) con 256 GB de RAM de host (247 GiB útiles en la máquina del autor); o 64 GB en TP2 (2× R9700) con ~320 GB de RAM de host (256 GB + ~64 GB adicionales para compensar los 64 GB de VRAM que faltan).
- GPU recomendada: AMD Radeon AI PRO R9700 (32 GB, RDNA4, `gfx1201`) en número de 4 (forma de referencia) o 2. No es compatible con CUDA ni con GPU NVIDIA sin recompilación del motor.
- En GPU consumer: cabe en R9700 de 32 GB; los modelos inferiores de RDNA4 con menos VRAM no están soportados oficialmente.
- Opciones de despliegue: motor Radiance C++/HIP con imagen `localhost/radiance-prod:v303-ds41-20261223` (etiqueta `2.12.1-ds41-v303-20261223`, revisión `47036393fdfd7ef63bb5a01277b972e0bb30986d`); configuración validable con `radiance --config <fichero> --check`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este contenedor.
- Almacenamiento: 475,25 GiB para el contenedor RAD2, más NVMe local rápido para el streaming de la tabla Engram y de un cola residual de ~1 GiB por rango en TP4 (`weights-disk-tier: true`, `host-pool-mib: 196560`).
- Torres de visión: se colocan en RAM de host (`vision-tower-placement: ram`), 0,90 GiB.
- Latencia y throughput: no disponibles; el texto proporcionado se interrumpe antes de incluir las mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad de ejecucion |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Profundus-RAD | 763B | ~32B | 512.000 (YaRN×16) | MIT (contenedor); Apache-2.0 (motor) | Radiance sobre AMD RDNA4 (`gfx1201`), TP4/TP2 |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | 763B | ~32B | hasta 512.000 | MIT | Checkpoint original en Hugging Face; formato FP8/MXFP4 nativo |
| Profundus Native 1.0 (build 300) | 763B | ~32B | 512.000 | MIT | Versión anterior del mismo contenedor, idéntica en pesos; build 303 beta reemplaza al build 300 |

No se dispone de información comparativa frente a modelos de la competencia (Llama, Qwen, Mistral) en los datos proporcionados; las únicas referencias son el checkpoint original y la versión previa del contenedor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información suministrada; al ser un modelo base de terceros, arrastra los sesgos del entrenamiento original de DeepSeek.
- Riesgo de alucinación: no cuantificado; conviene aplicar verificación factual y citas en usos profesionales.
- Idiomas: la model card no enumera idiomas soportados; conviene validar el comportamiento en castellano antes de producción.
- Licencia: MIT en el modelo y contenedor permite uso comercial, pero el motor Radiance está bajo Apache-2.0 y el contenedor asume la licencia del modelo base; verifica las obligaciones de atribución al redistribuir la imagen Docker.
- La build 303 es beta: la model card recomienda mantener el build 300 (`prod/v300-20261220`) como línea de rollback en producción.
- El contenedor ocupa 475,25 GiB en disco y la tabla Engram (188,83 GiB) se transmite desde NVMe local; sin almacenamiento suficientemente rápido la latencia degrada de forma notable.
- El KV cache en FP8 E4M3 está limitado por arquitectura y sólo habilitado para DeepSeek-V4.1; otras combinaciones pueden no funcionar.
- Antes de servir, el autor recomienda copiar la plantilla de configuración y validarla con `radiance --config <fichero> --check`; no inventar flags de memoria.
- No hay soporte documentado de CUDA ni GPU NVIDIA; el despliegue queda restringido al ecosistema AMD RDNA4 (`gfx1201`).
- El tamaño del contexto de 500.000 tokens en la configuración de referencia no equivale al máximo teórico de 512.000; deja margen para el sistema y las herramientas.
- La descripción del contenedor indica que 33.008 de 33.010 pesos son idénticos al checkpoint; los dos restantes derivan de las dos reglas f32 de Engram, lo cual es exacto pero conviene tenerlo presente en auditorías.

## Enlaces

- Hugging Face: https://huggingface.co/Noblistic/DeepSeek-V4.1-Flash-1214-Profundus-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Radiance (repositorio): https://codeberg.org/StillDeadcode/radiance
- Notas de versión Profundus Native 1.1 (build 303 beta): https://codeberg.org/Noblistic/radiance-ds41-native/src/branch/main/docs/releases/ds41-2.12.1-v303-beta-release-notes.md
- Repositorio Profundus Native: https://codeberg.org/Noblistic/radiance-ds41-native
