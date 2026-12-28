# ridloabelian/nusaedu-qwen3-8b-gguf

## Resumen

NusaEdu-8B v1.0 (GGUF) es la distribucion cuantizada en formato GGUF del modelo NusaEdu-8B v1.0, un ajuste fino de Qwen/Qwen3-8B mediante un adaptador LoRA (ridloabelian/nusaedu-qwen3-8b-lora) orientado a educacion y razonamiento en indonesio. Lo desarrolla Ridlo Abelian y forma parte del conjunto NusaStack v2.4 y del benchmark NusaBench 1.0, descritos en el informe tecnico arXiv:2612.31735. El autor no publica un numero de parametros verificado; el identificador del modelo indica la base Qwen3-8B.

El modelo resuelve un problema concreto: que un LLM de 8B base mantenga el razonamiento en indonesio en lugar de derivar al ingles, y que responda con exactitud verificable en tareas educativas. Segun la model card, sobre un conjunto no visto de 360 ejemplos la precision exacta verificable pasa de 42,78 % a 69,72 %, la pureza de razonamiento en indonesio de 0,00 % a 99,44 % y la precision de abstenerse (n = 60) de 58,33 % a 76,67 %.

La relevancia practica esta en la distribucion: los pesos se ofrecen en GGUF Q4_K_M (4,68 GB) y el adaptador LoRA en F16 GGUF (166,5 MB), convertidos con llama.cpp release b13097, con arranque en un solo comando mediante Ollama. Esto permite ejecutar el ajuste en GPU de consumo o en CPU, sin PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-8B) con ajuste fino LoRA; arquitectura interna no detallada en la model card |
| Parametros totales | no disponible (recuento sin verificar; el ID indica base Qwen3-8B) |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (pesos fusionados) y LoRA adaptador en F16 GGUF |
| Idiomas soportados | no disponible en metadatos; la model card declara enfasis en indonesio |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13097), mas Modelfile para Ollama |

Ficheros publicados:

| Fichero | Tipo | Tamano | SHA-256 |
|---|---|---:|---|
| nusaedu-qwen3-8b-v1-Q4_K_M.gguf | Fusionado Q4_K_M | 4,68 GB | f050728109fb3984065dbaed6721f3a376d9359aa9160d38a5bf93ccfb257d6b |
| nusaedu-qwen3-8b-v1-lora-f16.gguf | Adaptador LoRA F16 | 166,5 MB | a05c39321702be71b45f567ca2eb1e9225dd3a04efda3b5ec454b38e025527fc |
| Modelfile | Modelfile de Ollama | - | - |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso, y aplica un ajuste fino con LoRA (ridloabelian/nusaedu-qwen3-8b-lora) para especializarlo en tareas educativas en indonesio. En la distribucion se ofrecen dos variantes: los pesos LoRA con el adaptador fusionado y cuantizados a Q4_K_M (archivo de 4,68 GB) y el adaptador LoRA en F16 GGUF (166,5 MB) para aplicar sobre la base. La conversion se realizo con llama.cpp release b13097.

Los datos de entrenamiento, el numero de tokens, la composicion del dataset y si hubo RLHF o DPO no se detallan en la model card. Se referencia el dataset ridloabelian/nusaedu-bench como conjunto de evaluacion y el informe tecnico arXiv:2612.31735 ("NusaStack: An Open Zero-PyTorch Sovereign Indonesian AI Suite and NusaBench 1.0 Zero-Leakage Benchmarks"). No se describe ninguna innovacion de decodificacion especulativa ni de atencion lineal.

## Capacidades

- Generacion de texto en indonesio con razonamiento mantenido en ese idioma (pureza de razonamiento en indonesio del 99,44 % segun la evaluacion del autor), presumiblemente mediante etiquetas think heredadas de Qwen3.
- Ajuste para dar respuestas exactas verificables en ambito educativo (69,72 % de precision en el conjunto no visto de 360 ejemplos).
- Capacidad de abstenerse ante preguntas sin fundamento (76,67 % de precision de abstencion sobre 60 casos), aunque el autor no indica como se implementa.
- La base Qwen3-8B dispone de capacidades generales de instruccion y generacion, pero no se documentan en esta model card.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas; los tags solo mencionan indonesian.
- Vision y audio: no disponibles.

## Casos de uso

- Tutoria educativa en indonesio: el modelo responde preguntas de primaria y secundaria manteniendo el razonamiento en el idioma del alumno, lo que reduce confusiones en aulas y permite usar el modelo en modo cuantizado en equipos modestos.
- Generacion de preguntas y respuestas de ejercicios: a partir de un enunciado, generar soluciones verificables y explicaciones paso a paso; la tasa de precision verificable (69,72 %) lo hace util como apoyo para docentes, no como fuente unica de verdad.
- Sistemas de abstención en juegos de preguntas: el modelo puede declinar responder cuando no tiene informacion solvente (76,67 % de abstencion en la evaluacion del autor), util en aplicaciones donde una respuesta erronea cuesta mas que un "no lo se".
- Despliegue local en Ollama: con `ollama run hf.co/ridloabelian/nusaedu-qwen3-8b-gguf:Q4_K_M` el modelo se ejecuta en portatiles o estaciones con 8-12 GB de memoria, sin PyTorch, para demos y prototipos.
- Filtrado y clasificacion de contenidos en indonesio: usar el modelo para puntuar o etiquetar textos de contenido educativo, aprovechando su ajuste al idioma.
- Aplicacion del adaptador LoRA sobre la base Qwen3-8B: combinar `nusaedu-qwen3-8b-v1-lora-f16.gguf` con la base para integrar el ajuste en pipelines que ya despliegan Qwen3-8B con llama.cpp, sin duplicar los pesos completos.
- Evaluacion comparativa de razonamiento en indonesio: usar el modelo y el benchmark nusaedu-bench para comparar variantes de ajuste en investigacion sobre modelos de bajo coste.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto no visto (n = 360):

| Metrica | Base | NusaEdu-8B v1.0 |
|---|---:|---:|
| Exact Verifiable Answer Accuracy (n = 360) | 42,78 % | 69,72 % |
| Pureza de razonamiento en indonesio | 0,00 % | 99,44 % |
| Precision de abstencion (n = 60) | 58,33 % | 76,67 % |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el archivo Q4_K_M ocupa 4,68 GB; se necesita margen para el contexto y el calculo. No hay mediciones publicadas de pico de VRAM. Como referencia practica, entre 6 y 8 GB de memoria suele ser suficiente para Q4_K_M con contexto moderado, pero es una estimacion no verificada.
- GPU recomendadas: no disponibles en la model card. Cualquier GPU con 8 GB o mas (por ejemplo, RTX 3070/4060 Ti en adelante) o aceleracion CPU mediante llama.cpp, al estar distribuido en GGUF; las cifras concretas de latencia no se documentan.
- Cabe en GPU de consumo: si, al estar cuantizado a Q4_K_M y pesar 4,68 GB, aunque no hay datos de throughput del autor.
- Despliegue: llama.cpp (release b13097 para la conversion), Ollama mediante el `Modelfile` incluido, y cualquier runtime compatible con GGUF. Inferencia con las etiquetas think, si se usan en esta variante, debe gestionarla el runtime o el cliente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| NusaEdu-8B v1.0 (GGUF) | no verificado (base Qwen3-8B) | no disponible | 69,72 % precision verificable; 99,44 % pureza en indonesio (evaluacion del autor) | Apache 2.0 | GGUF y LoRA F16 en HF, Ollama |
| Qwen3-8B (base) | 8B (segun la base declarada) | no disponible en la ficha | Base del ajuste; 42,78 % de precision verificable segun el autor | Apache 2.0 | Pesos originales en HF |
| Otros modelos especializados en indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no aporta datos que permitan comparar con otros modelos de la misma categoria, mas alla de la referencia a Qwen3-8B.

## Limitaciones y advertencias

- Los parametros totales no estan verificados; no se debe inferir tamano de pesos ni requisitos de VRAM a partir del identificador del modelo.
- La evaluacion procede del propio autor (n = 360 y n = 60), con el benchmark nusaedu-bench que tambien es suyo; los resultados no son comparables con benchmarks publicos (MMLU, HumanEval, etc.) ni han sido replicados.
- No se detallan datos de entrenamiento, contexto maximo, sesgos conocidos ni rendimiento fuera del indonesio.
- El ajuste puede degradar capacidades generales de la base Qwen3-8B que no se hayan conservado en el LoRA; no hay datos para evaluarlo.
- Riesgo de alucinacion: el modelo puede dar respuestas erroneas; la tasa de abstencion de 76,67 % sobre 60 casos implica que alrededor de una cuarta parte de las abstenciones esperadas no se producen.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, con obligacion de mantener el aviso de licencia y la atribucion. Los terminos de la base Qwen3-8B deben verificarse por separado.
- El Modelfile de Ollama puede depender de configuraciones de la base (por ejemplo, el tratamiento de las etiquetas think) que no estan documentadas en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-gguf
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de evaluacion: https://huggingface.co/datasets/ridloabelian/nusaedu-bench
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
- Perfil del autor (Google Scholar): https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- Perfil del autor (ORCID): https://orcid.org/0009-0004-6302-5608
- Arranque en Ollama: `ollama run hf.co/ridloabelian/nusaedu-qwen3-8b-gguf:Q4_K_M`
