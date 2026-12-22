# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja

## Resumen

`edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja` es un paquete todo-en-uno publicado por StudioYebisu-ship-it que adapta el modelo base `third-intelligence/edama-petit-0.1-31b-a3b` al roleplay de personajes en japones. Incluye el modelo fusionado en BF16 (12 shards, unos 59,57 GiB), dos adaptadores LoRA independientes (roleplay y novela japonesa, r=64, alpha=128, 93 modulos), una memoria condicional externa denominada EdamaEngramSidecar y un kit de creacion de LoRA de personaje para Google Colab.

El modelo base es un hibrido de 52 capas que combina Mamba-2, atencion y un MoE de 128 expertos, con 31,2B parametros totales y 3,2B activos, implementado como `NemotronHForCausalLM`. La relevancia practica del repositorio reside en que agrupa el modelo, los adaptadores, el sistema de memoria externa y las herramientas de ajuste en un unico lugar, con variantes cuantizadas publicadas aparte para entornos de 15 GiB de VRAM como la GPU T4 gratuita de Colab.

La ficha se centra en el repositorio de roleplay en BF16; los datos de cuantizacion y despliegue se refieren a los repositorios hermanos que el autor enlaza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido Mamba-2 + atencion + MoE de 128 expertos, 52 capas (`NemotronHForCausalLM`) |
| Parametros totales | 31,2B (modelo base); el recuento del repo no esta verificado |
| Parametros activos | 3,2B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El repo principal es BF16; los repositorios hermanos ofrecen GGUF (`TQ2_0-Ternary`, `MXFP4_MOE`, `Q4_0`, `Q8_0`), PyTorch `W4A8` (INT4 grupo 64 x FP8/INT8) y ternarizacion estricta `{-1, 0, +1}` |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 12 shards); GGUF en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo base combina capas Mamba-2 (SSM) con capas de atencion en un diseno hibrido de 52 capas, y sustituye las capas densas de alimentacion por un MoE de 128 expertos con 3,2B parametros activos sobre 31,2B totales. Esta configuracion reduce el coste de inferencia por token frente a un modelo denso del mismo tamano y explica que el autor pueda ofrecer ejecucion en 15 GiB de VRAM mediante cuantizacion agresiva.

Sobre el modelo base se aplicaron dos LoRA de rango 64 y alpha 128 (93 modulos cada una), fusionadas con pesos `rp:1.0 + novel:0.15`. El entrenamiento de la LoRA de roleplay uso `max_seq_len=2048` y 240 pasos; la perdida de validacion bajo de 2,5070 (perplejidad 12,27) en el paso 0 a 1,3870 (perplejidad 4,00) en el paso 240. La fusion en BF16 por streaming se valido con una perdida de 1,3884 (diferencia de 0,0003 respecto a la fusion en memoria), 93 tensores modificados (186 pares), `unmatched_keys=0` y una delta de Frobenius media de 1,0495. No se documentan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni el uso de RLHF o DPO.

El componente diferencial es `EdamaEngramSidecar`, una memoria condicional externa de 279.939.842 parametros (560,9 MB en BF16) que se acopla al modelo sin modificar sus pesos. Sobre ella actua `EngramEdit`, que permite inyectar conocimiento de ambientacion mediante edicion de LoRA. En la prueba con la configuracion de Serafina, `detached_probe_nll` paso de 1,8859 (probabilidad geometrica 0,1517) a 1,7130 (0,1803), con una deriva en el control irrelevante de solo +0,0007.

## Capacidades

- Generacion de texto conversacional en japones para roleplay de personajes, con turnos coherentes y cierre de frase.
- Generacion de prosa narrativa en japones mediante la LoRA de novela incluida.
- Memoria externa condicional (`EdamaEngramSidecar`) para recordar datos de ambientacion y frases caracteristicas del personaje.
- Edicion de conocimiento mediante `EngramEdit`, que permite inyectar lore nuevo sin reentrenar el modelo completo.
- Capacidad de razonamiento con modo de pensamiento (etiquetas think); en las pruebas, la proporcion de pensamiento en japones fue de 0,3333 en los turnos 1 y 2 y completa en el turno 3.
- Capacidades multilingues limitadas a japones e ingles; el ajuste reduce la mezcla de ingles que presentaba el modelo base.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Roleplay conversacional en japones: el modelo fusionado con la LoRA de roleplay mantiene 18 de 18 turnos con cierre de frase en la comparativa frente al base (16 de 18), con una longitud media de turno de 64,3 caracteres y diversidad de bigramas de 0,8583, por lo que es adecuado para dialogos de personaje en produccion.
- Creacion de personajes con memoria persistente: el `EdamaEngramSidecar` permite fijar frases y nombres propios del personaje (por ejemplo, el nombre de una joya o un lema) que el modelo recupera en consultas de un solo turno, algo que el modelo base y el fusionado sin Engram no logran.
- Edicion de lore sin reentrenamiento: `EngramEdit` permite inyectar ajustes de ambientacion sobre el sidecar y verificar el efecto con metricas de NLL antes de desplegar, lo que reduce el coste de iterar sobre la ficha de un personaje.
- Generacion de ficcion y novelas en japones: la LoRA de novela (`edama-novel-ja-lora`) se puede aplicar de forma independiente o combinada con la de roleplay, con pesos de mezcla ajustables (0,15 en la fusion publicada).
- Despliegue en entornos con poca VRAM: las variantes GGUF (`TQ2_0-Ternary` de 9,55 GiB, `MXFP4_MOE` de 16,39 GiB, `Q4_0` de 16,55 GiB) y `W4A8` (17,97 GiB) permiten ejecutar el modelo en una T4 de 15 GiB de Colab o en GPU de consumo.
- Prototipado de personajes en Colab: el kit incluye cuadernos `edama_character_lora_neon.ipynb` y `edama_base_vs_ft_showcase.ipynb` que automatizan la creacion de LoRA de personaje y la comparativa base frente a ajustado.
- Evaluacion de calidad de ajuste: los scripts de `kit/tests` y los informes de metricas (`training_metrics.json`, `engram_metrics.json`, `edit_report.json`) permiten reproducir las cifras de validacion antes de adoptar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas propias de ajuste y evaluacion:

| Metrica | Base | Modelo ajustado |
|---|---|---|
| Perdida de validacion (paso 240, LoRA RP) | no disponible | 1,3870 |
| Perplejidad de validacion (paso 240, LoRA RP) | no disponible | 4,00 |
| Perdida tras fusion BF16 por streaming | no disponible | 1,3884 |
| Turnos con cierre de frase (18 turnos, 6 escenarios) | 16/18 | 18/18 |
| Longitud media de turno (caracteres) | 106,4 | 64,3 |
| Diversidad de bigramas | 0,8481 | 0,8583 |
| Fugas o caracteres corruptos | 0 | 0 |
| `detached_probe_nll` (Engram) | 1,8859 | 1,7130 (tras `EngramEdit`) |
| Deriva en control irrelevante (`drift_vs_detached`) | no disponible | +0,0007 |

En la comparativa cualitativa, el modelo base producia mezclas de ingles (`browsを微かに`, `gauntletedの手で`, `wandering soul...`), listas numeradas rotas y activaciones espurias de etiquetas de tool call; el modelo ajustado elimina esos comportamientos. Queda como limitacion documentada que, con el modo think activado, parte del razonamiento de los turnos 1 y 2 permanece en ingles, y que en formato de roleplay libre la recuperacion de la frase caracteristica fue parcial (0 de 2 coincidencias exactas) frente a la recuperacion completa en formato de pregunta-respuesta de un solo turno.

## Requisitos de hardware

- El modelo fusionado en BF16 ocupa 59,57 GiB en 12 shards, por lo que requiere al menos 64 GB de VRAM o descarga en disco con carga por capas.
- Variante `W4A8` (INT4 grupo 64 x FP8/INT8): 17,97 GiB en 4 shards, disenada para GPU T4 de 15 GiB.
- Variante ternaria estricta `{-1, 0, +1}`: 11,14 GiB en 3 shards, con los 23 modulos MoE residentes en GPU.
- Variantes GGUF: `TQ2_0-Ternary` 9,55 GiB, `MXFP4_MOE` 16,39 GiB, `Q4_0` 16,55 GiB y `Q8_0` 30,92 GiB con KV en `A4W8`.
- El autor reporta una prueba de humo con limite duro de 16,0 GiB (`set_per_process_memory_fraction(16.0 / total_gib, 0)`), lo que confirma ejecucion en GPU de 16 GB.
- GPU recomendadas: T4 de 15 GiB (Colab) para cuantizados; A100 80 GB o H100 para BF16 completo. No se documentan requisitos para RTX 4090 ni otras GPU de consumo.
- Opciones de despliegue: `transformers` (formato nativo), llama.cpp o similar para los GGUF, y los cuadernos de Colab incluidos. No se documenta compatibilidad con vLLM, TGI u Ollama.
- No se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja | 31,2B totales / 3,2B activos | no disponible | Perplejidad 4,00 en validacion; 18/18 turnos cerrados | Apache 2.0 | Hugging Face, con cuadernos de Colab |
| edama-petit-0.1-31b-a3b (base) | 31,2B totales / 3,2B activos | no disponible | 16/18 turnos cerrados; mezcla de ingles y tool call espurio | Apache 2.0 | Hugging Face |
| edama-petit-0.1-31b-a3b-novel-ja | 31,2B totales / 3,2B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| edama-petit-0.1-31b-a3b-roleplay-ja-w4a8 | 31,2B totales / 3,2B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta orientado exclusivamente a japones e ingles; el rendimiento en castellano no esta documentado y no deberia asumirse.
- Con el modo think activado, parte del razonamiento intermedio puede permanecer en ingles (`think_jp_ratio=0.3333` en los turnos 1 y 2 de la evaluacion).
- En roleplay libre, la recuperacion de frases caracteristicas mediante Engram fue parcial (0 de 2 coincidencias exactas), aunque funciono en formato de pregunta-respuesta.
- El modelo base mostraba activaciones espurias de etiquetas de tool call; el ajuste las elimina en las pruebas realizadas, pero no hay garantia de que no reaparezcan en prompts fuera de distribucion.
- El repositorio ocupa 63,9 GB y el modelo BF16 59,57 GiB, lo que dificulta su despliegue sin cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribucion especificas del autor.
- El recuento de parametros del repositorio no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se documentan sesgos conocidos, riesgo de alucinacion medido ni evaluaciones de seguridad.
- La memoria Engram anade 279.939.842 parametros y requiere carga adicional de 560,9 MB en BF16, ademas de un flujo de edicion propio (`EngramEdit`) que no forma parte de `transformers`.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces

- Repositorio principal: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Variante GGUF de roleplay: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-gguf
- Variante W4A8 de roleplay: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-w4a8
- Variante ternaria de roleplay: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary
- Variante BF16 de novela: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja
- Variante GGUF de novela: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf
- Variante W4A8 de novela: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-w4a8
- Cuaderno de Colab para crear LoRA de personaje: https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja/blob/main/kit/colab/edama_character_lora_neon.ipynb
- Cuaderno de Colab con comparativa base frente a ajustado: https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja/blob/main/kit/colab/edama_base_vs_ft_showcase.ipynb
- Informe de comparativa base frente a ajustado: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja/blob/main/reports/base_vs_ft_showcase.md
