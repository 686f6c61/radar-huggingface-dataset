# tls20/Muse-Glimmer-1.5-30B-oQ8e

## Resumen
Muse-Glimmer-1.5-30B-oQ8e es la version cuantizada en 8 bits con cuantizacion de precision mixta oQ (generada con oMLX v0.8.9) del modelo multimodal Muse Glimmer 1.5, un modelo causal denso de ~29,6B parametros desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. El repositorio pertenece al usuario tls20 y esta orientado a la libreria MLX, por lo que su uso principal es la inferencia local en hardware Apple.

El modelo base combina un transformer causal denso con un encoder de percepcion ViT-G/14 de ~1,8B parametros, soporta entradas de texto, imagen y video (salida solo texto) y alcanza una longitud de contexto de mas de 1M de tokens. Esta disenado de forma explicita para flujos agenticos y generacion de codigo, con enfasis en despliegue local eficiente mediante destilacion con cuantizacion consciente (QAD) y decodificacion especulativa con drafters DFlash-2.

Esta ficha es relevante ahora porque muestra el ecosistema de cuantizaciones de un modelo de frontera abierta: la variante oQ8e es una de las multiples recetas (NVFP4, INT4, oQ8e) que permiten ejecutar un modelo de casi 30B con capacidades multimodales en un portatil con Apple Silicon. El autor declara ~50 tokens/s en un M5 Max de 40 nucleos para una sesion unica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el encoder de vision de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | 8 bits (oQ, precision mixta, esquema 8-bit); el modelo base ofrece NVFP4 e INT4 (INT4w/INT8a) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria / runtime | mlx |
| Tamano del repo | 33,5 GB |
| Pipeline | image-text-to-text |
| Modalidades | Entrada: texto, imagen y video; salida: texto |
| Vocabulario | 202.048 tokens (200.000 BPE + 2.048 especiales) |
| Dimension oculta | 6.656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido, ventana deslizante de 2.048, atencion con compuerta (gated attention) |
| Cabezas Q / KV | 32 / 2 (GQA 16:1), dimension de cabeza 128 |
| FFN | SwiGLU, dimension intermedia 19.968 |
| Codificacion posicional | RoPE (θ = 500.000), solo en capas locales |
| Encoder de percepcion | ViT-G/14, ~1,8B, 50 capas, ancho 1.536, patch 14 |
| Tokens visuales maximos por imagen | 4.096 |
| Fecha de corte de conocimiento | 2026-02-28 |

## Arquitectura y entrenamiento
Muse Glimmer 1.5 es un transformer causal denso de 52 capas con dimension oculta 6.656 y FFN SwiGLU de dimension intermedia 19.968. La atencion alterna tres capas locales con ventana deslizante de 2.048 tokens y una capa global, con atencion con compuerta y GQA de relacion 16:1 (32 cabezas Q y 2 KV). RoPE con θ = 500.000 se aplica unicamente en las capas locales, lo que permite extender el contexto hasta 1M+ tokens con entrenamiento de contexto extendido. El componente multimodal es un encoder ViT-G/14 de ~1,8B parametros y 50 capas que procesa hasta 4.096 tokens visuales por imagen.

Los datos de entrenamiento son contenido multimodal procedente de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curado y enriquecido por redes de proveedores externos y personal de Meta; el modelo card no detalla el numero de tokens ni si hubo fases explicitas de RLHF o DPO. La innovacion principal en despliegue es la destilacion con cuantizacion consciente (QAD) desde el modelo BF16 a los esquemas NVFP4 e INT4, junto con drafters DFlash-2 (~2,8B, 5 capas, QAT W4A16) para decodificacion especulativa y encoders de percepcion con PTQ de precision mixta. Meta declara una perdida media de precision de 1,3% en NVFP4 frente a 2,0% en INT4 respecto al modelo a precision completa. La variante oQ8e de este repositorio es una cuantizacion 8-bit de precision mixta producida con oQ/oMLX sobre el modelo base, y el autor recomienda combinarla con meta-models/Muse-Glimmer-1.5-30B-assistant para obtener el rendimiento de 50 tokens/s en M5 Max.

## Capacidades
- Generacion de texto y razonamiento en un unico modelo denso, con trazas de razonamiento mas cortas y secuencias de tool-call mas concisas que la version 1.0.
- Generacion y edicion de codigo para tareas complejas y flujos de trabajo de varios pasos.
- Capacidades agenticas: uso de herramientas, planificacion multi-paso y ejecucion de tareas de codigo de larga duracion.
- Comprension multimodal nativa de imagenes y video (entrada texto + imagen + video, salida texto), con hasta 4.096 tokens visuales por imagen.
- Manejo de contexto largo de 1M+ tokens, reforzado mediante entrenamiento de contexto extendido.
- Compatibilidad con el motor muse-inference, que expone un servidor HTTP local con soporte de tool calling y multiples sesiones.
- Decodificacion acelerada mediante decodificacion especulativa con drafters DFlash-2.
- Idiomas soportados: no disponibles en la informacion proporcionada.

## Casos de uso
- Asistentes de programacion en local: el modelo puede resolver tareas de codigo de varios pasos en una maquina Apple Silicon gracias a su cuantizacion 8-bit, GQA 16:1 y drafters especulativos, sin depender de la nube.
- Refactorizacion de repositorios completos: con 1M+ tokens de contexto, es viable cargar ficheros, diffs y documentacion de un proyecto grande en una sola sesion y mantener coherencia entre cambios.
- Agentes autonomos de CI/CD: el soporte de tool calling y de razonamiento multi-paso permite integrar el modelo como agente que invoca herramientas de compilacion, tests y control de versiones.
- Revision de codigo asistida por imagen: al aceptar capturas de pantalla de errores o diagramas de arquitectura, puede diagnosticar fallos que solo aparecen visualmente (stack traces, UIs rotas) y proponer parches.
- Analisis de video en local: el encoder ViT-G/14 permite resumir, etiquetar o buscar contenido en videos sin enviar material sensible a servicios externos.
- Automatizacion de tareas de agentica local con privacidad: el despliegue via muse-inference expone un servidor HTTP local compatible con aplicaciones existentes, util para entornos donde los datos no pueden salir de la maquina.
- Prototipado de aplicaciones multimodales en macOS: la combinacion MLX + safetensors permite iterar rapido con un unico fichero de pesos cuantizado y sin dependencias CUDA.

## Benchmarks y rendimiento
| Modelo | Parametros | Contexto | Licencia | Rendimiento declarado |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ8e | ~29,6B | 1M+ | Apache 2.0 | ~50 tokens/s en M5 Max (40 nucleos), sesion unica, con el asistente del modelo base |
| Muse Glimmer 1.5 (NVFP4) | ~29,6B | 1M+ | Apache 2.0 | Perdida media de precision 1,3% frente a BF16 |
| Muse Glimmer 1.5 (INT4w/INT8a) | ~29,6B | 1M+ | Apache 2.0 | Perdida media de precision 2,0% frente a BF16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM/almacenamiento: el repo pesa 33,5 GB en safetensors 8-bit; para inferencia en MLX se recomienda memoria unificada de al menos 40 GB en Apple Silicon (M5 Max 40 nucleos es la referencia declarada para ~50 tokens/s en una sesion).
- GPU recomendadas: Apple Silicon de gama alta (M5 Max y superiores) para la variante MLX; el modelo base tambien publica esquemas NVFP4 para NVIDIA Blackwell e INT4 para NVIDIA pre-Blackwell, AMD, Intel y CPU.
- Encaje en GPU de consumo: si, en equipos Apple Silicon con 40 GB o mas de memoria unificada; en GPUs discretas de consumo (p. ej. RTX 4090 de 24 GB) no cabria a 8 bits sin descargar capas a RAM o aplicar cuantizaciones mas agresivas.
- Opciones de despliegue: MLX (libreria nativa de este repo), muse-inference (servidor HTTP local con tool calling y multi-sesion), y esquemas NVFP4/INT4 del modelo base para runtimes con aceleracion nativa.
- Latencia/throughput: ~50 tokens/s en M5 Max (40 nucleos) para una sesion unica usando el asistente del modelo base; no se declaran datos para otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ8e | ~29,6B | 1M+ | Si (imagen y video) | Apache 2.0 | Hugging Face (tls20), MLX |
| Muse Glimmer 1.5 NVFP4 | ~29,6B | 1M+ | Si (imagen y video) | Apache 2.0 | Repositorio del modelo base |
| Muse Glimmer 1.5 INT4 | ~29,6B | 1M+ | Si (imagen y video) | Apache 2.0 | Repositorio del modelo base |
| Muse Glimmer 1.0 | No disponible | No disponible | No disponible | Apache 2.0 (modelo base) | Repositorio del modelo base |

La comparativa con modelos de terceros de la misma categoria no esta disponible en la informacion proporcionada; solo se documentan las variantes de cuantizacion del propio Muse Glimmer 1.5.

## Limitaciones y advertencias
- El autor no publica datos de idiomas soportados; no se puede asumir un rendimiento multilingue concreto sin evaluacion previa.
- No se han publicado benchmarks estandar ni evaluaciones de sesgos; el modelo hereda los sesgos de sus datos de entrenamiento multimodales de fuentes publicas, de terceros y de productos de Meta.
- Riesgo de alucinacion en la generacion de codigo y texto, especialmente en contextos largos; se recomienda validar las salidas con tests y verificacion humana.
- La cuantizacion oQ8e es una receta de precision mixta de un tercero (usuario tls20) sobre el modelo base; el modelo card advierte que las cuantizaciones introducen degradacion de calidad (1,3% NVFP4, 2,0% INT4 en las recetas oficiales; no se documenta la perdida de oQ8e).
- La fecha de corte de conocimiento es 2026-02-28; la informacion posterior puede ser incorrecta o inexistente.
- El repo tiene 0 descargas y 0 likes, creado y actualizado el 2026-12-31, por lo que no existe validacion de la comunidad.
- La combinacion recomendada por el autor requiere un segundo modelo (Muse-Glimmer-1.5-30B-assistant) como drafter, lo que duplica parte de los requisitos de despliegue.
- Para uso comercial: la licencia Apache 2.0 permite uso comercial, pero las condiciones de los datos de entrenamiento declarados no se detallan mas alla de la licencia del modelo.
- Aunque se soporta video como entrada, la informacion no detalla la longitud maxima de video ni el numero de frames aceptados.

## Enlaces
- Repo en Hugging Face: https://huggingface.co/tls20/Muse-Glimmer-1.5-30B-oQ8e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repo oQ / oMLX (cuantizacion de precision mixta): https://github.com/jundot/omlx
- Repo muse-inference: https://github.com/meta-models/muse-inference
- Paper del encoder de percepcion (arXiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper sobre escalas KV (arXiv:2609.19969): https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Blog de NVIDIA sobre QAD: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
