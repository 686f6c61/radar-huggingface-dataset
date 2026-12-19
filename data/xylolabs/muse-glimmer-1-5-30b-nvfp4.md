# Xylolabs/Muse-Glimmer-1.5-30B-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-NVFP4 es una cuantizacion mixta en precision NVFP4 del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs y cuantizado por Xylolabs en formato ModelOpt con tamano de bloque de 16. El modelo base es un transformer causal denso de aproximadamente 29,6 mil millones de parametros con un codificador de percepcion ViT-G/14 de unos 1,8 mil millones de parametros, disenado para flujos de trabajo agenticos y generacion de codigo con enfasis en despliegue local eficiente.

La cuantizacion reduce el peso de los checkpoints a 17,401 GB, lo que permite ejecutar el modelo en GPU NVIDIA Blackwell (SM100/SM120/SM121) con 24 GB o mas de VRAM. Las capas MLP de texto usan W4A4 NVFP4, mientras que atencion, embeddings y capas de salida usan W4A16 NVFP4; las capas de vision mantienen el diseno MXFP8 y NVFP4 del modelo original. El modelo soporta entradas de texto, imagen y video con una longitud de contexto de mas de 1 millon de tokens.

Su relevancia actual radica en que combina capacidades agenticas, de codigo y multimodales en un tamano que cabe en hardware de consumo de gama alta, con perdida de precision medida y documentada frente al modelo BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion ViT-G/14 |
| Parametros totales | ~29,6B (incluye codificador de vision de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 mixta (W4A4 en MLP de texto, W4A16 en atencion/embeddings/salida, MXFP8 y NVFP4 en vision), formato ModelOpt con tamano de bloque 16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (formato ModelOpt) |

Datos adicionales de arquitectura: dimension oculta de 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con compuerta, 32 cabezas Q y 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia de 19.968, RoPE con theta 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), maximo de 4.096 tokens visuales por imagen y fecha de corte de conocimiento 2026-02-28.

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con un codificador de percepcion ViT-G/14 de 50 capas, anchura 1536 y tamano de parche 14. La atencion alterna capas locales con ventana deslizante de 2048 y capas globales en un patron de tres locales por cada global, con atencion con compuerta y GQA de ratio 16:1. El FFN es SwiGLU con dimension intermedia de 19.968. La codificacion posicional RoPE (theta 500.000) se aplica solo en las capas locales.

El modelo se entreno con datos multimodales de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. La version 1.5 se construyo sobre la arquitectura de Muse Glimmer 1.0 e incorpora entrenamiento extendido de contexto para soportar mas de 1 millon de tokens, distillation con conciencia de cuantizacion (QAD) para las variantes NVFP4 e INT4, y decodificacion especulativa mediante borradores DFlash-2. La cuantizacion de este repositorio aplica W4A4 NVFP4 a las capas MLP de texto y W4A16 NVFP4 a atencion, embeddings y salida, manteniendo el diseno MXFP8/NVFP4 en el codificador de vision.

## Capacidades

- Generacion de texto y razonamiento con trazas de razonamiento mas concisas que la version 1.0.
- Generacion de codigo y tareas de programacion complejas.
- Capacidades agenticas: ejecucion de tareas multi-paso y uso de herramientas con secuencias de llamadas mas breves.
- Soporte de tool calling y function calling.
- Entrada multimodal: texto, imagen y video; salida solo de texto.
- Manejo de contexto largo de mas de 1 millon de tokens para flujos de trabajo prolongados.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido: no disponible como caracteristica explicita en la informacion proporcionada.
- Decodificacion especulativa con borradores DFlash-2 para acelerar la inferencia local.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y revisar codigo en un entorno de desarrollo integrado con 1M+ tokens de contexto, lo que permite cargar repositorios completos y mantener el hilo de una sesion larga de depuracion sin perder referencias entre ficheros.
- Agente autonomo de tareas multi-paso: gracias al soporte de tool calling y a su entrenamiento agentico, puede encadenar llamadas a APIs, consultas a bases de datos y edicion de ficheros en pipelines de automatizacion, con secuencias de herramientas mas concisas que reducen el coste computacional.
- Atencion al cliente multimodal: el modelo acepta imagenes y video ademas de texto, por lo que puede gestionar conversaciones en las que el usuario envia capturas de pantalla o grabaciones de un problema tecnico y el modelo responde con diagnostico y pasos de resolucion.
- Analisis de documentos e imagenes en local: con 4.096 tokens visuales por imagen y contexto de 1M+ tokens, es adecuado para procesar lotes de documentos escaneados o capturas en entornos con requisitos de privacidad donde no se permite enviar datos a la nube.
- Revision de codigo en CI/CD: integrado mediante vLLM con cuantizacion modelopt, puede ejecutarse como paso de revision automatica en pipelines de integracion continua, analizando diffs y sugiriendo correcciones con latencia reducida gracias a la decodificacion especulativa.
- Automatizacion de tareas de oficina con agentes: el modelo puede actuar como planificador que descompone una peticion en subtareas, invoca herramientas de calendario, correo o ficheros y sintetiza el resultado, aprovechando la ventana de contexto extendida para mantener el estado de la tarea.
- Prototipado de aplicaciones multimodales en estaciones de trabajo: al caber en 24 GB de VRAM en GPU Blackwell de consumo, permite a desarrolladores probar aplicaciones image-text-to-text sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente al modelo BF16, medidas en NVIDIA GB10 sobre WikiText-2, chat y texto reservado en fragmentos de 512 tokens:

| Build | Pesos (GB) | KL media | Top-1 medio | Comprobacion de 7 prompts |
|---|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 17,401 | 0,036130 | 93,35% | 7/7 |
| Xylolabs NVFP4 (W4A4) | 17,401 | 0,065702 | 90,47% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 24 GB o mas segun la recomendacion del autor; el checkpoint pesa 17,401 GB, por lo que se necesita margen adicional para cache KV y activaciones.
- GPU recomendadas: NVIDIA Blackwell (SM100/SM120/SM121) con soporte nativo de Tensor Cores NVFP4; el autor menciona NVIDIA GB10 como plataforma de medida.
- Cabe en GPU de consumo: si, en GPU Blackwell de gama alta con 24 GB o mas de VRAM.
- Opciones de despliegue: vLLM con el flag `--quantization modelopt`; no se documentan otras opciones en la informacion disponible.
- Latencia y throughput estimados: no disponible. El modelo incorpora decodificacion especulativa con borradores DFlash-2 para acelerar la inferencia local, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4 | ~29,6B (denso) | 1M+ | KL media 0,036-0,066 frente a BF16 | Apache-2.0 | Hugging Face, formato ModelOpt |
| Muse-Glimmer-1.5-30B (BF16) | ~29,6B (denso) | 1M+ | Referencia BF16 | Apache-2.0 | Hugging Face, safetensors |
| Muse-Glimmer-1.5-30B INT4 (INT4w/INT8a) | ~29,6B (denso) | 1M+ | No disponible | Apache-2.0 | Hugging Face, esquema INT4 |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no se dispone de datos de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision medible: KL media de 0,036 (W4A16) y 0,066 (W4A4) frente a BF16, con acuerdo top-1 del 93,35% y 90,47% respectivamente.
- Requiere hardware NVIDIA Blackwell con Tensor Cores NVFP4; no es ejecutable de forma eficiente en GPU anteriores ni en aceleradores sin soporte nativo de FP4.
- La model card advierte de que el soporte nativo de Muse Glimmer 1.5 aun no ha llegado a los motores upstream y remite a una guia temporal de inicio.
- Idiomas soportados no documentados; no se puede garantizar el rendimiento multilingue.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible, aunque el modelo se entreno con datos de productos y servicios de Meta, lo que puede introducir sesgos de dominio.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio incluye un fichero USAGE_POLICY.md cuyas condiciones adicionales no se detallan en la informacion disponible.
- El recuento de parametros aparece marcado como no verificado en los metadatos de Hugging Face.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper adicional (arxiv:2609.19969): https://arxiv.org/abs/2609.19969
- Blog sobre QAD: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
