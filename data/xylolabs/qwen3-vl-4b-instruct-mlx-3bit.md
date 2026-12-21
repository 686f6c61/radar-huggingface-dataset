# Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit

## Resumen

Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo multimodal Qwen3-VL-4B-Instruct, desarrollado originalmente por el equipo Qwen (Alibaba). Se trata de un modelo vision-language de arquitectura densa de 4.000 millones de parametros que procesa imagenes, video y texto para generar respuestas conversacionales, y esta optimizado para ejecutarse en hardware Apple Silicon mediante el framework MLX.

El modelo base Qwen3-VL-4B-Instruct destaca por su contexto nativo de 256.000 tokens (ampliable a 1 millon), capacidades de agente visual (operacion de GUIs), percepcion espacial 2D/3D, OCR en 32 idiomas y comprension de video de larga duracion. Esta version cuantizada reduce el peso a 2,06 GB, lo que permite desplegarlo en equipos con memoria unificada limitada, a costa de una degradacion medible en calidad (KL de 0,102 frente a la referencia BF16).

Es relevante ahora porque permite ejecutar localmente un modelo multimodal de ultima generacion en portatiles y equipos de sobremesa Apple sin depender de la nube, con licencia Apache 2.0 que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language) con Interleaved-MRoPE, DeepStack y Text-Timestamp Alignment |
| Parametros totales | 4B (modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256K tokens nativo, ampliable a 1M |
| Tipos de cuantizacion | 3-bit MLX (esta version); el autor ofrece tambien 4-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponible en la ficha; el modelo base soporta OCR en 32 idiomas y texto multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct emplea una arquitectura transformer densa con fusion texto-vision. Incluye tres innovaciones tecnicas declaradas por el autor: Interleaved-MRoPE, que asigna frecuencias posicionales completas sobre tiempo, ancho y alto para mejorar el razonamiento en video de largo horizonte; DeepStack, que fusiona caracteristicas de multiples niveles del ViT para afinar el alineamiento imagen-texto; y Text-Timestamp Alignment, que sustituye a T-RoPE para localizar eventos con marcas temporales precisas en video.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Esta version concreta es una conversion y cuantizacion a 3 bits realizada por Xylolabs sobre los pesos BF16 del modelo base, con metricas de divergencia KL medidas frente a la referencia BF16 en WikiText-2, chat y un conjunto held-out.

## Capacidades

- Generacion de texto y comprension de imagenes y video (pipeline image-text-to-text).
- Razonamiento multimodal en STEM y matematicas con analisis causal y respuestas basadas en evidencia.
- Agente visual: reconoce elementos de interfaz, comprende funciones e invoca herramientas para operar GUIs de PC y movil.
- Generacion de codigo visual: produce Draw.io, HTML, CSS y JavaScript a partir de imagenes o video.
- Percepcion espacial avanzada: posiciones de objetos, puntos de vista, oclusiones, grounding 2D y 3D.
- OCR en 32 idiomas, robusto en condiciones de baja luz, desenfoque e inclinacion, con soporte de caracteres raros y jerga.
- Comprension de video de larga duracion con indexacion a nivel de segundo y contexto de 256K ampliable a 1M.
- Reconocimiento visual amplio (celebridades, anime, productos, monumentos, flora y fauna).
- Soporte de conversacion multi-turno y modo instruct.
- Capacidad de tool calling y function calling segun las mejoras de agente visual declaradas para la familia Qwen3-VL.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto con texto y mantener conversaciones multi-turno gracias a su contexto de 256K tokens, resolviendo dudas sobre pedidos o incidencias con evidencia visual.
- Automatizacion de escritorio y movil: como agente visual, reconoce elementos de la GUI e invoca herramientas para completar tareas como rellenar formularios o navegar por aplicaciones, util en RPA local en equipos Apple.
- Generacion de codigo a partir de disenos: convierte bocetos, capturas de wireframes o diagramas en HTML/CSS/JS o Draw.io, acelerando prototipado front-end.
- Digitalizacion de documentos con OCR multilingue: extrae texto de facturas, contratos o libros en 32 idiomas, incluyendo documentos inclinados o con poca luz, con parseo de estructura de documentos largos.
- Analisis de video para vigilancia o deporte: indexa eventos a nivel de segundo en videos de horas, permitiendo busquedas temporales precisas y resumenes con marcas de tiempo.
- Asistencia en robots o agentes encarnados: el grounding 3D y la percepcion de oclusiones permiten razonamiento espacial para planificacion de manipulacion en entornos fisicos simulados o reales.
- Analisis de imagenes medicas o cientificas en local: al ejecutarse en Apple Silicon sin nube, permite procesar imagenes sensibles manteniendo la privacidad de los datos.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por Xylolabs frente a la referencia BF16 (divergencia KL y acuerdo top-1):

| Version | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 2,06 GB | 0,102170 | 87,72% | 0,095687 | 88,61% | 0,080917 | 86,22% | 6/7 |
| Xylolabs MLX 4-bit | 2,32 GB | 0,056242 | 88,06% | 0,054782 | 89,84% | 0,057289 | 88,00% | no disponible |
| Xylolabs MLX 6-bit | 3,44 GB | 0,003875 | 97,84% | 0,002506 | 97,84% | 0,002732 | 97,43% | no disponible |
| Xylolabs MLX 8-bit | 4,27 GB | 0,002275 | 98,22% | 0,001722 | 98,20% | 0,003709 | 97,69% | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta version cuantizada; la model card original de Qwen3-VL-4B-Instruct incluye graficas de rendimiento multimodal y de texto puro, pero sin cifras textuales en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,06 GB de pesos en 3 bits; con overhead de contexto y vision, se recomienda al menos 4-6 GB de memoria unificada para uso comodo.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX; no esta pensado para GPUs NVIDIA o AMD en su formato actual.
- Cabe en consumer hardware: si, en cualquier Mac con Apple Silicon y 8 GB o mas de memoria unificada; es una de las configuraciones mas ligeras de un modelo multimodal de 4B.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), ecosistema MLX de Apple; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion previa a otro formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del chip Apple Silicon concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3-VL-4B-Instruct-MLX-3bit | 4B | 256K (1M) | MLX 3-bit | Apache 2.0 | Version mas ligera (2,06 GB), mayor degradacion KL |
| Xylolabs Qwen3-VL-4B-Instruct-MLX-8bit | 4B | 256K (1M) | MLX 8-bit | Apache 2.0 | 4,27 GB, casi sin perdida (KL 0,0023) |
| Qwen/Qwen3-VL-4B-Instruct (BF16) | 4B | 256K (1M) | safetensors BF16 | Apache 2.0 | Referencia completa, requiere mas memoria |
| Qwen3-VL-8B-Instruct | 8B | 256K (1M) | safetensors | Apache 2.0 | Version mayor de la misma familia, mas capacidad pero mas pesada |

No se dispone en la informacion proporcionada de comparativas con modelos de otras familias (Llama, Gemma, Phi) en formato MLX 3-bit.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una degradacion notable: KL de 0,102 en WikiText-2 y acuerdo top-1 del 86-88%, frente al 97-98% de las versiones 6 y 8 bits. El propio autor la etiqueta como "below 4.5 bits per weight: for memory-limited use".
- Riesgo de alucinacion incrementado respecto al modelo BF16, especialmente en tareas de razonamiento largo o generacion de codigo visual.
- Dependencia exclusiva del ecosistema MLX y hardware Apple Silicon; no es portable directamente a GPUs NVIDIA/AMD ni a servidores Linux con CUDA.
- El modelo base puede heredar sesgos de sus datos de entrenamiento; no se documentan mitigaciones especificas en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-4B-Instruct y de cualquier componente de terceros.
- El contexto de 256K es teorico; en la practica, la ventana efectiva con vision y video puede ser menor y el rendimiento decae con contextos muy largos.
- No se han publicado evaluaciones independientes de esta cuantizacion concreta en benchmarks estandar; las metricas disponibles son internas de Xylolabs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Version 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Version 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat Qwen: https://chat.qwenlm.ai/
- Papers referenciados en tags: arxiv:2505.09388, arxiv:2502.13923, arxiv:2409.12191, arxiv:2308.12966
