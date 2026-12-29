# UniversalAlgorithmic/ENIGMA

## Resumen

ENIGMA (Equivalent but Non-Isomorphic Computational Graphs for Model Training Acceleration) es un proyecto de investigacion del autor UniversalAlgorithmic, publicado en arXiv (2612.38482), que propone reescrituras del grafo computacional de un paso de entrenamiento completo para acelerar el entrenamiento de modelos grandes y reducir el pico de memoria GPU. No es un modelo de lenguaje en si, sino un conjunto de pruebas, resultados y programas ejecutables centrados en la optimizacion de actualizaciones de pesos y estado del optimizador.

El repositorio de Hugging Face ocupa 12.4 GB e incluye artefactos como un APK para Android que demuestra la ejecucion de dos actualizaciones LoRA de Qwen3-8B en un Pixel 8 (1.48x de speedup y 64.8% menos PSS pico del entrenador en el emulador). La propuesta trata el paso de entrenamiento como una unica expresion matematica, del batch preprocesado y estado actual a los siguientes pesos, momentos del optimizador y estado persistente.

La relevancia actual radica en que las reescrituras reportadas alcanzan un speedup mediano de 1.408x frente a baselines compiladas en 83 comparaciones emparejadas sobre una RTX A6000, con reduccion de asignacion pico de GPU en 55 de ellas, y permiten que dos cargas de trabajo Wan entren solo tras aplicar la reescritura. Esta orientado a estudiantes universitarios e investigadores con presupuestos limitados de memoria o computo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; framework de reescritura de grafos computacionales para entrenamiento (PyTorch, Triton) |
| Parametros totales | No disponible (repositorio de 12.4 GB con artefactos y resultados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (no distribuye pesos de un modelo propio; el APK y los scripts acompanan el repositorio) |

## Arquitectura y entrenamiento

ENIGMA no define una arquitectura de red neuronal propia, sino un enfoque que reformula el paso de actualizacion de entrenamiento como una expresion matematica unica, que abarca desde el batch preprocesado y el estado actual hasta los siguientes pesos, los momentos del optimizador y otro estado persistente. La idea central es que cambiar el grafo computacional (obtener grafos equivalentes pero no isomorfos) puede reducir el tiempo por paso, disminuir el pico de memoria GPU asignada y mejorar la precision numerica, sin necesidad de que el modelo realice predicciones durante el paso medido.

El material cubre seis familias de modelos (Qwen3-8B, DINOv2-B/14, SAM 3, Wan2.1-1.3B, SmolVLA y DiT-XL/2), con tres programas ejecutables por caso (baseline eager E, baseline compilada C y reescritura compilada R). Los resultados se miden con rapidez relativa (tiempo C dividido por tiempo R) y memoria pico de asignacion GPU durante la ventana cronometrada. La concordancia numerica se reporta por modelo como RMSE final de los pesos entrenables frente a una referencia independiente; las ejecuciones son cortas y no estudian la convergencia.

## Capacidades

- Aceleracion de entrenamiento mediante reescritura de grafos computacionales en PyTorch y Triton.
- Reduccion del pico de memoria GPU asignada en pasos de actualizacion de pesos.
- Soporte de actualizaciones completas (full) y LoRA, con distintos tamanos de batch y secuencias.
- Benchmarks reproducibles para seis familias de modelos: Qwen3-8B, DINOv2-B/14, SAM 3, Wan2.1-1.3B, SmolVLA y DiT-XL/2.
- Comparacion entre baseline eager (E), baseline compilada (C) y reescritura compilada (R).
- Verificacion numerica: RMSE de pesos entrenables frente a referencia independiente.
- Aplicacion Android (APK) para ejecutar dos actualizaciones LoRA de Qwen3-8B en un Pixel 8.
- Scripts de reproduccion (`verify.py`, `reproduce.py`) con modo `--dry-run` en CPU.
- No se documentan capacidades de generacion, vision, tool calling ni agentes, al no ser un modelo de proposito general.

## Casos de uso

- Investigacion academica con GPU limitada: usar las reescrituras como referencia para reducir el pico de memoria en pasos de entrenamiento, de modo que trabajos como DINOv2 con entrada 2048x2048 pasen de 14.823 GiB a 2.121 GiB en el caso Head mixed compilado.
- Afinado LoRA de modelos de lenguaje: aplicar la reescritura LoRA R con replay en caliente a Qwen3-8B, donde se reporta un speedup de 5.345x (7,270.76 ms a 1,360.22 ms) con batch 16.
- Entrenamiento eficiente de modelos de difusion: usar la reescritura Full BF16 de DiT-XL/2 con entrada 256x256, con 1.558x de speedup (84.76 ms a 54.40 ms).
- Ajuste de cabezas de segmentacion con codificador congelado: en DINOv2-B/14, las reescrituras Head strict y Head mixed dan 2.235x y 4.279x, respectivamente, con batch 2 a 2048x2048.
- Ajuste fino de modelos de segmentacion con prompts: en SAM 3, la reescritura Full masks a 1008x1008 con dos prompts y batch 1 reduce de 1,008.31 ms a 531.89 ms (1.896x).
- Entrenamiento de modelos de video: Wan2.1-1.3B con Full, entrada 49 x 480 x 832 y batch 2, pasa de 19,987.10 ms a 12,344.22 ms (1.619x) y de 15.676 GiB a 6.372 GiB.
- Prototipado movil: ejecutar actualizaciones LoRA de Qwen3-8B en un Pixel 8 mediante el APK incluido, con 1.48x de speedup y 64.8% menos PSS pico frente al emulador de Android.
- Integracion en pipelines de investigacion reproducibles: usar `matrix.csv`, los scripts de reproduccion y la validacion numerica para comparar E, C y R en entornos con Python 3.12 y CUDA.

## Benchmarks y rendimiento

Datos publicados en el repositorio (E = baseline eager, C = baseline compilada, R = reescritura compilada; speedup = tiempo C / tiempo R):

| Modelo | Actualizacion | Entrada | Batch | E → C → R (ms) | Speedup | E → C → R (GiB) |
|---|---|---|---:|---:|---:|---:|
| Qwen3-8B | Full B | 795 → 1,142 tokens por actualizacion | 16 | 4,778.80 → 4,806.01 → 1,460.65 | 3.290x | 42.298 → 42.298 → 44.531 |
| Qwen3-8B | Full L | 22,140 → 29,037 tokens por actualizacion | 16 | 31,477.63 → 31,898.99 → 16,207.31 | 1.968x | 45.213 → 45.213 → 45.738 |
| Qwen3-8B | LoRA R (replay en caliente) | 699 → 699 tokens por actualizacion | 16 | 7,242.68 → 7,270.76 → 1,360.22 | 5.345x | 15.776 → 15.749 → 15.798 |
| DINOv2-B/14 | Head strict | 2048² | 2 | 5,699.96 → 5,606.97 → 2,508.17 | 2.235x | 14.823 → 14.823 → 2.492 |
| DINOv2-B/14 | Head mixed | 2048² | 2 | 5,699.96 → 5,606.97 → 1,310.42 | 4.279x | 14.823 → 14.823 → 2.121 |
| SAM 3 | Full masks | 1008², dos prompts | 1 | 1,073.49 → 1,008.31 → 531.89 | 1.896x | 16.296 → 15.717 → 15.538 |
| Wan2.1-1.3B | Full | 49 x 480 x 832 | 2 | 24,106.75 → 19,987.10 → 12,344.22 | 1.619x | 17.325 → 15.676 → 6.372 |
| SmolVLA | Expert and projections | 3 x 256² → 512² | 144 | 2,720.16 → 2,501.54 → 1,398.03 | 1.789x | 41.838 → 41.838 → 11.267 |
| DiT-XL/2 | Full BF16 | 256² | 2 | 94.92 → 84.76 → 54.40 | 1.558x | 12.612 → 12.623 → 12.037 |

Notas del autor: el resultado global es un speedup mediano de 1.408x sobre baselines compiladas en 83 comparaciones emparejadas en una RTX A6000, con reduccion de asignacion pico de GPU en 55 de ellas. En Qwen3-8B los casos Full B y L usan memoria de host sin replay; LoRA R usa secuencias nuevas con longitudes que coinciden con CUDA Graphs en cache y su 5.345x excluye el tiempo de captura; LoRA M alcanza 1.298x con longitudes mixtas sin replay. En DINOv2 se entrena una cabeza de segmentacion con codificador congelado; SAM 3 se afina con imagenes individuales; DiT usa pesos aleatorios con semilla en las ejecuciones medidas. La concordancia numerica depende de la ruta aritmetica y cada pagina de modelo reporta el RMSE de los pesos entrenables finales frente a una referencia independiente; los estudios no cubren convergencia.

Datos en el emulador Android (Pixel 8): 1.48x de speedup y 64.8% menos PSS pico del entrenador en dos actualizaciones LoRA offline de Qwen3-8B.

## Requisitos de hardware

- Los experimentos de referencia se ejecutaron en una RTX A6000; no se publican requisitos minimos ni recomendados en la informacion disponible.
- Pico de memoria GPU observado segun caso: 2.121-15.798 GiB en DINOv2, SAM 3, Wan2.1-1.3B y DiT-XL/2; 15.776-45.738 GiB en Qwen3-8B; 11.267-41.838 GiB en SmolVLA. Esto condiciona si cabe en GPU de consumo: los casos por debajo de 16 GiB pueden caber en tarjetas tipo RTX 4090 (24 GB), a diferencia de los casos Qwen3-8B que superan ese tamano.
- Entorno: Python 3.12, CUDA y `nvcc` para medir en GPU; la ejecucion `--dry-run` de DINOv2 puede inspeccionarse en CPU sin descargar pesos ni instalar dependencias de GPU.
- Despliegue incluido: scripts de reproduccion (`verify.py`, `reproduce.py`), repositorio GitHub y APK de Android para Pixel 8. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: datos de tiempo por paso en la tabla de benchmarks (por ejemplo, DiT-XL/2 bajando de 84.76 ms a 54.40 ms; Qwen3-8B Full B pasando de 4,806.01 ms a 1,460.65 ms). No se publican tasas de tokens por segundo ni throughput agregado.

## Comparativa con modelos similares

No disponible. ENIGMA es una tecnica de aceleracion de entrenamiento y no un modelo de proposito general, por lo que no puede compararse directamente con modelos de lenguaje o vision del mismo tipo; la comparacion relevante es E frente a C frente a R dentro del propio conjunto de resultados.

## Limitaciones y advertencias

- No es un modelo entrenado para inferencia o generacion: no hay parametros, contexto ni idiomas que evaluar.
- Los estudios son ejecuciones cortas que miden coste de actualizacion y error; la convergencia del entrenamiento quedo fuera del estudio y no debe asumirse que las reescrituras mantengan la convergencia de las baselines.
- La concordancia numerica depende de la ruta aritmetica; conviene revisar el RMSE reportado por cada modelo antes de adoptar una reescritura en produccion.
- Los resultados de DiT usan pesos aleatorios con semilla, no pesos preentrenados.
- El speedup de Qwen3-8B LoRA R excluye el tiempo de captura de CUDA Graphs y requiere secuencias con longitudes compatibles con los grafos capturados; con longitudes mixtas sin replay el speedup baja a 1.298x.
- En algunos casos el pico de memoria de la reescritura no es menor que el de la baseline compilada (Qwen3-8B Full B: 44.531 GiB frente a 42.298 GiB), aunque el tiempo por paso baja.
- Algunos casos dependen de memoria de host sin replay (Qwen3-8B Full B y L); el patron de memoria cambia en funcion de la configuracion.
- Licencia MIT: permisiva para uso comercial, pero no se documentan avisos sobre los modelos de terceros (Qwen3-8B, SAM 3, Wan2.1, etc.) cuyas licencias pueden imponer condiciones adicionales.
- El APK de Android se valida en emulador (salvo la ejecucion declarada en Pixel 8); la reproducibilidad en otros dispositivos no esta documentada.
- No se publican idiomas soportados ni datos de sesgos, al no ser un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/UniversalAlgorithmic/ENIGMA
- Paper (arXiv): https://arxiv.org/abs/2612.38482
- Paper (PDF): https://arxiv.org/pdf/2612.38482
- Repositorio GitHub: https://github.com/LizhengMathAi/ENIGMA
- Guia de ejecucion: https://github.com/LizhengMathAi/ENIGMA/blob/main/GUIDE.md
- Guia de validacion numerica: https://github.com/LizhengMathAi/ENIGMA/blob/main/VALIDATION.md
- Medidas (matrix.csv): https://huggingface.co/UniversalAlgorithmic/ENIGMA/blob/main/matrix.csv
- Graficas de tiempo y memoria: https://huggingface.co/UniversalAlgorithmic/ENIGMA/blob/main/evidence/px-time-memory.pdf
- APK para Android: https://huggingface.co/UniversalAlgorithmic/ENIGMA/resolve/main/applications/qwen3-8b-android/ENIGMA-Pixel8.apk?download=true
- Checksum del APK: https://huggingface.co/UniversalAlgorithmic/ENIGMA/resolve/main/applications/qwen3-8b-android/ENIGMA-Pixel8.apk.sha256?download=true
- Guia para Pixel 8: https://github.com/LizhengMathAi/ENIGMA/blob/main/applications/qwen3-8b-android/README.md#run-on-your-pixel-8
