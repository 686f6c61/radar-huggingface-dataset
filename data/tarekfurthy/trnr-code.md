# tarekfurthy/trnr-code

## Resumen

trnr-code es una ternarización post-entrenamiento de los pesos de los expertos del modelo OLMoE-1B-7B-0125-Instruct, desarrollada por tarekfurthy. El modelo conserva la arquitectura MoE original de OLMoE (7B parámetros totales, 1B activos) pero comprime únicamente las matrices de los expertos a valores ternarios {-1, 0, +1} empaquetados en el tipo TQ1_0 de llama.cpp, alcanzando 1,6875 bits por peso y un 46% de ceros exactos. El resto de componentes (atención, embeddings, cabeza de salida y router) permanece en F16.

La relevancia técnica del trabajo reside en el método de cuantización: una rotación ortogonal aleatoria compartida por las 16 capas aplicada a la entrada de gate_up, con el router plegado por la misma rotación para preservar el enrutamiento, seguida de escalas ternarias por bloque de 256 columnas ajustadas mediante mínimos cuadrados ponderados por la Hessiana y realimentación de error GPTQ canónico. El resultado se empaqueta byte a byte en el formato TQ1_0 nativo de llama.cpp.

El modelo requiere obligatoriamente un fork de llama.cpp (trnr.cpp) que añade el tensor de rotación `trnr.rot`; sobre llama.cpp estándar el modelo carga pero produce salida corrupta. El checkpoint es experimental: la perplejidad resultante es 3,08x la del fp16 de referencia (28,23 frente a 9,1512 en wikitext-2-raw), y los benchmarks downstream de este checkpoint concreto todavía no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (OLMoE), expertos ternarizados, resto F16 |
| Parametros totales | 7B (modelo base OLMoE-1B-7B) |
| Parametros activos | 1B (modelo base OLMoE-1B-7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ1_0 (ternario, 1,6875 bits/peso en expertos) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de OLMoE-1B-7B-0125-Instruct, un transformer con mezcla de expertos de 7B parámetros totales y 1B activos. La intervención de trnr-code no es un fine-tuning sino una ternarización post-entrenamiento: no se usó fine-tuning en ningún momento. El procedimiento consta de cuatro pasos. Primero, se aplica una rotación ortogonal aleatoria densa R, compartida por las 16 capas, a la entrada de las matrices gate_up de los expertos, plegando el router por la misma R para que el enrutamiento quede inalterado. Segundo, se ajusta una escala ternaria por bloque de 256 columnas de entrada mediante un objetivo de mínimos cuadrados ponderado por la Hessiana. Tercero, se aplica realimentación de error GPTQ canónico entre bloques, con una Hessiana por experto para down_proj. Cuarto, los bytes se empaquetan en el layout de TQ1_0, verificado byte-idéntico al codificador propio de llama.cpp.

El autor documenta que el pipeline alcanza 0,1954 de NMSE frente al óptimo escalar ternario para pesos gaussianos de 0,1903, es decir, está en el óptimo para este alfabeto de tres niveles. El gap restante respecto a fp16 es atribuible al propio esquema ternario, no al ajuste. El cuantizador TQ1_0 estándar de llama.cpp es inutilizable para este modelo (su escala absmax lleva el ~92% de los pesos a cero y produce perplejidad 5178); la escala aprendida por bloque es lo que hace funcionar el formato.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base OLMoE-1B-7B-0125-Instruct, con la degradación propia de la ternarización de expertos.
- Capacidad de código y matemáticas del modelo base, degradada de forma no medida en este checkpoint.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Inferencia en CPU sin GPU y sin kernels personalizados, a ~16 tok/s con 4 hilos.
- No incluye visión, audio ni modo thinking.

## Casos de uso

- Experimentación en investigación sobre cuantización ternaria: permite reproducir y auditar el pipeline completo (rotación, escalas por bloque, GPTQ, empaquetado TQ1_0) sobre un MoE real, sirviendo como referencia para comparar estrategias de ternarización.
- Despliegue en CPU de bajo coste: con ~16 tok/s en 4 hilos y sin GPU, es viable para prototipos y demos interactivas donde no hay acelerador disponible.
- Evaluación de la relación perplejidad-calidad: útil para estudiar cuánto degradan las tareas downstream cuando la perplejidad sube a 3,08x, dado que el autor advierte que la degradación es mayor de lo que sugiere wikitext.
- Pruebas de integración de formatos GGUF no estándar: sirve para validar forks de llama.cpp que añaden tensores personalizados, como el tensor de rotación `trnr.rot`.
- Generación de texto offline en entornos con restricciones de memoria: el archivo de expertos ocupa 1,359 GB a 1,6875 bits/peso, lo que reduce el espacio frente a fp16.
- Docencia y divulgación sobre MoE y cuantización extrema: el modelo y su patch ilustran de forma concreta cómo el enrutamiento puede preservarse bajo transformaciones lineales de los pesos.

## Benchmarks y rendimiento

| Metrica | trnr-code | fp16 referencia (OLMoE-1B-7B-0125-Instruct) | Ratio |
|---|---|---|---|
| Perplejidad (wikitext-2-raw, 8x512 tokens) | 28,23 | 9,1512 | 3,08x |
| Retención downstream (configuración anterior, 1,664x ppl) | 83,9% bruto / ~67% corregido por azar | — | — |
| Velocidad CPU (4 hilos, sin GPU) | ~16 tok/s | no disponible | — |

No se han publicado resultados de benchmarks downstream para este checkpoint concreto en la información disponible. El autor indica que la retención del 83,9% corresponde a una configuración anterior más suave (perplejidad 1,664x) y que para este checkpoint se espera un rendimiento materialmente peor, ya que la retención sigue al ratio de perplejidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo está pensado para inferencia en CPU. Los expertos ocupan 1,359 GB en TQ1_0; el resto de componentes en F16 añaden peso adicional no cuantificado.
- GPU recomendadas: no disponibles; el autor reporta velocidades solo en CPU.
- Cabe en GPU consumer: no confirmado en la información proporcionada.
- Despliegue: exclusivamente mediante el fork trnr.cpp (un commit sobre llama.cpp en 16f090f) o aplicando `trnr_rot.patch` a un checkout limpio. Build con `cmake -B build -DCMAKE_BUILD_TYPE=Release -DGGML_CUDA=OFF` y objetivos `llama-cli` y `llama-perplexity`. También se distribuye un árbol parcheado precompilado como `trnr.cpp.tar.gz`.
- Latencia y throughput: ~16 tok/s en 4 hilos de CPU, sin GPU y sin kernels personalizados.
- Comprobación de sanidad: el modelo debe dar perplejidad ~28,23 en wikitext-2-raw a 8x512 tokens; si da miles, el tensor de rotación no se está leyendo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (wikitext-2-raw 8x512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trnr-code (este) | 7B totales / 1B activos | no disponible | 28,23 | apache-2.0 | Hugging Face, requiere fork |
| OLMoE-1B-7B-0125-Instruct (fp16) | 7B totales / 1B activos | no disponible | 9,1512 | apache-2.0 | Hugging Face, llama.cpp estándar |
| Cuantizaciones TQ1_0 estándar de llama.cpp sobre OLMoE | 7B totales / 1B activos | no disponible | 5178 (según el autor) | apache-2.0 | llama.cpp estándar |

No se dispone de datos de benchmarks downstream ni de otras alternativas ternarias comparables en la información proporcionada.

## Limitaciones y advertencias

- La perplejidad es 3,08x la del fp16 de referencia; el propio autor señala que este es el precio del esquema ternario y que el pipeline ya está en el óptimo para el alfabeto de tres niveles.
- La perplejidad no equivale a calidad: las tareas downstream degradan más de lo que sugiere wikitext, y los benchmarks de este checkpoint aún no se han medido.
- No se usó fine-tuning; no hay recuperación de calidad posterior a la cuantización.
- El modelo no funciona en llama.cpp estándar: carga pero produce basura porque la entrada de los expertos nunca se rota. Es obligatorio el fork trnr.cpp o aplicar `trnr_rot.patch`.
- El cuantizador TQ1_0 nativo de llama.cpp es inutilizable para este modelo (perplejidad 5178); la escala aprendida por bloque es imprescindible.
- Riesgo de alucinación: no cuantificado en la información disponible, pero previsiblemente elevado dado el nivel de compresión.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base OLMoE.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero la dependencia de un fork no publicado formalmente (el patch de 4 KB constituye todo el fork) añade un riesgo de mantenimiento para producción.
- El checkpoint es experimental (0 descargas, 1 like) y no está validado en cargas de trabajo reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tarekfurthy/trnr-code
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct
- Patch de rotación: `trnr_rot.patch` (4 KB) incluido en el repositorio del modelo
- Árbol parcheado precompilado: `trnr.cpp.tar.gz` incluido en el repositorio del modelo
- Fork trnr.cpp: no publicado todavía según el autor; el patch constituye el fork completo
- llama.cpp (commit base): 16f090f
