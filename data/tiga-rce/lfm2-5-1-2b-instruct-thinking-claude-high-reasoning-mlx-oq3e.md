# TiGa-RCE/LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ3e

## Resumen

LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ3e es una cuantizacion mixta en formato MLX del modelo LFM2.5-1.2B-Instruct-Thinking, un modelo de lenguaje de 1.170 millones de parametros orientado a instrucciones y razonamiento. Lo publica el usuario TiGa-RCE en Hugging Face, no el desarrollador original del modelo base, y esta pensado para ejecucion en hardware Apple Silicon mediante la libreria MLX. El nombre del repositorio sugiere un ajuste orientado a razonamiento de alta calidad ("Claude-High-Reasoning"), aunque la model card no documenta el proceso de entrenamiento ni el origen de ese ajuste.

El interes practico del artefacto esta en su compresion: aplica cuantizacion de precision mixta con oQ (oMLX v0.8.6rc1), con un promedio efectivo de 3.801 bits por peso sobre el checkpoint completo. El 77,77% de los pesos se almacena en 3 bits afines con grupo de 64, mientras que una minoria de tensores sensibles se mantiene en 4, 5, 6 y 8 bits. El resultado ocupa 0,556 GB en disco (0,518 GiB), lo que permite cargar un modelo de 1.2B en memoria unificada de equipos Apple con relativa holgura.

Es relevante ahora porque demuestra el estado del arte en cuantizacion mixta para el ecosistema MLX: asignar mas bits a las capas que lo necesitan y menos al resto permite reducir el peso a un tercio del tamaño BF16 con una perdida de calidad que el autor no cuantifica. No obstante, la ausencia de benchmarks, licencia e idiomas en la model card limita seriamente su uso en produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2, segun tags; detalles no disponibles) |
| Parametros totales | 1.170.340.608 (1.170B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX oQ mixta: affine 3/4/5/6/8 bits con grupo 64 y BF16 residual; promedio 3.801 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), cuantizacion oQ |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM2 (segun los tags del repositorio), que corresponde a los modelos de lenguaje de Liquid AI. La model card no aporta detalles sobre el numero de capas, dimensiones ocultas, tipo de atencion ni composicion del dataset de entrenamiento. Tampoco documenta si hubo RLHF, DPO o una fase de razonamiento supervisado, pese a que el nombre del repositorio alude a "Thinking" y "High-Reasoning", lo que sugiere un ajuste orientado a cadenas de razonamiento largas, presumiblemente con etiquetas think, aunque no se confirma.

La innovacion tecnica documentada es la cuantizacion mixta con oQ: el checkpoint asigna 3 bits afines (grupo 64) al 77,77% de los pesos, 4 bits al 16,31%, 5 bits al 4,30%, 6 bits al 1,52% y 8 bits al 0,09%, con un 0,011% en BF16. Esta distribucion busca preservar la precision en las capas mas sensibles (probablemente embeddings, cabezas de atencion o proyecciones criticas) mientras comprime agresivamente el resto. El autor indica que el modelo fue re-cuantizado con oMLX v0.8.6rc1 el 2026-12-09, por lo que versiones anteriores del repositorio pueden diferir.

## Capacidades

- Generacion de texto e instrucciones en un modelo de 1.2B parametros, adecuado para tareas ligeras y despliegue en dispositivo.
- Razonamiento multi-paso presumiblemente habilitado por el ajuste "Thinking" (no verificado en la model card).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni multi-step reasoning estructurado.
- Capacidades multilingues no disponibles.
- No se documenta vision, audio ni otras modalidades.
- No se documenta modo thinking explicito ni etiquetas think en la model card.

## Casos de uso

- Prototipado local en Apple Silicon: cargar el modelo en MLX con 0,556 GB de pesos permite iterar rapidamente en un Mac con memoria unificada, sin GPU dedicada, para probar prompts y flujos de razonamiento.
- Asistentes de texto en dispositivo: al ocupar menos de 1 GB, el modelo puede integrarse en aplicaciones macOS o iOS que requieran generacion de texto sin enviar datos a la nube, siempre que se valide la calidad tras la cuantizacion.
- Generacion de borradores y resumenes: para tareas de redaccion corta o condensacion de documentos, un modelo de 1.2B cuantizado a 3.8 bits puede servir como primera pasada en pipelines de bajo coste.
- Evaluacion de cuantizacion: el artefacto es util como caso de estudio para medir la degradacion de un modelo de razonamiento al comprimirlo a 3 bits, comparando contra el checkpoint BF16 original.
- Educacion e investigacion: sirve para experimentar con tecnicas de cuantizacion mixta y decodificacion en MLX sin requerir hardware de datacenter.
- Filtrado y clasificacion de texto: con prompts bien definidos, un modelo pequeno cuantizado puede etiquetar o clasificar contenido en lotes pequenos en local, reduciendo costes frente a APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 0,6 GB solo para pesos; con overhead de MLX y cache KV, entre 1 y 2 GB segun longitud de contexto.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada de al menos 8 GB.
- Cabe en GPU consumer: si, en cualquier Mac con chip Apple Silicon; no esta pensado para CUDA, ya que el formato es MLX.
- Opciones de despliegue: MLX (libreria mlx), oMLX para gestion de cuantizaciones; no compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion de formato.
- Latencia y throughput: no disponibles; dependen del chip y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-Thinking-mlx-oQ3e (este) | 1.170B | no disponible | oQ mixta 3.801 bits/peso | no disponible | Hugging Face, formato MLX |
| LFM2.5-1.2B-Instruct-Thinking (base) | 1.170B | no disponible | BF16 | no disponible | Hugging Face |
| Otros modelos 1B-2B cuantizados para MLX | ~1-2B | variable | 4 bits tipico | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide determinar si el uso comercial esta permitido; tratarlo como no apto para produccion hasta aclararlo con el autor.
- No hay benchmarks ni evaluacion de la degradacion introducida por la cuantizacion a 3.801 bits/peso; la calidad real es desconocida.
- El ajuste "Claude-High-Reasoning" no esta documentado: se desconoce el dataset, el metodo y si introduce sesgos especificos.
- Riesgo de alucinacion propio de un modelo de 1.2B, probablemente acentuado por la compresion agresiva.
- Idiomas soportados no declarados; no se puede asumir buen rendimiento en castellano.
- Formato exclusivo MLX: no es portable a CUDA ni a otros runtimes sin conversion.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria.
- El autor indica que el checkpoint se re-cuantizo el 2026-12-09; versiones anteriores pueden tener pesos distintos.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ3e
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
