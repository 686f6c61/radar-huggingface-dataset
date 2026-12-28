# pjain001/Arete-27B-bf16-mlx-oQ8h

## Resumen

Arete-27B-bf16-mlx-oQ8h es un checkpoint cuantizado en formato MLX del modelo Qwen3.5 de 27B, publicado por el usuario pjain001. No se trata de un modelo entrenado desde cero, sino de una conversión y cuantización mixta del checkpoint original orientada a la ejecución en Apple Silicon mediante la librería MLX. El autor lo ha generado con oQ (oMLX v0.8.0), una herramienta de cuantización de precisión mixta, y lo ha redistribuido bajo licencia Apache 2.0.

El checkpoint incluye tanto el modelo de lenguaje (9.017B parámetros lógicos, 25.914 GiB) como un módulo de visión (0.461B parámetros lógicos, 0.858 GiB), lo que indica que el modelo base es multimodal. El repositorio ocupa 28.8 GB y se actualizó el 26 de diciembre de 2026; la model card advierte de una recuantización previa con oMLX v0.8.0 el 20 de noviembre de 2026.

Su relevancia ahora es acotada pero concreta: permite ejecutar un modelo Qwen3.5 de gran tamaño en equipos con memoria unificada de Apple, manteniendo una media efectiva de 24.265 bits por peso gracias a una mezcla de tensores en U32, BF16 y cuantización afín de 8 bits con grupo de 64. Las descargas son muy bajas (33) y el modelo no tiene likes, por lo que debe considerarse un artefacto de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformador multimodal con modulo de vision); detalles internos no disponibles |
| Parametros totales | Alcance no verificado. El recuento logico del checkpoint cuantizado es de 9.478B (9.017B lenguaje + 0.461B vision); el autor no confirma el total del modelo original |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion mixta oQ (oMLX v0.8.0): U32 (32 bits), BF16 (16 bits) y afin de 8 bits con grupo 64; media efectiva de 24.265 bits por peso |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); libreria mlx; tamano del repo 28.8 GB |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen3.5, una familia de modelos con soporte multimodal, segun se desprende de la presencia de un componente de vision de 0.461B parametros logicos en el desglose de almacenamiento. La arquitectura interna (numero de capas, cabezas de atencion, mecanismo de atencion, presencia de MoE o de estados selectivos) no se detalla en la informacion disponible.

No hay informacion sobre el proceso de entrenamiento del modelo base: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF, DPO o entrenamiento por refuerzo. La unica intervencion documentada es la cuantizacion: se aplico oQ de oMLX v0.8.0, que asigna precision distinta segun el tipo de tensor. El desglose indica que el 64.231% de los pesos logicos (6.088B) se almacena en U32 a 32 bits, el 26.829% (2.543B) en afin de 8 bits con grupo 64, y el 8.939% (0.847B) en BF16. Este esquema preserva en alta precision una parte sustancial del checkpoint, lo que explica el tamano elevado para un modelo de 9.478B pesos logicos.

## Capacidades

- Generacion de texto y razonamiento, heredados de la familia Qwen3.5; el grado de rendimiento concreto no esta documentado.
- Procesamiento de imagenes: el checkpoint incluye un modulo de vision de 0.461B parametros logicos, por lo que cabe esperar capacidad de entrada visual, aunque no se detallan tareas soportadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes y razonamiento multi-paso: no se documentan en la model card; previsiblemente heredados del modelo base, pero no verificables con los datos dados.
- Modo de pensamiento (etiquetas think): no se documenta en la model card.
- Ejecucion en Apple Silicon: capacidad operativa del formato MLX, con decodificacion acelerada por Metal en chips Apple.

## Casos de uso

- Inferencia local en Mac Apple Silicon: cargar el checkpoint con la libreria MLX para ejecutar un modelo Qwen3.5 de gran tamano sin GPU dedicada, aprovechando la memoria unificada de los chips M-series. Es el caso de uso principal y la razon de existir de este formato.
- Prototipado de aplicaciones multimodales en escritorio: usar el modulo de vision incluido para tareas de descripcion o问答 sobre imagenes en un entorno local, sin enviar datos a la nube.
- Desarrollo de asistentes privados en equipo: desplegar el modelo en una estacion de trabajo Apple para tareas de redaccion, resumen o analisis de documentos donde la confidencialidad impide usar APIs externas.
- Generacion de codigo en local: emplear el modelo como asistente de programacion en el editor mediante integraciones compatibles con MLX (por ejemplo, conectores locales de inferencia), con la advertencia de que no se ha verificado el rendimiento en tareas HumanEval o similares.
- Evaluacion comparativa de cuantizaciones: usar este checkpoint como referencia para medir la perdida de calidad frente al original en BF16 y frente a cuantizaciones mas agresivas de 4 bits, dado que la model card documenta la distribucion exacta de precisiones.
- Investigacion sobre esquemas de precision mixta: estudiar el efecto de la asignacion U32/BF16/8 bits por tensor en la estabilidad de la generacion, aprovechando que se publica el desglose completo de pesos logicos por formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mediciones de MMLU, HumanEval, GSM8K ni de tareas multimodales, ni datos de latencia o throughput.

## Requisitos de hardware

- Almacenamiento: 28.8 GB en disco para el repositorio; 26.773 GiB de tensor storage efectivo segun la desglose del autor.
- Memoria: el checkpoint requiere al menos ~27 GiB solo para los pesos; con overhead de contexto y buffers de inferencia, se recomienda memoria unificada de 32 GB o superior en Apple Silicon, preferiblemente 48 GB o 64 GB para ventanas de contexto amplias.
- GPUs Apple recomendadas: chips M-series con 32 GB o mas de memoria unificada (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max en configuraciones altas).
- GPUs NVIDIA compatibles: no aplica directamente, al estar en formato MLX; requeriria conversion a otro formato para vLLM, TGI o llama.cpp.
- Cabe en GPU de consumidor: no en GPUs de 24 GB en este formato; en GPUs NVIDIA de 24 GB habria que recurrir a una cuantizacion de 4 bits distinta a este checkpoint.
- Opciones de despliegue: MLX (libreria declarada), herramientas basadas en MLX como mlx_lm o mlx-vlm para el componente de vision; para otros runtimes haria falta reconvertir los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-bf16-mlx-oQ8h (este) | 9.478B logicos en el checkpoint cuantizado; total del base no verificado | No disponible | MLX (mixto: U32/BF16/8 bits) | Apache 2.0 | Hugging Face, 33 descargas |
| Qwen3.5 original (BF16) | 27B segun el nombre; recuento no verificado | No disponible | safetensors (BF16) | Apache 2.0 | Repositorio oficial de Qwen (no verificado en esta busqueda) |
| Cuantizaciones GGUF de Qwen3.5 | No disponible | No disponible | GGUF (Q4/Q8) | Apache 2.0 | Existentes en la comunidad (no verificado) |
| Cuantizaciones MLX de Qwen3.5 (8 bits estandar) | No disponible | No disponible | MLX | Apache 2.0 | Existentes en la comunidad (no verificado) |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; los datos de arriba solo pueden confirmarse para el propio checkpoint.

## Limitaciones y advertencias

- El autor advierte que el checkpoint fue recuantizado con oMLX v0.8.0 el 20 de noviembre de 2026 y recomienda descargar de nuevo si se tenia una copia anterior; no se aclara que cambio entre versiones.
- La cuantizacion mixta introduce una posible perdida de calidad frente al BF16 original, especialmente en los tensores que bajan a 8 bits y BF16; no hay evaluaciones publicadas que midan esa degradacion.
- El recuento de parametros no esta verificado y el nombre "27B" no coincide con los 9.478B pesos logicos reportados; no se debe inferir tamano de pesos ni requisitos de VRAM a partir del nombre.
- No se documentan sesgos conocidos, pero cualquier sesgo del modelo base Qwen3.5 se hereda integramente; la model card no los detalla.
- Riesgo de alucinacion: no evaluado ni documentado.
- Idiomas y contexto: no disponibles; no apto para tareas que dependan de capacidades multilingues o de ventana larga sin validacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; el modelo base Qwen3.5 tambien es Apache 2.0, pero se recomienda verificar la licencia del repositorio oficial y de los archivos de configuracion.
- En produccion: la baja popularidad (33 descargas, 0 likes) y la ausencia de benchmarks implican que el checkpoint no ha sido validado por la comunidad; conviene ejecutar evaluaciones propias antes de adoptarlo.
- Dependencia de plataforma: el formato MLX limita la ejecucion a Apple Silicon; no es desplegable directamente con vLLM, TGI, llama.cpp u Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pjain001/Arete-27B-bf16-mlx-oQ8h
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
