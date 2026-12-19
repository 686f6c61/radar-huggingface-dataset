# Ritesh-hf/Grounded-Self-Evolving-Curriculum

## Resumen

Grounded-Self-Evolving-Curriculum es un repositorio de adaptadores LoRA (PEFT) publicados por Ritesh Thawkar y colaboradores de MBZUAI, Linköping University y Aalto University, asociados al articulo arXiv:2612.29446 "What to Trust, What to Learn: A Grounded Learning Curriculum for Self-Evolving Large Multimodal Models". El repositorio no contiene pesos completos de un modelo, sino los adaptadores del componente Solver del framework Grounded Learning Curriculum (GLC), un metodo de entrenamiento auto-evolutivo para modelos multimodales grandes (LMM) que separa que evidencia visual confiar de que tareas aprender, sin etiquetas humanas de QA, sin VLM o LLM profesor y sin juez de respuestas durante el entrenamiento.

Los adaptadores se construyen sobre dos modelos base: Qwen/Qwen3.5-9B y Qwen/Qwen3-VL-8B-Instruct, con rangos LoRA de 48 y 16 respectivamente. El pipeline declarado es image-text-to-text y el unico idioma soportado es ingles. En inferencia solo se ejecuta el VLM base mas el adaptador Solver, sin sobrecoste adicional ni herramientas externas. Cada adaptador subido paso una compuerta de aprendibilidad pre-registrada (HeldoutProbe con particion de pixeles disjunta) y el repositorio incluye recibos y sumas SHA-256 en MANIFEST.json.

La relevancia actual radica en que propone una alternativa verificable al auto-entrenamiento con consenso por mayoria, y publica una evaluacion homogenea en 11 benchmarks multimodales con tres semillas por configuracion, mostrando mejoras consistentes sobre las lineas base y sobre metodos auto-evolutivos previos como EvoLMM, MM-Zero v3, CVPD y VISE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre VLM transformer denso Qwen3.5-9B y Qwen3-VL-8B-Instruct |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base Qwen3.5-9B tiene 9B y Qwen3-VL-8B-Instruct 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion usa 16.384 tokens como limite de re-ejecucion de respuestas cortadas) |
| Tipos de cuantizacion | No disponible (el repo distribuye adaptadores safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA), con MANIFEST.json y sumas SHA-256 |

Datos adicionales del repositorio: tamano del repo 2,0 GB; libreria peft; pipeline image-text-to-text; rango LoRA r=48 para Qwen3.5-9B GLC-V4 y r=16 para Qwen3-VL-8B Grounded Bank.

## Arquitectura y entrenamiento

El entrenamiento sigue el framework Grounded Learning Curriculum (GLC), un esquema auto-evolutivo con dos componentes: un Proposer que genera tareas y un Solver que las resuelve. La innovacion principal es separar "que confiar" de "que aprender": en lugar de usar consenso por mayoria del Solver como pseudo-etiqueta, se emplea evidencia visual verificada (grounded) para filtrar la supervision; y en lugar de recompensar solo la dificultad, el Proposer recibe recompensa por progreso en la frontera aprendible con regularizacion de diversidad. No se usan etiquetas humanas de QA, ni VLM/LLM profesor, ni juez de respuestas.

Los adaptadores distribuidos son LoRA consolidados en bloque diagonal (Qwen3.5-9B GLC-V4, r=48, tres semillas s42/s43/s44) y LoRA de rango 16 (Qwen3-VL-8B Grounded Bank, tres semillas). Cada adaptador paso una compuerta de aprendibilidad pre-registrada HeldoutProbe con particion de pixeles disjunta, con recibo `passed: true` y sumas SHA-256 en MANIFEST.json. En inferencia solo se carga el VLM base mas el adaptador Solver, sin herramientas externas ni sobrecoste computacional adicional. La evaluacion se realizo con un protocolo congelado (eval_peft.py, modo thinking desactivado, prompts directos por defecto, decodificacion greedy, re-ejecucion a 16.384 tokens de respuestas cortadas y parser oficial por benchmark).

## Capacidades

- Generacion de texto e imagen-a-texto (image-text-to-text) sobre modelos base Qwen3.5-9B y Qwen3-VL-8B-Instruct.
- Razonamiento multimodal: comprension de imagen, diagramas cientificos (AI2D), graficos (ChartQA), matematicas visuales (MathVista) y conocimiento multimodal (MMMU, MMBench, MMStar).
- Reduccion de alucinacion visual: mejoras medidas en POPE y HallusionBench respecto a la linea base.
- Respuesta a preguntas visuales abiertas (A-OKVQA) y razonamiento sobre mundo real (RWQA).
- Capacidades heredadas del modelo base Qwen3-VL (vision-lenguaje); el adaptador no anade tool calling ni function calling especifico segun la informacion disponible.
- Soporte multilingue: solo ingles declarado.
- Modo thinking: la evaluacion se realiza con thinking desactivado; no se documentan capacidades adicionales de razonamiento extendido.

## Casos de uso

- Evaluacion de investigacion en auto-evolucion de LMM: el repositorio sirve como referencia reproducible para comparar metodos auto-evolutivos (EvoLMM, MM-Zero v3, CVPD, VISE) bajo un protocolo congelado de 11 benchmarks con tres semillas.
- Analisis de graficos y tablas en documentos: sobre Qwen3.5-9B GLC-V4, que obtiene 86,96 en ChartQA y 88,00 en AI2D, puede extraerse informacion de graficos e ilustraciones cientificas en pipelines de extraccion documental.
- Razonamiento matematico visual: MathVista sube de 77,60 a 83,27 en Qwen3.5-9B GLC-V4, lo que lo hace adecuado para asistencia en problemas con diagramas o figuras.
- Mitigacion de alucinacion en produccion: POPE (89,95) y HallusionBench (73,47) superan a la base, por lo que el adaptador es util en tareas donde la fidelidad a la imagen es critica, como verificacion de contenido visual.
- Fine-tuning incremental sobre Qwen3.5-9B o Qwen3-VL-8B-Instruct: al ser adaptadores PEFT/LoRA (r=48 y r=16), se pueden cargar sobre el modelo base sin reentrenar pesos completos, reduciendo coste de almacenamiento y despliegue.
- Investigacion sobre verificacion de evidencia visual: el mecanismo grounded (evidencia visual verificada en lugar de consenso por mayoria) es aplicable a diseno de curricula de entrenamiento auto-supervisado en otros dominios multimodales.

## Benchmarks y rendimiento

Los resultados publicados en la model card, bajo protocolo congelado (thinking desactivado, decodificacion greedy, 16.384 tokens):

| Modelo / adaptador | MMMU | A-OKVQA | MMStar | MMBench | RWQA | AI2D | ChartQA | MathVista | POPE | HallB | CV-Bench | Avg11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-9B Base | 69,89 | 65,36 | 74,20 | 86,08 | 75,03 | 86,46 | 86,04 | 77,60 | 89,13 | 72,13 | 87,13 | 79,00 |
| Qwen3.5-9B EvoLMM (baseline) | 68,11 | 67,16 | 72,73 | 86,25 | 73,99 | 86,33 | 86,60 | 75,20 | 89,91 | 70,45 | 87,71 | 78,59 |
| Qwen3.5-9B GLC-V4 (media 3 semillas ± SD) | 71,55 ± 1,35 | 66,02 ± 0,35 | 75,80 ± 0,27 | 89,18 ± 0,00 | 75,56 ± 0,14 | 88,00 ± 0,22 | 86,96 ± 0,36 | 83,27 ± 0,25 | 89,95 ± 0,39 | 73,47 ± 0,70 | 87,90 ± 0,44 | 80,69 ± 0,24 |
| Qwen3.5-9B GLC-V4 s42 (r=48) | 71,33 | 65,80 | 75,80 | 89,18 | 75,42 | 88,24 | 86,84 | 83,50 | 89,51 | 73,29 | 87,41 | 80,57 |
| Qwen3.5-9B GLC-V4 s43 (r=48) | 73,00 | 66,42 | 76,07 | 89,18 | 75,56 | 87,95 | 86,68 | 83,30 | 90,24 | 74,24 | 88,06 | 80,97 |
| Qwen3.5-9B GLC-V4 s44 (r=48) | 70,33 | 65,83 | 75,53 | 89,18 | 75,69 | 87,82 | 87,36 | 83,00 | 90,09 | 72,87 | 88,24 | 80,54 |
| Qwen3-VL-8B Base | 57,22 | 65,24 | 65,00 | 85,31 | 70,85 | 83,87 | 85,04 | 69,50 | 88,61 | 71,82 | 86,79 | 75,39 |
| Qwen3-VL-8B EvoLMM (baseline) | 56,11 | 66,29 | 65,60 | 85,82 | 71,76 | 84,26 | 85,52 | 68,70 | 88,94 | 72,34 | 88,04 | 75,76 |
| Qwen3-VL-8B Grounded Bank (media 3 semillas ± SD) | 56,52 ± 2,12 | 65,78 ± 0,28 | 67,80 ± 1,10 | 86,11 ± 0,73 | 71,15 ± 0,83 | 84,21 ± 0,21 | 85,13 ± 0,21 | 70,60 ± 1,56 | 89,06 ± 0,56 | 72,42 ± 0,34 | 87,30 ± 0,64 | 76,01 ± 0,35 |
| Qwen3-VL-8B Grounded Bank s42 (r=16) | 56,44 | 66,05 | 67,87 | 85,82 | 71,63 | 84,42 | 85,36 | 69,80 | 88,58 | 72,56 | 86,91 | 75,95 |
| Qwen3-VL-8B Grounded Bank s43 (r=16) | 54,44 | 65,80 | 66,67 | 86,94 | 70,20 | 84,20 | 84,96 | 69,60 | 89,67 | 72,03 | 88,04 | 75,69 |
| Qwen3-VL-8B Grounded Bank s44 (r=16) | 58,67 | 65,49 | 68,87 | 85,57 | 71,63 | 84,00 | 85,08 | 72,40 | 88,94 | 72,66 | 86,95 | 76,39 |

Puntos destacados declarados por el autor: Qwen3.5-9B GLC-V4 alcanza 80,69 ± 0,24 en Avg11 (+1,69 sobre base 79,00, +2,10 sobre EvoLMM 78,59; semilla pico s43 = 80,97), con 33/33 celdas semilla × benchmark estrictamente por encima de la base y 0/33 caidas significativas. Qwen3-VL-8B Grounded Bank alcanza 76,01 ± 0,35 (+0,62 sobre base 75,39; semilla pico s44 = 76,39), superando a EvoLMM (75,76), MM-Zero v3 (75,59), CVPD (75,48) y VISE (75,31) en Avg11 y en benchmarks de alucinacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, los modelos base son de 8B y 9B parametros; en precision bf16/fp16 requieren aproximadamente 16-18 GB de VRAM solo para pesos, sin contar cache KV ni procesamiento de imagen. El repositorio pesa 2,0 GB (adaptadores y artefactos).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del modelo base, serian necesarias GPU de 24 GB o mas (p. ej. RTX 4090) para bf16, o GPU de datacenter (A100, H100) para mayor throughput.
- Cabe en consumer GPU: no confirmado por el autor; con cuantizacion del modelo base (no distribuida en este repo) podria caber en GPUs de 16-24 GB, pero es una inferencia no verificada.
- Opciones de despliegue: la libreria declarada es peft; no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. El protocolo de evaluacion usa eval_peft.py con el VLM base mas el adaptador Solver.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / metodo | Parametros base | Contexto | Avg11 (protocolo del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B GLC-V4 (este repo) | 9B (LoRA r=48) | No disponible | 80,69 ± 0,24 | Apache 2.0 | Hugging Face (adaptadores) |
| Qwen3.5-9B Base | 9B | No disponible | 79,00 | Apache 2.0 (Qwen) | Hugging Face |
| Qwen3.5-9B EvoLMM | 9B | No disponible | 78,59 | No disponible | No disponible |
| Qwen3-VL-8B Grounded Bank (este repo) | 8B (LoRA r=16) | No disponible | 76,01 ± 0,35 | Apache 2.0 | Hugging Face (adaptadores) |
| Qwen3-VL-8B Base | 8B | No disponible | 75,39 | Apache 2.0 (Qwen) | Hugging Face |
| MM-Zero v3 | No disponible | No disponible | 75,59 | No disponible | No disponible |
| CVPD | No disponible | No disponible | 75,48 | No disponible | No disponible |
| VISE | No disponible | No disponible | 75,31 | No disponible | No disponible |

Los valores de Avg11 corresponden al protocolo congelado descrito en la model card; los metodos comparados se evaluan sobre Qwen3-VL-8B segun los datos del autor.

## Limitaciones y advertencias

- Solo ingles: el campo language declara unicamente `en`; no se garantiza rendimiento en castellano ni en otros idiomas.
- No son pesos completos: el repositorio contiene adaptadores PEFT/LoRA; es obligatorio cargar el modelo base correspondiente (Qwen/Qwen3.5-9B o Qwen/Qwen3-VL-8B-Instruct) con la misma configuracion de rango (r=48 o r=16).
- Riesgo de alucinacion: aunque POPE y HallusionBench mejoran respecto a la base, los valores absolutos (POPE ~89-90, HallusionBench ~72-74) indican que sigue habiendo errores de fidelidad visual; no debe usarse sin verificacion en dominios criticos.
- Variabilidad entre semillas: el SD en MMMU para Qwen3-VL-8B Grounded Bank es de ±2,12 y en MathVista ±1,56, lo que indica sensibilidad al entrenamiento; los resultados deben interpretarse con la media de tres semillas, no con una sola.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base Qwen debe verificarse por separado y puede imponer condiciones adicionales.
- Repositorio sin traccion publica: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni soporte de la comunidad.
- Protocolo de evaluacion especifico: los resultados usan thinking desactivado, prompts directos y decodificacion greedy; otros ajustes de inferencia pueden dar cifras distintas.
- Fecha del articulo (arXiv:2612.29446) y del repositorio (diciembre de 2026) son posteriores al conocimiento de referencia; no hay verificacion independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Ritesh-hf/Grounded-Self-Evolving-Curriculum
- Articulo arXiv: https://arxiv.org/abs/2612.29446
- Pagina del proyecto: https://mbzuai-oryx.github.io/Grounded-Self-Evolving-Curriculum/
- Repositorio GitHub: https://github.com/mbzuai-oryx/Grounded-Self-Evolving-Curriculum
- Licencia en GitHub: https://github.com/mbzuai-oryx/Grounded-Self-Evolving-Curriculum/blob/main/LICENSE
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
