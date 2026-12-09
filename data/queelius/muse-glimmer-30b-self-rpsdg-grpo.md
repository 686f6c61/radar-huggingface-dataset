# queelius/muse-glimmer-30b-self-rpsdg-grpo

## Resumen

Muse-Glimmer-30B Self-RPSDG + Balanced Offline GRPO es un ajuste fino del modelo multimodal `meta-models/Muse-Glimmer-30B` (29.776 millones de parametros) desarrollado por Alexander Richard Towell (`@queelius`) para la competicion WhiteCircle Halo, en la categoria `ft-meta`. El modelo se ha post-entrenado con una metodologia propia llamada Self-RPSDG (Reverse-Process Self-Distillation via Generation) combinada con un GRPO offline balanceado, sin emplear ningun modelo profesor externo. El objetivo declarado es mejorar el razonamiento simbolico, el calculo integral y el razonamiento abductivo en circuitos, tareas donde el modelo base rinde de forma notablemente inferior.

La relevancia del checkpoint radica en que, segun la model card, un modelo de 30B post-entrenado con esta receta supera en ciertas pruebas a modelos frontera cerrados como `openai/gpt-5.4-mini` y a un modelo de 671B como `deepseek/deepseek-v3.2` en tareas de circuitos abductivos. La arquitectura subyacente es la del modelo base (transformer multimodal de tipo image-text-to-text, con torre de texto y capacidades de vision), y el ajuste se aplica principalmente sobre la torre de texto mediante adaptadores LoRA.

El checkpoint se publica con licencia Apache-2.0, en formato safetensors bf16 fusionado, con un tamano de repositorio de 61,1 GB. No se han publicado datos sobre idiomas soportados ni sobre la longitud de contexto nativa del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (clase `MuseGlimmerForConditionalGeneration`), con torre de texto ajustada mediante LoRA |
| Parametros totales | 29.776.626.688 (aprox. 29,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la evaluacion se ejecuta con `--max-model-len 8192`) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16 fusionado) + adaptadores LoRA PEFT en `adapters/` |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-30B` (revision `1297fd7dfeac4598948a5d15886968435c81c2b7`), un transformer multimodal de tipo image-text-to-text. El post-entrenamiento se estructura en dos etapas: una primera fase de SFT con Self-RPSDG (adaptador LoRA `r=64, alpha=128`, aplicado solo a la torre de texto) y una segunda fase de GRPO offline balanceado sobre el modelo fusionado, con `loss_type: dapo` y `kl_beta: 0.04`. El entrenamiento se realizo en Modal con 1 GPU H200, atencion SDPA, batch efectivo de 32 y `max_grad_norm: 1.0`, sin picos de gradiente en bf16.

La innovacion principal es la receta Self-RPSDG, que genera datos de destilacion sin modelo profesor: el propio modelo produce trayectorias de razonamiento inverso que luego se filtran y se usan como senal de entrenamiento. El GRPO offline se aplica despues con un esquema de perdida DAPO y una penalizacion KL suave (0.04) para evitar el colapso de la politica. Los adaptadores se fusionan shard-by-shard en CPU mediante el script `merge_peft_adapters.py --streaming` del framework WhiteCircle Halo. El dataset de entrenamiento es `queelius/self-rpsdg-muse-glimmer-30b` (Apache-2.0).

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada imagen + texto, salida texto).
- Razonamiento matematico simbolico: calculo integral, integrales OOD y problemas de competicion.
- Razonamiento abductivo sobre circuitos: certificados estrictos, ambiguedad y extrapolacion.
- Modo de razonamiento configurable mediante `reasoning_effort` (la evaluacion usa `medium`).
- Soporte de plantilla de chat especifica (`muse-glimmer-reasoning-effort.jinja`) y parser de razonamiento `muse_glimmer` en vLLM.
- Capacidades conversacionales multi-turno (tag `conversational`).
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de audio ni de agentes multi-paso mas alla del razonamiento extendido.

## Casos de uso

- Resolucion de integrales y calculo simbolico asistido: el modelo esta especificamente post-entrenado para integrales OOD, con una mejora de +13,62 pp sobre el base en `ood_integrals`, por lo que encaja en asistentes de matematicas avanzadas o correccion automatica de ejercicios.
- Verificacion de circuitos y razonamiento abductivo: puede emitir certificados estrictos en tareas de circuitos (`circuits_test` strict cert 37,33% frente a 0,89% del base), util en herramientas de diagnostico o tutoria de logica digital.
- Evaluacion comparativa de recetas de post-entrenamiento: al publicar adaptadores separados por etapa (SFT y GRPO), sirve como referencia reproducible para investigadores que estudien Self-RPSDG o GRPO offline.
- Generacion de datos sinteticos de razonamiento: el pipeline Self-RPSDG puede reutilizarse para producir trayectorias de razonamiento inverso en dominios cientificos, con el checkpoint como generador.
- Asistente multimodal de documentacion tecnica: al ser image-text-to-text, puede procesar figuras, diagramas de circuitos o capturas de pizarras y razonar sobre ellas.
- Despliegue en investigacion con vLLM: la model card incluye un comando de servicio con vLLM 0.32.0 en 1 GPU H200/B200, lo que permite montar un endpoint compatible con OpenAI para experimentacion interna.
- Benchmarking de modelos frontera en dominios especializados: el checkpoint se ha usado para comparar contra `gpt-5.4-mini` y `deepseek-v3.2` en calculo y circuitos, por lo que puede integrarse en paneles de evaluacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (media ± desviacion estandar sobre semillas 42, 137 y 2026, `reasoning_effort = medium`, `max_tokens = 1600`):

| Arm | `ood_integrals` (142) | `ood_competition` (37) | `circuits_test` verdict | `circuits_test` strict cert | `circuits_extrap` verdict | `general_sanity_150` |
|---|---:|---:|---:|---:|---:|---:|
| Arm 0 Base (Muse-Glimmer-30B) | 68,54% ± 0,40% | 62,16% ± 2,70% | 21,33% ± 2,40% | 0,89% ± 0,77% | 6,30% ± 2,31% | 97,33% |
| Arm 1 Pure Offline GRPO | 70,42% ± 1,86% | 66,67% ± 4,13% | 56,00% ± 5,03% | 14,00% ± 2,00% | 12,22% ± 0,00% | 98,67% |
| Arm 2 v3 Self-RPSDG SFT | 73,48% ± 1,07% | 66,67% ± 1,56% | 66,67% ± 4,00% | 41,34% ± 4,16% | 34,81% ± 2,80% | 95,33% |
| Arm 3b Champion (este checkpoint) | 82,16% ± 1,07% | 79,28% ± 1,56% | 66,22% ± 2,53% | 37,33% ± 2,00% | 38,15% ± 2,79% | 95,33% |

Resultados adicionales declarados en la model card:

| Split / comparacion | Este checkpoint | Referencia |
|---|---:|---:|
| `fresh` (seed=999, 120 items) overall | 66,67% | Base 46,67% |
| `fresh` strict | 53,33% | Base 39,17% |
| `fresh` circuit strict certificates | 30,00% | Base 0,00% |
| OOD calculus vs `openai/gpt-5.4-mini` | 83,10% | 76,06% |
| Circuits vs `openai/gpt-5.4-mini` | 68,0% / 37,3% | 50,0% / 6,0% |
| Circuits abductivos vs `deepseek/deepseek-v3.2` (671B) | 68,0% / 37,3% | 16,0% / 0,0% |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 60 GB solo para pesos (29,8B x 2 bytes), mas overhead de activaciones y cache KV; en la practica requiere GPUs de 80 GB o mas para contexto de 8192 tokens.
- GPU recomendadas: H200 o B200 segun la propia model card (1 GPU); A100 80 GB como alternativa razonable para bf16.
- Cuantizacion: no se publican pesos GGUF ni AWQ/GPTQ, por lo que no hay una ruta oficial para consumer GPU (RTX 4090 de 24 GB no cabe en bf16 sin cuantizar).
- Despliegue: vLLM 0.32.0 (comando documentado con `--reasoning-parser muse_glimmer`, `--enable-prefix-caching` y plantilla de chat especifica); compatible con `transformers` para carga directa.
- Evaluacion: el autor usa `python -m rpsdg.eval` contra un endpoint compatible con OpenAI, con concurrencia 16 y sin tokens de API externos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Muse-Glimmer-30B Self-RPSDG + GRPO (este) | 29,8B | no disponible (eval. a 8192) | 82,16% OOD integrals; 37,33% strict cert circuitos | Apache-2.0 | Hugging Face |
| Muse-Glimmer-30B (base) | 29,8B | no disponible | 68,54% OOD integrals; 0,89% strict cert | Apache-2.0 | Hugging Face |
| `openai/gpt-5.4-mini` | no disponible | no disponible | 76,06% OOD calculus; 6,0% strict cert circuitos | propietaria | API OpenRouter |
| `deepseek/deepseek-v3.2` | 671B | no disponible | 16,0% / 0,0% en circuitos abductivos | no disponible | OpenRouter |

La comparativa se limita a los datos aportados por el autor; no se dispone de resultados independientes que permitan verificar estas cifras.

## Limitaciones y advertencias

- El modelo es un ajuste fino de investigacion para una competicion concreta; no hay validacion independiente de los benchmarks declarados.
- El `general_sanity_150` baja 2,0 pp respecto al base (95,33% frente a 97,33%), lo que sugiere una ligera perdida de rendimiento general tras el post-entrenamiento especializado.
- El checkpoint esta optimizado para calculo simbolico y circuitos; su comportamiento en tareas generales, codigo o conversacion abierta no se documenta.
- No se especifican idiomas soportados; la evaluacion parece centrada en ingles tecnico.
- No hay informacion sobre sesgos, alucinacion o robustez fuera de los dominios evaluados.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones de `meta-models/Muse-Glimmer-30B`.
- El repositorio incluye adaptadores LoRA separados por etapa; mezclar el checkpoint fusionado con los adaptadores sin seguir el procedimiento documentado puede producir resultados inconsistentes.
- El despliegue requiere hardware de gama alta (H200/B200 o A100 80 GB) y una plantilla de chat y parser de razonamiento especificos; sin ellos, el modo `reasoning_effort` puede no funcionar correctamente.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de replicaciones externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queelius/muse-glimmer-30b-self-rpsdg-grpo
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/queelius/self-rpsdg-muse-glimmer-30b
- Framework WhiteCircle Halo: https://github.com/whitecircle/halo
- Perfil del autor: https://huggingface.co/queelius
