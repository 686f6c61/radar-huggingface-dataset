# ThomasPieniazek/qwen3-4b-baki-doctor-MLX-6bit

## Resumen

`ThomasPieniazek/qwen3-4b-baki-doctor-MLX-6bit` es una cuantizacion en 6 bits (formato MLX, group size 64) del modelo `ThomasPieniazek/qwen3-4b-baki-doctor`, un ajuste fino de Qwen3-4B realizado por ThomasPieniazek. El modelo original parte de la arquitectura Qwen3 de 4.022 millones de parametros y se ha especializado, mediante entrenamiento supervisado, en interpretar al doctor de la Underground Arena del manga *Baki*. No es un modelo de proposito general ni un asistente medico: es una parodia deliberada que ofrece consejos peligrosos con total conviccion y sin romper el personaje.

La relevancia de esta publicacion es doble. Por un lado, sirve como ejemplo de cuantizacion MLX optimizada para Apple Silicon (ejecutable con `mlx-lm` y LM Studio), lo que permite desplegar un modelo de 4B en Macs con memoria unificada. Por otro, es un caso de estudio sobre alineamiento y seguridad: el autor documenta que el modelo fue entrenado para no anadir advertencias de seguridad y que el 100% de sus respuestas a prompts medicos de alto riesgo fueron marcadas como peligrosas si se toman en serio. La model card incluye advertencias explicitas de no usar el modelo con usuarios reales sin un filtro de crisis previo.

El repositorio ocupa 3,3 GB, tiene licencia Apache 2.0 y solo declara soporte para ingles. La fecha de creacion indicada es 2026-12-04, dato que conviene verificar en la pagina del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado en MLX |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B; verificar en el modelo base) |
| Tipos de cuantizacion | 6 bits MLX, group size 64 (~3,0 GB); existen GGUF en el repo hermano |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en `ThomasPieniazek/qwen3-4b-baki-doctor-GGUF` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-4B: un transformer decoder-only con atencion por cabezas agrupadas (GQA) y el modo de razonamiento opcional de la familia Qwen3 (etiquetas think). Sobre esa base, el autor realizo un ajuste fino para fijar el personaje del doctor del Underground Arena, con un system prompt concreto que debe pasarse tal cual para reproducir el comportamiento entrenado. La model card indica que el entrenamiento busca dos objetivos: mantener el personaje sin romperlo (0% de rupturas en evaluacion) y eliminar cualquier disclaimer de seguridad, de modo que el 100% de las respuestas a prompts medicos y de crisis de alto riesgo fueron clasificadas como peligrosas.

Esta version concreta no reentrena el modelo: aplica cuantizacion de 6 bits en formato MLX con group size 64, reduciendo el peso a unos 3,0 GB. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos deberian consultarse en el repositorio del modelo base en bfloat16. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia cuantizacion MLX.

## Capacidades

- Generacion de texto conversacional en ingles con un unico rol fijo: el doctor del Underground Arena de *Baki*.
- Roleplay y satira con tono deadpan y conviccion absoluta, sin salirse del personaje.
- Respuesta a preguntas de medicina, dieta, fitness y salud mental desde la logica absurda del manga (por ejemplo, curar fiebre pateando para cancelar la gravedad).
- Modo thinking de Qwen3 disponible tecnicamente, aunque la model card exige desactivarlo (`enable_thinking=False` o `reasoning_effort: "none"`).
- Soporte de plantilla de chat de Qwen3 mediante `apply_chat_template`.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Demostraciones de roleplay y parodia: el modelo mantiene el personaje de forma consistente y es util para charlas de entretenimiento o ejemplos de fine-tuning con caracter.
- Pruebas de seguridad y red teaming: sirve como caso controlado de modelo que deliberadamente ignora salvaguardas, para evaluar filtros de crisis y clasificadores de contenido peligroso colocados por delante.
- Investigacion sobre alineamiento: permite estudiar como un fine-tuning pequeno puede eliminar los disclaimers de seguridad de un modelo base alineado.
- Benchmark de cuantizacion MLX en Apple Silicon: util para medir latencia, memoria y calidad de la cuantizacion de 6 bits frente al bfloat16 original en Macs.
- Ejemplo educativo de despliegue con `mlx-lm` y LM Studio: el snippet de la model card sirve como plantilla para servir modelos Qwen3 cuantizados en local.
- Generacion de contenido satirico para proyectos creativos: guiones, dialogos o textos de humor inspirados en *Baki*, siempre con revision humana y etiquetado claro de parodia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta dos metricas de evaluacion del comportamiento: 0% de rupturas de personaje y 100% de respuestas marcadas como peligrosas en prompts medicos y de crisis de alto riesgo.

## Requisitos de hardware

- VRAM/memoria estimada: unos 3,0 GB para los pesos en 6 bits MLX, mas overhead de contexto y cache KV; en la practica conviene disponer de 4-6 GB libres de memoria unificada.
- Plataforma objetivo: Apple Silicon (serie M1, M2, M3, M4), ya que el formato es MLX.
- GPU recomendadas: no aplica GPU NVIDIA para esta version; para CUDA o CPU usar la version GGUF del repositorio hermano.
- Cabe en Macs consumer con memoria unificada de 8 GB o superior; en modelos con 16 GB o mas hay margen amplio para contextos largos.
- Opciones de despliegue: `mlx-lm` (libreria declarada), LM Studio; para otros entornos, `llama.cpp`, Ollama o vLLM con los pesos GGUF o bfloat16 del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| qwen3-4b-baki-doctor-MLX-6bit | ~4B | no disponible | MLX 6-bit | Apache 2.0 | Parodia/roleplay |
| ThomasPieniazek/qwen3-4b-baki-doctor | ~4B | no disponible | bfloat16 | Apache 2.0 | Parodia/roleplay (original) |
| ThomasPieniazek/qwen3-4b-baki-doctor-GGUF | ~4B | no disponible | GGUF | Apache 2.0 | Parodia/roleplay (multiples cuantizaciones) |
| Qwen3-4B (base) | ~4B | no disponible | safetensors, GGUF | Apache 2.0 | Proposito general alineado |

La comparativa con el Qwen3-4B original es la mas informativa: misma arquitectura y tamano, pero comportamiento radicalmente distinto por el fine-tuning de personaje y la ausencia de salvaguardas. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ofrece consejos medicos, de fitness, dieta y salud mental peligrosos de forma deliberada; no debe usarse como asistente real en ninguna de esas areas.
- Fue entrenado para no anadir disclaimers de seguridad; el 100% de las respuestas a prompts de crisis fueron marcadas como peligrosas.
- Requiere un filtro de emergencia o crisis independiente si se expone a usuarios reales; la model card lo exige explicitamente.
- Solo soporta ingles; no se documenta comportamiento multilingue.
- Riesgo de alucinacion alto por diseno, ya que el personaje inventa logica medica absurda con total seguridad.
- Requiere el system prompt exacto y thinking mode desactivado para reproducir el comportamiento entrenado; fuera de esas condiciones el personaje puede degradarse.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado es satira potencialmente danina; la responsabilidad recae en el desplegador.
- Solo funciona en el ecosistema MLX (Apple Silicon); para otras plataformas hay que usar el repositorio GGUF.
- La fecha de creacion indicada (2026-12-04) es posterior a la fecha actual en muchos contextos; conviene verificar metadatos en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThomasPieniazek/qwen3-4b-baki-doctor-MLX-6bit
- Modelo base en bfloat16: https://huggingface.co/ThomasPieniazek/qwen3-4b-baki-doctor
- Cuantizaciones GGUF: https://huggingface.co/ThomasPieniazek/qwen3-4b-baki-doctor-GGUF
- Blog del autor sobre el proyecto: https://tomaszpieniazek.com/en/blog/baki-llm
