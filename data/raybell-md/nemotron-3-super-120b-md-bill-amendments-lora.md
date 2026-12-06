# raybell-md/nemotron-3-super-120b-md-bill-amendments-lora

## Resumen

El repositorio `raybell-md/nemotron-3-super-120b-md-bill-amendments-lora` contiene un adaptador LoRA de PEFT entrenado sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`, un modelo de mezcla de expertos (MoE) de 120 mil millones de parametros totales y 12 mil millones activos con capas Mamba-2 combinadas con atencion. El adaptador esta especializado en una tarea muy concreta: generar el texto consolidado de un proyecto de ley de la Asamblea General de Maryland a partir de su version original y las enmiendas de comite o de pleno adoptadas, respetando el formato del Department of Legislative Services (DLS).

El modelo resuelve un problema de edicion de texto juridico estructurado: aplicar enmiendas legislativas de forma fiel y con el formato oficial. El autor lo entrena con NVIDIA NeMo AutoModel 26.10 sobre 8 GPU H200 en poco mas de 21 minutos, usando un split temporal estricto (entrenamiento 2017rs-2024rs, validacion 2025rs, test 2026rs retenido). Sobre 40 proyectos no vistos de la sesion 2026rs, el adaptador reduce la perdida de entropia cruzada de 0,1371 a 0,0209 (-84,8 %) y la perplejidad de 1,1470 a 1,0211.

Es relevante como ejemplo de especializacion eficiente: un LoRA de rango 32 sobre un modelo MoE grande consigue una mejora drastica en una tarea de dominio muy especifico con un coste de entrenamiento minimo. La licencia MIT y el caracter de investigacion del adaptador lo hacen accesible, aunque su utilidad quede acotada al ambito legislativo de Maryland en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre MoE hibrido Mamba-2 + atencion (Nemotron-3 Super) |
| Parametros totales | 120B en el modelo base; el adaptador LoRA ocupa 0,2 GB |
| Parametros activos | 12B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT); el base en BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `NVIDIA-Nemotron-3-Super-120B-A12B-BF16`, un transformer MoE hibrido que combina capas Mamba-2 con mecanismos de atencion, con 120B parametros totales y 12B activos por token. El LoRA usa `dim=32` (rango 32) y `alpha=64`, excluyendo los modulos `*.out_proj` del entrenamiento. Se entreno con el framework `nvcr.io/nvidia/nemo-automodel:26.10` en modo FSDP2 con paralelismo de expertos `EP=8` y checkpointing de activaciones, sobre 8 GPU NVIDIA H200 con 1,13 TB de HBM3e en total; el entrenamiento completo duro 21 minutos y 26 segundos.

Los datos provienen del dataset `stateofmaryland/general-assembly-bill-amendments`. El split es temporal: 5.073 proyectos emparejados completos de las sesiones 2017rs-2024rs (con limite de 24.000 caracteres) para entrenamiento, 128 proyectos de 2025rs para validacion (perdida final 0,0221) y 40 proyectos de 2026rs retenidos para test. Se uso el optimizador AdamW con tasa de aprendizaje 2e-5 y decaimiento coseno hasta 2e-6, tamano de lote global 32, 159 pasos en una sola epoca. La evaluacion se hace con perdida de entropia cruzada solo sobre tokens del asistente, sobre 92.274 tokens objetivo.

## Capacidades

- Generacion de texto juridico estructurado: aplica enmiendas de comite o de pleno a proyectos de ley y produce el texto consolidado en formato DLS.
- Edicion de texto con fidelidad a un formato oficial (numeracion, sangria, marcado de texto nuevo y eliminado).
- Especializacion en dominio legislativo: vocabulario y convenciones de la Asamblea General de Maryland.
- Trabajo en ingles unicamente.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidad multilingue: no disponible (solo ingles declarado).

## Casos de uso

- Automatizacion de la consolidacion de enmiendas legislativas: dado un proyecto de ley de Maryland y sus enmiendas adoptadas, el adaptador genera el texto resultante en formato DLS, reduciendo el trabajo manual de transcripcion.
- Publicacion interna de borradores: equipos de servicios legislativos pueden generar versiones preliminares del texto enmendado para revision humana antes de la publicacion oficial.
- Control de calidad y comparacion de versiones: el modelo sirve para producir el texto esperado y contrastarlo con el publicado oficialmente, detectando discrepancias.
- Investigacion en NLP juridico: banco de pruebas para estudiar la aplicacion automatica de enmiendas y la fidelidad de formato en textos legislativos.
- Analisis de impacto normativo: generar el texto enmendado permite a analistas comparar el antes y el despues de una propuesta de ley de forma sistematica.
- Generacion de datos sinteticos de entrenamiento: el adaptador puede producir pares (version original + enmiendas, texto enmendado) para ampliar corpus legislativos anotados.
- Pipeline de gestion documental legislativa: integrar el adaptador en un sistema de tramitacion para preprocesar lotes de proyectos antes de la revision por el personal juridico.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test retenido `2026rs` (40 proyectos no vistos, 92.274 tokens objetivo, perdida de entropia cruzada solo sobre tokens del asistente):

| Modelo | Perdida test `2026rs` | Perplejidad | Mejora |
|---|---:|---:|---:|
| Base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16` | 0,1371 | 1,1470 | — |
| Este adaptador LoRA (paso 158) | 0,0209 | 1,0211 | -84,8 % de perdida |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 120B parametros en BF16, lo que requiere del orden de 240 GB solo para pesos; el adaptador LoRA anade 0,2 GB. No se dispone de cifras oficiales de VRAM en la informacion proporcionada.
- GPU recomendadas: el autor entreno sobre 8 GPU H200 (1,13 TB HBM3e). Para inferencia con el modelo completo en BF16 se necesitan nodos multi-GPU (H200, H100 o A100 de 80 GB en configuracion tensor-parallel).
- Cabe en GPU de consumo: no disponible; el modelo base de 120B no cabe en una GPU consumer individual en BF16.
- Opciones de despliegue: el autor recomienda vLLM con `--tensor-parallel-size 8 --enable-lora`. Tambien es posible el uso con `transformers` + `peft` segun el ejemplo de la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Nemotron-3 Super 120B LoRA) | 120B totales / 12B activos + LoRA r32 | no disponible | Adaptador especializado en enmiendas legislativas de Maryland | MIT | Hugging Face |
| Base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16` | 120B / 12B activos | no disponible | Modelo generalista MoE + Mamba-2 | no disponible en la informacion | Hugging Face (NVIDIA) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables adicionales en la documentacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el autor indica explicitamente que no es una publicacion oficial de la Asamblea General de Maryland ni del Department of Legislative Services, y que no constituye asesoramiento legal.
- Ambito muy restringido: solo procesa proyectos de ley de Maryland en ingles; no es un modelo generalista.
- Riesgo de alucinacion: aunque la perplejidad de test es muy baja (1,0211), cualquier omision o alteracion del texto legal debe verificarse manualmente; no hay garantia de fidelidad juridica.
- Limitaciones de contexto: el entrenamiento filtro proyectos de hasta 24.000 caracteres; proyectos mas largos pueden degradar la calidad.
- Sesgos: no se documentan sesgos especificos, pero el corpus de entrenamiento se limita a un periodo y jurisdiccion concretos (2017rs-2024rs, Maryland).
- Licencia MIT para el adaptador, pero el uso comercial del modelo base subyacente depende de la licencia de NVIDIA, no detallada en la informacion disponible.
- Requiere el modelo base completo (120B) para funcionar; no es desplegable de forma autonoma.
- Datos de cuantizacion y contexto no disponibles; conviene validar el comportamiento en produccion antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raybell-md/nemotron-3-super-120b-md-bill-amendments-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Dataset: https://huggingface.co/datasets/stateofmaryland/general-assembly-bill-amendments
- Framework de entrenamiento: NVIDIA NeMo AutoModel (`nvcr.io/nvidia/nemo-automodel:26.10`)
