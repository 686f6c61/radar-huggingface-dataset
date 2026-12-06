# VelociQ8/multilingual-e5-large-instruct-Q8A64-GGUF

## Resumen

VelociQ8/multilingual-e5-large-instruct-Q8A64-GGUF es una cuantizacion en formato Q8A64 del modelo de embeddings intfloat/multilingual-e5-large-instruct, desarrollado originalmente por intfloat (Liang Wang et al.). El modelo convierte texto en vectores densos de 1024 dimensiones para tareas de recuperacion de informacion y similitud semantica, y cubre aproximadamente 100 idiomas. Esta version concreta la publica VelociQ8, un proyecto que mantiene un runtime propio derivado de llama.cpp para ejecutar modelos GGUF en CPU sobre Arm y x86.

La relevancia de esta ficha no esta en el modelo base, sino en el formato. Q8A64 es un formato propietario de pesos de 8 bits que solo carga el runtime VelociQ8 1.1 o superior. Herramientas GGUF estandar como llama.cpp, Ollama convencional o vLLM no pueden leer estos ficheros, lo que condiciona por completo el despliegue. A cambio, el proyecto ofrece binarios precompilados para Linux y Windows en Arm64 y x86-64, ademas de una imagen Docker y archivos portables de Ollama.

El modelo base es un transformer de 24 capas y unos 560 millones de parametros segun la model card (el dato de safetensors del repositorio asciende a 833.662.688 parametros, probablemente contando la matriz de embeddings de vocabulario). La ventana de contexto es de 512 tokens y el uso previsto es la generacion de embeddings para RAG, busqueda semantica y recuperacion multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings de frases) |
| Parametros totales | 833.662.688 (safetensors); la model card indica ~560M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens; los textos mas largos se truncan |
| Tipos de cuantizacion | Q8A64 (8 bits, formato propietario de VelociQ8) |
| Idiomas soportados | Multilingue (aproximadamente 100 idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF con cuantizacion Q8A64 (solo cargable con VelociQ8 1.1+) |
| Dimension del vector de salida | 1024 |
| Capas | 24 |
| Tamano del repositorio | 2,5 GB |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder de 24 capas que produce embeddings de 1024 dimensiones. La variante "instruct" del e5 esta disenada para recibir una instruccion de tarea de una frase en la consulta, mientras que los documentos se codifican sin instruccion. Esta asimetria es caracteristica de la familia e5 y afecta directamente a la forma de construir los pares consulta-documento en un sistema de recuperacion.

La model card de esta version cuantizada no aporta informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO. Tampoco documenta innovaciones tecnicas propias del proceso de cuantizacion mas alla de la definicion del formato Q8A64. Los unicos datos tecnicos disponibles sobre el entrenamiento remiten al modelo original intfloat/multilingual-e5-large-instruct, cuyos detalles no se incluyen en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de texto de 1024 dimensiones para similitud semantica y recuperacion.
- Soporte multilingue: la model card indica aproximadamente 100 idiomas.
- Codificacion asimetrica consulta-documento mediante instruccion de tarea de una frase en la consulta.
- Busqueda semantica y recuperacion densa (dense retrieval).
- Aplicaciones de RAG (retrieval-augmented generation) como componente de indexacion y consulta.
- Tareas de sentence-similarity y feature-extraction.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- RAG sobre documentacion corporativa multilingue: se indexan los fragmentos (chunks) de hasta 512 tokens con el modelo y se codifican las consultas con una instruccion de tarea; el vector resultante alimenta un indice vectorial para recuperar pasajes relevantes en cualquiera de los idiomas soportados.
- Busqueda semantica en catalogos de productos: se generan embeddings de descripciones y titulos, y las consultas de usuario se comparan por similitud coseno para devolver resultados aunque no compartan palabras clave.
- Deduplicacion y agrupacion de documentos: se calculan embeddings de articulos o tickets y se agrupan por cercania en el espacio vectorial para detectar duplicados o temas recurrentes.
- Clasificacion de textos por similitud con prototipos: se codifican frases de referencia por categoria y se asigna cada texto nuevo a la categoria del prototipo mas cercano, sin entrenamiento adicional.
- Moderacion o filtrado semantico: se comparan mensajes entrantes con una lista de patrones problematicos codificados previamente para marcar candidatos a revision.
- Despliegue en servidores Arm sin GPU: al ejecutarse en CPU con el runtime VelociQ8, encaja en entornos como AWS Graviton o Ampere Altra donde no hay acelerador disponible y se necesita un servicio de embeddings de baja latencia.
- Sistemas de recomendacion basados en contenido: se codifican descripciones de items y perfiles de usuario (resumidos a 512 tokens) para calcular afinidad semantica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo no tiene mediciones propias y que solo se ha verificado que carga y se ejecuta.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el runtime esta pensado para CPU. El repositorio ocupa 2,5 GB, lo que da una idea del espacio en disco necesario.
- GPU recomendadas: el proyecto ofrece archivos portables de Ollama con CUDA para GPUs NVIDIA Turing o posteriores (GeForce RTX 20 y superiores) con driver actualizado. Tambien hay soporte de GPU via Vulkan en los archivos x86-64 de Ollama.
- CPU: binarios para Arm64 con dotprod (Ampere Altra, AWS Graviton2 y posteriores, Neoverse N1 y posteriores), Arm64 generico con seleccion de kernels en el arranque, y x86-64 con AVX2 y FMA (Intel Haswell, AMD Zen y posteriores).
- Cabe en hardware de consumo: si, al ejecutarse en CPU; no requiere GPU dedicada.
- Opciones de despliegue: runtime VelociQ8 (llama-server, llama-cli, llama-embedding, llama-bench, llama-quantize), Ollama portable incluido en los archivos del proyecto, imagen Docker ghcr.io/dhaern/velociq8. No es compatible con llama.cpp estandar, vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito de sistema: glibc 2.28 o superior en los archivos Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Formato y runtime |
|---|---|---|---|---|---|
| VelociQ8/multilingual-e5-large-instruct-Q8A64-GGUF | ~560M (833M en safetensors) | 512 | 1024 | MIT | Q8A64, solo runtime VelociQ8 |
| intfloat/multilingual-e5-large-instruct | ~560M | 512 | 1024 | MIT | Safetensors/PyTorch, transformers |
| Otros modelos de embeddings multilingues de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con alternativas de la misma categoria no puede completarse con los datos disponibles. La diferencia principal frente al modelo base es el formato de pesos y el runtime necesario, no las capacidades.

## Limitaciones y advertencias

- El formato Q8A64 es propietario: solo carga en VelociQ8 1.1 o superior. Los fragmentos de codigo que Hugging Face muestra bajo "Use this model" (llama.cpp, Ollama estandar y similares) no funcionan con estos ficheros.
- El runtime VelociQ8 es software propietario de uso gratuito construido sobre llama.cpp, lo que introduce una dependencia de un proveedor unico para el despliegue.
- Ventana de contexto de 512 tokens: los documentos mas largos se truncan, lo que puede perder informacion relevante en fragmentos extensos.
- No es un modelo generativo: no produce texto, no razona ni ejecuta herramientas. Su unico cometido es generar embeddings.
- No se han publicado mediciones de calidad de los embeddings tras la cuantizacion Q8A64; se desconoce la perdida de rendimiento respecto al modelo original.
- La model card no documenta sesgos conocidos ni riesgos de alucinacion, aunque al ser un modelo de embeddings el riesgo se traslada a la recuperacion de pasajes irrelevantes.
- La licencia MIT del modelo base se mantiene, pero el uso del runtime esta sujeto a los terminos del software propietario de VelociQ8.
- El numero de parametros difiere entre la model card (~560M) y los metadatos de safetensors (833M); conviene verificar el conteo real antes de dimensionar recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VelociQ8/multilingual-e5-large-instruct-Q8A64-GGUF
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- Runtime VelociQ8: https://github.com/dhaern/VelociQ8
- Releases del runtime: https://github.com/dhaern/VelociQ8/releases
- Documentacion de uso: https://github.com/dhaern/VelociQ8/blob/main/docs/usage.md
- Imagen Docker: https://github.com/dhaern/VelociQ8/pkgs/container/velociq8
- Todos los modelos VelociQ8: https://huggingface.co/VelociQ8
- Paper de referencia (arxiv:2402.05672): https://arxiv.org/abs/2402.05672
- Paper de referencia (arxiv:2401.00368): https://arxiv.org/abs/2401.00368
