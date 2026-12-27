# Thomasche/quvis-pharm-v3-qwen4-35b-a3b

## Resumen

QuVis-Pharm v3 (ID `Thomasche/quvis-pharm-v3-qwen4-35b-a3b`) es un fine-tuning sobre el backbone MoE `Qwen/Qwen4-35B-A3B` orientado a quimica y farmacologia computacional, con enfasis en quiralidad, prediccion de actividad molecular en FS-Mol y reconocimiento optico de enantio-isomeros. Lo publica el usuario Thomasche en Hugging Face bajo licencia Apache 2.0 y lo asocia al repositorio `Thomasche69/quvis-pharm`. Es relevante porque introduce una arquitectura de puente denominada `chem_deepstack` que conecta representaciones quimicas con el LLM, y porque el autor publica una descomposicion causal anti-alucinacion (ablaciones `Δ_mol_zero`, `Δ_assay_shuffle` y `mirror flip`) que permite auditar si las predicciones dependen de la estructura molecular o de sesgos del dataset.

El modelo se presenta en un repo de solo 0,2 GB, lo que sugiere que no contiene pesos completos en bf16 del backbone de 35B sino un adaptador o una parte de los artefactos (no hay confirmacion en la informacion disponible). El pipeline no esta declarado y los idiomas soportados no se especifican. La model card reporta resultados multimetrica agregados sobre tres armas (baseline quiral 2D, baseline no quiral 2D y `llm_full__quantum_vision`), no resultados en benchmarks generales tipo MMLU o HumanEval.

Como ficha de evaluacion rapida: se trata de un modelo de nicho experimental, con metricas publicadas solo para tareas quimicas especializadas y con un armado de evaluacion poco convencional (seeds=1, agregados de 3 ficheros), por lo que debe tratarse como candidato de investigacion y no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen4-35B-A3B) con puente quimico `chem_deepstack`; detalles internos no disponibles |
| Parametros totales | no disponible (el backbone se denomina 35B-A3B, pero no se confirma el recuento exacto en la informacion) |
| Parametros activos | no disponible (la denominacion A3B sugiere ~3B activos, sin confirmacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el backbone se cita en bf16; no se listan GGUF, AWQ, GPTQ ni similares) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,2 GB; no se declara safetensors, GGUF ni otro) |

## Arquitectura y entrenamiento

La model card identifica el backbone como `Qwen/Qwen4-35B-A3B` en `bf16` y anade un componente llamado `chem_deepstack` como "bridge". Por los nombres de las configuraciones evaluadas (`baseline__clamp_2d_chiral__dual_encoder_2d`, `baseline__clamp_2d_nonchiral__dual_encoder_2d`, `llm_full__quantum_vision__chem_deepstack`) se infiere que el sistema combina un encoder 2D de moleculas (en variante quiral y no quiral) con el LLM mediante ese puente, y que existe una rama `quantum_vision` orientada a lectura optica de estructuras quirales. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO.

La innovacion tecnica mas destacable documentada es la evaluacion causal anti-alucinacion en tres vias: `Δ_mol_zero` (impacto de anular la molecula), `Δ_assay_shuffle` (impacto de permutar los ensayos) y `mirror flip` (impacto de invertir la quiralidad). En la rama `llm_full__quantum_vision__chem_deepstack__s2` el `mirror flip` produce un delta de +0,406 en Stereo Cliff y +0,992 en ChiDeK, lo que indica sensibilidad efectiva a la quiralidad, mientras que en FS-Mol el `Δ_mol_zero` es negativo (-0,018), es decir, anular la molecula no degrada la prediccion y sugiere que esa tarea concreta no esta siendo resuelta a partir de la estructura molecular.

## Capacidades

- Prediccion de propiedades farmacologicas y de actividad molecular en el benchmark FS-Mol (AUPRC delta y AUROC).
- Razonamiento sobre quiralidad: tareas Stereo Cliff (exactitud, enantiomer accuracy y stereo MCR) y ChiDeK Optical Acc para reconocimiento optico.
- Procesamiento de moleculas representadas como SMILES (la evaluacion se ejecuta con `prompt_mode=with_smiles`).
- Rama de vision cuantica/optica (`quantum_vision`) para lectura de imagenes de estructuras quirales.
- Capacidades generales de LLM heredadas del backbone Qwen4-35B-A3B: generacion de texto y razonamiento, aunque no se documentan ni verifican en la model card.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Filtrado virtual de librerias quimicas: el modelo puntua moleculas en SMILES contra ensayos del dominio FS-Mol, permitiendo priorizar candidatos antes de sintesis; su utilidad depende de validar que el `Δ_mol_zero` sea positivo en la tarea objetivo, algo que en los datos publicados no ocurre para FS-Mol.
- Revision de quiralidad en pipelines de registro farmaceutico: las metricas Stereo Cliff y ChiDeK Optical Acc estan disenadas para detectar enantio-isomeros, por lo que encaja en controles de calidad de estructuras 2D antes de pasar a registro regulatorio.
- Analisis de "activity cliffs" estereoquimicas: el modelo puede señalar pares de moleculas casi identicas con cambios drasticos de actividad, un fenomeno critico en optimizacion de leads.
- Lectura automatica de figuras de patentes y publicaciones: la rama `quantum_vision` puede extraer informacion de imagenes de estructuras quiralas cuando no hay SMILES disponible en texto.
- Auditoria de sesgo en modelos quimicos: la descomposicion causal publicada (`Δ_mol_zero`, `Δ_assay_shuffle`, `mirror flip`) sirve como plantilla metodologica para evaluar si otros modelos dependen realmente de la estructura molecular.
- Investigacion academica sobre integracion LLM-quimica: el par `chem_deepstack` y los baselines quiral/no quiral permiten estudiar cuanto aporta la informacion estereoquimica al backbone.
- Prototipos de asistente de laboratorio: combinado con el backbone Qwen4 y prompts con SMILES, puede responder preguntas sobre propiedades de moleculas concretas, siempre con validacion experimental posterior.

## Benchmarks y rendimiento

Resultados publicados en la model card (agregado de 3 ficheros de resultados; cada configuracion con 1 semilla):

| Config | Seeds | FS-Mol ΔAUPRC ↑ | FS-Mol AUROC ↑ | Stereo Cliff Acc ↑ | Enantiomer Acc ↑ | Stereo MCR ↑ | ChiDeK Optical Acc ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `baseline__clamp_2d_chiral__dual_encoder_2d__s1` | 1 | 0.1347 | 0.6348 | 0.6094 | 0.6364 | 0.9688 | — |
| `baseline__clamp_2d_nonchiral__dual_encoder_2d__s1` | 1 | 0.1396 | 0.6401 | 0.5000 | 0.5000 | 0.0000 | — |
| `llm_full__quantum_vision__chem_deepstack__s2` | 1 | 0.0454 | 0.5226 | 0.3984 | 0.4091 | 0.9844 | 0.7583 |

Descomposicion causal anti-alucinacion:

| Config | FS-Mol `Δ_mol_zero` / `Δ_assay_shuf` | Stereo Cliff `Δ_mol_zero` / `Δ_assay_shuf` / Mirror Flip | ChiDeK `Δ_mol_zero` / Mirror Flip |
|---|---:|---:|---:|
| `baseline__clamp_2d_chiral__dual_encoder_2d__s1` | +0.135 / +0.070 | +0.109 / +0.086 / — | — / — |
| `baseline__clamp_2d_nonchiral__dual_encoder_2d__s1` | +0.140 / +0.076 | +0.000 / +0.000 / — | — / — |
| `llm_full__quantum_vision__chem_deepstack__s2` | -0.018 / +0.029 | -0.102 / -0.062 / +0.406 | +0.258 / +0.992 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repo ocupa 0,2 GB, lo que sugiere que no incluye el backbone completo en bf16 (un MoE de 35B con ~3B activos en bf16 requiere del orden de 60-70 GB de pesos si estuviera completo, calculo orientativo no confirmado por el autor).
- GPU recomendadas: no disponibles; para el backbone completo serian necesarias GPU de datacenter (A100, H100) o configuraciones multi-GPU, no confirmado.
- Encaje en GPU consumer: no disponible; el repo de 0,2 GB podria cargarse en cualquier GPU consumer si solo contiene adaptadores, pero no se documenta el procedimiento de carga.
- Opciones de despliegue: no disponibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El codebase asociado (`Thomasche69/quvis-pharm`) seria el punto de partida.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Especialidad | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuVis-Pharm v3 (este) | Qwen4-35B-A3B | Farmacologia, quiralidad, FS-Mol | no disponible | Apache 2.0 | Hugging Face + GitHub |
| Qwen4-35B-A3B (base) | — | LLM generalista MoE | no disponible en esta info | no disponible en esta info | Hugging Face |
| Baselines quiral y no quiral 2D del propio repo | dual encoder 2D | Quiralidad 2D | no aplica | no disponible | dentro del repo quvis-pharm |
| Otros modelos quimicos sobre Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos en la informacion proporcionada para comparar con alternativas externas de quimica computacional (como modelos especializados publicados por otros autores) en parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y todas las metricas publicadas provienen de una sola semilla por configuracion (segs=1), por lo que la estabilidad estadistica de los resultados no esta demostrada.
- En la tarea FS-Mol, el `Δ_mol_zero` del modelo completo es negativo (-0,018), lo que indica que anular la molecula no degrada la prediccion; es una senal de posible dependencia de sesgos del dataset o de la formulacion del prompt en lugar de la estructura.
- La rama `llm_full__quantum_vision` obtiene resultados inferiores a los baselines 2D en FS-Mol AUROC (0,5226 frente a 0,6401) y Stereo Cliff Acc (0,3984 frente a 0,6094); debe evaluarse si el puente quimico aporta valor real en la tarea objetivo.
- No hay informacion sobre sesgos del backbone ni sobre comportamiento en idiomas distintos del ingles (idiomas no disponibles).
- Riesgo de alucinacion: alto en un modelo especializado sin validacion experimental; las predicciones farmacologicas nunca deben sustituir ensayos in vitro o in silico formales.
- Longitud de contexto no documentada: desaconseja usarlo en conversaciones multi-turno largas sin caracterizacion previa.
- Licencia Apache 2.0 permitiria uso comercial, pero el backbone Qwen4-35B-A3B puede tener condiciones propias no reflejadas en la ficha; conviene revisar la licencia del modelo base.
- Repo de 0,2 GB sin formato de pesos declarado: no es un despliegue directo en pipelines de inferencia sin revisar el repositorio GitHub para obtener pesos y adaptadores.
- Sin pipeline declarado en Hugging Face y sin documentacion de tool calling ni capacidades de agente.

## Enlaces

- Hugging Face: https://huggingface.co/Thomasche/quvis-pharm-v3-qwen4-35b-a3b
- Repositorio GitHub asociado: https://github.com/Thomasche69/quvis-pharm
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper o blog adicional: no disponible en la informacion proporcionada.
