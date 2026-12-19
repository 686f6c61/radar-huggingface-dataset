# noMasGPUs/Muse-Glimmer-1.5-30B-CoffeyRoast-GGUF

## Resumen

Muse-Glimmer-1.5-30B-CoffeyRoast-GGUF es una coleccion de cuantizaciones GGUF del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado por meta-models y redistribuido por el usuario noMasGPUs. El objetivo declarado de esta ficha no es crear un modelo nuevo, sino producir variantes cuantizadas de baja precision (entre 3,57 y 3,77 bits por peso) que permitan ejecutar el modelo completo, junto con su drafter de decodificacion especulativa DFlash-2 y el proyector de vision, dentro de los 16 GB de VRAM de una GPU de consumo como la RTX 5080.

El modelo base es un transformer multimodal de 30.000 millones de parametros con ventana de contexto declarada de hasta 1.048.576 tokens (1M) y capacidad image-text-to-text. La cuantizacion se realiza desde pesos sin perdida Q8_0 mediante una matriz de importancia Q8_0 completa de 52 capas (416 tensores), evitando la degradacion por doble cuantizacion que supone recuantizar checkpoints INT4. El repositorio incluye tres variantes principales (Espresso, Turbo y ColdBrew-1M), un drafter opcional, la matriz de importancia y un parche en C++ para llama.cpp.

La relevancia actual radica en que demuestra tecnicas de ingenieria de cuantizacion orientadas a un limite de hardware muy concreto: el umbral de paginacion silenciosa de VRAM compartida en Windows WDDM, que degrada drasticamente el rendimiento cuando se superan aproximadamente 15.480 MiB de memoria dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos de la arquitectura base no disponibles |
| Parametros totales | 30B segun nombre del modelo base; metadatos del Hub indican 2.772.159.744 parametros en los tensores del repo cuantizado |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) en la variante ColdBrew-1M; 256K+ con DFlash-2 en Turbo |
| Tipos de cuantizacion | GGUF: Q8_0, Q4_K, Q3_K (con imatrix Q8_0), combinaciones por capa; BPW entre 3,57 y 3,77 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer multimodal de meta-models con pipeline image-text-to-text, disenado para conversacion y procesamiento conjunto de imagen y texto. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion tecnica del repositorio CoffeyRoast reside en la receta de cuantizacion. Se parte de pesos Q8_0 sin perdida (27,58 GiB) y se aplica una matriz de importancia Q8_0 de 52/52 capas (416/416 tensores) para asignar precision de forma selectiva: las capas de atencion k/v se mantienen en Q8_0, las proyecciones q/gate/output y los embeddings en Q4_K, y las capas FFN se cuantizan a Q3_K con imatrix. En la variante Espresso, las seis capas ffn_down de mayor norma L2 (indices 0, 1, 3, 44, 48 y 49) se elevan a Q4_K para preservar calidad en las capas residuales mas sensibles, lo que sugiere un patron de sensibilidad en forma de U a lo largo de la profundidad de la red.

El repositorio incluye ademas un parche en C++ para llama.cpp que anade las variables LLAMA_DFLASH_SWA_BOUND, LLAMA_DFLASH_SWA_SKIP_PREFILL y LLAMA_DFLASH2_BELLMAN_GAMMA, orientadas a acelerar el prefill de contexto largo con DFlash-2 y habilitar decodificacion con retícula de Bellman. La decodificacion especulativa DFlash-2 utiliza un drafter de 5 capas que se ejecuta junto al modelo objetivo.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens en la variante ColdBrew-1M.
- Procesamiento multimodal image-text-to-text mediante el proyector de vision mmproj oficial (no incluido en este repo, disponible en el repo de meta-models).
- Decodificacion especulativa DFlash-2 con drafter dedicado, que multiplica el throughput de generacion.
- Razonamiento y generacion de codigo: los benchmarks del autor incluyen tareas de codigo C++20 con picos de 254,27 tok/s en la variante Turbo.
- Soporte de contexto largo con ventana de atencion deslizante (SWA) gestionada por el parche de llama.cpp.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre GPU de 16 GB: la variante Turbo alcanza 254,27 tok/s en decodificacion de codigo C++20 y 150,64 tok/s de media a temperatura 0,2, lo que permite integrarla en un flujo de autocompletado o generacion de funciones sin depender de la nube.
- Analisis de documentos largos con imagenes: la variante ColdBrew-1M mantiene una ventana de 1.048.576 tokens en 16 GB de VRAM, adecuada para procesar manuales tecnicos, informes o expedientes que combinan texto extenso y figuras.
- Atencion al cliente multimodal: el pipeline image-text-to-text permite recibir capturas de pantalla o fotos de producto junto con la consulta del usuario, manteniendo conversaciones multi-turno con contexto amplio.
- Investigacion sobre cuantizacion y decodificacion especulativa: el repositorio incluye la matriz de importancia Q8_0 de 52 capas, el log de telemetria de 20 rondas y el parche de llama.cpp, lo que lo convierte en una base reproducible para experimentar con recetas de cuantizacion selectiva.
- Despliegue en estaciones de trabajo con RTX 5080 o 4080: las tres variantes caben en VRAM dedicada junto con el drafter DFlash-2 y una cache KV FP8 de 64K, evitando la paginacion a memoria compartida que degrada el rendimiento en Windows WDDM.
- Generacion de codigo en pipelines de CI/CD: la compatibilidad con llama.cpp y los endpoints permite servir el modelo como API local para tareas de revision, generacion de tests o documentacion tecnica.
- Prototipado de agentes con contexto largo: la combinacion de 256K de contexto con DFlash-2 en la variante Turbo (159,8 tok/s en respuestas cortas y 120,6 tok/s a 32K) facilita iteraciones rapidas en bucles de razonamiento multi-paso.

## Benchmarks y rendimiento

Los datos provienen de las mediciones del autor en una NVIDIA RTX 5080 de 16 GB bajo Windows WDDM. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Meta INT4-Q4_K (14,61 GiB) | CoffeyRoast Espresso (12,23 GiB) | CoffeyRoast Turbo (12,13 GiB) | CoffeyRoast ColdBrew-1M (11,60 GiB) |
|---|---|---|---|---|
| Cabe DFlash-2 + vision en 16 GB | No | Si (15.369 MiB) | Si (15.224 MiB) | Si (14.722 MiB) |
| Media 5 tareas (temp=1,0) | 47,93 tok/s | 137,34 tok/s (2,87x) | 128,63 tok/s (2,68x) | no disponible |
| Media 5 tareas (temp=0,2, codigo) | 47,93 tok/s | 141,82 tok/s (2,96x) | 150,64 tok/s (3,14x) | no disponible |
| Pico decodificacion codigo (C++20) | 51,68 tok/s | 148,12 tok/s (2,87x) | 254,27 tok/s (4,92x) | 187,73 tok/s (3,63x) |
| Decodificacion / prefill a 32K | ~45 tok/s | 113,2 / 1.872 tok/s | 155,1 / 2.048 tok/s | 123,6 / 1.835 tok/s |
| 256K + DFlash-2 + vision en 16 GB | OOM | no disponible | 159,8 tok/s corto / 120,6 tok/s a 32K | Cabe |
| Contexto 1M en 16 GB | OOM | OOM | OOM | 53,5 tok/s corto / 38,8 tok/s a 32K |
| Perplejidad held-out (24 x 512) | 2,0382 +/- 0,046 | 2,0807 +/- 0,048 (+2,08%) | 2,0840 +/- 0,049 (+2,25%) | 2,1096 +/- 0,050 (+3,50%) |

Referencia del autor: el modelo Q8_0 sin perdida (27,58 GiB) obtiene 1,9881 +/- 0,044 de perplejidad sobre el mismo corpus, y recuantizar de forma ingenua el INT4-Q4_K a Q3_K degrada hasta 2,1088 +/- 0,049 (+3,46%).

## Requisitos de hardware

- VRAM estimada: entre 11,60 y 12,23 GiB para el modelo objetivo segun variante, mas aproximadamente 1,75 GiB del drafter DFlash-2 de 5 capas, mas cache KV FP8 de 64K; el total medido es de 14.722 a 15.369 MiB en configuracion completa.
- GPU recomendadas: NVIDIA RTX 5080 (16 GB), RTX 4080 (16 GB), RTX 5070 Ti (16 GB). El autor disena las recetas especificamente para el limite de 16 GB y advierte del umbral de paginacion en Windows WDDM alrededor de 15.480 MiB.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB. El modelo base INT4-Q4_K de Meta (14,61 GiB) no cabe con el drafter y la vision en 16 GB.
- Opciones de despliegue: llama.cpp (libreria declarada en el repo), con soporte de imatrix, DFlash-2 y el parche C++ incluido. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 137,34 tok/s de media a temperatura 1,0 en Espresso; 150,64 tok/s a temperatura 0,2 en Turbo; 254,27 tok/s de pico en codigo C++20; prefill de 1.835 a 2.048 tok/s a 32K segun variante; 53,5 tok/s en contexto de 1M con ColdBrew-1M.
- Nota de despliegue: el proyector de vision mmproj debe ejecutarse en CPU con --no-mmproj-offload para mantener la VRAM por debajo del limite de 16 GB; token_embd.weight (721 MiB) queda residente en RAM fijada CUDA_Host sin penalizacion de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-CoffeyRoast-GGUF (este) | 30B (base) | Hasta 1M | 137-254 tok/s en RTX 5080; PPL 2,08-2,11 | Apache 2.0 | Hugging Face (noMasGPUs) |
| Meta Muse-Glimmer-1.5-30B INT4-Q4_K | 30B | 256K / 1M segun config | 47,93 tok/s en RTX 5080; PPL 2,0382 | Apache 2.0 | Hugging Face (meta-models) |
| ggml-org Muse-Glimmer-1.5-30B-GGUF Q8_0 | 30B | Hasta 1M | No medido en la info; PPL 1,9881; 27,58 GiB | Apache 2.0 | Hugging Face (ggml-org) |
| Recuantizacion ingenua INT4 a Q3_K | 30B | Hasta 1M | PPL 2,1088 (+3,46%) | Apache 2.0 | No disponible |

No se dispone de datos de otros modelos multimodales de 30B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medida: la perplejidad aumenta entre un 2,08% y un 3,50% respecto al INT4-Q4_K oficial, y entre un 4,6% y un 6,1% respecto al Q8_0 sin perdida. La variante ColdBrew-1M es la mas degradada.
- El modelo base INT4-Q4_K de Meta ya parte de una cuantizacion; estas variantes se construyen desde Q8_0 para evitar doble cuantizacion, pero siguen siendo cuantizaciones agresivas de 3,57 a 3,77 BPW.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion en la informacion disponible; la cuantizacion a Q3_K en las capas FFN puede afectar a la precision en tareas de razonamiento.
- Limitacion de hardware: el rendimiento medido depende de Windows WDDM; superar aproximadamente 15.480 MiB de VRAM dedicada provoca paginacion silenciosa a memoria compartida y reduce la potencia de la GPU a la mitad (260W a 125W). En Linux el comportamiento puede diferir y no esta documentado.
- El proyector de vision no esta incluido en este repositorio y debe descargarse del repo oficial de meta-models; ejecutarlo en GPU puede exceder el limite de 16 GB.
- El parche C++ de llama.cpp es necesario para las funciones DFlash-2 de contexto largo y la retícula de Bellman; sin el, el rendimiento con contexto largo puede ser inferior al reportado.
- La decodificacion especulativa DFlash-2 requiere el drafter correspondiente; usar el drafter Q8Sel ahorra 124 MiB pero con aceptacion aproximadamente identica (231,0 tok/s de pico).
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue fuera de los idiomas del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B y de los archivos complementarios (mmproj y drafter oficial).
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y fue creado el 19 de diciembre de 2026; no existe validacion independiente de las mediciones del autor.
- Los metadatos del Hub indican 2.772.159.744 parametros en los tensores del repo, muy inferior a los 30B del nombre del modelo base; esta discrepancia no esta explicada en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/noMasGPUs/Muse-Glimmer-1.5-30B-CoffeyRoast-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repo oficial GGUF de Meta (mmproj y drafter): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Repo ggml-org Q8_0 de referencia: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Archivos incluidos en el repo: Muse-Glimmer-1.5-30B-CoffeyRoast-Espresso.gguf, Muse-Glimmer-1.5-30B-CoffeyRoast-Turbo.gguf, Muse-Glimmer-1.5-30B-CoffeyRoast-ColdBrew-1M.gguf, dflash-Muse-Glimmer-1.5-30B-CoffeyRoast-Q8Sel.gguf, imatrix-Muse-Glimmer-1.5-30B-Q8_0-52L.gguf, patches/coffeyroast_dflash_swa_skip_bellman.patch, benchmarks/glimmer15_results.csv
