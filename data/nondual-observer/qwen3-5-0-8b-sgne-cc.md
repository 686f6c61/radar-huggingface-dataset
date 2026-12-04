# Nondual-Observer/Qwen3.5-0.8B-SGNE-CC

## Resumen

Qwen3.5-0.8B-SGNE-CC es un checkpoint derivado de Qwen/Qwen3.5-0.8B publicado por el investigador independiente Igor M. Zhuk (cuenta Nondual-Observer). No se trata de un fine-tuning convencional: el autor aplica una tecnica de edicion de pesos en espacio de pesos denominada SGNE-CC (Spherical Gated Norm-preserving Edit, Column-Constrained), parte del estudio "DNA Weight Editing", que modifica directamente un conjunto acotado de matrices del modelo base sin reentrenamiento.

El modelo conserva la arquitectura del base Qwen3.5-0.8B (transformer hibrido con capas de atencion y capas recurrentes GatedDeltaNet) y sus 873.438.784 parametros, y se distribuye tanto como checkpoint BF16 listo para inferencia como parche compacto de 3,13 MiB (`sgne_cc_dna_delta.npz`) verificable criptograficamente contra el modelo oficial. La edicion afecta a 802 columnas de `mlp.down_proj` en 15 capas feed-forward, 1.182 columnas de `linear_attn.out_proj` en 9 capas GatedDeltaNet y una fila de compuerta recurrente, en total 2.032.640 escalares (0,270% de los pesos de texto).

Su relevancia es metodologica: el autor sostiene que gran parte de la mejora atribuida a ediciones previas de pesos (MIT-p50c) dependia de muestreo aleatorio y penalizacion de presencia, y que bajo decodificacion greedy pura SGNE-CC supera a MIT-p50c en las cinco suites evaluadas. El modelo esta pensado para investigadores interesados en programacion de espacio de pesos, no como sustituto de produccion de un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: capas de atencion + capas recurrentes GatedDeltaNet (arquitectura Qwen3.5) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (limite de nuevos tokens usado en la evaluacion; contexto nativo del base no disponible) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); cuantizaciones GGUF/INT de terceros no disponibles |
| Idiomas soportados | en, zh, ru, de, es, fr, ja, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) + parche NPZ (`sgne_cc_dna_delta.npz`, 3,13 MiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.5-0.8B: un transformer hibrido que combina capas de atencion con capas recurrentes lineales GatedDeltaNet. La intervencion SGNE-CC no reentrena el modelo; edita pesos existentes preservando la norma de columna dentro del redondeo BF16 (desviacion maxima del 0,1625%, ratio en [0,998375, 1,001620]). El parche modifica 2.032.640 escalares (1.993.382 cambiados a nivel de bit en BF16), con un angulo de rotacion mediano de 8,8 grados y maximo de 93,7 grados.

La distribucion del cambio es deliberadamente repartida: el primer modo singular concentra el 67,58% de la energia de actualizacion en la capa 15, el 73,43% en la capa 19 y el 55,92% en la capa 23. Se editan 15 capas feed-forward (`mlp.down_proj`) y 9 capas recurrentes GatedDeltaNet (`linear_attn.out_proj`), sin tocar las capas de atencion, mas una unica fila de compuerta recurrente (fila 12 de la capa 16, coseno 0,986582). El autor no documenta en la informacion disponible el volumen de tokens de entrenamiento del base ni si hubo RLHF/DPO; esos datos corresponden a la model card de Qwen/Qwen3.5-0.8B, no incluida aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno en ocho idiomas (en, zh, ru, de, es, fr, ja, ar).
- Razonamiento matematico: evaluado sobre MATH-500 en el estudio del autor.
- Razonamiento logico y de sentido comun: evaluado sobre BBH-160.
- Generacion de codigo: evaluado sobre HumanEval-164.
- Modo de razonamiento (tag `reasoning` en la model card) heredado del base.
- Entrada image-text-to-text segun los tags del repositorio (capacidad multimodal declarada, sin detalles de implementacion en la informacion disponible).
- Inferencia determinista bajo decodificacion greedy (T = 0, pp = 0) sin muestreo aleatorio ni penalizacion de presencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en edicion de pesos: reproducir el experimento SGNE-CC aplicando el parche de 3,13 MiB sobre Qwen/Qwen3.5-0.8B oficial y verificar la geometria de pesos en FP64 con `apply_dna_patch.py --verify-only`. Es el uso principal para el que se publica el checkpoint.
- Auditoria de metodologia de benchmarks: comparar resultados bajo decodificacion greedy frente a ajustes de model card (T = 0,6, pp = 1,5) para detectar dependencias de muestreo en estudios de edicion de pesos.
- Evaluacion de razonamiento matematico en modelos pequenos: ejecutar MATH-500 con el limite de 32.768 nuevos tokens para estudiar el efecto de la edicion sobre problemas de varios pasos.
- Pruebas de generacion de codigo en entornos con recursos limitados: el tamano de 0,87B parametros permite ejecutar HumanEval-164 en una unica GPU consumer con BF16.
- Experimentos de destilacion o comparacion de tecnicas: usar el checkpoint como referencia frente a MIT-p50c y otras ediciones sobre el mismo base para aislar el efecto de cada tecnica.
- Despliegue de bajo coste para prototipos multilingues: servir el modelo con vLLM (`--max-model-len 32768`) en ocho idiomas para demos internas donde el coste computacional es critico.
- Docencia y formacion: ilustrar en cursos de interpretabilidad y programacion de espacio de pesos como un cambio del 0,270% de los pesos puede alterar el comportamiento medido en benchmarks.

## Benchmarks y rendimiento

La informacion disponible describe la matriz 5 x 2 (cinco suites bajo decodificacion greedy y bajo ajustes de model card) a un limite de 32.768 nuevos tokens, pero solo aporta cifras concretas de MATH-500 para la comparacion MIT-p50c frente a SGNE-CC. No se proporcionan los valores numericos de SGNE-CC en cada suite.

| Benchmark | Condicion | MIT-p50c | SGNE-CC |
|---|---|---|---|
| MATH-500 (estricto, 500 problemas) | Greedy (T = 0, pp = 0) | 25/500 (5,00%) | supera a MIT-p50c (valor no disponible) |
| MATH-500 (estricto, 500 problemas) | Model card (T = 0,6, pp = 1,5) | 259/500 (51,80%) | no disponible |
| BBH-160 | Greedy | no disponible | supera a MIT-p50c (valor no disponible) |
| HumanEval-164 | Greedy | no disponible | supera a MIT-p50c (valor no disponible) |
| Resto de suites (2 de 5) | Greedy y model card | no disponible | no disponible |

El autor afirma que SGNE-CC supera a MIT-p50c en las 5 de 5 suites bajo decodificacion greedy, y que la precision de MIT-p50c cae entre 2,2x y 13,5x al eliminar muestreo y penalizacion de presencia. No se han publicado en la informacion disponible los resultados absolutos de SGNE-CC por suite ni comparaciones con el modelo base sin editar.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1,75 GB solo para pesos (873M parametros x 2 bytes), mas cache KV y activaciones; en la practica entre 3 y 6 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,9-1,2 GB para pesos; en 4 bits, en torno a 0,5-0,7 GB (cuantizaciones no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; en centros de datos, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 8 GB o mas; tambien en CPU con suficiente RAM.
- Opciones de despliegue: vLLM (comando documentado con `--language-model-only --max-model-len 32768`), Transformers con `AutoModelForCausalLM` en `torch.bfloat16` y `device_map="auto"`, y SGLang segun la model card. Compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-0.8B-SGNE-CC | 873M | 32.768 (limite de evaluacion) | Apache-2.0 | Edicion de pesos SGNE-CC sobre Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B | 873M | no disponible | Apache-2.0 | Modelo base sin editar; referencia de comparacion |
| MIT-p50c (edicion sobre el mismo base) | 873M | no disponible | no disponible | Tecnica de edicion de pesos previa; cae a 5,00% en MATH-500 bajo greedy |
| DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2 | 1,5B | no disponible | no disponible | Seguimiento del mismo autor con SGNE-CC v2 sobre otro base |

No se dispone de comparaciones con modelos generalistas de tamano similar (por ejemplo, variantes de 1B de otras familias) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el objetivo declarado es estudiar edicion de pesos, no competir como modelo generalista de produccion.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del base Qwen3.5-0.8B, no descritos aqui.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en un modelo de 0,87B el riesgo es estructuralmente alto en tareas abiertas.
- Dependencia de la decodificacion: el rendimiento medido cambia drasticamente entre greedy y ajustes de model card (el caso de MIT-p50c pasa de 51,80% a 5,00% en MATH-500), por lo que cualquier comparacion debe fijar los parametros de muestreo.
- Cobertura de benchmarks incompleta: solo hay cifras absolutas publicas para MATH-500 en la comparacion; el resto de suites se describe cualitativamente.
- Idiomas: ocho idiomas declarados; no hay evaluacion por idioma en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; la verificacion del parche requiere ejecutar scripts propios (`apply_dna_patch.py`).
- Capacidad multimodal declarada en los tags (image-text-to-text) sin documentacion tecnica en la informacion disponible; conviene validarla antes de usarla.
- Fecha de publicacion futura respecto a la mayoria de referencias del ecosistema; verificar la vigencia de los enlaces y DOIs antes de citarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nondual-Observer/Qwen3.5-0.8B-SGNE-CC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Preprint combinado SGNE-CC v1 + v2: https://hexagonmath.org/abs/2611.00955v1 (PDF: https://hexagonmath.org/pdf/2611.00955v1)
- Paper completo de benchmarks y verificador CPU: https://github.com/Nondual-Observer/dna-weight-editing
- Deposito Zenodo: https://doi.org/10.5281/zenodo.24235218
- Seguimiento SGNE-CC v2 sobre DeepSeek-R1-Distill-Qwen-1.5B: https://huggingface.co/Nondual-Observer/DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2
- Repositorio del seguimiento v2: https://github.com/Nondual-Observer/deepseek-r1-1.5b-sgne-cc-v2
- DOI del seguimiento v2: https://doi.org/10.5281/zenodo.24398165
- Replicacion independiente en llama.cpp (Dave Uhlemann): https://doi.org/10.5281/zenodo.24420522
- Marco teorico DOT, parte I: https://hexagonmath.org/abs/2612.00140v1 (PDF: https://hexagonmath.org/pdf/2612.00140v1)
- Marco teorico DOT, parte II: https://hexagonmath.org/abs/2612.00141v1 (PDF: https://hexagonmath.org/pdf/2612.00141v1)
- Repositorio DOTheory: https://github.com/Nondual-Observer/DOTheory
- DOI conceptual Zenodo DOT: https://doi.org/10.5281/zenodo.23481643
- Blog de referencia sobre programacion de espacio de pesos (MIT CSAIL): https://rikiyat.github.io/blog/weight-space-programming/
- ORCID del autor: https://orcid.org/0009-0003-1670-8388
