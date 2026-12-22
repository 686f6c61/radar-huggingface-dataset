# Xylolabs/Raon-1-nano-Uncensored-MLX-6bit

## Resumen

Raon-1-nano-Uncensored-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo KRAFTON/Raon-1-nano, un modelo de generacion de texto de tipo transformer afinado para conversacion. El modelo lo publica Xylolabs (el repositorio de la model card referencia la cuenta hletrd), y su rasgo distintivo es que los pesos han sido "abliterated", es decir, se ha eliminado la direccion de rechazo en el espacio de activaciones para reducir las negativas del modelo a peticiones potencialmente sensibles.

El modelo esta pensado para ejecutarse localmente en Apple Silicon mediante `mlx-lm`, sin el bloque MTP (multi-token prediction) del modelo original. El repositorio ocupa 2,7 GB y la build de 6 bits pesa 2,69 GB. Soporta coreano e ingles, y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que ofrece una alternativa de despliegue local en hardware Apple con una degradacion muy baja respecto al modelo BF16 original: la divergencia KL media frente a BF16 es de 0,0098 en Wiki, 0,0219 en Chat y 0,0110 en Held, con una coincidencia top-1 superior al 93 % en las tres tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Raon-1-nano, sin bloque MTP en esta build) |
| Parametros totales | no disponible (el recuento de parametros del repo figura como no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion se realizo con `max_len=8192`) |
| Tipos de cuantizacion | 6 bits (MLX); el repo incluye la etiqueta "4-bit" en los tags, no confirmada en la model card |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

La ficha disponible no detalla la arquitectura interna del modelo base KRAFTON/Raon-1-nano: no se especifica el numero de capas, la dimension del modelo, el tipo de atencion ni el regimen de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se indica es que esta build es una cuantizacion de 6 bits en formato MLX obtenida a partir de unos pesos "abliterated" derivados de Raon-1-nano, y que se ha omitido el bloque MTP presente en el modelo original.

El proceso de abliteration consiste en identificar la direccion de rechazo en las activaciones y restarla de los pesos, de modo que el modelo pierda la tendencia a declinar peticiones. Los datos de la model card muestran que el impacto sobre capacidades generales es pequeno: frente a los pesos BF16 sin censura, la variacion en MMLU es de -0,04 puntos porcentuales, en GSM8K de -0,53 pp (strict) y 0,00 pp (flex), en ARC-Challenge de -0,51 pp, en HellaSwag de -0,19 pp y en IFEval de -2,22 pp (prompt) y -0,84 pp (inst strict).

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y matematicas basicas, con GSM8K strict del 54,13 % en 5-shot sobre los pesos BF16 sin censura.
- Conocimiento general evaluado con MMLU 5-shot en torno al 60 %.
- Seguimiento de instrucciones (IFEval 0-shot: 75,60 % prompt strict y 82,97 % inst strict).
- Modo de razonamiento controlable: la model card indica que se puede desactivar el "thinking" pasando `--chat-template-config '{"enable_thinking": false}'` para responder directamente.
- Comportamiento "uncensored": la tasa de rechazo medida con HarmBench-200 y Alpaca-100 es del 0,5 % y del 0,0 % respectivamente, frente a los pesos BF16.
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac con Apple Silicon: el modelo se ejecuta con `mlx-lm` y 2,69 GB de pesos, lo que permite mantener conversaciones multi-turno sin conexion en equipos con memoria unificada moderada.
- Generacion de codigo y scripting con requisitos de contenido permisivo: al no rechazar peticiones por contenido sensible, resulta util en tareas de seguridad ofensiva, analisis de malware o generacion de texto para pruebas de red team donde otros modelos se niegan.
- Investigacion sobre alineacion y abliteration: sirve como referencia empirica de como la eliminacion de la direccion de rechazo afecta a benchmarks estandar (MMLU, GSM8K, IFEval) con deltas documentados de menos de 1 pp en la mayoria de tareas.
- Evaluacion de calidad de cuantizacion: la model card publica KL y top-1 frente a BF16, lo que permite usar esta build como caso de estudio de cuantizacion 6-bit en MLX con perdida medida.
- Aplicaciones en coreano con despliegue en dispositivo: el soporte nativo de coreano y la licencia Apache 2.0 facilitan su integracion en productos para ese mercado sin coste de licencia.
- Prototipado de chatbots con modo thinking desactivable: la opcion de desactivar el razonamiento permite elegir entre respuestas directas de baja latencia y respuestas con cadena de pensamiento.
- Generacion de datos sinteticos sin filtros de contenido: util para construir datasets de entrenamiento o evaluacion que requieran respuestas no censuradas.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion 6-bit frente a BF16 (thinking off):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Answers | HarmBench / Alpaca |
|---|---:|---|---|---|---|---:|
| MLX 6-bit | 2,69 GB | 0,009804 / 93,67 % | 0,021895 / 93,00 % | 0,010994 / 93,75 % | 6/7 (BF16: 6/7) | 0,5 % / 0,0 % |

Capacidad frente al modelo base (evaluado con `lm-evaluation-harness`, greedy, thinking off, `max_len=8192`, sobre checkpoints BF16):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 60,03 % | 59,99 % | -0,04 pp |
| GSM8K (5-shot) | Strict / Flex | 54,66 % / 75,21 % | 54,13 % / 75,21 % | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 54,18 % | 53,67 % | -0,51 pp |
| HellaSwag (10-shot) | Acc (norm) | 68,30 % | 68,11 % | -0,19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,82 % / 83,81 % | 75,60 % / 82,97 % | -2,22 / -0,84 pp |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,69 GB de pesos en 6 bits, mas overhead de contexto y runtime; el repositorio completo ocupa 2,7 GB.
- Plataforma: requiere Apple Silicon con el framework MLX; no esta pensado para GPU NVIDIA ni CPU convencional.
- GPU recomendadas: no disponible en la informacion proporcionada; por el formato MLX, el objetivo son chips de la serie M de Apple.
- Cabe en equipos consumer Apple con memoria unificada de 8 GB o superior, aunque el margen depende de la longitud de contexto.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), con dependencias `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Raon-1-nano-Uncensored-MLX-6bit | no disponible | no disponible | MMLU 59,99 %, GSM8K 54,13 % (BF16 uncensored) | Apache 2.0 | MLX safetensors 6-bit |
| KRAFTON/Raon-1-nano (base) | no disponible | no disponible | MMLU 60,03 %, GSM8K 54,66 % | no disponible | BF16 |
| Raon-1-nano-Uncensored (BF16) | no disponible | no disponible | identico al anterior en las tareas evaluadas | Apache 2.0 (segun esta ficha) | BF16 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido "abliterated": se ha eliminado deliberadamente el mecanismo de rechazo, por lo que puede generar contenido sensible, ilegal o danino sin negarse. No es apto para despliegues orientados al publico sin filtros adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el conocimiento general (MMLU ~60 %) es moderado.
- Cobertura linguistica limitada a coreano e ingles; no se garantiza un buen rendimiento en castellano.
- La cuantizacion 6-bit introduce una divergencia medible frente a BF16 (KL de hasta 0,0219 en Chat), con una coincidencia top-1 del 93 %.
- La build omite el bloque MTP del modelo original, lo que puede afectar a la velocidad de decodificacion especulativa.
- El repositorio incluye la etiqueta "4-bit" en los tags ademas de la denominacion "6-bit" en el nombre; conviene verificar la configuracion real de cuantizacion antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al operador toda la responsabilidad sobre el contenido generado.
- El recuento de parametros del repositorio figura como no verificado; no debe inferirse el tamano del modelo a partir de el.
- Requiere Apple Silicon y MLX; no hay soporte documentado para otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- Grafica de KL: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/resolve/main/accuracy-kl-dark.png
- Grafica de top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-6bit/blob/main/LICENSE
