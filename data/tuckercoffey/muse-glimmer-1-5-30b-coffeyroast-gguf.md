# tuckercoffey/Muse-Glimmer-1.5-30B-CoffeyRoast-GGUF

## Resumen

Muse-Glimmer-1.5-30B-CoffeyRoast-GGUF es una familia de cuantizaciones GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario tuckercoffey. El objetivo declarado es conseguir que un modelo de 30B con vision, decodificacion especulativa DFlash-2 y ventanas de contexto de hasta 1.048.576 tokens quepa integramente en una unica GPU consumer de 16 GB de VRAM (RTX 5080, RTX 4080, RTX 5070 Ti) sin recurrir a offload parcial a CPU.

La particularidad tecnica del trabajo es que las cuantizaciones se generan a partir de pesos sin perdida en 8 bits (`Q8_0`) en lugar de recuantizar checkpoints INT4, empleando una matriz de importancia pura `Q8_0` que cubre las 52 capas y 416 tensores del modelo. El repositorio incluye tres recetas principales (Espresso, Turbo y ColdBrew-1M) con tamanos de 11,60 a 12,23 GiB, un borrador DFlash opcional comprimido, la matriz de importancia y un parche en C++ para llama.cpp.

La relevancia actual radica en que demuestra una via practica para ejecutar modelos multimodales de 30B con contexto ultralargo en hardware de consumo, con metricas de rendimiento y perplejidad publicadas de forma transparente (20 rondas de telemetria, CSV incluido). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 19 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificacion especulativa DFlash-2; 52 capas segun la model card |
| Parametros totales | 2.772.159.744 segun metadatos del Hub (el nombre del modelo indica 30B; discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) en la variante ColdBrew-1M; 256K con DFlash-2 y vision en la variante Turbo |
| Tipos de cuantizacion | GGUF: mezclas de `Q8_0`, `Q4_K` y `Q3_K` con imatrix; BPW de 3,57 a 3,77 en los modelos principales; borrador en `Q8_0` selectivo; matriz de importancia en `Q8_0` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

La model card describe un transformer multimodal de 52 capas con atencion de ventana deslizante (referenciada como SWA en el parche) y un proyector de vision/video independiente (`mmproj`). El modelo base es meta-models/Muse-Glimmer-1.5-30B y este repositorio solo contiene cuantizaciones derivadas, no entrenamiento nuevo. El proceso de cuantizacion parte de los pesos `Q8_0` sin perdida de ggml-org/Muse-Glimmer-1.5-30B-GGUF y aplica una matriz de importancia `Q8_0` completa (52/52 capas, 416/416 tensores), evitando la degradacion por doble cuantizacion que se produce al recuantizar checkpoints INT4.

La receta de cuantizacion es asimetrica por tipo de tensor: las claves y valores de atencion (`attn_k/v`) se mantienen en `Q8_0` en las 52 capas; las proyecciones `attn_q`, `gate`, `output`, `token_embd` y `output.weight` pasan a `Q4_K`; y las FFN se cuantizan a `Q3_K` con la imatrix `Q8_0`. La variante Espresso conserva ademas en `Q4_K` las seis capas `ffn_down` de mayor norma L2 (indices 0, 1, 3, 44, 48 y 49), lo que sugiere una sensibilidad residual en forma de U a lo largo de la profundidad de la red.

El repositorio incluye el parche `coffeyroast_dflash_swa_skip_bellman.patch` para llama.cpp, que anade los simbolos `LLAMA_DFLASH_SWA_BOUND`, `LLAMA_DFLASH_SWA_SKIP_PREFILL` y `LLAMA_DFLASH2_BELLMAN_GAMMA`, orientados a acelerar el prefill de contexto largo con DFlash-2 y a habilitar decodificacion mediante retícula de Bellman. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, porque el modelo base no se documenta en esta ficha.

## Capacidades

- Generacion de texto conversacional en formato multimodal image-text-to-text.
- Comprension de imagenes y video mediante el proyector `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`, que la model card recomienda ejecutar en CPU con `--no-mmproj-offload` para no superar el limite de 16 GB de VRAM.
- Contexto ultralargo: hasta 256K tokens con DFlash-2 y vision en la variante Turbo, y hasta 1.048.576 tokens en la variante ColdBrew-1M.
- Decodificacion especulativa DFlash-2 con un borrador de 5 capas, que acelera la generacion en tareas de codigo y contexto corto.
- Razonamiento y generacion de codigo, con picos medidos de 254,27 tok/s en decodificacion de C++20 con la variante Turbo a temperatura 0,2.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con llama.cpp.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan listados.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con la variante Turbo a temperatura 0,2 se miden 150,64 tok/s de media en cinco tareas y picos de 254,27 tok/s en C++20, suficiente para autocompletado y generacion de fragmentos en un flujo interactivo sobre una RTX 5080 de 16 GB.
- Analisis de repositorios y documentos largos: la variante ColdBrew-1M admite una ventana viva de 1.048.576 tokens en una sola GPU de 16 GB (53,5 tok/s en contexto corto, 38,8 tok/s a 32K), lo que permite cargar bases de codigo o expedientes completos sin troceado.
- Procesamiento de imagenes y video en local: el pipeline image-text-to-text con el proyector `mmproj` permite describir, etiquetar o extraer informacion de capturas y fotogramas sin enviar datos a la nube, ejecutando el proyector en CPU para respetar el presupuesto de VRAM.
- Atencion al cliente con contexto largo: la combinacion de 256K tokens, DFlash-2 y vision en la variante Turbo (159,8 tok/s en contexto corto, 120,6 tok/s a 32K) permite mantener historiales extensos y adjuntar capturas en conversaciones multi-turno.
- Servidor de inferencia para un equipo pequeno: con llama.cpp y el borrador DFlash-2 se obtienen 137,34 tok/s de media a temperatura 1,0 con Espresso, lo que da cabida a varios usuarios concurrentes en una unica GPU consumer.
- Evaluacion de recetas de cuantizacion: el repositorio publica la matriz de importancia `Q8_0` de 52 capas y el CSV de telemetria de 20 rondas, de modo que un investigador puede reproducir las cuantizaciones o disenar recetas propias por capa.
- Despliegue en entornos con restricciones de memoria: las tres variantes caben por debajo de 15,4 GiB de VRAM dedicada (15.369, 15.224 y 14.722 MiB medidos), lo que evita el paging silencioso a memoria compartida de WDDM en Windows.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor, medidos en una NVIDIA RTX 5080 de 16 GB bajo Windows WDDM. No son benchmarks academicos estandar, sino metricas de velocidad y perplejidad sobre un corpus propio.

| Metrica | Meta INT4-Q4_K (14,61 GiB) | Espresso (12,23 GiB) | Turbo (12,13 GiB) | ColdBrew-1M (11,60 GiB) |
|---|---|---|---|---|
| Cabe DFlash-2 + vision en 16 GB | No | Si (15.369 MiB) | Si (15.224 MiB) | Si (14.722 MiB) |
| Media de 5 tareas (temp=1,0) | 47,93 tok/s | 137,34 tok/s (2,87x) | 128,63 tok/s (2,68x) | no disponible |
| Media de 5 tareas (temp=0,2, codigo) | 47,93 tok/s | 141,82 tok/s (2,96x) | 150,64 tok/s (3,14x) | no disponible |
| Pico de decodificacion en C++20 | 51,68 tok/s | 148,12 tok/s (2,87x) | 254,27 tok/s (4,92x) | 187,73 tok/s (3,63x) |
| Contexto 32K, decodificacion / prefill | ~45 tok/s | 113,2 / 1.872 tok/s | 155,1 / 2.048 tok/s | 123,6 / 1.835 tok/s |
| 256K + DFlash-2 + vision | OOM | no disponible | 159,8 tok/s corto / 120,6 tok/s a 32K | Cabe |
| Contexto de 1.048.576 tokens | OOM | OOM | OOM | 53,5 tok/s corto / 38,8 tok/s a 32K |
| Perplejidad en corpus reservado (24 x 512) | 2,0382 ± 0,046 | 2,0807 ± 0,048 (+2,08%) | 2,0840 ± 0,049 (+2,25%) | 2,1096 ± 0,050 (+3,50%) |

Referencia adicional de la model card: el `Q8_0` sin perdida (27,58 GiB) obtiene 1,9881 ± 0,044 de perplejidad en el mismo corpus, y recuantizar el INT4-Q4_K de Meta a `Q3_K` de forma directa degrada hasta 2,1088 ± 0,049 (+3,46%).

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 11,60 y 12,23 GiB para los pesos segun variante, mas el borrador DFlash-2 (1,63 GiB en la version Q8Sel o 1,75 GiB en la oficial) y la cache KV; el consumo total medido con todo cargado es de 14.722 a 15.369 MiB.
- GPU recomendadas por el autor: RTX 5080, RTX 4080 y RTX 5070 Ti, todas de 16 GB. No se documentan pruebas en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU consumer de 16 GB; por debajo de ese umbral no hay datos. El autor advierte que superar aproximadamente 15.480 MiB en Windows WDDM provoca paging silencioso a memoria compartida y reduce el consumo de 260 W a 125 W.
- Opciones de despliegue: llama.cpp con el parche incluido para DFlash-2 y SWA; el proyector de vision se recomienda en CPU con `--no-mmproj-offload`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: prefill de 1.835 a 2.048 tok/s a 32K; decodificacion de 113,2 a 155,1 tok/s a 32K; 53,5 tok/s en contexto corto con la ventana de 1M activa. El borrador Q8Sel alcanza 231,0 tok/s de pico con una tasa de aceptacion aproximadamente identica a la oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-CoffeyRoast (este repo) | 30B nominales (2,77B en metadatos del Hub) | Hasta 1M | 137,3 tok/s medio (Espresso, temp=1,0); PPL 2,0807 | Apache-2.0 | GGUF en este repo, 0 descargas |
| Muse-Glimmer-1.5-30B INT4-Q4_K oficial (Meta) | 30B nominales | No disponible | 47,93 tok/s medio; PPL 2,0382; no cabe DFlash-2 en 16 GB | Apache-2.0 (segun este repo) | GGUF en meta-models/Muse-Glimmer-1.5-30B-GGUF |
| Muse-Glimmer-1.5-30B Q8_0 sin perdida | 30B nominales | No disponible | PPL 1,9881; 27,58 GiB, no cabe en 16 GB | Apache-2.0 (segun este repo) | GGUF en ggml-org/Muse-Glimmer-1.5-30B-GGUF |
| Recauntizacion ingenua INT4 a Q3_K | 30B nominales | No disponible | PPL 2,1088 (+3,46%) | Apache-2.0 (segun este repo) | Referencia citada en la model card |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de parametros: los metadatos del Hub indican 2.772.159.744 parametros mientras el nombre y la model card hablan de 30B; conviene verificar el modelo base antes de usarlo en produccion.
- Sesgos conocidos: no disponible; no se documenta nada sobre sesgos del modelo base.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones de fidelidad ni de tasas de alucinacion en la informacion disponible.
- Idiomas: no disponibles; no se especifica cobertura linguistica.
- Licencia: apache-2.0 segun el repositorio, pero es una cuantizacion derivada; conviene confirmar los terminos del modelo base meta-models/Muse-Glimmer-1.5-30B antes de uso comercial.
- Dependencia de un parche no oficial de llama.cpp para DFlash-2, SWA y la retícula de Bellman; sin el parche se pierden las ventajas de prefill en contexto largo.
- El rendimiento medido es especifico de Windows WDDM y de una RTX 5080; en Linux u otras GPU los umbrales de VRAM y el comportamiento pueden diferir.
- Las cifras de rendimiento y perplejidad las publica el autor de la cuantizacion, no un tercero independiente, y el repositorio no tiene descargas ni validacion de la comunidad.
- El contexto de 1M solo cabe en la variante ColdBrew-1M y con calidad inferior (PPL +3,50% respecto al INT4 oficial).
- El proyector de vision debe ejecutarse en CPU para no superar el limite de 16 GB, lo que anade latencia en entrada multimodal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tuckercoffey/Muse-Glimmer-1.5-30B-CoffeyRoast-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial de Meta (proyector de vision y borrador DFlash-2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Pesos `Q8_0` sin perdida de partida: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
