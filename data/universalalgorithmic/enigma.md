# UniversalAlgorithmic/ENIGMA

## Resumen

ENIGMA (Equivalent but Non-Isomorphic Computational Graphs for Model Training Acceleration) es un proyecto de investigacion y un repositorio de codigo publicado por UniversalAlgorithmic, acompanado del paper arXiv:2612.38482. No es un modelo de lenguaje en sentido estricto, sino un conjunto de reescrituras de grafos computacionales que aceleran el entrenamiento de modelos grandes manteniendo equivalencia matematica con la actualizacion original. El repositorio incluye programas ejecutables para seis familias de modelos: Qwen3-8B, DINOv2-B/14, SAM 3, Wan2.1-1.3B, SmolVLA y DiT-XL/2.

El enfoque trata la actualizacion completa de pesos, momentos del optimizador y estado persistente como una unica expresion matematica, y aplica optimizaciones guiadas por LLM sobre el grafo para reducir tiempo de paso, memoria pico y error numerico. En una RTX A6000 se reporta una aceleracion mediana de 1,408x sobre lineas base compiladas en 83 comparaciones emparejadas, con reduccion de asignacion pico de GPU en 55 de ellas; en Qwen3-8B con LoRA en modo replay caliente se alcanza hasta 5,345x.

Su relevancia actual radica en que permite ejecutar experimentos de entrenamiento que de otro modo excederian presupuesto de memoria o computo en GPU academicas, e incluso en movil: la model card anuncia una aplicacion Android que ejecuta dos actualizaciones LoRA de Qwen3-8B en un Pixel 8 con 1,48x de aceleracion y 64,8 % menos PSS pico del entrenador. El repositorio ocupa 12,4 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: conjunto de reescrituras de grafos computacionales (PyTorch/Triton) aplicadas a seis familias de modelos (Qwen3-8B, DINOv2-B/14, SAM 3, Wan2.1-1.3B, SmolVLA, DiT-XL/2) |
| Parametros totales | No disponible (depende del modelo objetivo; Qwen3-8B tiene 8.000 millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (en Qwen3-8B se reportan entradas de hasta 29.037 tokens por actualizacion) |
| Tipos de cuantizacion | No disponible (se menciona BF16 en DiT-XL/2 y pesos LoRA en Qwen3-8B) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio incluye codigo Python, scripts de reproduccion, CSV de mediciones y un APK para Android) |

## Arquitectura y entrenamiento

ENIGMA no define una red neuronal propia, sino una metodologia de optimizacion de entrenamiento. Cada caso de estudio parte de tres implementaciones comparables: baseline en modo eager (E), baseline compilado (C) y actualizacion reescrita compilada (R). La reescritura transforma el grafo de la actualizacion completa (batch preprocesado y estado actual hasta nuevos pesos, momentos del optimizador y estado persistente) en un grafo no isomorfo pero equivalente, es decir, con el mismo resultado matematico pero distinta estructura de computo. Las optimizaciones se guian por un LLM y se implementan con PyTorch y kernels Triton.

Los datos de entrenamiento no aplican a ENIGMA como tal; lo que se reporta son mediciones de coste de actualizacion y error numerico en ejecuciones cortas. Para cada modelo se publica el RMSE de los pesos entrenables finales frente a una referencia independiente, y la model card advierte explicitamente de que la convergencia queda fuera del estudio. Se mencionan innovaciones como el uso de CUDA Graphs en el caso LoRA de Qwen3-8B (modo warm replay, excluyendo el tiempo de captura) y la reordenacion de operaciones para reducir asignaciones pico de memoria.

## Capacidades

- Aceleracion de pasos de entrenamiento en seis familias de modelos: LLM (Qwen3-8B), vision (DINOv2-B/14, SAM 3), video generativo (Wan2.1-1.3B), robotica (SmolVLA) y difusion (DiT-XL/2).
- Reescritura de grafos computacionales guiada por LLM con verificacion de equivalencia numerica mediante RMSE frente a referencia.
- Reduccion de memoria pico de GPU: por ejemplo, DINOv2 mixed pasa de 14,823 GiB a 2,121 GiB en 2048x2048, y Wan2.1-1.3B de 15,676 GiB a 6,372 GiB.
- Soporte de entrenamiento completo (full fine-tuning) y LoRA, con modos estrictos y mixtos de longitud de secuencia.
- Ejecucion en CPU para inspeccion y dry-run sin descargar pesos ni instalar dependencias de GPU.
- Aplicacion Android (APK) para ejecutar actualizaciones LoRA de Qwen3-8B en un Pixel 8 en modo offline.
- No se documentan capacidades de generacion de texto, vision, tool calling ni agentes, por no tratarse de un modelo generativo.

## Casos de uso

- Investigacion academica con GPU limitada: aplicar las reescrituras a un fine-tuning de Qwen3-8B permite reducir el tiempo de actualizacion de 4.806 ms a 1.460 ms (3,290x) en el caso Full B, haciendo viables experimentos que antes excedian el presupuesto de computo.
- Fine-tuning de modelos de vision con encoder congelado: en DINOv2-B/14 con cabeza de segmentacion a 2048x2048, la memoria pico cae de 14,823 GiB a 2,121 GiB (4,279x de aceleracion), lo que permite entrenar en GPU de menor capacidad.
- Ajuste de modelos de segmentacion por imagen: SAM 3 con mascaras completas a 1008x1008 reduce el paso de 1.008 ms a 532 ms, util para iterar rapidamente sobre datasets pequenos.
- Entrenamiento de modelos de video generativo: Wan2.1-1.3B con entradas 49x480x832 pasa de 19.987 ms a 12.344 ms y de 15,676 GiB a 6,372 GiB, permitiendo ejecutar dos cargas de trabajo que solo cabian tras la reescritura.
- Ajuste de politicas roboticas: SmolVLA con batch 144 reduce el paso de 2.502 ms a 1.398 ms y la memoria de 41,838 GiB a 11,267 GiB, adecuado para experimentos de imitation learning en laboratorio.
- Entrenamiento en dispositivo movil: el APK para Pixel 8 ejecuta dos actualizaciones LoRA de Qwen3-8B offline con 1,48x de aceleracion y 64,8 % menos PSS pico, util para demos educativas sin acceso a cluster.
- Validacion de equivalencia numerica en pipelines de investigacion: los scripts de validacion comparan el RMSE de pesos entrenables frente a una referencia independiente antes de adoptar una reescritura en produccion.

## Benchmarks y rendimiento

| Modelo | Actualizacion | Entrada | Batch | E → C → R (ms) | Aceleracion | E → C → R (GiB) |
|---|---|---|---:|---:|---:|---:|
| Qwen3-8B | Full B | 795 → 1.142 tokens | 16 | 4.778,80 → 4.806,01 → 1.460,65 | 3,290x | 42,298 → 42,298 → 44,531 |
| Qwen3-8B | Full L | 22.140 → 29.037 tokens | 16 | 31.477,63 → 31.898,99 → 16.207,31 | 1,968x | 45,213 → 45,213 → 45,738 |
| Qwen3-8B | LoRA R (warm replay) | 699 → 699 tokens | 16 | 7.242,68 → 7.270,76 → 1.360,22 | 5,345x | 15,776 → 15,749 → 15,798 |
| DINOv2-B/14 | Head strict | 2048² | 2 | 5.699,96 → 5.606,97 → 2.508,17 | 2,235x | 14,823 → 14,823 → 2,492 |
| DINOv2-B/14 | Head mixed | 2048² | 2 | 5.699,96 → 5.606,97 → 1.310,42 | 4,279x | 14,823 → 14,823 → 2,121 |
| SAM 3 | Full masks | 1008², dos prompts | 1 | 1.073,49 → 1.008,31 → 531,89 | 1,896x | 16,296 → 15,717 → 15,538 |
| Wan2.1-1.3B | Full | 49 × 480 × 832 | 2 | 24.106,75 → 19.987,10 → 12.344,22 | 1,619x | 17,325 → 15,676 → 6,372 |
| SmolVLA | Expert and projections | 3 × 256² → 512² | 144 | 2.720,16 → 2.501,54 → 1.398,03 | 1,789x | 41,838 → 41,838 → 11,267 |
| DiT-XL/2 | Full BF16 | 256² | 2 | 94,92 → 84,76 → 54,40 | 1,558x | 12,612 → 12,623 → 12,037 |

Agregado: 1,408x de aceleracion mediana sobre lineas base compiladas en 83 comparaciones emparejadas en una RTX A6000, con reduccion de asignacion pico de GPU en 55 de ellas. El caso LoRA M de Qwen3-8B alcanza 1,298x con longitudes mixtas sin replay. No se publican resultados de benchmarks tipo MMLU, HumanEval o GSM8K porque ENIGMA no es un modelo de lenguaje evaluable en esas tareas.

## Requisitos de hardware

- GPU de referencia en el estudio: NVIDIA RTX A6000 (48 GB de VRAM), donde se obtiene la aceleracion mediana de 1,408x.
- Consumo de memoria pico durante la ventana medida: entre 2,121 GiB (DINOv2 mixed) y 45,738 GiB (Qwen3-8B Full L). Qwen3-8B Full B y L usan memoria de host sin replay y superan los 42 GiB de asignacion en GPU.
- DINOv2-B/14, SAM 3, DiT-XL/2 y SmolVLA caben en GPUs de 16 a 24 GB tras la reescritura; Wan2.1-1.3B queda en 6,372 GiB, compatible con GPUs consumer de 8-12 GB.
- Despliegue: el repositorio usa Python 3.12 con CUDA y nvcc, PyTorch y Triton; se instalan dependencias por entorno especifico (`environments/dinov2.txt`, etc.). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Inspeccion en CPU: los comandos `verify.py` y `reproduce.py --dry-run` permiten previsualizar las ejecuciones sin GPU ni descarga de pesos.
- Movil: APK ejecutable en Pixel 8 en modo offline con dos actualizaciones LoRA de Qwen3-8B.
- Latencia y throughput: los tiempos de paso reportados en la tabla de benchmarks son la referencia disponible; no se publican cifras de latencia por token.

## Comparativa con modelos similares

ENIGMA no es un modelo comparable a LLMs; se compara con herramientas de compilacion y optimizacion de entrenamiento.

| Herramienta | Enfoque | Beneficio reportado | Licencia | Disponibilidad |
|---|---|---|---|---|
| ENIGMA | Reescritura de grafos guiada por LLM sobre actualizaciones completas | 1.408x mediana sobre baseline compilado (RTX A6000) | MIT | Hugging Face, GitHub, APK Android |
| torch.compile (baseline C) | Compilacion de graficos PyTorch | Utilizado como referencia; en los nueve casos ENIGMA lo supera | BSD-3 | Integrado en PyTorch |
| Baseline eager (E) | Ejecucion sin compilacion | Referencia inferior; en Qwen3-8B LoRA 7.242,68 ms frente a 1.360,22 ms de ENIGMA | BSD-3 | Integrado en PyTorch |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a prompts; su uso requiere el codigo del repositorio y modelos objetivo descargables por separado.
- Las mediciones son de ejecuciones cortas centradas en el coste de actualizacion y el error numerico; la convergencia del entrenamiento queda fuera del estudio.
- La equivalencia numerica depende de la ruta aritmetica; cada pagina de modelo publica el RMSE de pesos entrenables frente a una referencia independiente y debe consultarse antes de adoptar una reescritura.
- El caso LoRA R de Qwen3-8B excluye del 5,345x el tiempo de captura de CUDA Graphs, y LoRA M sin replay baja a 1,298x con longitudes mixtas.
- En Qwen3-8B Full B y Full L la reescritura aumenta ligeramente la memoria pico (42,298 → 44,531 GiB y 45,213 → 45,738 GiB), por lo que la mejora es de tiempo y no de memoria.
- DiT-XL/2 se mide con pesos aleatorios con semilla, no con un modelo entrenado realista.
- El repositorio ocupa 12,4 GB y tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto muy reciente y con poca validacion comunitaria independiente.
- La licencia MIT permite uso comercial, pero el paper y el codigo los firma un unico autor (LizhengMathAi); el soporte y la evolucion del proyecto no estan garantizados.
- No se dispone de informacion sobre sesgos, idiomas ni alucinaciones por no tratarse de un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/UniversalAlgorithmic/ENIGMA
- Paper: https://arxiv.org/abs/2612.38482
- PDF del paper: https://arxiv.org/pdf/2612.38482
- Repositorio GitHub: https://github.com/LizhengMathAi/ENIGMA
- Guia de ejecucion: GUIDE.md en el repositorio
- Validacion numerica: VALIDATION.md en el repositorio
- Mediciones: matrix.csv en el repositorio
- Graficas de tiempo y memoria: https://huggingface.co/UniversalAlgorithmic/ENIGMA/blob/main/evidence/px-time-memory.pdf
- APK Android Pixel 8: https://huggingface.co/UniversalAlgorithmic/ENIGMA/resolve/main/applications/qwen3-8b-android/ENIGMA-Pixel8.apk?download=true
- Suma SHA-256 del APK: https://huggingface.co/UniversalAlgorithmic/ENIGMA/resolve/main/applications/qwen3-8b-android/ENIGMA-Pixel8.apk.sha256?download=true
- Guia movil: https://github.com/LizhengMathAi/ENIGMA/blob/main/applications/qwen3-8b-android/README.md#run-on-your-pixel-8
- Resultados Qwen3-8B: results/qwen3-8b/README.md en el repositorio
- Resultados DINOv2: results/dinov2/README.md en el repositorio
- Resultados SAM 3: results/sam3/README.md en el repositorio
- Resultados Wan2.1: results/wan/README.md en el repositorio
- Resultados SmolVLA: results/smolvla/README.md en el repositorio
- Resultados DiT: results/dit/README.md en el repositorio
