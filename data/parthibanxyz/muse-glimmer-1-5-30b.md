# PARTHIBANXYZ/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje multimodal de 29,6 mil millones de parametros desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Se trata de un transformer causal denso acompanado de un codificador de percepcion (ViT-G/14 de unos 1,8B de parametros) que acepta entradas de texto, imagen y video y genera texto. Su diseno esta orientado a flujos de trabajo agenticos y generacion de codigo, con enfasis en el despliegue local eficiente.

La version 1.5 mantiene la arquitectura de Muse Glimmer 1.0 pero mejora las capacidades agenticas y de codigo, reduce la longitud de las trazas de razonamiento y de las secuencias de llamadas a herramientas, y amplia la ventana de contexto hasta mas de 1 millon de tokens. Ademas incorpora cuantizacion con destilacion consciente de cuantizacion (QAD) y decodificacion especulativa mediante borradores DFlash-2, lo que acelera la inferencia en hardware de consumo.

Su relevancia actual radica en que combina un contexto de 1M+ tokens, soporte multimodal nativo, tool calling y pesos cuantizados en NVFP4 e INT4 con un motor de inferencia propio (muse-inference), lo que permite ejecutar un modelo de ~30B en GPUs Blackwell o en hardware con aceleracion INT8, incluyendo equipos Apple con Neural Accelerators.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el codificador de vision; metadatos del Hub: 29.776.626.688) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16, NVFP4, INT4 (INT4w/INT8a), W4A16, MXFP8 en el codificador |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 59,6 GB en BF16) |

Datos adicionales de arquitectura: dimension oculta de 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con compuerta (gated attention), 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia de 19.968, codificacion posicional RoPE (theta = 500.000) solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y maximo de 4.096 tokens visuales por imagen.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con un patron de atencion hibrido que alterna tres capas locales con ventana deslizante de 2048 y una capa global. La codificacion posicional RoPE se aplica unicamente en las capas locales, mientras que las capas globales gestionan el contexto largo. El codificador de percepcion es un ViT-G/14 de 50 capas y anchura 1536, con un tamano de parche de 14, que aporta unos 1,8B de parametros al total.

Los datos de entrenamiento son contenido multimodal procedente de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. La fecha de corte de conocimiento es el 28 de febrero de 2026. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

Como innovaciones tecnicas destacan la destilacion consciente de cuantizacion (QAD) para generar los esquemas NVFP4 e INT4 a partir del modelo BF16, la decodificacion especulativa con borradores DFlash-2 (unos 2,8B de parametros, 5 capas, QAT W4A16) y el motor muse-inference, construido sobre PyTorch, ExecuTorch y Helion, que fusiona kernels para mejorar la utilizacion de computo en inferencia local.

## Capacidades

- Generacion de texto y razonamiento en tareas complejas, con trazas de razonamiento mas concisas que en la version 1.0.
- Generacion y comprension de codigo, con soporte para tareas de programacion multi-paso.
- Capacidades agenticas: ejecucion de tareas multi-paso y secuencias de llamadas a herramientas mas cortas.
- Tool calling y function calling, con soporte en el motor muse-inference.
- Entrada multimodal: texto, imagen y video; salida unicamente de texto.
- Procesamiento de imagenes de hasta 4.096 tokens visuales cada una.
- Manejo de contexto largo de 1M+ tokens, reforzado con entrenamiento en contexto extendido.
- Gestion de multiples sesiones en el servidor local de muse-inference.
- Modo de decodificacion especulativa para acelerar la generacion en hardware compatible.

## Casos de uso

- Asistencia de programacion en repositorios grandes: con 1M+ tokens de contexto, el modelo puede cargar archivos completos de un proyecto y razonar sobre dependencias entre modulos sin truncar el codigo, lo que resulta adecuado para refactorizaciones y revisiones de codigo a gran escala.
- Agentes autonomos de desarrollo: el soporte de tool calling y de razonamiento multi-paso permite integrar el modelo en bucles agenticos que editan archivos, ejecutan comandos y validan resultados, con secuencias de llamadas a herramientas mas concisas que reducen el coste computacional.
- Analisis de documentos con imagenes y video: al aceptar entradas de imagen y video, el modelo sirve para extraer informacion de capturas de pantalla, diagramas tecnicos o grabaciones, por ejemplo en tareas de soporte o documentacion.
- Atencion al cliente automatizada: la ventana de contexto de 1M+ tokens permite mantener conversaciones multi-turno con historial extenso y documentacion de producto adjunta, manteniendo coherencia en sesiones largas.
- Despliegue local en estaciones de trabajo: las variantes NVFP4 e INT4 con destilacion QAD y el motor muse-inference hacen viable ejecutar el modelo en GPUs Blackwell o en hardware con aceleracion INT8, como equipos Apple con Neural Accelerators, sin depender de la nube.
- Generacion aumentada por recuperacion (RAG) sobre corpus extensos: el contexto de 1M+ tokens admite inyectar grandes volumentes de documentos recuperados en una sola peticion, reduciendo la necesidad de resumir o fragmentar el contexto.
- Automatizacion de tareas de vision por computador asistida por lenguaje: el codificador ViT-G/14 y la salida de texto permiten describir, clasificar o responder preguntas sobre imagenes dentro de pipelines de inspeccion o catalogacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos comparativos de degradacion por cuantizacion: NVFP4 presenta una perdida media de precision del 1,3% frente al modelo BF16, mientras que INT4 presenta una perdida del 2,0%.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB de pesos (el repo ocupa 59,6 GB), mas la cache KV y activaciones; requiere GPUs de 80 GB o configuraciones multi-GPU.
- VRAM estimada en NVFP4 o INT4: aproximadamente la mitad que en BF16 para los pesos del LLM, con consumo de memoria similar entre ambos esquemas segun la model card.
- GPUs recomendadas: NVIDIA Blackwell con Tensor Cores NVFP4 nativos para el esquema NVFP4; GPUs NVIDIA anteriores a Blackwell, AMD, Intel y CPUs con operaciones INT8 nativas para el esquema INT4.
- Hardware de consumo: Apple M5 o superior con Neural Accelerators para INT8; el modelo no cabe en GPUs de consumo de 24 GB en BF16.
- Opciones de despliegue: motor muse-inference (servidor HTTP local con soporte de tool calling y multi-sesion), formatos GGUF con tipos Q4_1 y Q8_0 en el codificador de percepcion, y soporte nativo en transformers pendiente de integrarse en motores upstream segun la guia de inicio.
- Latencia y throughput: no disponibles; la model card indica aceleracion mediante decodificacion especulativa con DFlash-2 y fusion de kernels, pero sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento con datos de productos y servicios de Meta puede introducir sesgos de dominio.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como modelo generativo de ~30B, es esperable que pueda producir contenido incorrecto en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: la lista de idiomas soportados no esta disponible, por lo que no se puede garantizar un rendimiento multilingue uniforme.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Caveats para produccion: el soporte nativo en motores upstream (vLLM, TGI, llama.cpp) aun no esta disponible segun la guia de inicio temporal; la cuantizacion introduce una perdida media de precision del 1,3% (NVFP4) o del 2,0% (INT4) frente a BF16; el esquema NVFP4 requiere hardware Blackwell para aprovechar la aceleracion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una publicacion muy reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/PARTHIBANXYZ/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Motor muse-inference: https://github.com/meta-models/muse-inference
- Paper del codificador de percepcion (arXiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper sobre cuantizacion de cache KV (arXiv:2609.19969): https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Blog de quantization-aware training de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
