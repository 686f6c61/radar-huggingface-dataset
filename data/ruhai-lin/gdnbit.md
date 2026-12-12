# ruhai-lin/GDNBit

## Resumen

GDN-Bit es un modelo de lenguaje de 30 millones de parámetros desarrollado por el autor independiente ruhai-lin y publicado en Hugging Face. Se trata de una Gated DeltaNet (una arquitectura de atención lineal con compuertas) cuyas capas lineales son todas BitLinear ternarias, es decir, pesos ternarios con normalización absmean y activaciones int8 por token. El modelo puede repetir su pila completa de capas T veces (looped transformer), con variantes sin bucle (T1) y con bucle ×4 (T4).

El modelo se enmarca en la competición BabyLM 2026, en la categoría Strict-Small, y está entrenado sobre 100 millones de palabras. Su relevancia radica en que combina tres líneas de investigación activas: arquitecturas de estado recurrente eficientes (Gated DeltaNet), cuantización extrema tipo BitNet (1,58 bits por peso) y transformers con bucles. El objetivo es demostrar que un modelo de este tamaño puede mantener un rendimiento competitivo frente a su equivalente en precisión completa, con una huella de memoria mucho menor.

El repositorio incluye además los modelos de referencia de precisión completa (GDN), una alternativa MatMul-free (HGRN-Bit) y un estudio de ablación sobre la dimensión de la clave de estado (dk = 16, 32 y 64), todo con tres semillas distintas. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaNet con capas lineales ternarias BitLinear (absmean ternary, activaciones int8 por token); variante con bucle de pila completa |
| Parametros totales | 30.470.472 (T1) / 30.472.520 (T4) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos ternarios (BitLinear, ~1,58 bits) con activaciones int8 por token; se distribuyen pesos safetensors |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

GDN-Bit se basa en Gated DeltaNet, un mecanismo de atención lineal con compuertas que sustituye la atención cuadrática por una recurrencia con estado matricial. La innovación principal es que todas las capas lineales del modelo usan BitLinear: los pesos se cuantizan a valores ternarios mediante normalización absmean y las activaciones a int8 por token. Esto reduce drásticamente el coste de memoria y cómputo frente a un transformer convencional. Además, el modelo admite un bucle sobre la pila completa de capas (T veces), de modo que la misma parametrización se reutiliza en profundidad sin aumentar el número de pesos.

El entrenamiento se realizó sobre el corpus BabyLM 2026 Strict-Small, con 100 millones de palabras y el tokenizador oficial de 2026. Se entrenaron tres semillas (1337, 42 y 2026) para cada configuración. Los modelos principales usan AdamW con weight decay 0,3; la ablación de dimensión de clave usa weight decay 0,1 y se compara solo internamente. El repositorio conserva checkpoints intermedios en las ramas `chck_1M` a `chck_100M`, lo que permite reproducir el análisis de edad de adquisición (AoA) y la evaluación rápida. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y modelado de lenguaje causal a pequeña escala (30M de parámetros), orientado a investigación y evaluación, no a producción general.
- Razonamiento lingüístico básico evaluado en tareas BabyLM: BLiMP (juicios gramaticales), EWoK, Entity, COMPS y GlobalPIQA.
- Comprensión lectora y correlatos de lectura humana (eye-tracking y self-paced reading).
- Clasificación de pares de frases en tareas GLUE (con fine-tuning oficial).
- Memoria recurrente de estado: capacidad de recuperar pasajes tras 256 tokens de distancia (sonda de copy-recall).
- Soporte de bucle de pila completa (T4), que mejora ligeramente el rendimiento sin aumentar parámetros.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles; el entrenamiento se limita al corpus BabyLM en inglés.

## Casos de uso

- Investigación en arquitecturas eficientes: sirve como banco de pruebas reproducible para comparar Gated DeltaNet ternaria frente a precisión completa y frente a HGRN-Bit, con tres semillas y checkpoints intermedios.
- Estudio de cuantización extrema: permite analizar el impacto de pesos ternarios en tareas lingüísticas finas (BLiMP, EWoK) con una penalización medible frente al modelo full-precision.
- Análisis de transformers con bucles: la comparación T1 frente a T4 con los mismos parámetros facilita estudiar si el cómputo recurrente en profundidad compensa la falta de parámetros adicionales.
- Modelado cognitivo del lenguaje: las métricas de Reading (eye-tracking y self-paced) y AoA permiten correlacionar el modelo con datos de adquisición infantil del lenguaje.
- Evaluación de memoria de estado recurrente: la sonda de copy-recall a L = 16, 32, 64, 128 y 256 tokens permite medir cuánta información retiene el estado tras secuencias largas.
- Docencia y divulgación: al ser un modelo pequeño con licencia MIT y pesos safetensors, es adecuado para demostrar en clase cómo funciona una Gated DeltaNet ternaria sin requerir hardware especializado.
- Reproducción de benchmarks BabyLM: el repositorio incluye scripts y CSV de evaluación que permiten replicar el pipeline oficial y comparar con la línea base GPT-2 Strict-Small.

## Benchmarks y rendimiento

Resultados oficiales de BabyLM 2026 Strict-Small, media ± desviación típica sobre las semillas 1337, 42 y 2026, checkpoint final:

| Modelo | Parametros | Dev NLL | BLiMP | Supp. | EWoK | Entity | COMPS | GPIQA | GLUE | NLP Avg | Reading | AoA | Recall gain L256 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GDN-Bit T1 | 30.470.472 | 3,479 ± 0,056 | 69,62 ± 0,30 | 57,08 ± 1,96 | 51,14 ± 0,32 | 20,52 ± 0,85 | 52,51 ± 0,28 | 35,51 ± 3,35 | 65,00 ± 1,20 | 50,20 ± 0,92 | 4,73 ± 0,79 | -0,17 ± 0,01 | 0,216 ± 0,015 |
| GDN-Bit T4 | 30.472.520 | 3,441 ± 0,024 | 70,05 ± 0,41 | 59,41 ± 2,24 | 51,29 ± 0,72 | 19,73 ± 0,36 | 52,49 ± 0,24 | 33,87 ± 0,59 | 65,21 ± 0,48 | 50,29 ± 0,41 | 5,61 ± 0,21 | -0,20 ± 0,05 | 0,226 ± 0,010 |
| GDN full precision T1 | 30.453.064 | 3,386 ± 0,022 | 70,60 ± 0,88 | 59,37 ± 0,87 | 52,72 ± 0,68 | 20,87 ± 1,47 | 52,61 ± 0,11 | 32,85 ± 1,01 | 63,76 ± 0,72 | 50,40 ± 0,32 | 5,53 ± 0,57 | 0,00 ± 0,00 | 0,305 ± 0,010 |
| GDN full precision T4 | 30.455.112 | 3,332 ± 0,018 | 72,10 ± 0,30 | 60,23 ± 2,38 | 52,72 ± 0,53 | 23,53 ± 0,13 | 53,15 ± 0,18 | 33,29 ± 0,57 | 64,55 ± 0,70 | 51,37 ± 0,34 | 5,33 ± 0,14 | -0,05 ± 0,08 | 0,434 ± 0,027 |
| HGRN-Bit T1 | 30.566.304 | 3,512 ± 0,020 | 69,96 ± 0,85 | 58,61 ± 2,13 | 51,51 ± 0,21 | 19,31 ± 0,16 | 52,72 ± 0,13 | 34,85 ± 0,79 | 64,87 ± 0,60 | 50,26 ± 0,49 | 5,00 ± 0,51 | -0,17 ± 0,02 | 0,060 ± 0,004 |
| HGRN-Bit T4 | 30.568.352 | 3,511 ± 0,009 | 70,27 ± 0,26 | 59,33 ± 0,88 | 51,85 ± 0,02 | 19,38 ± 0,52 | 52,71 ± 0,23 | 32,25 ± 1,78 | 64,74 ± 0,22 | 50,08 ± 0,46 | 5,18 ± 1,02 | -0,06 ± 0,10 | 0,083 ± 0,002 |

Ablación de dimensión de clave (weight decay 0,1, sin fine-tuning GLUE salvo la referencia dk = 64):

| Modelo | Parametros | Dev NLL | BLiMP | Supp. | EWoK | Entity | COMPS | GPIQA | Reading | AoA | Recall gain L256 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GDN-Bit dk 16 T1 | 28.701.000 | 3,622 ± 0,039 | 69,11 ± 0,67 | 58,63 ± 1,11 | 50,94 ± 0,35 | 20,21 ± 0,36 | 52,81 ± 0,07 | 31,88 ± 2,75 | 5,06 ± 0,21 | -0,16 ± 0,05 | 0,137 ± 0,014 |
| GDN-Bit dk 16 T4 | 28.703.048 | 3,568 ± 0,022 | 69,47 ± 0,23 | 57,78 ± 0,78 | 50,87 ± 0,34 | 19,80 ± 0,37 | 52,39 ± 0,41 | 32,20 ± 2,16 | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 30M de parámetros con pesos ternarios, la huella es muy reducida. En safetensors ternarios empaquetados ronda los 6-10 MB de pesos; con activaciones y overhead de runtime, cabe holgadamente en cualquier GPU consumer con 4 GB o menos.
- GPU recomendadas: cualquier GPU moderna sirve; para entrenamiento o evaluación completa se usaron GPUs de 24 GB (el autor menciona micro-batches de 16 para ajustar los modelos T4 en 24 GB). Para inferencia basta una GTX 1650, RTX 3050 o incluso CPU.
- Cabe en GPU consumer: sí, en prácticamente todas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: al ser un modelo `transformers` con pesos safetensors, se puede cargar con la librería `transformers`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. La cuantización ternaria es nativa del modelo, no un formato GGUF estándar.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño, se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dev NLL | NLP Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GDN-Bit T4 (este) | 30,47M | no disponible | 3,441 | 50,29 | MIT | Hugging Face |
| GDN full precision T4 | 30,46M | no disponible | 3,332 | 51,37 | MIT (mismo repo) | Hugging Face |
| HGRN-Bit T4 | 30,57M | no disponible | 3,511 | 50,08 | MIT (mismo repo) | Hugging Face |
| GPT-2 Strict-Small (línea base oficial) | ~30M | 1.024 tokens (GPT-2 estándar) | no disponible en la ficha | no disponible en la ficha | MIT | Hugging Face |

La comparación directa más informativa es interna: GDN-Bit T4 queda a 0,109 de NLL del GDN de precisión completa T4 y a 1,08 puntos de NLP Avg, mientras que supera a HGRN-Bit T4 en NLL y NLP Avg. Frente a GPT-2 Strict-Small, el repositorio indica que reproduce sus puntuaciones oficiales con el mismo pipeline, pero no se incluyen esos números en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación de 30M de parámetros: no es adecuado para generación de texto en producción ni para tareas de razonamiento complejo.
- Entrenado exclusivamente sobre BabyLM 2026 Strict-Small (100M palabras), un corpus limitado; el conocimiento del mundo es muy reducido y el riesgo de alucinación es alto en preguntas abiertas.
- Idiomas: no se documenta soporte multilingüe; se asume inglés por el corpus BabyLM.
- Longitud de contexto: no disponible; al ser un modelo recurrente, la ventana efectiva depende del estado, pero no se publica una cifra oficial.
- Sesgos: no se documenta ninguna evaluación de sesgos; al entrenarse con un corpus académico pequeño, puede reflejar sesgos del mismo.
- Licencia MIT: permite uso comercial, pero el modelo no está pensado para ello y su calidad en tareas reales es limitada.
- La cuantización ternaria es nativa y específica de la implementación BitLinear del autor; no es directamente compatible con herramientas estándar de cuantización (GPTQ, AWQ, GGUF).
- Las métricas de AoA negativas o cercanas a cero indican que la correlación con la edad de adquisición infantil no es significativa según el scorer oficial.
- El repositorio ocupa 114,3 GB por incluir múltiples semillas, checkpoints intermedios y modelos de ablación; descargar el modelo completo no es necesario para usar una sola variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruhai-lin/GDNBit
- Repositorio del autor en Hugging Face (perfil): https://huggingface.co/ruhai-lin
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
