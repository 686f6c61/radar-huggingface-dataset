# noahqxs/qwen35-0.8b-paperforge-v2-draft-mlx4

## Resumen

PaperForge v2 Draft es un modelo borrador (draft model) de 4 bits en formato MLX, afinado a partir de Qwen3.5-0.8B, desarrollado por el usuario noahqxs. Su funcion no es la generacion autonoma de texto de alta calidad, sino servir como acelerador de decodificacion especulativa (speculative decoding) sin perdida de calidad para el modelo mayor `noahqxs/qwen35-9b-paperforge-v2-mlx4`, especializado en tareas de codigo, LaTeX y contenido estructurado. Con aproximadamente 752 millones de parametros y un peso de unos 424 MB tras la cuantizacion a 4 bits, esta pensado para ejecutarse en Apple Silicon junto al modelo objetivo.

El modelo se apoya en la arquitectura Qwen3.5 y hereda su tokenizador y su configuracion de contexto del modelo base Qwen/Qwen3.5-0.8B. Al ser un draft model, su utilidad practica depende de emparejarlo con el modelo de 9B citado; por si solo puede generar texto, pero su proposito declarado es acelerar la inferencia del modelo grande en tareas de dominio PaperForge (codigo, LaTeX, salidas estructuradas), alcanzando segun el autor hasta unos 50+ tokens por segundo en esas tareas.

La relevancia de esta ficha es doble: por un lado documenta una tecnica concreta de optimizacion de inferencia en hardware de Apple; por otro, advierte de que se trata de un artefacto muy especializado, con cero descargas y sin datos publicados de idiomas ni de benchmarks, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5), modelo borrador para decodificacion especulativa |
| Parametros totales | 752.393.024 (segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B, no confirmada en la model card) |
| Tipos de cuantizacion | 4 bits (MLX); el repositorio contiene pesos safetensors en formato MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4 bits); tamano del repo 0.4 GB |

## Arquitectura y entrenamiento

El modelo es una instancia de Qwen3.5-0.8B adaptada como draft model para decodificacion especulativa. En este esquema, el modelo pequeno propone varios tokens candidatos que el modelo objetivo de 9B verifica en paralelo, aceptandolos o rechazandolos; el resultado es una aceleracion sin perdida de calidad respecto a la generacion del modelo grande. La model card indica que el borrador esta alineado al dominio PaperForge v2, es decir, entrenado o ajustado sobre un corpus de ese dominio para maximizar la tasa de aceptacion en tareas de codigo, LaTeX y salidas estructuradas.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la innovacion arquitectonica concreta mas alla de su rol como borrador; la model card unicamente menciona el formato MLX de 4 bits y el objetivo de aceleracion en Apple Silicon. La cuantizacion a 4 bits reduce el peso a unos 424 MB, lo que facilita mantener simultaneamente el borrador y el modelo objetivo en memoria unificada de equipos Apple.

## Capacidades

- Generacion de texto y conversacion (pipeline text-generation), aunque su calidad como modelo autonomo no esta documentada.
- Aceleracion por decodificacion especulativa del modelo `qwen35-9b-paperforge-v2-mlx4` en Apple Silicon.
- Enfoque de dominio en codigo, LaTeX y salidas estructuradas, segun el corpus PaperForge v2.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia local en Mac: emparejar este borrador con el modelo de 9B en MLX para elevar el throughput en tareas de codigo y LaTeX, aprovechando la verificacion paralela de tokens y la memoria unificada de Apple Silicon.
- Generacion de documentos cientificos con LaTeX: usar el par borrador-objetivo para redactar y completar fragmentos de LaTeX de forma mas rapida, ya que el borrador esta alineado al dominio PaperForge v2.
- Asistencia de codigo en el editor: integrar el par en un flujo local sobre macOS para autocompletado y generacion de funciones, donde la baja latencia del borrador reduce el tiempo por token percibido.
- Prototipado de pipelines de decodificacion especulativa: emplear este modelo como referencia para medir tasas de aceptacion y throughput en hardware Apple antes de desplegar variantes mayores.
- Procesamiento por lotes de salidas estructuradas: generar JSON, tablas o bloques de codigo en volumen sobre un Mac con memoria unificada suficiente, beneficiandose del menor coste por token del esquema especulativo.
- Evaluacion comparativa de tecnicas de aceleracion: usar el borrador como base para comparar MLX frente a otros runtimes (llama.cpp, vLLM) en terminos de velocidad y fidelidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento aportada por el autor es una velocidad de hasta aproximadamente 50+ tokens por segundo en tareas de codigo, LaTeX y estructuradas al emparejarlo con el modelo de 9B en Apple Silicon; no se especifica el hardware exacto ni la metodologia de medida.

## Requisitos de hardware

- VRAM/memoria: el borrador ocupa unos 424 MB en 4 bits; debe coexistir con el modelo objetivo de 9B, por lo que la memoria total requerida depende de la cuantizacion de este ultimo.
- Hardware objetivo: Apple Silicon con memoria unificada; el formato MLX esta disenado para GPU integradas de la serie M.
- GPU consumer: no esta pensado para GPUs NVIDIA; el runtime MLX no soporta CUDA. En Apple Silicon, equipos con 16 GB o mas de memoria unificada son el escenario natural para el par borrador-objetivo.
- Opciones de despliegue: MLX (libreria declarada en la model card); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: hasta aproximadamente 50+ tokens por segundo en tareas de dominio segun el autor; sin datos de latencia por token ni de tasa de aceptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaperForge v2 Draft (este) | 752 M | no disponible | Borrador especulativo 4 bits MLX | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B (base) | ~0.8 B | no disponible | Modelo generativo generalista | no disponible en esta ficha | Hugging Face |
| qwen35-9b-paperforge-v2-mlx4 | ~9 B | no disponible | Modelo objetivo del dominio PaperForge | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas opciones; la comparativa se limita a rol, tamano y licencia.

## Limitaciones y advertencias

- Modelo altamente especializado: su valor esta en emparejarlo con el modelo objetivo de 9B; como modelo autonomo su calidad no esta documentada.
- Sin datos de benchmarks, idiomas ni contexto declarados; no es posible verificar su comportamiento fuera del dominio PaperForge.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- Dependencia de MLX y Apple Silicon: no es desplegable en GPUs NVIDIA ni en la mayoria de entornos de servidor convencionales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; en decodificacion especulativa el modelo objetivo verifica los tokens, lo que mitiga el riesgo en ese modo, pero no en generacion autonoma.
- Sesgos: no documentados; al derivar de Qwen3.5-0.8B puede heredar los sesgos del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-0.8B y del modelo objetivo antes de un despliegue en produccion.
- Fecha de creacion en el repositorio (2026-12-09): verificar la vigencia y el estado de mantenimiento antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noahqxs/qwen35-0.8b-paperforge-v2-draft-mlx4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo objetivo citado: https://huggingface.co/noahqxs/qwen35-9b-paperforge-v2-mlx4
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
