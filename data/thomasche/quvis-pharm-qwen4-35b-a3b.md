# Thomasche/quvis-pharm-qwen4-35b-a3b

## Resumen

QuVis-Pharm es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario Thomasche, orientado a farmacologia quimica y quiralidad. El autor documenta experimentos sobre el conjunto de datos FS-Mol (deteccion de actividad molecular en zero-shot), tareas de "acantilados estereoquimicos" (moléculas con actividad muy distinta pese a cambios minimos de estereoisomeria) y benchmarks de reconocimiento optico de quiralidad (ChiDeK). El modelo se distribuye con licencia Apache 2.0 y su repositorio ocupa 0,4 GB, lo que sugiere pesos cuantizados o deltas de adaptadores parciales, aunque el autor no especifica el formato exacto de pesos.

La relevancia de este modelo radica en el intento de evaluar de forma explicita los sesgos de razonamiento en quimica 3D y quiralidad mediante una infraestructura de "puente" denominada `chem_deepstack` y una descomposicion causal en tres vias que mide si las ganancias proceden realmente de la informacion molecular o de artefactos de correlacion (por ejemplo, ensayos aleatorizados, moleculas anuladas o "mirror flip" de quiralidad). Es una publicacion experimental y de investigacion, con cero descargas y cero "likes" en el momento de la consulta, sin resultados publicados de benchmarks estandar de LLM (MMLU, HumanEval, GSM8K).

Los resultados reportados por el autor muestran un cuadro mixto: las configuraciones baseline con codificador dual 2D alcanzan mejor rendimiento predictivo en FS-Mol (ΔAUPRC 0,110-0,115 frente a 0,025-0,030 de las configuraciones `llm_full`), mientras que la configuracion completa con `quantum_vision` mejora en tareas de estereoquimica y quiralidad optica (hasta 0,800 de precision en ChiDeK para la semilla s3). Esto convierte al modelo mas en una prueba de concepto metodologica que en un modelo de produccion listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (heredada de Qwen/Qwen4-35B-A3B); modulo adicional `chem_deepstack` y `quantum_vision` descrito por el autor |
| Parametros totales | 35B (heredados del modelo base Qwen/Qwen4-35B-A3B, segun el identificador) |
| Parametros activos | A3B segun el identificador del modelo base; el autor no publica el desglose exacto |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 citado para el backbone; opciones de cuantizacion del artefacto final no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (tamano del repo: 0,4 GB; no se especifica safetensors, GGUF ni otro) |

## Arquitectura y entrenamiento

El backbone es Qwen/Qwen4-35B-A3B, un modelo transformer con mezcla de expertos (la nomenclatura A3B indica 3B parametros activos sobre un total de 35B) en precision bf16. Sobre el mismo, el autor incorpora un puente denominado `chem_deepstack`, que conecta el modelo de lenguaje con un modulo de vision cuantica (`quantum_vision`) y representaciones 2D/quirales de moleculas. El procedimiento de evaluacion usa la modalidad de prompt `with_smiles`, es decir, que la molecula se presenta al modelo mediante su cadena SMILES.

El autor no facilita datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La informacion publicada se centra en la evaluacion multi-semilla (cuatro semillas: s1, s2, s3 y una baseline no quiral) sobre tres benchmarks: `fsmol_zeroshot`, `fsmol_stereo_cliff` y `chidek_optical`. La innovacion metodologica es una descomposicion causal en tres vias (`Δ_mol_zero`, `Δ_assay_shuffle` y "Mirror Flip") disenada para detectar si las mejoras se deben a senal molecular real o a artefactos. Por ejemplo, en la configuracion `llm_full__quantum_vision__chem_deepstack__s3`, el "Mirror Flip" afecta en 0,648 a Stereo Cliff y en 0,867 a ChiDeK, lo que indica una fuerte dependencia de la orientacion quiral que el autor interpreta como evidencia de sensibilidad estereoquimica genuina.

## Capacidades

- Razonamiento sobre moleculas representadas como SMILES, orientado a farmacologia y quimica computacional.
- Prediccion de actividad molecular zero-shot sobre tareas tipo FS-Mol (AUROC y ΔAUPRC).
- Discriminacion de moleculas con cambios minimos de estereoisomeria (acantilados estereoquirales).
- Reconocimiento de quiralidad optica en el benchmark ChiDeK (hasta 0,800 de precision en la mejor configuracion reportada).
- Razonamiento causal controlado mediante perturbaciones (`mol_zero`, `assay_shuffle`, `mirror flip`) para auditar posibles ilusiones del modelo.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion publicada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion publicada.

## Casos de uso

- Filtrado preliminar de candidatos farmaceuticos: usar el modelo para estimar actividad molecular zero-shot sobre una libreria en SMILES y priorizar compuestos antes de ensayos experimentales. La evaluacion FS-Mol reportada (AUROC en torno a 0,48-0,59 en las configuraciones publicadas) es baja, por lo que solo seria adecuado como herramienta auxiliar, no como filtro unico.
- Analisis de estereoisomeros en desarrollo de farmacos: comparar el rendimiento del modelo entre un enantiomero y su imagen especular para detectar riesgo de cambios de actividad por quiralidad, aprovechando el "Mirror Flip" con efectos de 0,65-0,87 en los benchmarks del autor.
- Auditoria de modelos quimicos: emplear la descomposicion causal (`mol_zero`, `assay_shuffle`) para verificar si un clasificador molecular esta explotando correlaciones espurias del dataset en lugar de la estructura quimica real.
- Investigacion sobre "vision cuantica" aplicada a quimica: usar el puente `chem_deepstack` como banco de pruebas para estudiar representaciones cuanticas frente a lineales en tareas de quiralidad.
- Ensenanza universitaria de quimica computacional: ilustrar con ejemplos reproducibles la diferencia entre codificadores chirales y no chirales (Stereo MCR 0,9718 frente a 0,0000 en las dos baselines) para explicar por que la 2D no quiral no distingue enantiomeros.
- Prototipado de investigacion academica: analisis multi-semilla de estimadores de AUROC/AUPRC y de perturbaciones controladas, reutilizando el repositorio GitHub del autor para reproducir los experimentos.
- Integracion experimental en un asistente cientifico: peticiones de analisis de SMILES con explicaciones sobre quiralidad; no se recomienda su uso en produccion sin un benchmark propio de validacion.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (prompt_mode=with_smiles, una semilla por configuracion):

| Config | Semillas | FS-Mol ΔAUPRC ↑ | FS-Mol AUROC ↑ | Stereo Cliff Acc ↑ | Enantiomer Acc ↑ | Stereo MCR ↑ | ChiDeK Optical Acc ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `baseline__clamp_2d_chiral__dual_encoder_2d__s1` | 1 | 0,1155 | 0,5949 | 0,4648 | 0,4545 | 0,9718 | — |
| `baseline__clamp_2d_nonchiral__dual_encoder_2d__s1` | 1 | 0,1101 | 0,5897 | 0,5000 | 0,5000 | 0,0000 | — |
| `llm_full__quantum_vision__chem_deepstack__s2` | 1 | 0,0251 | 0,4857 | 0,5493 | 0,5000 | 0,7746 | 0,7500 |
| `llm_full__quantum_vision__chem_deepstack__s3` | 1 | 0,0303 | 0,4842 | 0,5352 | 0,4545 | 0,6620 | 0,8000 |

Descomposicion causal ("anti-ilusion"):

| Config | FS-Mol `Δ_mol_zero` / `Δ_assay_shuf` | Stereo Cliff `Δ_mol_zero` / `Δ_assay_shuf` / Mirror Flip | ChiDeK `Δ_mol_zero` / Mirror Flip |
|---|---:|---:|---:|
| `baseline__clamp_2d_chiral__dual_encoder_2d__s1` | +0,115 / +0,054 | −0,035 / +0,014 / — | — / — |
| `baseline__clamp_2d_nonchiral__dual_encoder_2d__s1` | +0,110 / +0,051 | +0,000 / +0,000 / — | — / — |
| `llm_full__quantum_vision__chem_deepstack__s2` | −0,016 / −0,005 | +0,049 / +0,007 / +0,697 | +0,250 / +0,842 |
| `llm_full__quantum_vision__chem_deepstack__s3` | +0,006 / −0,005 | +0,035 / +0,007 / +0,648 | +0,300 / +0,867 |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni de benchmarks estandar de lenguaje. La model card indica "Result files aggregated: 4", pero solo presenta resultados de cuatro configuraciones con una semilla cada una; las desviaciones tipicas figuran como ±0,0000.

## Requisitos de hardware

- El modelo hereda un backbone de 35B parametros totales con 3B activos (MoE); en precision bf16 los pesos rondarian los 70 GB, aunque el repositorio publicado solo ocupa 0,4 GB, lo que sugiere que el artefacto contiene parcialmente adaptadores o pesos comprimidos no detallados. La VRAM real de inferencia no puede estimarse con fiabilidad a partir de la informacion disponible.
- En un escenario de pesos bf16 completos, se requeriria una GPU con 80 GB o mas (A100 80GB, H100, H200) o bien un despliegue multi-GPU; la configuracion no esta confirmada por el autor.
- Cabe en GPU de consumo (por ejemplo, RTX 4090 con 24 GB) unicamente si se dispone de cuantizacion 4-8 bits del modelo completo; el autor no publica versiones GGUF ni AWQ/GPTQ.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para la parte LLM, siempre que existan pesos compatibles; no disponibles en el repositorio en la informacion consultada. El puente `chem_deepstack` y el modulo `quantum_vision` exigen ademas el codigo del repositorio GitHub del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de comparacion publicados por el autor frente a modelos como ChemDFM, Galactica o LlaSMol. Como referencia de categoria y disponibilidad:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuVis-Pharm (Qwen4-35B-A3B) | 35B totales / 3B activos (backbone) | No disponible | Farmacologia quiroral + vision cuantica experimental | Apache 2.0 | Hugging Face + GitHub del autor |
| Galactica | 120M-120B (varias tallas) | 2048 tokens (segun variante) | Ciencia general | CC-BY-NC 4.0 | Modelos y demo publicos (no oficiales tras retirada) |
| ChemDFM | ~13B / 8B (segun variante) | No disponible | Quimica conversacional | Uso no comercial (segun variante) | Repositorio de investigacion |
| LlaSMol | 7B (segun variante) | No disponible | Quimica con instruction tuning | Apache 2.0 (segun variante) | Repositorio de investigacion |

La comparativa de rendimiento numerico frente a estos modelos no esta disponible en la informacion consultada; cualquier comparacion directa seria especulativa.

## Limitaciones y advertencias

- Modelo experimental de investigacion: 0 descargas y 0 "likes" en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- No se han publicado datos de entrenamiento (tokens, datasets, tecnicas de alineacion), por lo que no se puede auditar el origen de sus capacidades.
- Los resultados en FS-Mol de la configuracion `llm_full` son muy modestos (ΔAUPRC 0,025-0,030; AUROC 0,484-0,486, cercanos a azar), muy por debajo de las baselines 2D (ΔAUPRC 0,110-0,115), lo que contradice el objetivo declarado del modelo en su tarea principal.
- Los resultados se presentan con una unica semilla por configuracion (std ±0,0000), por lo que no se puede evaluar la varianza estadistica de las conclusiones.
- Riesgo alto de alucinacion en contextos quimicos: no hay verificado de utilidad clinica, toxicologica ni regulatoria; cualquier prediccion de actividad debe considerarse preliminar.
- El efecto `Δ_assay_shuf` (perturbacion del ensayo) positivo en las baselines (+0,051 a +0,054) y ligeramente negativo en `llm_full` (−0,005) sugiere que parte de las ganancias baseline podria deberse a correlacion con etiquetas del ensayo, no a estructura molecular.
- Idiomas soportados y capacidades multilingues no disponibles; no se recomienda su uso en aplicaciones fuera de ingles tecnico sin validacion.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el aviso de patentes y marcas aplica; el modelo base Qwen habria que verificar sus terminos adicionales (la informacion de la ficha cita Apache 2.0 para el finetune).
- Requiere codigo externo (`chem_deepstack`, `quantum_vision`) para reproducir las capacidades declaradas; no basta con cargar los pesos en un servidor de inferencia estandar.
- No se especifica el formato de pesos, lo que impide garantizar compatibilidad directa con vLLM, llama.cpp u Ollama.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Thomasche/quvis-pharm-qwen4-35b-a3b
- Repositorio de codigo: https://github.com/Thomasche69/quvis-pharm
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmark FS-Mol (referencia citada por el autor): no disponible en la informacion proporcionada
- Benchmark ChiDeK (referencia citada por el autor): no disponible en la informacion proporcionada
