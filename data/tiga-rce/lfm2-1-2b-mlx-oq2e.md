# TiGa-RCE/LFM2-1.2B-MLX-oQ2e

## Resumen

LFM2-1.2B-MLX-oQ2e es una cuantizacion mixta del modelo LFM2-1.2B de Liquid AI, publicada por el usuario TiGa-RCE en Hugging Face. El checkpoint original LFM2 pertenece a la familia de modelos de lenguaje de Liquid AI, disenados con una arquitectura hibrida que combina capas convolucionales y de atencion para optimizar el coste computacional en inferencia. Esta version concreta no entrena ni modifica el modelo, sino que reduce su huella de almacenamiento mediante cuantizacion de precision mixta.

La cuantizacion se ha realizado con oQ (oMLX v0.8.6rc1), una herramienta de cuantizacion de precision mixta para el ecosistema MLX de Apple. El checkpoint resultante ocupa 0.409 GiB y presenta una media efectiva de 3.001 bits por peso, combinando bloques de 2 y 3 bits en distintos tensores. El formato es exclusivamente MLX, por lo que esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria mlx.

El modelo es relevante para desarrolladores que necesiten desplegar un modelo de ~1.200 millones de parametros en equipos Apple con memoria unificada limitada, manteniendo un equilibrio entre compresion y calidad. Al tratarse de una cuantizacion de terceros con cero descargas y sin model card detallada sobre el modelo base, debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2 de Liquid AI; arquitectura hibrida segun la familia, no confirmado en la informacion) |
| Parametros totales | 1.170.340.608 (~1,17 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta: affine 2-bit grupo 64, affine 3-bit grupo 128, affine 3-bit grupo 64 y BF16; media efectiva 3.001 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del checkpoint | 0.439 GB / 0.409 GiB |
| Repositorio | 0.4 GB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El identificador LFM2-1.2B remite a la familia LFM2 de Liquid AI, pero la model card de esta cuantizacion no detalla el tipo de transformer, la composicion de capas ni la innovacion arquitectonica concreta. Tampoco se indica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion posterior: se aplico oQ (oMLX v0.8.6rc1) con precision mixta, asignando 2 bits a un 37,272 % de los pesos logicos (0,436 B), 3 bits con grupo 128 al 51,249 % (0,600 B), 3 bits con grupo 64 al 11,468 % (0,134 B) y manteniendo un 0,011 % en BF16. El resultado es un checkpoint de 0,409 GiB con 3.001 bits/peso de media efectiva. La model card indica que se re-cuantizo el 2026-12-09 y pide volver a descargar copias anteriores.

## Capacidades

- Generacion de texto: capacidad esperable por tratarse de un modelo de lenguaje, aunque no se detalla en la informacion disponible.
- Razonamiento y matematicas: no confirmado en la documentacion.
- Generacion de codigo: no confirmado en la documentacion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Vision o audio: no disponible.
- Modo thinking: no disponible.
- Ejecucion en Apple Silicon mediante MLX: capacidad operativa confirmada por el formato y la libreria del repositorio.

## Casos de uso

- Prototipado local en Mac: el checkpoint de 0,409 GiB permite cargar el modelo en equipos Apple Silicon con memoria unificada modesta para pruebas de generacion de texto sin depender de la nube.
- Evaluacion de cuantizacion: util para comparar la calidad de una cuantizacion mixta de ~3 bits frente al modelo LFM2-1.2B original en tareas de generacion controlada.
- Aplicaciones de escritorio offline: integrable en apps macOS que requieran inferencia local sin conexion, gracias al ecosistema MLX.
- Experimentacion academica: sirve como caso de estudio de tecnicas de cuantizacion de precision mixta (oQ) y su impacto en un modelo de ~1,2 B de parametros.
- Filtrado y clasificacion de texto en local: para tareas ligeras de etiquetado o resumen en dispositivos con recursos limitados, sujeto a validacion previa de calidad.
- Base para fine-tuning ligero: al ocupar menos de medio giga, puede servir de punto de partida para ajustes en hardware Apple, siempre que la licencia del modelo base lo permita (no confirmada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 0,409 GiB; la inferencia requiere memoria adicional para activaciones y cache KV, no cuantificada en la informacion.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (series M1, M2, M3, M4 y posteriores); no se documentan requisitos para GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: si, en equipos Apple con memoria unificada suficiente; el tamano reducido del checkpoint facilita su carga.
- Opciones de despliegue: libreria mlx; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, dado que el formato es especifico de MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-1.2B-MLX-oQ2e (este) | ~1,17 B | no disponible | Mixta ~3 bits (MLX) | no disponible | Hugging Face, 0 descargas |
| LFM2-1.2B (original) | ~1,2 B | no disponible | BF16/FP16 | no disponible | Hugging Face (referencia de la familia) |
| Alternativas de ~1 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones del modelo base que permitan una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos de alucinacion ni evaluaciones de seguridad del modelo base.
- La cuantizacion a ~3 bits de media puede degradar la calidad respecto al checkpoint original; no se aportan metricas de perdida.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingue es incierto.
- La licencia no esta indicada: no puede asumirse uso comercial sin verificar la licencia del modelo LFM2-1.2B original de Liquid AI.
- El formato es exclusivo de MLX; no es portable a otros runtimes sin conversion adicional.
- Repositorio con cero descargas y cero likes: sin validacion de la comunidad.
- Fecha de creacion futura (2026-12-09) en los metadatos; conviene verificar la integridad y procedencia del checkpoint.
- No hay informacion sobre la longitud de contexto, lo que impide planificar cargas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/LFM2-1.2B-MLX-oQ2e
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Modelo base LFM2-1.2B de Liquid AI: no disponible en la informacion proporcionada.
