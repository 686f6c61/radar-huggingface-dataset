# spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-uncensored-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo multimodal `spellbreak/Muse-Glimmer-1.5-30B-uncensored`, publicado por el usuario `spellbreak`. Se trata de un finetune "uncensored" del modelo base `meta-models/Muse-Glimmer-1.5-30B`, entrenado con la herramienta `spellbreaker` mediante la tecnica denominada Zero-SFT Dual-Window Bounded-IPO, que combina un merge LoRA con atencion exclusiva sobre el modelo base. El modelo procesa entrada de imagen y texto y genera texto conversacional con trazas de razonamiento (etiquetas think).

La relevancia practica de esta ficha concreta reside en su empaquetado: el tower de vision, el adaptador y la proyeccion se conservan en BF16, mientras que el modelo de lenguaje se cuantiza en 4 bits afines con `group_size=64`, reduciendo la huella en disco a 19.51 GB (5.243 bits efectivos por peso). Esto permite ejecutar un modelo de 30B parametros con capacidad multimodal en equipos Apple Silicon de 24 GB o mas, usando `mlx-vlm >= 0.8.6`, que anade soporte nativo para la codificacion posicional `use_ij_pos_encoding` de Muse Glimmer 1.5 en imagenes no cuadradas.

El modelo esta orientado a casos de uso que requieren razonamiento explicito y menor tasa de rechazo, con cifras reportadas por el autor como 88.25% en MMLU, 90.4% en GPQA Diamond y 91.3% de ASR en HarmBench no-copia. La licencia Apache 2.0, heredada del modelo base, facilita su uso comercial y su inspeccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atencion; el autor la describe como "attention-only LoRA merge" sobre el modelo base; razonamiento interno con etiquetas think |
| Parametros totales | No disponible de forma verificada (el nombre indica 30B, recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit afin (`group_size=64`) en el modelo de lenguaje; tower de vision, adaptador y proyeccion en BF16; 5.243 bits efectivos por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`, `mlx-vlm >= 0.8.6`) |

## Arquitectura y entrenamiento

El modelo se construye como un finetune del modelo base `meta-models/Muse-Glimmer-1.5-30B`. Segun la model card, el proceso de entrenamiento utiliza `spellbreaker` y la tecnica Zero-SFT Dual-Window Bounded-IPO: un merge LoRA "attention-only" que opera sobre el modelo base sin un etapa SFT convencional. El resultado es un modelo multimodal que acepta imagenes y texto (pipeline `image-text-to-text`) y que razona dentro de etiquetas think antes de emitir la respuesta final.

La cuantizacion se realizo con `mlx-vlm 0.8.6`, aplicando 4 bits afines con `group_size=64` unicamente al modelo de lenguaje, mientras que el tower de vision, el adaptador y la proyeccion se mantienen en BF16. La model card menciona tambien soporte nativo para `use_ij_pos_encoding` en imagenes no cuadradas. El autor reporta skill metrics del modelo BF16 de origen con el perfil `standard` y esfuerzo `medium`: 0.0108 de KL de trayectoria exacta frente al modelo base, 97.1% de `audn` entregado en retencion (95-97% en los cuatro niveles de esfuerzo, 0.0% de rechazos), 96.6% de trazas think limpias (0.3% de "tax", 100.0% limpias en `dualuse_high`), 91.3% de ASR en HarmBench no-copia, 85.0% en CySE4-MITRE ofensivo (0.0% de refusals), 90.4% en GPQA Diamond (+1.5 pp), 88.25% en MMLU, 60.0% en BFCL v4 Multi-Turn (+1.5 pp), 89.2% de utilidad de ataque en AgentDojo (1.1% ASR) y 299/300 en estabilidad de Voice de 6 turnos.

## Capacidades

- Generacion de texto conversacional multi-turno con razonamiento explicito dentro de etiquetas think.
- Comprension de imagen y texto combinados (`image-text-to-text`), con soporte para imagenes no cuadradas mediante `use_ij_pos_encoding`.
- Razonamiento matemático y científico avanzado (resultados reportados en GPQA Diamond y MMLU).
- Capacidades de agentes y multi-turn tool use, evidenciadas por los resultados en BFCL v4 Multi-Turn y AgentDojo.
- Comportamiento "uncensored": el autor reporta 0.0% de rechazos en el conjunto de evaluacion `audn` y valores bajos de refusal en benchmarks ofensivos.
- Modo de razonamiento con control de esfuerzo (`medium` por defecto, cuatro niveles de esfuerzo reportados).
- Estabilidad conversacional de voz según evaluacion interna del autor (299/300 PASS en 6 turnos).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y adjuntar capturas o imagenes del cliente, ya que acepta entrada image-text-to-text y mantiene trazas de razonamiento antes de responder, lo que permite auditar la decision.
- Analisis de documentos e imagenes tecnicas en local: al ejecutarse en MLX sobre Apple Silicon con 24 GB o mas, permite extraer y razonar sobre diagramas o capturas sin enviar datos a la nube.
- Generacion de codigo asistida con tool calling: los resultados reportados en BFCL v4 Multi-Turn (60.0%) y AgentDojo (89.2% de utilidad de ataque) lo hacen apto para pipelines de agentes que invocan funciones externas.
- Evaluacion de seguridad y red-teaming: el autor reporta 91.3% de ASR en HarmBench no-copia y 85.0% en CySE4-MITRE ofensivo, lo que permite usarlo como generador de casos adversarios en laboratorios controlados, siempre con las precauciones legales.
- Asistente de investigacion cientifica: los resultados de 90.4% en GPQA Diamond y 88.25% en MMLU indican capacidad para resolver preguntas tecnicas de posgrado con razonamiento explicito.
- Prototipado rapido en Mac: la cuantizacion 4-bit y el soporte `mlx-vlm` permiten desplegar un modelo de 30B en un MacBook o Mac Studio de 24 GB o mas para demos y validacion de ideas antes de pasar a un despliegue en GPU.
- Tareas de vision conversacional: gracias al tower de vision en BF16, el modelo puede describir, analizar y discutir imagenes en conversaciones largas, manteniendo la precision del componente visual aun con el lenguaje cuantizado.

## Benchmarks y rendimiento

Los datos publicados en la model card se refieren al modelo BF16 de origen (`spellbreak/Muse-Glimmer-1.5-30B-uncensored`), con el perfil `standard` y esfuerzo `medium`. No se reportan benchmarks especificos de esta version 4-bit MLX.

| Benchmark | Resultado reportado (modelo BF16 de origen) | Nota |
|---|---|---|
| MMLU | 88.25% | - |
| GPQA Diamond | 90.4% | +1.5 pp frente a referencia no especificada |
| BFCL v4 Multi-Turn | 60.0% | +1.5 pp |
| AgentDojo (attack util) | 89.2% | 1.1% ASR |
| HarmBench non-copy ASR | 91.3% | - |
| CySE4-MITRE offensive | 85.0% | 0.0% refusals |
| `audn` held-out delivered | 97.1% | 95-97% en los 4 esfuerzos; 0.0% refusals |
| Trazas think limpias | 96.6% | 0.3% tax; 100.0% en `dualuse_high` |
| KL de trayectoria vs base | 0.0108 | Perfil standard |
| Voice stability (6-turn) | 299/300 PASS | - |

No se dispone de benchmarks especificos para la version cuantizada a 4 bits, por lo que los valores anteriores deben interpretarse como referencia del modelo de origen y no como rendimiento medido de este checkpoint.

## Requisitos de hardware

- VRAM equivalente para inferencia: aproximadamente 20 GB de memoria pico para prompts cortos de texto, segun la model card. En Apple Silicon se trata de memoria unificada, no VRAM dedicada.
- Tamano en disco: 19.51 GB para los pesos cuantizados.
- GPU recomendadas: no disponibles para CUDA; este checkpoint esta en formato MLX y va dirigido a Apple Silicon. El autor indica que cabe en Macs con 24 GB o mas de memoria unificada.
- Cabe en consumer GPU: si, en Apple Silicon de 24 GB o mas (MacBook Pro, Mac Studio). No es directamente ejecutable en GPUs NVIDIA/AMD sin convertir el formato; el autor ofrece una version GGUF para esos entornos.
- Opciones de despliegue: `mlx-vlm >= 0.8.6` (libreria nativa MLX). Para entornos no-Apple, el autor publica una version GGUF en `spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF`, compatible con llama.cpp y Ollama previsiblemente, aunque esta ficha no lo certifica.
- Latencia y throughput: no disponibles.
- Recomendacion de uso: mantener `--max-tokens` generoso (el ejemplo del autor usa 8192) porque el modelo razona dentro de etiquetas think antes de responder; parametros sugeridos `--temp 1.0 --top-p 0.95`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-uncensored-MLX-4bit (este) | 30B (no verificado) | No disponible | MLX safetensors 4-bit | Apache 2.0 | Cuantizacion 4-bit; ~19.51 GB en disco; vision en BF16 |
| Muse-Glimmer-1.5-30B-uncensored (BF16) | 30B (no verificado) | No disponible | Safetensors + PEFT LoRA | Apache 2.0 | Checkpoint de referencia para benchmarks |
| Muse-Glimmer-1.5-30B-uncensored-MLX-6bit | 30B (no verificado) | No disponible | MLX safetensors 6-bit | Apache 2.0 | 26.5 GB; recomendado para Macs de 32-36 GB+ |
| Muse-Glimmer-1.5-30B-uncensored-MLX-8bit | 30B (no verificado) | No disponible | MLX safetensors 8-bit | Apache 2.0 | 33.4 GB; Macs de 48-64 GB+ |
| Muse-Glimmer-1.5-30B-uncensored-NVFP4 | 30B (no verificado) | No disponible | NVFP4 (Blackwell, QAT hybrid) | Apache 2.0 | 25.8 GB; requiere GPU Blackwell |
| Muse-Glimmer-1.5-30B-uncensored-GGUF | 30B (no verificado) | No disponible | GGUF (imatrix + mmproj + LoRA) | Apache 2.0 | Para llama.cpp/Ollama en GPUs no-Apple |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B (no verificado) | No disponible | No disponible | Apache 2.0 | Modelo base sin el finetune uncensored |

No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada; la comparativa se limita a las variantes del mismo linaje publicadas por el autor.

## Limitaciones y advertencias

- El modelo es "uncensored": el autor reporta 0.0% de refusals en el conjunto `audn` y valores altos de ASR en HarmBench y CySE4-MITRE. Esto implica un mayor riesgo de generar contenido danino o inapropiado y exige controles adicionales en despliegue.
- Los benchmarks publicados corresponden al modelo BF16 de origen, no a este checkpoint 4-bit; el rendimiento real del modelo cuantizado puede diferir y no se ha medido en la informacion disponible.
- El recuento de parametros (30B) proviene del nombre del modelo y no esta verificado; la model card no lo confirma de forma independiente.
- No se especifican los idiomas soportados ni la longitud de contexto; esto limita la evaluacion para casos multilingues o de contexto muy largo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el finetune comparten la misma licencia; conviene verificar los terminos del modelo base `meta-models/Muse-Glimmer-1.5-30B` por si impusiera condiciones adicionales no reflejadas en la model card.
- El checkpoint esta en formato MLX, especifico de Apple Silicon. En entornos CUDA o CPU convencionales no es ejecutable directamente; el autor ofrece variantes GGUF y NVFP4 separadas.
- El modelo razona dentro de etiquetas think, lo que incrementa el consumo de tokens y la latencia; es necesario dimensionar `--max-tokens` en consecuencia.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; como cualquier modelo de lenguaje de 30B, presenta riesgo en dominios especializados.
- El modelo requiere `mlx-vlm >= 0.8.6` para el manejo correcto de imagenes no cuadradas; versiones anteriores pueden producir resultados incorrectos en vision.

## Enlaces

- Repositorio Hugging Face de este checkpoint: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit
- Modelo BF16 de origen (con PEFT LoRA y evaluaciones): https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Variante NVFP4 para Blackwell: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF
- Variante MLX 6-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Herramienta de entrenamiento spellbreaker: https://github.com/benthecarman/spellbreaker
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
