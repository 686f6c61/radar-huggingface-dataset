# Syninresearch/Muse-Glimmer-1.5-30B

## Resumen

Muse-Glimmer-1.5-30B es la versión 1.5 del modelo multimodal de 30.000 millones de parámetros desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Se trata de un transformer causal denso con un codificador de percepción dedicado (ViT-G/14 de aproximadamente 1.800 millones de parámetros) que acepta texto, imagen y vídeo como entrada y genera texto como salida. Esta ficha corresponde a la réplica publicada por Syninresearch, que reproduce los pesos en BF16 eliminando el archivo USAGE_POLICY.md del repositorio original.

El modelo está orientado a flujos de trabajo agénticos, generación de código y despliegue local eficiente: mantiene el tamaño de la versión 1.0 pero mejora el razonamiento multi-paso, reduce la longitud de las trazas de razonamiento y de las secuencias de llamadas a herramientas, y amplía la ventana de contexto hasta más de 1 millón de tokens. Incluye cuantizaciones NVFP4 e INT4 (INT4w/INT8a) obtenidas mediante destilación con conciencia de cuantización (QAD), junto con borradores DFlash-2 para decodificación especulativa.

La relevancia inmediata reside en que combina contexto de 1M+ tokens, capacidades multimodales nativas y un peso total de 29.600 millones de parámetros en un único modelo denso con licencia permisiva, lo que facilita su despliegue en hardware de consumo y en entornos on-premise sin dependencias de API externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | 29,6B (29.776.626.688 segun metadatos del Hub, incluido el codificador visual) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (pesos completos), NVFP4, INT4w/INT8a (asimétrica, grupo 256), formatos GGUF Q4_1 y Q8_0 para el codificador de percepcion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), variantes cuantizadas NVFP4 e INT4; GGUF en el ecosistema de despliegue |

Detalles adicionales de arquitectura: dimension oculta de 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido con ventana deslizante de 2048, atencion con compuerta (gated attention), 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia de 19.968, codificacion posicional RoPE con theta = 500.000 aplicada solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y hasta 4.096 tokens visuales por imagen. Fecha de corte de conocimiento: 2026-02-28.

## Arquitectura y entrenamiento

La arquitectura combina un transformer causal denso con atencion mixta local/global: tres capas locales con ventana deslizante de 2048 tokens seguidos de una capa global, lo que reduce el coste cuadratico en secuencias largas y permite sostener el contexto de 1M+ tokens. La atencion usa GQA con relacion 16:1 y atencion con compuerta; las representaciones posicionales se codifican con RoPE (theta 500.000) únicamente en las capas locales. El codificador de percepcion es un ViT-G/14 de 50 capas, anchura 1536 y parches de 14x14, con aproximadamente 1.800 millones de parametros, que procesa imagenes y fotogramas de video.

Los pesos se publican en BF16 y de ellos se derivan dos esquemas cuantizados mediante destilacion con conciencia de cuantizacion (QAD): NVFP4 para GPU NVIDIA Blackwell con Tensor Cores nativos y INT4w/INT8a asimetrico (grupo 256, escalas y puntos cero FP16) para hardware con operaciones INT8 nativas (aceleradores neurales Apple M5+, GPU NVIDIA pre-Blackwell, AMD/Intel y CPU). Las activaciones se cuantizan de forma dinamica por token a INT8 simetrico en todas las capas lineales, y la cache KV mantiene BF16 en las capas locales (SWA-2048) mientras cuantiza las capas globales (13 globales frente a 39 locales). Cada esquema se acompana de un borrador DFlash-2 de aproximadamente 2.800 millones de parametros y 5 capas, entrenado con QAT W4A16, para decodificacion especulativa.

Los datos de entrenamiento son contenido multimodal procedente de datos publicamente disponibles, datos aportados por terceros e informacion de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El autor tambien distribuye el motor *muse-inference*, construido sobre PyTorch, ExecuTorch y Helion, que expone un servidor HTTP local con soporte de tool calling y multiples sesiones.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con trazas de razonamiento mas concisas que en la version 1.0.
- Generacion y edicion de codigo, con enfasis declarado en tareas de programacion complejas.
- Comprension de imagenes y video como entrada nativa (hasta 4.096 tokens visuales por imagen); la salida es siempre texto.
- Soporte de tool calling / function calling y de agentes, con secuencias de llamadas a herramientas optimizadas para reducir sobrecarga de computo.
- Capacidades agenticas de largo alcance gracias a la ventana de contexto de 1M+ tokens.
- Despliegue local mediante cuantizacion NVFP4 e INT4 y decodificacion especulativa con borradores DFlash-2.
- Compatibilidad con la libreria transformers y con endpoints compatibles segun las etiquetas del Hub.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de programacion autonomo sobre repositorios grandes: con 1M+ tokens de contexto puede cargar el arbol de archivos, los diffs y el historial de conversaciones en una unica ventana, mientras el soporte de tool calling le permite ejecutar busquedas, editar archivos y lanzar comandos de forma iterativa.
- Generacion de codigo integrada en CI/CD: el modelo puede revisar pull requests, proponer parches y ejecutar comprobaciones mediante herramientas invocadas como funciones, con la vantaja de desplegarse on-premise sin envio de codigo propietario a servicios externos.
- Atencion al cliente multimodal automatizada: gestiona conversaciones multi-turno con imagenes adjuntas (capturas, fotos de productos, documentos escaneados) y mantiene contexto largo de la sesion cliente.
- Analisis de documentos extensos: informes, contratos o expedientes de cientos de miles de tokens junto con paginas escaneadas, resumiendo y respondiendo preguntas cruzadas sobre el contenido textual y visual.
- Automatizacion de rastreo y diagnostico de incidencias: el modelo puede procesar registros de ejecucion, capturas de pantalla de errores y trazas de varios servicios en una sola ventana, con tool calling para consultar estado de sistemas.
- Revision de calidad de video y contenido visual: al aceptar video como entrada, resulta adecuado para etiquetado, deteccion de elementos concretos en fotogramas y generacion de descripciones estructuradas en pipelines de catalogo o moderacion.
- Asistente local de escritorio o portatil con privacidad: gracias a las cuantizaciones NVFP4 e INT4 y al motor muse-inference, se puede servir un endpoint HTTP local al que apuntar aplicaciones existentes sin salida de datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos de calidad facilitados por el autor son las perdidas medias de precision asociadas a cada esquema de cuantizacion respecto al modelo BF16: aproximadamente 1,3% para NVFP4 y 2,0% para INT4.

## Requisitos de hardware

- Pesos completos en BF16: el repositorio ocupa 59,6 GB, por lo que se necesitan aproximadamente 60 GB de VRAM o memoria unificada solo para los pesos, mas la cache KV del contexto usado.
- Despliegue en BF16: adecuado para NVIDIA H100 (80 GB), A100 (80 GB) o configuraciones de dos A100/H100 de 40 GB y memorias unificadas grandes.
- Cuantizacion NVFP4: disenada para GPU NVIDIA Blackwell con Tensor Cores NVFP4 nativos; reduce el peso del modelo de forma sustancial respecto a BF16.
- Cuantizacion INT4w/INT8a: pensada para hardware con operaciones INT8 nativas, incluidos aceleradores neurales de Apple M5+, GPU NVIDIA pre-Blackwell, AMD/Intel y CPU, además de formatos GGUF Q4_1 y Q8_0 en el codificador de percepcion.
- Encaje en GPU de consumo: el autor afirma explicitamente que la combinacion QAD y decodificacion especulativa acelera la inferencia en hardware de consumo compatible, aunque no se concretan que GPU consumer aceptan el modelo completo.
- Borrador DFlash-2: aproximadamente 2.800 millones de parametros y 5 capas en W4A16, por lo que suma unas decenas de GB adicionales en comparacion con la inferencia sin decodificacion especulativa.
- Opciones de despliegue: libreria transformers, motor propietario muse-inference (PyTorch, ExecuTorch, Helion) con servidor HTTP local, y formatos GGUF parciales en el codificador de percepcion compatibles con llama.cpp. No hay datos sobre soporte en vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (Syninresearch) | 29,6B densos | 1M+ | Texto, imagen, video | Apache 2.0 | Hugging Face, 46 descargas, 0 likes |
| Muse-Glimmer-1.5-30B (Meta) | 29,6B densos | 1M+ | Texto, imagen, video | Apache 2.0 con USAGE_POLICY.md adicional | Repositorio oficial de Meta en Hugging Face |
| Muse-Glimmer-1.0-30B | 30B densos | No disponible | Texto, imagen, video | No disponible | Referenciado por el autor como arquitectura base |
| Alternativas de otros fabricantes de tamano equivalente | No disponible | No disponible | No disponible | No disponible | No disponible |

La diferencia entre esta ficha y el repositorio oficial de Meta es la eliminacion de USAGE_POLICY.md; conviene verificar las condiciones de licencia del original antes de uso comercial. No se dispone de datos comparativos de rendimiento frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la informacion disponible, si bien el modelo se entrenó con datos de productos y servicios de Meta, lo que puede introducir sesgos en el dominio de lenguajes y contextos concretos.
- Riesgo de alucinacion: al operar con ventanas de 1M+ tokens y en modos agenticos, el riesgo de generar afirmaciones o llamadas a herramientas incorrectas aumenta; se recomienda validacion en tareas de codigo y automatizacion.
- Restricciones de licencia: el repositorio indica Apache 2.0 y se describe como modificado a partir del lanzamiento original de Meta eliminando USAGE_POLICY.md. El uso comercial del modelo original puede estar sujeto a condiciones adicionales; conviene consultar el repositorio oficial antes de productivizar.
- Trazabilidad del artefacto: es una replica publicada por un tercero (Syninresearch) con 46 descargas y 0 likes, no el repositorio oficial de Meta; no hay informacion sobre verificacion de integridad de los pesos.
- Idiomas soportados: no disponibles, de modo que el rendimiento en castellano u otros idiomas no puede garantizarse sin evaluacion propia.
- Contexto amplio y cuantizacion: la cache KV usa BF16 en las capas locales y cuantizada en las globales; la memoria necesaria para contextos de 1M+ tokens sigue siendo muy elevada aunque el peso del modelo este cuantizado.
- Perdida de calidad por cuantizacion: se declara una perdida media de precision del 1,3% (NVFP4) y del 2,0% (INT4) respecto a BF16, lo que debe considerarse en tareas sensibles.
- Motor propietario: las ventajas de rendimiento declaradas dependen parcialmente del motor muse-inference; el soporte nativo en motores upstream (vLLM, TGI) no estaba disponible en el momento de publicar la model card.
- Salida solo texto: aunque la entrada es multimodal, no se generan imagenes ni video.
- Rendimiento y benchmarks no publicados: no hay datos que permitan comparar con modelos de su misma categoria.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/Syninresearch/Muse-Glimmer-1.5-30B
- Repositorio oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio rapido: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Paper del codificador de percepcion (arXiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper sobre cuantizacion de KV cache (arXiv:2609.19969): https://arxiv.org/abs/2609.19969
- Blog sobre cuantizacion con conciencia de cuantizacion (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
