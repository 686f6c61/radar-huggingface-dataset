# nokkela-ai/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la distribucion en formato GGUF del modelo multimodal Muse Glimmer 1.5, desarrollado por Meta Superintelligence Labs (el repositorio analizado es una copia independiente publicada por nokkela-ai). Se trata de un transformer causal denso de aproximadamente 29.600 millones de parametros que incorpora un encoder de percepcion visual ViT-G/14 de unos 1.800 millones de parametros, pensado para flujos de trabajo agenticos, generacion de codigo e inferencia local eficiente.

El modelo acepta entradas de texto, imagen y video, y genera texto. Su ventana de contexto supera el millon de tokens, y se distribuye con esquemas de cuantizacion entrenados mediante destilacion consciente de cuantizacion (QAD) junto con un drafter DFlash-2 para decodificacion especulativa. La version GGUF esta orientada a llama.cpp e incluye los pesos INT4 en Q4_K, el proyector de vision (mmproj) y el drafter INT4.

Su relevancia actual radica en que combina capacidades agenticas y de codigo con despliegue en hardware de consumo, manteniendo el tamano del modelo respecto a la version 1.0 y mejorando el manejo de contexto largo y la eficiencia del razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el encoder de vision); 27.854.794.240 segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | GGUF Q4_K (INT4); esquemas NVFP4 e INT4 (INT4w/INT8a) en el modelo base; encoder de vision en Q4_1/Q8_0 en GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea un transformer causal denso de 52 capas con dimension oculta de 6656 y FFN de tipo SwiGLU con dimension intermedia de 19.968. El patron de atencion alterna tres capas locales y una global ([Local, Local, Local, Global]), con ventana deslizante de 2048 tokens, atencion con compuertas y GQA con 32 cabezas de consulta y 2 de clave/valor (ratio 16:1), dimension de cabeza 128. La codificacion posicional es RoPE con theta 500.000, aplicada solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE mas 2.048 especiales). El encoder de percepcion es un ViT-G/14 de 50 capas y anchura 1536, con patch de 14 y hasta 4.096 tokens visuales por imagen.

El entrenamiento utiliza contenido multimodal de datos publicos, datos de terceros e informacion de productos y servicios de Meta, con fecha de corte de conocimiento el 28 de febrero de 2026. El modelo se distribuye con dos esquemas cuantizados obtenidos mediante destilacion consciente de cuantizacion (QAD) desde el modelo BF16: NVFP4 (para GPU NVIDIA Blackwell) e INT4 asimetrico con grupo 256 (para hardware con operaciones INT8 nativas). Ademas incorpora un drafter DFlash-2 de unos 2,8B parametros y 5 capas entrenado con QAT W4A16 para decodificacion especulativa, y un encoder de percepcion con PTQ de precision mixta. Segun la model card, NVFP4 presenta una perdida media de precision del 1,3% frente al 2,0% de INT4.

## Capacidades

- Generacion de texto y razonamiento en tareas complejas y de multiples pasos.
- Generacion y edicion de codigo, con enfasis en tareas agenticas de programacion.
- Entrada multimodal nativa: texto, imagen y video (salida solo texto).
- Soporte de tool calling y secuencias de llamadas a herramientas mas concisas.
- Flujos agenticos de multiples pasos con trazas de razonamiento mas cortas.
- Manejo de contexto largo superior a 1M de tokens para tareas prolongadas.
- Decodificacion especulativa mediante el drafter DFlash-2 para acelerar la inferencia local.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion agentico: el modelo puede resolver tareas de codigo de multiples pasos con tool calling y trazas de razonamiento reducidas, lo que disminuye el coste computacional en pipelines de desarrollo integrados.
- Analisis de repositorios extensos: con mas de 1M de tokens de contexto, puede cargar grandes bases de codigo y mantener coherencia entre archivos durante sesiones largas de refactorizacion.
- Revision de documentacion tecnica con imagenes: al aceptar imagenes y video, permite extraer informacion de diagramas de arquitectura, capturas de pantalla o grabaciones de pantalla junto con el texto asociado.
- Atencion al cliente multimodal: puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas de error, fotos de producto) gracias a su encoder de percepcion y ventana de contexto amplia.
- Automatizacion de agentes en local: la version GGUF con cuantizacion INT4 y decodificacion especulativa permite desplegar agentes en estaciones de trabajo sin GPU de datacenter.
- Procesamiento de video para extraccion de informacion: la entrada de video y hasta 4.096 tokens visuales por imagen facilitan tareas de resumen o busqueda sobre contenido audiovisual.
- Generacion de codigo en produccion: el soporte de tool calling y el formato GGUF permiten integrarlo en entornos de CI/CD o herramientas de desarrollo locales con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 19,2 GB, por lo que la cuantizacion Q4_K con el proyector de vision requiere aproximadamente 20-24 GB de memoria, dependiendo del contexto y del drafter.
- GPU recomendadas: NVIDIA Blackwell para el esquema NVFP4 nativo; GPU pre-Blackwell, AMD/Intel y Apple M5+ con aceleradores Neural para el esquema INT4/INT8.
- Compatibilidad con GPU de consumo: la cuantizacion Q4_K esta disenada para caber en GPU de consumo de gama alta; el modelo base BF16 (unos 60 GB) no cabe en GPU de consumo.
- Opciones de despliegue: llama.cpp (formato GGUF con mmproj y drafter DFlash-2); el modelo base soporta otros runtimes con NVFP4 o INT8. Segun la model card, el soporte nativo en motores upstream es temporalmente limitado y existe una guia de inicio.
- Latencia y throughput: no disponibles; la model card indica aceleracion mediante decodificacion especulativa y QAD, sin cifras concretas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento para establecer una comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse con datos de productos y servicios de Meta, pueden existir sesgos derivados de esa composicion.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como modelo generativo de 30B, es susceptible de alucinar en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: la ventana de 1M+ tokens es amplia, pero el rendimiento en contextos extremos no esta cuantificado; los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del repositorio fork.
- Caveats para produccion: el soporte nativo en motores upstream es temporalmente limitado (se requiere una guia de inicio especifica); la cuantizacion INT4 introduce una perdida media de precision del 2,0% frente al 1,3% de NVFP4; el drafter DFlash-2 anade unos 2,8B parametros al despliegue; el repositorio analizado es una copia independiente con 0 descargas y 0 likes, por lo que su mantenimiento no esta garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokkela-ai/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre cuantizacion NVFP4: https://arxiv.org/abs/2609.19969
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Blog sobre QAD: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
