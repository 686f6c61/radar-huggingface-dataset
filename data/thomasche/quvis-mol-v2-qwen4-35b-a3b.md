# Thomasche/quvis-mol-v2-qwen4-35b-a3b

## Resumen

QuVis-Mol v2 es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B orientado a quimica cuantica y modelado molecular, publicado por el usuario Thomasche en Hugging Face bajo licencia Apache 2.0. El modelo se presenta como un LLM multimodal especializado en tareas de quimica, empleando una combinacion de tecnicas de entrenamiento que el autor denomina Zero-Gated Residual Pareto Fusion, un puente de atencion llamado Chem-DeepStack y una perdida contrafactual anti-atajo llamada MolPO, junto con GRPO verificado por fisica.

El backbone es Qwen/Qwen4-35B-A3B, un modelo Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (deducido de la nomenclatura A3B). El repositorio ocupa solo 0,2 GB, lo que indica que se publican adaptadores o pesos cuantizados en 4 bits, no los pesos completos en precision nativa. Se trata de un modelo muy reciente (creado el 24 de diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, por lo que su calidad y reproducibilidad no estan verificadas de forma independiente.

La relevancia de este modelo radica en el nicho: aplicar LLMs de gran escala a problemas de quimica cuantica computacional (energias conformacionales, quiralidad, propiedades electronicas) mediante un puente multimodal que procesa representaciones moleculares 3D, un campo emergente con escasa oferta de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base: Qwen/Qwen4-35B-A3B) con puente Chem-DeepStack |
| Parametros totales | 35,0 B (heredados del backbone Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3,0 B (A3B, heredado del backbone) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (el autor indica backbone `4bit`); resto no disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (tamano del repo: 0,2 GB, compatible con safetensors o adaptadores) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un Mixture-of-Experts de 35.000 millones de parametros con unos 3.000 millones activos por token. Sobre ese backbone, el autor aplica tres componentes propietarios: Zero-Gated Residual Pareto Fusion, un mecanismo de fusion de residuos con compuerta que el autor describe como Pareto-optimo; Full-Attention-snapped Chem-DeepStack, un puente de atencion que integra las representaciones moleculares 3D con las del LLM; y MolPO, una perdida contrafactual anti-atajo que penaliza que el modelo acierte por correlaciones superficiales en lugar de por fisica. El ajuste final se realiza con Physics-Verified GRPO (Group Relative Policy Optimization), una variante de refuerzo donde el verificador es un criterio fisico.

Los benchmarks listados por el autor (`conformer_delta_e`, `chiral_mirror`, `chiral_axial`, `seechem_3d`, `qm9_electronic`, `regiosqm`, `moleculeace`) apuntan a tareas de quimica computacional: energia relativa de conformeros, quiralidad axial y de espejo, modelos fisicoquimicos 3D, propiedades electronicas sobre QM9, regioselectividad y bioactividad molecular. No se detalla la composicion del dataset de entrenamiento, el numero de tokens ni la procedencia de las etiquetas fisicas, por lo que no es posible evaluar el riesgo de fuga de datos ni la calidad de la supervision.

## Capacidades

- Modelado molecular 3D: procesamiento de conformeros y geometrias moleculares mediante el puente Chem-DeepStack.
- Prediccion de propiedades quimicas y fisicoquimicas: energia relativa de conformeros, propiedades electronicas, regioselectividad.
- Razonamiento sobre quiralidad: distincion de enantiomeros y quiralidad axial, tarea historicamente dificil para LLMs.
- Clasificacion de bioactividad molecular: el benchmark `moleculeace` sugiere capacidad de predecir actividad biologica.
- Capacidades generales del backbone Qwen4-35B-A3B: generacion de texto, razonamiento y codigo, aunque no verificadas en este finetune.
- Soporte de tool calling y agentes: no documentado en la informacion disponible; las etiquetas del backbone no se detallan.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento adicional: no documentado.

## Casos de uso

- Cribado virtual de conformeros: el modelo puede estimar diferencias de energia entre conformaciones moleculares (`conformer_delta_e`) antes de lanzar calculos DFT, reduciendo el coste computacional en pipelines de descubrimiento de farmacos.
- Analisis de quiralidad en sintesis: la evaluacion `chiral_mirror` y `chiral_axial` lo hace adecuado para revisar propuestas de moleculas quiralmente inestables o con riesgo de racemizacion.
- Prediccion de propiedades electronicas sobre conjuntos tipo QM9 (`qm9_electronic`) para prefiltrar candidatos en proyecto de materiales.
- Prediccion de regioselectividad (`regiosqm`) en planificacion de rutas sinteticas, priorizando posiciones de reaccion antes de validacion experimental.
- Clasificacion de bioactividad (`moleculeace`) como primera etapa de un embudo de drug discovery, descartando compuestos con bajo perfil de actividad.
- Modelado fisicoquimico 3D (`seechem_3d`) para evaluar representaciones moleculares tridimensionales en tareas de docking o comparacion estructural.
- Asistente de investigacion sobre quimica cuantica: la naturaleza multimodal del modelo permite combinar texto tecnico con representaciones moleculares, si bien la ausencia de benchmarks generales limita la confianza en tareas de razonamiento abierto.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card unicamente enumera los nombres de los benchmarks evaluados (`conformer_delta_e`, `chiral_mirror`, `chiral_axial`, `seechem_3d`, `qm9_electronic`, `regiosqm`, `moleculeace`) sin indicar metricas ni valores concretos. No se ha realizado, por tanto, comparacion cuantitativa verificable.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo de 0,2 GB sugiere adaptadores o pesos parciales; no se indica el tamano final en memoria ni la cuantizacion exacta de todos los componentes.
- Backbone de 35B MoE: para bf16 completo se requieren aproximadamente 70 GB de VRAM; en cuantizacion 4 bits puede estimarse un rango de 18-22 GB, aunque esta cifra no la proporciona el autor y debe considerarse orientativa.
- GPU recomendadas: no especificadas por el autor. Un backbone de esta categoria encaja habitualmente en A100 40/80 GB, H100 80 GB o dos RTX 4090 en 4 bits, pero no es un dato verificado para este finetune.
- Consumer GPU: la cuantizacion 4 bits del backbone podria encajar en una RTX 4090 de 24 GB, pero el puente Chem-DeepStack y la cabeza multimodal anaden memoria no cuantificada.
- Opciones de despliegue: no documentadas. Sistemas compatibles con Qwen MoE como vLLM, llama.cpp o TGI deberian ser aplicables en principio, sin garantia del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque quimico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuVis-Mol v2 (Qwen4-35B-A3B) | 35B (3B activos) | No disponible | Quimica cuantica 3D, quiralidad | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | No disponible | Generalista | No disponible en la informacion | Hugging Face |
| Modelos especializados en quimica abiertos (p. ej. ChemLLM, MolInstructions) | No disponible | No disponible | Prediccion molecular en texto 1D | No disponible | No disponible |

La comparacion cuantitativa no es posible porque el autor no publica resultados numericos ni existe en la informacion proporcionada un catalogo de modelos comparables con datos de rendimiento verificables.

## Limitaciones y advertencias

- Resultados no verificados: cero descargas y cero likes; los benchmarks se mencionan por nombre pero sin valores, y no hay evaluacion independiente.
- Repositorio insuficiente para reproducir el modelo: 0,2 GB es consistente con adaptadores o pesos cuantizados parciales, no con un checkpoint completo de 35B. La ausencia de pipeline y de formatos declarados impide confirmar como cargarlo.
- Entrenamiento opaco: no se describen datasets, numero de tokens, composicion ni procedencia de las verificaciones fisicas, lo que impide evaluar sesgos y fuga de datos.
- Riesgo de alucinacion: la perdida MolPO esta disenada precisamente para corregir atajos, pero sin metricas publicadas no es seguro que el modelo no confunda correlaciones quimicas con causalidad.
- Capacidades generales del backbone no acreditadas: no hay evidencia en la model card de que el finetune preserve razonamiento, codigo o multilingue.
- Contexto desconocido: no se especifica la ventana de contexto, lo que limita el diseno de pipelines con moleculas de gran tamano o documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el finetune hereda cualquier restriccion de licencia del backbone Qwen4-35B-A3B, cuya licencia no se detalla.
- Idiomas no disponibles: no se documenta soporte de castellano ni de otros idiomas.
- Caveat de produccion: en un entorno critico de quimica o farmacia, las predicciones deben verificarse con metodos fisicos (DFT, docking), pues el modelo no circula como validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thomasche/quvis-mol-v2-qwen4-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/Thomasche
- Papers, blogs o repositorios adicionales: no disponible
