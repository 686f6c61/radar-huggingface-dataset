# UniversalAlgorithmic/ENIGMA

## Resumen

ENIGMA (Equivalent but Non-Isomorphic Computational Graphs for Model Training Acceleration) no es un modelo de lenguaje, sino un conjunto de programas de entrenamiento y un estudio de optimizacion de grafos computacionales guiado por LLM. Lo desarrolla el usuario UniversalAlgorithmic y se publica bajo licencia MIT como material complementario de un articulo de investigacion. Su objetivo es reducir el tiempo por paso y la memoria pico de GPU reescribiendo el grafo de actualizacion de pesos (operaciones combinadas, reordenadas y almacenadas de forma equivalente) sin cambiar la semantica matematica del entrenamiento.

El repositorio incluye tres programas ejecutables por caso (baseline eager, baseline compilado y reescritura compilada) para seis familias de modelos: Qwen3-8B, DINOv2-B/14, SAM 3, Wan2.1-1.3B, SmolVLA y DiT-XL/2. Sobre una RTX A6000 se reporta una aceleracion mediana de 1.408x frente a los baselines compilados en 83 comparaciones emparejadas, con reduccion de la asignacion pico de GPU en 55 de ellas. La relevancia actual reside en que permite ejecutar experimentos de modelos grandes en presupuestos de memoria o computo limitados, algo habitual en entornos universitarios.

El tamano del repositorio en Hugging Face es de 0.1 GB y contiene codigo, tensores de entrada preprocesados, registros de medicion y programas de referencia, no pesos de modelos entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: conjunto de programas de entrenamiento y reescritura de grafos computacionales (PyTorch, Triton) |
| Parametros totales | No disponible (no es un modelo con pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica; se distribuyen scripts, tensores de entrada y registros de medicion |

## Arquitectura y entrenamiento

ENIGMA no entrena un modelo propio: define un metodo para reescribir el grafo de una actualizacion de entrenamiento completa (desde el lote preprocesado y el estado actual hasta los pesos siguientes, los momentos del optimizador y el resto del estado persistente) y evalua el resultado. Diez afirmaciones o restricciones guian a un LLM en la busqueda de grafos equivalentes que alteran como se combinan, ordenan y almacenan las operaciones. Las reescrituras se compilan y comparan contra baselines eager y compilados en procesos separados sobre los mismos datos.

Los casos cubren actualizaciones de tipo full, LoRA y cabezas de segmentacion, con ventanas de tiempo y mediciones de asignacion pico de GPU. El estudio mide coste de actualizacion y error numerico (RMSE de los pesos entrenables frente a una referencia independiente); la convergencia queda fuera del alcance declarado. Dos cargas de trabajo Wan solo caben en memoria despues de la reescritura. El proyecto usa PyTorch, Triton y CUDA Graphs (en el caso LoRA R de Qwen3-8B, con secuencias de longitud coincidente con las grafias capturadas).

## Capacidades

- Generacion de grafos computacionales equivalentes para pasos de entrenamiento, guiada por un LLM bajo restricciones explicitas.
- Comparacion reproducible de tres variantes por caso: baseline eager (E), baseline compilado (C) y reescritura compilada (R).
- Medicion de tiempo por paso, asignacion pico de GPU y acuerdo numerico de pesos entrenables.
- Soporte de actualizaciones full, LoRA (R y M) y entrenamiento de cabezas con encoder congelado.
- Casos para modelos de lenguaje (Qwen3-8B), vision (DINOv2-B/14, SAM 3), video (Wan2.1-1.3B), robotica (SmolVLA) y difusion (DiT-XL/2).
- Verificacion offline en CPU de las tablas reportadas mediante `evidence/recompute.py`.
- Modo `--dry-run` para previsualizar comandos sin descargar pesos ni instalar dependencias de GPU.

## Casos de uso

- Ajuste fino de Qwen3-8B con LoRA en una sola GPU: el caso LoRA R reporta 5.345x de aceleracion (7,270.76 ms a 1,360.22 ms) con 15.8 GiB de pico, adecuado para experimentos de investigacion con presupuesto de memoria ajustado.
- Entrenamiento de cabezas de segmentacion sobre DINOv2-B/14 a 2048x2048: la variante mixed reduce la memoria pico de 14.823 GiB a 2.121 GiB (4.279x de aceleracion), lo que permite resolver la tarea en GPUs de menor capacidad.
- Fine-tuning de SAM 3 sobre imagenes individuales: 1.896x de aceleracion con reduccion de memoria pico, util para prototipado de segmentacion con prompts.
- Entrenamiento de modelos de video Wan2.1-1.3B: dos cargas de trabajo solo caben en memoria tras la reescritura (de 15.676 GiB a 6.372 GiB en el caso full), habilitando experimentos que de otro modo excederian la GPU.
- Entrenamiento de politicas roboticas SmolVLA: 1.789x de aceleracion y reduccion de 41.838 GiB a 11.267 GiB, relevante para iterar en robotica con hardware limitado.
- Entrenamiento de DiT-XL/2 en BF16: 1.558x de aceleracion con memoria pico practicamente estable, util para experimentos de difusion a 256x256.
- Reproduccion y auditoria de resultados: descarga del snapshot de Hugging Face y recomputo offline de las tablas en CPU, adecuado para revision por pares o docencia.

## Benchmarks y rendimiento

| Modelo | Actualizacion | Entrada | Batch | E → C → R (ms) | Speedup | E → C → R (GiB) |
|---|---|---|---:|---:|---:|---:|
| Qwen3-8B | Full B | 795 → 1,142 tokens | 16 | 4,778.80 → 4,806.01 → 1,460.65 | 3.290x | 42.298 → 42.298 → 44.531 |
| Qwen3-8B | Full L | 22,140 → 29,037 tokens | 16 | 31,477.63 → 31,898.99 → 16,207.31 | 1.968x | 45.213 → 45.213 → 45.738 |
| Qwen3-8B | LoRA R (warm replay) | 699 → 699 tokens | 16 | 7,242.68 → 7,270.76 → 1,360.22 | 5.345x | 15.776 → 15.749 → 15.798 |
| DINOv2-B/14 | Head strict | 2048² | 2 | 5,699.96 → 5,606.97 → 2,508.17 | 2.235x | 14.823 → 14.823 → 2.492 |
| DINOv2-B/14 | Head mixed | 2048² | 2 | 5,699.96 → 5,606.97 → 1,310.42 | 4.279x | 14.823 → 14.823 → 2.121 |
| SAM 3 | Full masks | 1008², dos prompts | 1 | 1,073.49 → 1,008.31 → 531.89 | 1.896x | 16.296 → 15.717 → 15.538 |
| Wan2.1-1.3B | Full | 49 × 480 × 832 | 2 | 24,106.75 → 19,987.10 → 12,344.22 | 1.619x | 17.325 → 15.676 → 6.372 |
| SmolVLA | Expert and projections | 3 × 256² → 512² | 144 | 2,720.16 → 2,501.54 → 1,398.03 | 1.789x | 41.838 → 41.838 → 11.267 |
| DiT-XL/2 | Full BF16 | 256² | 2 | 94.92 → 84.76 → 54.40 | 1.558x | 12.612 → 12.623 → 12.037 |

Resumen agregado: 1.408x de aceleracion mediana sobre baselines compilados en 83 comparaciones emparejadas; reduccion de memoria pico en 55 de ellas. El caso LoRA R excluye el tiempo de captura de CUDA Graphs; LoRA M alcanza 1.298x en longitudes mixtas sin replay. DiT usa pesos aleatorios con semilla para las mediciones. No se reportan benchmarks de calidad de modelos (MMLU, HumanEval, etc.) porque el estudio no entrena modelos finales.

## Requisitos de hardware

- GPU de referencia del estudio: RTX A6000 (48 GB de VRAM), con CUDA y `nvcc`.
- Memoria pico observada: desde 2.121 GiB (DINOv2 mixed) hasta 45.738 GiB (Qwen3-8B full L). Varios casos superan los 40 GiB, por lo que no caben en GPUs de consumo.
- Casos que caben en GPUs de consumo (24 GB o menos): DINOv2 strict y mixed, SAM 3, Wan2.1-1.3B, DiT-XL/2 y Qwen3-8B LoRA R (15.8 GiB, cabe en RTX 3090/4090 de 24 GB).
- Casos que requieren GPU profesional: Qwen3-8B full B y full L (42-46 GiB) y SmolVLA (41.8 GiB), aptos para A6000, A100 80 GB o H100.
- Entorno: Python 3.12, CUDA, `nvcc`, PyTorch y Triton; dependencias por caso en `environments/`.
- Inspeccion en CPU: `verify.py` y recomputo de tablas con `evidence/recompute.py` sin GPU.
- Latencia y throughput: los tiempos por paso de la tabla anterior constituyen la referencia; no se reportan cifras de throughput en tokens/s porque el estudio mide pasos de entrenamiento.

## Comparativa con modelos similares

| Aspecto | ENIGMA | torch.compile (baseline C) | Frameworks de compilacion de grafos (p. ej. TorchInductor, XLA) |
|---|---|---|---|
| Tipo | Reescritura guiada por LLM + programas de entrenamiento | Compilador de PyTorch | Compiladores de grafos |
| Enfoque | Busqueda de grafos equivalentes no isomorfos bajo restricciones | Fusion y generacion de kernels automatica | Fusion y particionado de grafos |
| Resultado reportado | 1.408x mediana sobre C en 83 comparaciones | Linea base (100%) | No disponible en la informacion |
| Licencia | MIT | BSD (PyTorch) | Variable |
| Disponibilidad | Repositorio Hugging Face y GitHub | Integrado en PyTorch | No disponible |

No se han publicado comparativas frente a otros metodos de optimizacion de grafos en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni dispone de pesos, contexto o capacidades de inferencia.
- Las mediciones miden coste de actualizacion y error numerico; la convergencia del entrenamiento queda fuera del estudio.
- El acuerdo numerico depende de la ruta aritmetica; cada pagina de modelo reporta RMSE de pesos entrenables frente a una referencia independiente.
- La aceleracion de LoRA R excluye el tiempo de captura de CUDA Graphs y exige longitudes de secuencia coincidentes con las grafias capturadas.
- Los resultados se obtuvieron en una unica GPU (RTX A6000); no hay datos de escalado multi-GPU.
- El caso DiT-XL/2 usa pesos aleatorios con semilla, no un modelo preentrenado.
- Cada caso requiere su propio entorno y directorio de salida; mezclar casos en el mismo entorno no esta soportado segun la guia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto muy reciente (creado en diciembre de 2026) sin validacion externa conocida.
- Licencia MIT: permite uso comercial, pero no se ofrece garantia ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/UniversalAlgorithmic/ENIGMA
- Snapshot de archivos: https://huggingface.co/UniversalAlgorithmic/ENIGMA/tree/main
- Repositorio GitHub: https://github.com/LizhengMathAi/ENIGMA
- Graficas de tiempo y memoria: https://huggingface.co/UniversalAlgorithmic/ENIGMA/blob/main/evidence/px-time-memory.pdf
- Guia de ejecucion: GUIDE.md (en el repositorio)
- Validacion numerica: VALIDATION.md (en el repositorio)
- Matriz de mediciones: matrix.csv (en el repositorio)
- Paginas por caso: results/qwen3-8b/README.md, results/dinov2/README.md, results/sam3/README.md, results/wan/README.md, results/smolvla/README.md, results/dit/README.md
