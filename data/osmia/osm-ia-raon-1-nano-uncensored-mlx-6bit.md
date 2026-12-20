# OSMIA/OSM-IA-Raon-1-nano-Uncensored-MLX-6bit

## Resumen

OSM-IA-Raon-1-nano-Uncensored-MLX-6bit es una cuantizacion en 6 bits para el framework MLX (Apple Silicon) del modelo KRAFTON/Raon-1-nano, a la que se ha aplicado una tecnica de "abliteration" para eliminar los mecanismos de rechazo. El modelo lo publica OSMIA como re-subida de hletrd/Raon-1-nano-Uncensored-MLX-6bit, y esta pensado para ejecutarse en `mlx-lm` sobre hardware de Apple.

La relevancia de esta ficha radica en que ofrece una variante sin censura de un modelo pequeno orientado a conversacion y generacion de texto, con soporte para coreano e ingles, cuantizada para reducir el peso del repositorio a 2,69 GB y facilitar la inferencia local en equipos con memoria unificada. La model card incluye mediciones de divergencia KL y de agresion de rechazo (HarmBench-200 y Alpaca-100) frente a los pesos BF16 originales, lo que permite evaluar el coste de la abliteration.

No se dispone de datos publicados sobre arquitectura interna, numero de parametros ni longitud de contexto del modelo base en la informacion proporcionada; el recuento de parametros aparece sin verificar y no debe usarse para inferir tamano de pesos ni VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones usan `max_len=8192`) |
| Tipos de cuantizacion | 6 bits (MLX); la etiqueta del repo indica tambien 4-bit |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 2,7 GB (build de 2,69 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo base KRAFTON/Raon-1-nano (tipo de transformer, atencion, capas, dimensiones). Lo que si se documenta es el proceso de derivacion: se parte de los pesos BF16 de Raon-1-nano, se aplica abliteration para suprimir el comportamiento de rechazo y se cuantiza a 6 bits en formato MLX para `mlx-lm`, eliminando el bloque MTP (multi-token prediction). El resultado se evalua contra los pesos BF16 originales mediante divergencia KL y acuerdo top-1 en tres conjuntos (Wiki, Chat y Held), con valores de KL de 0,009804, 0,021895 y 0,010994 respectivamente, y acuerdos top-1 del 93,67 %, 93,00 % y 93,75 %.

La model card tambien reporta comparativas de capacidad entre el base BF16 y los pesos sin censura BF16 usando `lm-evaluation-harness` en modo greedy, con thinking desactivado y `max_len=8192`. Las diferencias son pequenas en tareas de conocimiento y razonamiento (MMLU -0,04 pp, GSM8K -0,53 pp en strict, ARC-Challenge -0,51 pp, HellaSwag -0,19 pp) y algo mayores en seguimiento de instrucciones (IFEval -2,22 pp en prompt strict, -0,84 pp en inst strict). No se documenta el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Razonamiento y matematicas basicas, segun los resultados de MMLU y GSM8K reportados.
- Seguimiento de instrucciones (IFEval) con calidad cercana al modelo base.
- Modo "thinking" configurable: la model card indica que se puede desactivar con `--chat-template-config '{"enable_thinking": false}'` para responder directamente.
- Comportamiento sin censura: las tasas de rechazo medidas son del 0,5 % en HarmBench-200 y del 0,0 % en Alpaca-100.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con `mlx-lm` sobre Apple Silicon, apropiado para prototipos y uso personal en equipos con memoria unificada, gracias a su peso de 2,69 GB en 6 bits.
- Generacion de texto en coreano e ingles: util para aplicaciones bilingues de redaccion o resumen donde el soporte de ambos idiomas es requisito.
- Evaluacion de tecnicas de abliteration: los datos de KL, top-1 y tasas de rechazo permiten comparar el impacto de eliminar la censura frente al modelo base.
- Investigacion sobre seguridad y alineacion: las metricas de HarmBench-200 y Alpaca-100 sirven para estudiar el equilibrio entre utilidad y rechazo en modelos pequenos.
- Despliegue en pipelines de generacion de texto con requisitos de baja huella de memoria: el formato MLX 6-bit reduce el peso y permite cargar el modelo en equipos consumer con memoria unificada.
- Base para fine-tuning o adaptacion en dominios concretos: al estar bajo Apache 2.0 y en safetensors, se puede partir de estos pesos para ajustes posteriores con `mlx-lm` o convertir a otros formatos.

## Benchmarks y rendimiento

Resultados de capacidad reportados en la model card (evaluados con `lm-evaluation-harness`, greedy, thinking off, `max_len=8192`, sobre checkpoints BF16):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 60,03 % | 59,99 % | -0,04 pp |
| GSM8K (5-shot) | Strict / Flex | 54,66 % / 75,21 % | 54,13 % / 75,21 % | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 54,18 % | 53,67 % | -0,51 pp |
| HellaSwag (10-shot) | Acc (norm) | 68,30 % | 68,11 % | -0,19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,82 % / 83,81 % | 75,60 % / 82,97 % | -2,22 / -0,84 pp |

Fidelidad de la cuantizacion MLX 6-bit frente a BF16:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas | HB / Alp |
|---|---:|---|---|---|---|---:|
| MLX 6-bit | 2,69 GB | 0,009804 / 93,67 % | 0,021895 / 93,00 % | 0,010994 / 93,75 % | 6/7 (BF16: 6/7) | 0,5 % / 0,0 % |

## Requisitos de hardware

- VRAM/memoria: el build MLX 6-bit ocupa 2,69 GB en disco; la memoria necesaria para inferencia no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible; el modelo esta en formato MLX, orientado a Apple Silicon (memoria unificada).
- Compatibilidad con GPU consumer: no disponible para GPUs NVIDIA/AMD; en Apple Silicon depende del chip y de la memoria unificada disponible.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), con dependencias `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.2`. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion proporcionada. Como referencia interna, la model card compara el modelo sin censura con su base KRAFTON/Raon-1-nano en BF16 (ver tabla de benchmarks), pero no con alternativas externas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OSM-IA-Raon-1-nano-Uncensored-MLX-6bit | no disponible | no disponible | Apache 2.0 | MLX safetensors | 6-bit, abliterated |
| KRAFTON/Raon-1-nano | no disponible | no disponible | no disponible | BF16 | modelo base |
| hletrd/Raon-1-nano-Uncensored-MLX-6bit | no disponible | no disponible | Apache 2.0 | MLX safetensors | origen de esta re-subida |

## Limitaciones y advertencias

- La abliteration elimina el rechazo, lo que puede producir contenido inapropiado o danino; no es adecuado para despliegues publicos sin filtros adicionales.
- Las tasas de rechazo de 0,5 % (HarmBench-200) y 0,0 % (Alpaca-100) implican que el modelo apenas se niega a peticiones, incluidas potencialmente daninas.
- Riesgo de alucinacion: no se han publicado mediciones especificas; el modelo base obtiene 60,03 % en MMLU, lo que indica limitaciones de conocimiento.
- Idiomas: solo coreano e ingles; no hay soporte documentado para castellano ni otros idiomas.
- Contexto: no se documenta la longitud de contexto del modelo; las evaluaciones usan `max_len=8192`, pero no confirma el limite real.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base KRAFTON/Raon-1-nano debe verificarse por si impone condiciones adicionales.
- Requiere Apple Silicon y `mlx-lm`; no es directamente desplegable en GPUs NVIDIA sin conversion previa.
- La etiqueta del repositorio indica "4-bit" mientras que el nombre y la model card indican 6-bit; conviene verificar la configuracion real de cuantizacion antes de usar.
- El recuento de parametros figura sin verificar; no debe usarse para estimar VRAM ni tamano de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Raon-1-nano-Uncensored-MLX-6bit
- Origen de la re-subida: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Discord del autor: https://discord.gg/hKrYsatX9X
- BENCHMARKS.md: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- Grafica de KL: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/resolve/main/accuracy-kl-dark.png
- Grafica de top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/resolve/main/accuracy-top1-dark.png
