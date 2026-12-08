# Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit

## Resumen

Qwen3-VL-8B-Instruct-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo multimodal Qwen3-VL-8B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba. La publica el usuario Xylolabs, que convierte y comprime los pesos originales para su ejecucion eficiente en hardware Apple Silicon mediante el framework MLX. El modelo base resuelve tareas de comprension y generacion conjunta de imagen, video y texto, con especial enfasis en agentes visuales, OCR multilingue y razonamiento espacial.

El modelo original emplea una arquitectura transformer densa con un codificador de vision ViT integrado mediante las innovaciones DeepStack (fusion de caracteristicas ViT multinivel), Interleaved-MRoPE (asignacion de frecuencias sobre tiempo, ancho y altura) y alineacion texto-marca temporal para modelado temporal de video. Cuenta con 8.190.735.360 parametros totales y un contexto nativo de 256K tokens, ampliable a 1M. Esta version cuantizada reduce el repositorio a 4,32 GB, lo que la hace viable en equipos con memoria unificada limitada.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo vision-lenguaje de 8B en Macs con 8-16 GB de memoria unificada, a costa de una perdida de fidelidad medible: la divergencia KL frente a la referencia BF16 en GPU completa es de 0,085923 en WikiText-2 y la coincidencia top-1 baja al 88,31%, frente al 98,00% de la version de 8 bits. Es, por tanto, una opcion para entornos con restricciones severas de memoria, no para produccion de alta fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (ViT + LLM) con DeepStack, Interleaved-MRoPE y alineacion texto-marca temporal |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256K tokens nativo, ampliable a 1M |
| Tipos de cuantizacion | 3 bits (esta version); el autor publica tambien variantes de 4, 6 y 8 bits |
| Idiomas soportados | No disponible en la informacion proporcionada; el modelo base soporta OCR en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer denso que combina un codificador de vision con un modelo de lenguaje. La model card del autor original destaca tres innovaciones arquitectonicas: Interleaved-MRoPE, que distribuye frecuencias posicionales completas sobre las dimensiones temporal, de anchura y de altura para mejorar el razonamiento en videos de horizonte largo; DeepStack, que fusiona caracteristicas del ViT a multiples niveles para capturar detalles finos y afinar la alineacion imagen-texto; y la alineacion texto-marca temporal, que sustituye a T-RoPE para localizar eventos con precision temporal en video.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card original menciona un preentrenamiento visual mas amplio y de mayor calidad que generaciones anteriores, orientado a reconocimiento abierto (celebridades, anime, productos, monumentos, flora y fauna) y a OCR en 32 idiomas, pero no aporta cifras concretas de entrenamiento. Esta version concreta es una conversion cuantizada a 3 bits realizada por Xylolabs, sin reentrenamiento: los pesos se derivan directamente de Qwen/Qwen3-VL-8B-Instruct (commit 0c351dd01ed8).

## Capacidades

- Generacion de texto y comprension lectora equiparable a modelos de lenguaje puros, segun la model card original.
- Comprension de imagenes y video, incluyendo video de varias horas con indexacion a nivel de segundo.
- Agente visual: reconoce elementos de interfaz en PC y movil, entiende su funcion, invoca herramientas y completa tareas.
- Codigo visual: genera diagramas Draw.io y codigo HTML/CSS/JS a partir de imagenes o videos.
- Percepcion espacial avanzada: posiciones de objetos, puntos de vista, oclusiones, grounding 2D y 3D para IA encarnada.
- OCR en 32 idiomas, robusto ante poca luz, desenfoque, inclinacion, caracteres raros o antiguos y documentos largos.
- Razonamiento multimodal en STEM y matematicas con analisis causal y respuestas basadas en evidencia.
- Capacidad de agente y razonamiento multi-paso, con soporte de interaccion con herramientas segun la model card del modelo base.
- Soporte multilingue: no disponible el listado concreto de idiomas de texto; el OCR cubre 32 idiomas.

## Casos de uso

- Automatizacion de interfaz de usuario: el modelo puede operar GUIs de escritorio y movil reconociendo elementos e invocando acciones, lo que permite construir agentes RPA que sustituyen scripts fragiles por comprension visual directa.
- Digitalizacion de documentos escaneados: con OCR en 32 idiomas y buena tolerancia a inclinacion y baja luz, se usa para extraer texto estructurado de facturas, formularios y archivos historicos en un pipeline local.
- Analisis de video de vigilancia o deportivo: el contexto nativo de 256K y la indexacion a nivel de segundo permiten localizar eventos concretos en grabaciones de varias horas sin segmentacion manual previa.
- Generacion de prototipos de interfaz: a partir de una captura o un boceto, produce HTML/CSS/JS o diagramas Draw.io, util para pasar de diseno a codigo en equipos pequenos.
- Asistente de accesibilidad: describe escenas, lee texto de imagenes y responde preguntas espaciales sobre el entorno, ejecutandose en un Mac local sin enviar imagenes a la nube.
- Razonamiento sobre documentacion tecnica con figuras: combina comprension de diagramas y texto para responder preguntas sobre manuales, planos o papers, aprovechando el contexto largo.
- Despliegue en portatiles Apple Silicon: al ocupar 4,32 GB, permite prototipar aplicaciones vision-lenguaje en un MacBook con memoria unificada limitada antes de escalar a una version de mayor precision.

## Benchmarks y rendimiento

La model card de esta cuantizacion proporciona metricas de fidelidad frente a la referencia BF16 en GPU completa, no resultados de tareas estandar como MMLU o HumanEval:

| Metrica | 3 bits (esta version) | 4 bits | 6 bits | 8 bits |
|---|---:|---:|---:|---:|
| Tamano | 4,32 GB | 4,72 GB | 7,09 GB | 8,70 GB |
| WikiText-2 KL | 0,085923 | 0,024397 | 0,002354 | 0,001815 |
| WikiText-2 top-1 | 88,31% | 93,12% | 97,72% | 98,00% |
| Chat KL | 0,075547 | 0,023631 | 0,002118 | 0,001494 |
| Chat top-1 | 88,67% | 93,02% | 97,98% | 98,39% |
| Held-out KL | 0,065867 | 0,019273 | 0,001506 | 0,001720 |
| Held-out top-1 | 88,39% | 93,75% | 98,06% | 98,16% |
| Answer check | 6/7 | no disponible | 7/7 | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta cuantizacion concreta. La model card original enlaza graficas de rendimiento multimodal y de texto puro del modelo base, pero sin cifras textuales.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 4,32 GB de pesos mas overhead de activaciones y cache KV; en la practica requiere un Mac con al menos 8 GB de memoria unificada, y 16 GB es recomendable para contextos largos.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y posteriores) mediante el framework MLX. No esta pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en Macs con memoria unificada; en GPUs dedicadas requeriria conversion a otro formato (GGUF, AWQ), no incluida en este repositorio.
- Opciones de despliegue: runtime compatible con MLX y con la arquitectura Qwen3-VL; la model card indica cargarlo con una version de runtime que soporte Qwen/Qwen3-VL-8B-Instruct. Para el modelo base, Transformers desde el repositorio principal (se recomienda instalar desde git; la version 4.57.0 aun no estaba publicada en el momento de la model card).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit | 8,19B | 256K (hasta 1M) | 3 bits, 4,32 GB | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit | 8,19B | 256K (hasta 1M) | 4 bits, 4,72 GB | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit | 8,19B | 256K (hasta 1M) | 8 bits, 8,70 GB | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8,19B | 256K (hasta 1M) | BF16 | Apache 2.0 | safetensors |

Frente a la version de 4 bits, esta cuantizacion ahorra solo 0,40 GB pero degrada la coincidencia top-1 de 93,12% a 88,31% en WikiText-2 y multiplica por 3,5 la divergencia KL. Frente a la de 8 bits, el ahorro es de 4,38 GB con una caida de casi 10 puntos en top-1. La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad significativa: con 3 bits, la coincidencia top-1 ronda el 88% y la divergencia KL es de 0,085923 en WikiText-2, muy superior a la de las variantes de 4, 6 y 8 bits. No es adecuada para tareas que exijan alta precision.
- El autor la describe explicitamente como opcion "para uso con memoria limitada" y por debajo de 4,5 bits por peso, lo que implica un compromiso deliberado de calidad.
- Solo funciona en el ecosistema MLX (Apple Silicon); no hay pesos GGUF ni compatibilidad directa con vLLM, TGI o llama.cpp en este repositorio.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion agresiva; conviene validar salidas en produccion.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada; el modelo base hereda los de sus datos de preentrenamiento.
- Idiomas de texto no disponibles; aunque el OCR cubre 32 idiomas, no se detalla el soporte multilingue de generacion.
- Licencia Apache 2.0, permisiva para uso comercial, pero el usuario debe verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Repositorio del autor (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat oficial de Qwen: https://chat.qwenlm.ai/
- Papers referenciados en los tags: arXiv:2505.09388, arXiv:2502.13923, arXiv:2409.12191, arXiv:2308.12966
