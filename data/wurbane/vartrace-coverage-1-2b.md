# WUrbane/vartrace-coverage-1.2b

## Resumen

VarTrace coverage variant (`WUrbane/vartrace-coverage-1.2b`) es un repositorio de modelos de lenguaje de 1.200 millones de parámetros publicados por el usuario WUrbane en Hugging Face. No se trata de un modelo único, sino de un conjunto de 16 subcarpetas, cada una con un checkpoint completo resultante de un ajuste fino (fine-tuning) sobre modelos base preentrenados de la familia `OptimizerStudy` (variantes `adamw_*` y `muon_*`). El repositorio está diseñado como un estudio comparativo de optimizadores: cada checkpoint combina un optimizador de preentrenamiento (AdamW o Muon), un optimizador de ajuste fino (AdamW o Muon), una tasa de aprendizaje principal y una variante de datos (`anchor_cov`, `anchor_unc`, `perm_cov`, `perm_unc`).

El problema que aborda es experimental: medir el efecto de distintas combinaciones de optimizador y variantes de cobertura de datos durante el ajuste fino de modelos de 1,2B. El repositorio ocupa 102,5 GB, lo que refleja los 16 checkpoints completos en formato safetensors. No se proporciona información sobre arquitectura interna, longitud de contexto, idiomas, licencia ni benchmarks, por lo que la ficha se limita a los datos verificables de la model card y de los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `transformers`, `AutoModelForCausalLM`) |
| Parámetros totales | 1,2B (según el nombre del repositorio y de las subcarpetas) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | transformers |
| Tamaño del repositorio | 102,5 GB |
| Número de checkpoints | 16 subcarpetas |
| Pasos de ajuste fino | 682 en todos los checkpoints |
| Precisión de matmul | tf32 |
| Clase de host de entrenamiento | h100 |
| Rotación / semilla | k0 / 20261022 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base (tipo de transformer, número de capas, dimensiones, mecanismo de atención ni tokenizador). Los checkpoints se cargan mediante `AutoModelForCausalLM`, lo que confirma que son modelos de lenguaje causal estándar compatibles con la librería `transformers`, pero no se detalla su configuración.

El entrenamiento se estructura en dos fases. Primero, un preentrenamiento con un optimizador base (AdamW o Muon, según la subcarpeta). Después, un ajuste fino de 682 pasos con un optimizador (AdamW o Muon) y una tasa de aprendizaje principal concreta: 3e-05, 3e-04, 3e-06 o 1e-04, según la combinación. Las variantes de datos son cuatro: `anchor_cov`, `anchor_unc`, `perm_cov` y `perm_unc`, que presumiblemente corresponden a distintas estrategias de cobertura o permutación del conjunto de ajuste, aunque la model card no las define. Todos los checkpoints comparten la rotación `k0`, la semilla `20261022`, precisión `tf32` y entrenamiento sobre GPU H100. Cada subcarpeta incluye un `EXPORT.json` con hiperparámetros, hashes y modelo base.

## Capacidades

- Generación de texto causal mediante `AutoModelForCausalLM` y `AutoTokenizer` de `transformers`.
- Ajuste fino experimental sobre modelos base de 1,2B para estudiar el efecto de optimizadores (AdamW frente a Muon) y variantes de datos.
- Capacidad de razonamiento, código, matemáticas o multilingüismo: no disponible, no se documenta ninguna capacidad específica.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Estudio comparativo de optimizadores: el repositorio permite evaluar sistemáticamente 16 combinaciones de optimizador de preentrenamiento y ajuste fino sobre la misma base de 1,2B, con hiperparámetros idénticos salvo el optimizador y la tasa de aprendizaje, lo que facilita aislar el efecto de cada variable.
- Investigación en cobertura de datos: las variantes `anchor_cov`, `anchor_unc`, `perm_cov` y `perm_unc` permiten comparar estrategias de selección o permutación de datos de ajuste manteniendo constantes el resto de factores.
- Reproducibilidad de experimentos: cada subcarpeta incluye un `EXPORT.json` con hashes y modelo base, lo que permite auditar y reproducir el ajuste fino en un entorno H100 con precisión tf32.
- Punto de partida para ajustes posteriores: al ser checkpoints completos de 1,2B en safetensors, pueden servir como base para nuevos ajustes finos en tareas específicas de generación de texto.
- Evaluación de la estabilidad de tasas de aprendizaje: las cuatro tasas (3e-06, 3e-05, 1e-04, 3e-04) permiten estudiar el rango de aprendizaje estable para cada combinación de optimizadores.
- Docencia y formación en entrenamiento de LLM: el repositorio ilustra de forma práctica cómo organizar un estudio factorial de optimizadores y variantes de datos con checkpoints separados y metadatos exportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 1,2B en safetensors en precisión completa (fp32) se requerirían aproximadamente 4,8 GB de pesos, y en fp16/bf16 unos 2,4 GB, pero estos cálculos no están confirmados por la model card.
- GPU recomendadas: la model card indica que el entrenamiento se realizó en GPU H100 con precisión tf32; no se especifican requisitos de inferencia.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño de 1,2B es plausible que quepa en GPU de consumo con cuantización, pero no hay datos confirmados.
- Opciones de despliegue: compatible con `transformers` mediante `AutoModelForCausalLM.from_pretrained(repo, subfolder=sub)`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no especificada: no se indica licencia en los metadatos ni en la model card, por lo que no se puede confirmar el uso comercial.
- Idiomas no documentados: no se declara qué idiomas soporta el modelo.
- Arquitectura y contexto no documentados: se desconoce la longitud de contexto máxima, el tokenizador y la configuración interna.
- Sin benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede evaluar su calidad de forma objetiva.
- Repositorio experimental: se trata de un estudio de optimizadores con 16 checkpoints de 682 pasos de ajuste fino, no de un modelo orientado a producción.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- Tamaño del repositorio: 102,5 GB, lo que implica un coste de almacenamiento y descarga considerable si se quieren obtener todos los checkpoints.
- Fecha de creación y actualización: 22 y 23 de noviembre de 2026, con 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Precisión de entrenamiento tf32: puede introducir diferencias numéricas frente a entrenamientos en fp32 o bf16.

## Enlaces

- Hugging Face: https://huggingface.co/WUrbane/vartrace-coverage-1.2b
- Modelos base referenciados en la model card (no verificados): `OptimizerStudy/adamw_*` y `OptimizerStudy/muon_*` en Hugging Face.
