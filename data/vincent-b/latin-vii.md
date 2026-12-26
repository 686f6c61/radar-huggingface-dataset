# vincent-b/latin-vii

## Resumen

LATIN-VII es un modelo de generacion de texto de 7,28 millones de parametros desarrollado por el usuario vincent-b en el marco del proyecto Varro, una iniciativa que construye un corpus de latin clasico con licencias libres y entrena modelos especializados unicamente en esa lengua. A diferencia de los modelos multilingues actuales, LATIN-VII se entrena desde inicializacion aleatoria exclusivamente con texto en latin clasico, sin datos en ingles ni en lenguas modernas, lo que lo convierte en una pieza de investigacion sobre aprendizaje de morfologia y sintaxis en un regimen de datos muy limitado.

El modelo es un transformer decoder-only con 7.278.912 parametros, 6 capas, dimension de modelo de 288, 8 cabezas de atencion y una ventana de contexto de 512 tokens. Fue entrenado el 22 de diciembre de 2026 durante aproximadamente 3 horas en un Apple M2 usando MLX, sobre 4,73 millones de palabras de latin clasico (142,3 millones de tokens vistos, unas 14,2 epocas). Es relevante como demostracion reproducible y redistribuible de lo que se puede lograr con un corpus pequeno y una arquitectura ajustada al limite de datos disponible.

El modelo se distribuye en formato MLX/safetensors, con licencia CC-BY-SA-4.0, y requiere Apple Silicon para su ejecucion mediante el cargador incluido en el repositorio. No es compatible con la arquitectura de `transformers` sin adaptaciones, y el autor lo presenta explicitamente como un artefacto de investigacion y demostracion, no como un oraculo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm, MLP GELU a 4x, sin sesgos, embeddings de entrada atados a la cabeza de salida, embeddings posicionales aprendidos |
| Parametros totales | 7.278.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (el repositorio se distribuye en safetensors/MLX; no se documentan cuantizaciones especificas) |
| Idiomas soportados | Latin clasico (codigo `la`) unicamente |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (MLX), con `tokenizer.json` incluido |

## Arquitectura y entrenamiento

LATIN-VII es un transformer decoder-only de 6 capas con `d_model` de 288 y 8 cabezas de atencion. Usa normalizacion pre-norm, activacion GELU en el MLP con expansion 4x, ausencia de sesgos en las capas lineales, embeddings de entrada compartidos con la matriz de salida y embeddings posicionales aprendidos. El vocabulario es de 4.000 tokens, generado con BPE a nivel de bytes entrenado sobre el propio corpus; el autor justifica este tamano porque obliga al tokenizador a aprender raices y terminaciones latinas (por ejemplo, `amabamus` se segmenta como `am · ab · amus`) en lugar de memorizar paradigmas completos, y mantiene la tabla de embeddings proporcional al tamano del modelo.

El entrenamiento se realizo desde inicializacion aleatoria sobre el split clasico del corpus Varro: 211 documentos y 4.728.242 palabras datables antes del 200 d.C., procedentes en su mayoria de Perseus Digital Library (93,2%, CC-BY-SA-4.0), Tesserae (2,6%, UB-Public-License-1.0), DigilibLT (2,2%, CC-BY-SA-4.0), The Latin Library (2,1%, dominio publico) y Latin Wikisource (0,0%, CC-BY-SA-4.0). Se procesaron 142,3 millones de tokens en 14,2 epocas sobre 10,02 millones de tokens unicos, lo que equivale a unos 20 tokens por parametro. Cada documento de entrenamiento comienza con las etiquetas `<|endoftext|>` y `<CLASSICAL>`, que el cargador antepone automaticamente. El autor no menciona fases de RLHF ni DPO; el entrenamiento descrito es puramente de modelado de lenguaje autoregresivo.

## Capacidades

- Generacion de texto en latin clasico exclusivamente, con normalizacion ortografica clasica (`u` por `v`, `i` por `j`).
- Morfologia latina mayoritariamente bien formada y esqueleto de palabras funcionales genuinamente latino, segun la model card.
- Coherencia local a nivel de sintagma y oracion corta, sin coherencia global ni argumentacion sostenida.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues: nunca ha visto texto fuera del latin clasico.
- No dispone de modo de razonamiento explicito, vision ni audio.
- Conocimiento del periodo clasico limitado al corpus de entrenamiento; el tokenizador incluye etiquetas para otros periodos, pero el modelo solo fue entrenado con la etiqueta `<CLASSICAL>`, por lo que las demas carecen de significado aprendido.

## Casos de uso

- Investigacion academica sobre aprendizaje morfologico en regimen de datos escasos: utilizar el modelo como linea base reproducible para estudiar cuanto aprende un transformer pequeno sobre flexion nominal y verbal latina con 10 millones de tokens unicos.
- Demostracion educativa de entrenamiento desde cero: emplear el repositorio, el tokenizador y los pesos para ilustrar en docencia el ciclo completo de entrenamiento de un modelo de lenguaje sobre un dominio cerrado.
- Generacion de ejemplos morfologicos para ejercicios de latin: el modelo produce formas flexionadas con terminaciones plausibles que pueden servir como material de practica, siempre revisadas por un especialista.
- Estudio de memorizacion en modelos pequenos: el protocolo de evaluacion del autor (busqueda exacta de ventanas de 3 a 12 palabras contra el corpus) puede reutilizarse para medir fuga de datos de entrenamiento en otros modelos.
- Pruebas de protocolos de evaluacion por autor: el split por autor completo sirve como referencia metodologica para evaluaciones de generalizacion fuera de dominio en corpus historicos.
- Evaluacion de herramientas MLX en Apple Silicon: el modelo permite medir latencia, throughput y consumo de memoria de MLX en un caso real de transformer de 7 millones de parametros.
- Prototipado de interfaces de autocompletado para textos latinos breves: dada su ventana de 512 tokens y su baja latencia previsible en M2, puede integrarse en demos locales de continuacion de texto.

## Benchmarks y rendimiento

| Metrica | LATIN-VII | Referencia |
|---|---|---|
| Perplejidad en split de validacion (por autor) | 60,9 | 161,9 (linea base bigramas interpolados en el mismo split) |
| Ventanas de 3 palabras presentes en entrenamiento | 14,2% | 5,1% (latin real no visto) |
| Ventanas de 4 palabras presentes en entrenamiento | 1,1% | 0,4% (latin real no visto) |
| Ventanas de 5 palabras presentes en entrenamiento | 0,0% | 0,0% (latin real no visto) |
| Ventanas de 6, 8 y 12 palabras presentes en entrenamiento | 0,0% | 0,0% (latin real no visto) |

La evaluacion separa validacion por autor completo, con el 0,09% del texto retenido identificandose como repetido literal del entrenamiento. El autor declara que la linea base de bigramas se fijo antes del entrenamiento. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Requiere Apple Silicon: el modelo se entrena y distribuye en MLX, y la model card indica explicitamente que no es una arquitectura `transformers`.
- VRAM o memoria unificada estimada: el repositorio ocupa 0,1 GB, por lo que la inferencia en precision de entrenamiento cabe holgadamente en cualquier Mac con chip serie M.
- GPU recomendadas: Apple M1, M2, M3 o superiores (entrenado en M2); no se documenta soporte para GPU NVIDIA.
- Cabe en GPU de consumo en el sentido de que cabe en cualquier equipo Apple Silicon; no hay soporte documentado para CUDA.
- Opciones de despliegue: MLX con el cargador `generate.py` incluido (`pip install mlx tokenizers`), o integracion manual cargando los safetensors.
- Latencia y throughput: no disponible en la informacion proporcionada; el autor solo indica que el entrenamiento completo tomo unas 3 horas en un Apple M2.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. LATIN-VII pertenece a una categoria muy especifica (modelos de lenguaje entrenados exclusivamente en latin clasico con licencia redistribuible), y la fuente consultada no ofrece alternativas con especificaciones verificables de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El propio autor advierte que el modelo es localmente coherente pero globalmente incoherente: no sostiene un argumento entre oraciones y genera no-palabras plausibles.
- Ortografia estricta: el modelo practicamente nunca ha visto la letra `v`; los prompts deben usar `u` por `v` e `i` por `j`. El cargador incluido normaliza automaticamente, pero una tokenizacion manual debe replicarlo.
- Etiqueta de periodo obligatoria: cada documento de entrenamiento comienza con `<|endoftext|><CLASSICAL>`; si se tokeniza manualmente hay que anteponer ambas etiquetas.
- Contexto limitado a 512 tokens, lo que restringe el uso a fragmentos breves.
- Unico idioma soportado: latin clasico; no responde a prompts en castellano ni en otras lenguas.
- Riesgo de alucinacion: el autor documenta la invencion de no-palabras plausibles y la falta de coherencia global, aunque la memorizacion literal es practicamente nula a partir de 5 palabras.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribucion y compartir derivados bajo la misma licencia, lo que puede limitar la integracion en productos propietarios.
- El modelo se presenta como artefacto de investigacion y demostracion; no debe usarse como fuente autoritativa de traduccion, datacion o critica textual latina sin revision humana especializada.
- Requiere Apple Silicon; no es ejecutable en infraestructura CUDA estandar sin trabajo de conversion adicional no documentado.
- No se documenta cuantizacion; la conversion a GGUF u otros formatos no esta verificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vincent-b/latin-vii
- Proyecto Varro (GitHub): https://github.com/y-a-v-a/varro
- MLX (biblioteca de inferencia y entrenamiento): https://github.com/ml-explore/mlx
