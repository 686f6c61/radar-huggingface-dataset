# OSMIA/OSM-IA-Muse-Glimmer-1.5-30B

## Resumen

OSM-IA-Muse-Glimmer-1.5-30B es un re-upload del modelo Muse Glimmer 1.5-30B, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026. Se trata de un modelo de lenguaje causal denso de aproximadamente 29,6 mil millones de parametros con un codificador de percepcion dedicado (ViT-G/14 de unos 1,8B), disenado para flujos de trabajo agenticos y generacion de codigo, con enfasis en el despliegue local eficiente.

Arquitectura transformer causal densa con patron de atencion hibrido [Local, Local, Local, Global] repetido, ventana deslizante de 2048 tokens, atencion con compuerta (gated attention), GQA con ratio 16:1 (32 cabezas Q, 2 KV) y FFN SwiGLU. El modelo destaca por su contexto de 1M+ tokens, soporte multimodal nativo de imagen y video como entrada, y la publicacion de dos esquemas de cuantizacion (NVFP4 e INT4) obtenidos mediante destilacion consciente de cuantizacion (QAD), acompanados de drafters DFlash-2 para decodificacion especulativa.

Su relevancia actual radica en que combina capacidades agenticas y de codigo de nivel 30B con tecnicas de aceleracion en hardware de consumo (GPUs Blackwell para NVFP4, aceleradores Neural de Apple M5+ para INT8), y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con perception encoder (ViT-G/14) |
| Parametros totales | ~29,6B (29.776.626.688 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (pesos completos), NVFP4, INT4 (INT4w/INT8a) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 59,6 GB) |

Detalles adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido |
| Ventana deslizante | 2048 |
| Cabezas Q / KV | 32 / 2 (GQA 16:1) |
| Dimension de cabeza | 128 |
| Tipo de FFN | SwiGLU |
| Dimension intermedia FFN | 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Encoder de percepcion | ViT-G/14 de ~1,8B, 50 capas, ancho 1536, patch 14 |
| Vocabulario | 202.048 (200.000 BPE + 2.048 tokens especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen + video; salida: texto |
| Knowledge cutoff | 2026-02-28 |

## Arquitectura y entrenamiento

El modelo emplea un transformer causal denso de 52 capas con dimension oculta 6656 y FFN SwiGLU de dimension intermedia 19.968. La atencion alterna tres capas locales con ventana deslizante de 2048 tokens por cada capa global, lo que reduce el coste computacional en secuencias largas manteniendo capacidad de atencion global periodica. Las capas locales usan RoPE con theta 500.000. La atencion incorpora compuertas (gated attention) y usa GQA con ratio 16:1, lo que reduce drastivamente el tamano de la KV cache: 13 capas globales y 39 locales SWA-2048. El encoder de percepcion es un ViT-G/14 de ~1,8B parametros, 50 capas, ancho 1536 y patch 14, con hasta 4.096 tokens visuales por imagen.

Los datos de entrenamiento proceden de contenido multimodal de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. No se especifica el numero de tokens de entrenamiento ni si se aplico RLHF o DPO. Las innovaciones tecnicas destacables son: (1) destilacion consciente de cuantizacion (QAD) para producir esquemas NVFP4 e INT4 con degradacion de precision limitada (1,3% de perdida media de precision para NVFP4 y 2,0% para INT4); (2) drafters DFlash-2 de ~2,8B, 5 capas y QAT W4A16 para decodificacion especulativa; (3) encoders de percepcion con PTQ de precision mixta; y (4) el motor muse-inference basado en PyTorch, ExecuTorch y Helion, que expone un servidor HTTP local.

## Capacidades

- Generacion de texto y razonamiento con trazas de razonamiento mas concisas que la version 1.0.
- Generacion de codigo y tareas de programacion complejas.
- Flujos agenticos multi-paso con uso de herramientas (tool calling) y secuencias de llamadas mas breves.
- Comprension multimodal nativa: entrada de imagen y video, salida de texto.
- Manejo de contexto largo de 1M+ tokens, reforzado con entrenamiento en contexto extendido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa acelerada mediante drafters DFlash-2.
- Modo de razonamiento eficiente: la model card menciona trazas de razonamiento mas cortas, pero no detalla etiquetas think ni un modo thinking explicito.
- Inferencia local optimizada con esquemas de cuantizacion NVFP4 e INT4 y el motor muse-inference.

## Casos de uso

- Asistentes de programacion en IDE: el modelo puede generar y refactorizar codigo en repositorios grandes gracias a su contexto de 1M+ tokens, manteniendo coherencia entre archivos y permitiendo iteraciones multi-turno sobre el mismo proyecto.
- Agentes autonomos de desarrollo: con soporte de tool calling y razonamiento multi-paso, puede orquestar tareas como ejecutar tests, leer errores y aplicar parches en pipelines de CI/CD.
- Analisis de documentacion tecnica con imagenes: al aceptar imagen y video como entrada, puede interpretar diagramas de arquitectura, capturas de pantalla de errores o esquemas y responder preguntas sobre ellos.
- Revision de codigo asistida: su ventana de contexto permite cargar diffs extensos y multiples archivos, y su capacidad agentica facilita generar comentarios estructurados y sugerencias de correccion.
- Automatizacion de atencion al cliente tecnica: conversaciones multi-turno con contexto largo para mantener historial de incidencias y consultar bases de conocimiento extensas.
- Procesamiento de video para extraccion de informacion: analisis de grabaciones de pantalla o demos tecnicas para generar resumenes, transcripciones estructuradas o documentacion.
- Despliegue local en estaciones de trabajo: gracias a las variantes NVFP4 e INT4 y al motor muse-inference, puede ejecutarse en hardware de consumo con aceleracion nativa, util para entornos con requisitos de privacidad.
- Generacion de codigo en produccion con decodificacion especulativa: los drafters DFlash-2 reducen la latencia en inferencia local, adecuado para herramientas interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de degradacion por cuantizacion: 1,3% de perdida media de precision con NVFP4 frente a 2,0% con INT4, ambas respecto al modelo BF16.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB de pesos (29,6B parametros a 2 bytes), mas KV cache y overhead; requiere GPUs de 80 GB (A100, H100) o configuraciones multi-GPU.
- VRAM estimada con cuantizacion NVFP4 o INT4: aproximadamente 15-20 GB para pesos, mas KV cache; la model card indica que ambos esquemas tienen consumo de memoria similar.
- GPUs recomendadas: NVIDIA Blackwell (B100, B200, RTX 50 series) para NVFP4 nativo; GPUs pre-Blackwell, AMD/Intel y CPUs con operaciones INT8 nativas para INT4; Apple M5+ Neural Accelerators para INT8.
- Cabe en GPU de consumo: si, en configuraciones cuantizadas (NVFP4/INT4) en GPUs con 24 GB o mas, como RTX 4090 o RTX 5090, segun el esquema y la longitud de contexto.
- Opciones de despliegue: motor muse-inference (PyTorch, ExecuTorch, Helion) con servidor HTTP local; soporte nativo en motores upstream pendiente segun la model card; formatos GGUF mencionados para el encoder de percepcion (Q4_1/Q8_0).
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona aceleracion mediante decodificacion especulativa con DFlash-2 y mayor utilizacion computacional con fusion de kernels, pero sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales conocidas:

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5-30B | ~29,6B | 1M+ | Imagen y video (entrada) | Apache 2.0 | Hugging Face (re-upload OSMIA) |
| Muse Glimmer 1.0 | No disponible | No disponible | No disponible | No disponible | Referenciado en la model card |
| Alternativas de ~30B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con datos de productos y servicios de Meta y fuentes publicas, es previsible que herede sesgos de esas fuentes.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; como modelo generativo de 30B, existe riesgo en tareas factuales y de codigo sin verificacion.
- Limitaciones de contexto: aunque soporta 1M+ tokens, las capas locales tienen ventana deslizante de 2048, por lo que la atencion exacta a distancias largas depende de las capas globales (13 de 52).
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue mas alla del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el soporte nativo en motores upstream (vLLM, TGI, llama.cpp) esta pendiente segun la model card, que remite a una guia temporal de inicio; el repositorio es un re-upload de terceros (OSMIA) con 0 descargas y 0 likes, lo que no garantiza la integridad de los pesos frente al repositorio original.
- El conocimiento tiene corte en 2026-02-28, por lo que eventos posteriores no estan cubiertos.
- La cuantizacion NVFP4 requiere hardware Blackwell para aprovechar sus Tensor Cores nativos; en otro hardware se sirve en W4A16 con activaciones BF16/FP16.
- El motor muse-inference es nuevo y su ecosistema de soporte puede ser limitado en comparacion con motores establecidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Muse-Glimmer-1.5-30B
- Repositorio original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del perception encoder: https://arxiv.org/abs/2504.13181
- Paper sobre cuantizacion de KV cache: https://arxiv.org/abs/2609.19969
- Blog sobre QAD (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Discord de OSM IA: https://discord.gg/hKrYsatX9X
