# Thomasche/quvis-pharm-v4-qwen4-35b-a3b

## Resumen

QuVis-Pharm es un ajuste fino (finetune) del backbone `Qwen/Qwen4-35B-A3B` orientado a química y farmacología, con énfasis explícito en quiralidad, predicción de actividad a partir de SMILES y evaluación sobre benchmarks de FS-Mol y ChiDeK. El modelo lo publica el usuario Thomasche bajo licencia Apache 2.0 en Hugging Face, con un repositorio de un solo commit (creado y actualizado el 28 de diciembre de 2026) y un peso de repositorio de solo 0,3 GB, muy inferior al esperado para un modelo de 35B en `bf16`, lo que sugiere que en el repositorio solo se publican adaptadores o artefactos parciales y no los pesos completos.

El autor describe una arquitectura de integración denominada `chem_deepstack` sobre el backbone Qwen4-35B-A3B, con variantes experimentales (`dual_encoder_2d`, `quantum_vision`, `cached_llm_dual`) evaluadas en modo de prompt `with_smiles`. La relevancia inmediata del modelo es metodológica más que de rendimiento bruto: la model card publica una descomposición causal anti-alucinación que mide la contribución real de la información molecular frente al sesgo de etiqueta del benchmark, algo poco habitual en finetunes químicos.

Conviene señalar que el modelo tiene 0 descargas y 0 likes en el momento de la ficha y que el repositorio no incluye pipeline, idiomas ni ficha detallada de hiperparámetros de entrenamiento, por lo que buena parte de las especificaciones estándar figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con capa de integración química `chem_deepstack` |
| Parametros totales | 35B en el backbone base (según denominación del modelo); parámetros del adaptador no disponibles |
| Parametros activos | "A3B" indica aproximadamente 3B activos en el backbone; no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles (el backbone se cita en `bf16`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (tamaño de repo 0,3 GB; el backbone se referencia en `bf16`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B` como backbone en `bf16`, un modelo Mixture-of-Experts con 35B parámetros totales y aproximadamente 3B activos según la nomenclatura del identificador. Sobre ese backbone, el autor introduce un componente denominado `chem_deepstack`, evaluado bajo cuatro configuraciones distintas: `baseline__clamp_2d_chiral__dual_encoder_2d`, `baseline__clamp_2d_nonchiral__dual_encoder_2d`, `llm_full__quantum_vision__chem_deepstack` y `stage1_dual__quantum_vision__cached_llm_dual`.

Las configuraciones con `quantum_vision` incorporan una variante multimodal orientada a la representación de moléculas, según se desprende de la nomenclatura, aunque la model card no detalla el mecanismo ni la arquitectura interna. Todas las evaluaciones se realizan con `prompt_mode=with_smiles`. No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni detalles de la función de pérdida. La única información empírica son las métricas agregadas de cuatro ficheros de resultados (un seed por configuración), presentadas junto a una descomposición causal con pruebas de `Δ_mol_zero`, `Δ_assay_shuffle` y `Mirror Flip`.

## Capacidades

- Evaluación de propiedades farmacológicas a partir de SMILES (protocolo FS-Mol zero-shot, con métrica ΔAUPRC y AUROC).
- Sensibilidad a quiralidad: evaluación en `Stereo Cliff` y `Enantiomer Acc`, con una métrica adicional de éxito de `Mirror Flip` en los benchmarks de estereoisomería.
- Predicción óptica en el benchmark ChiDeK (`ChiDeK Optical Acc`).
- Soporte de `prompt_mode=with_smiles` para inyectar estructura molecular en el prompt.
- Capacidades generales del backbone Qwen4-35B-A3B (razonamiento, código, tool calling, agentes, multilingüismo) heredables, aunque no verificado ni documentado en esta ficha.
- Capacidad de análisis anti-alucinación mediante descomposición causal de métricas (`Δ_mol_zero`, `Δ_assay_shuffle`, `Mirror Flip`).
- No se documenta soporte de visión general, audio, thinking mode ni etiquetas think en la información disponible.

## Casos de uso

- Cribado virtual temprano: puntuar pares ligando-ensayo con prototipo de FS-Mol zero-shot usando el prompt con SMILES, obteniendo un ΔAUPRC de referencia de 0,122 a 0,140 según configuración.
- Distinción de enantiómeros en pipelines de química médica: emplear la variante con `quantum_vision` para separar pares especulares, con `Stereo MCR` de 0,984 a 1,000 en las configuraciones evaluadas.
- Análisis de acantilados de estereoactividad: aplicar `Stereo Cliff` para detectar cambios de actividad asociados a inversión de configuración en series de análogos.
- Validación de metodología de benchmarks químicos: usar la descomposición anti-alucinación para auditar si una mejora reportada proviene de la molécula o del sesgo de la etiqueta.
- Investigación en representación multimodal molecular: utilizar la variante `quantum_vision` como punto de partida para estudios de fusión entre codificador 2D y modelo de lenguaje.
- Replicación experimental: el repositorio enlaza el código en `Thomasche69/quvis-pharm`, lo que permite rehacer los entrenamientos y las evaluaciones multi-seed.

## Benchmarks y rendimiento

Resultados publicados en la model card (un seed por configuración; `prompt_mode=with_smiles`):

| Config | FS-Mol ΔAUPRC | FS-Mol AUROC | Stereo Cliff Acc | Enantiomer Acc | Stereo MCR | ChiDeK Optical Acc |
|---|---:|---:|---:|---:|---:|---:|
| `baseline__clamp_2d_chiral__dual_encoder_2d__s1` | 0,1346 | 0,6348 | 0,6094 | 0,6364 | 0,9688 | — |
| `baseline__clamp_2d_nonchiral__dual_encoder_2d__s1` | 0,1396 | 0,6401 | 0,5000 | 0,5000 | 0,0000 | — |
| `llm_full__quantum_vision__chem_deepstack__s2` | 0,1337 | 0,6387 | 0,4297 | 0,4091 | 0,9844 | 0,7833 |
| `stage1_dual__quantum_vision__cached_llm_dual__s1` | 0,1393 | 0,6419 | 0,4062 | 0,4545 | 1,0000 | 0,7417 |

Descomposición causal (valores absolutos de Δ):

| Config | FS-Mol Δ_mol_zero / Δ_assay_shuf | Stereo Cliff Δ_mol_zero / Δ_assay_shuf / Mirror Flip | ChiDeK Δ_mol_zero / Mirror Flip |
|---|---:|---:|---:|
| `baseline__clamp_2d_chiral__dual_encoder_2d__s1` | +0,135 / +0,070 | +0,109 / +0,086 / — | — / — |
| `baseline__clamp_2d_nonchiral__dual_encoder_2d__s1` | +0,140 / +0,076 | 0,000 / 0,000 / — | — / — |
| `llm_full__quantum_vision__chem_deepstack__s2` | +0,122 / +0,002 | −0,070 / −0,016 / +0,969 | +0,283 / +1,000 |
| `stage1_dual__quantum_vision__cached_llm_dual__s1` | +0,139 / +0,005 | −0,094 / +0,031 / +1,000 | +0,242 / +1,000 |

No se han publicado comparaciones con terceros modelos (por ejemplo, MolFormer, ChemBERTa u otros LLM químicos) en la información disponible.

## Requisitos de hardware

- VRAM para el backbone de 35B en `bf16`: aproximadamente 70 GB solo para pesos; no verificable a partir de la model card, que no da requisitos.
- El repositorio ocupa 0,3 GB, por lo que la inferencia completa requeriría además descargar los pesos del backbone Qwen4-35B-A3B o su cuantización, no incluidos aquí.
- En GPU consumidor (RTX 4090, 24 GB) solo sería viable con cuantización agresiva del backbone o ejecutando el adaptador sobre una versión ya cuantizada; no hay guía oficial.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no documentadas; vLLM y llama.cpp son compatibles, en principio, con backbones Qwen en formatos estándar, pero el adaptador `chem_deepstack` no tiene receta de carga publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay comparaciones publicadas con modelos de la misma categoría en la información disponible. Los modelos de química y fármacos con los que cabría contrastar (MolFormer, ChemBERTa, tamaño 100M–1B) no son directamente equivalentes: este proyecto se apoya en un backbone LLM MoE de 35B con un adaptador químico, por lo que la comparación sería de otro orden técnico.

## Limitaciones y advertencias

- Tamaño anómalamente bajo del repositorio (0,3 GB) para un modelo de 35B: probablemente no contiene los pesos completos. Muy alto riesgo de que el identificador de modelo no sea directamente cargable sin los artefactos del backbone y del adaptador.
- Un solo seed por configuración: las comparaciones entre variantes (que difieren en 1-2 puntos) están sujetas a ruido; no se puede concluir un ganador claro.
- Resultados mixtos: `quantum_vision` obtiene buena `Stereo MCR` y `ChiDeK Optical`, pero peor `Stereo Cliff Acc` y `Enantiomer Acc` que la línea `baseline__clamp_2d_chiral`, con Δ_assay_shuf negativo en Stereo Cliff y valores `Mirror Flip` cercanos a 1.000; la lectura causal es no trivial.
- Riesgo de alucinación en predicción química: el propio autor introduce una descomposición anti-alucinación, lo que sugiere fragilidad ante cambios en el prompt o en el formato de SMILES.
- Idiomas y contexto no documentados; no se puede asumir soporte multilingüe ni ventana larga más allá del backbone base.
- Licencia Apache 2.0 permite uso comercial, pero el backbone Qwen4-35B-A3B puede tener sus propias condiciones adicionales que deben verificarse.
- Modelo sin uso observado (0 descargas, 0 likes) y creado y actualizado el mismo día: no está validado por terceros y es adecuado para experimentación, no para producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thomasche/quvis-pharm-v4-qwen4-35b-a3b
- Código en GitHub: https://github.com/Thomasche69/quvis-pharm
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
