# WUrbane/igsm-finetune-1.2b

## Resumen

`WUrbane/igsm-finetune-1.2b` es un repositorio que agrupa cuatro modelos de lenguaje de aproximadamente 1.200 millones de parámetros, obtenidos mediante ajuste fino (fine-tuning) supervisado a partir de modelos base preentrenados del proyecto `OptimizerStudy` (variantes `adamw_*` y `muon_*`). Lo publica el usuario WUrbane en Hugging Face con fecha de creación en noviembre de 2026 y lo etiqueta como `fine-tuned`, compatible con `transformers` y con pesos en formato `safetensors`.

El propósito declarado es un estudio comparativo de optimizadores: cada subcarpeta corresponde a una combinación distinta de optimizador de preentrenamiento (AdamW o Muon) y optimizador de ajuste fino (AdamW o Muon) sobre el mismo conjunto de datos iGSM, con semilla y rotación fijas (`k0 / 20261023`) y 682 pasos de entrenamiento. Es relevante para investigadores interesados en el efecto de Muon frente a AdamW en modelos pequeños, no como un modelo listo para producción.

El repositorio ocupa 25,7 GB y contiene cuatro directorios de modelo completos, cada uno con su propia model card y un fichero `EXPORT.json` con hiperparámetros, hashes y modelo base. No se especifican arquitectura exacta, licencia, idiomas ni resultados de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo causal de tipo transformer, inferido de `AutoModelForCausalLM`; detalles no publicados) |
| Parámetros totales | aproximadamente 1,2 mil millones (según el nombre del repositorio) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en `safetensors`; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `safetensors` (librería `transformers`) |

## Arquitectura y entrenamiento

No se publica información sobre la arquitectura interna (número de capas, dimensiones, tipo de atención, tokenizador o función de activación). Por el uso de `AutoModelForCausalLM` se trata de un modelo de lenguaje causal estándar de la familia `transformers`, pero no hay datos verificables en la información proporcionada.

El entrenamiento documentado es únicamente el ajuste fino sobre el conjunto iGSM (tarea sintética de razonamiento aritmético y algorítmico). Los cuatro modelos parten de bases preentrenadas por el proyecto `OptimizerStudy` y se ajustan durante 682 pasos con precisión `tf32` en GPU A100, con rotación y semilla `k0 / 20261023`. La matriz de variantes es:

| Subcarpeta | Optimizador de preentrenamiento | Optimizador de ajuste fino | LR principal | Pasos |
|---|---|---|---|---|
| `rrsurf-v51p2b-A-adamw-lr3e-5-k0-o23` | AdamW | AdamW | 3e-05 | 682 |
| `rrsurf-v51p2b-A-muon-lr1e-3-k0-o23` | AdamW | Muon | 0,001 | 682 |
| `rrsurf-v51p2b-M-adamw-lr1e-5-k0-o23` | Muon | AdamW | 1e-05 | 682 |
| `rrsurf-v51p2b-M-muon-lr1e-4-k0-o23` | Muon | Muon | 0,0001 | 682 |

No se documenta número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Generación de texto autorregresiva mediante `AutoModelForCausalLM` y su tokenizador asociado.
- Ajuste específico sobre tareas de tipo iGSM (razonamiento aritmético y algorítmico sintético), según el nombre y la descripción del repositorio.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso más allá de lo que pueda emerger del ajuste en iGSM.
- Capacidades multilingües: no disponibles.
- No se documentan capacidades de visión, audio, modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Estudio comparativo de optimizadores: usar las cuatro variantes con la misma semilla y el mismo número de pasos para medir el efecto de AdamW frente a Muon en ajuste fino de un modelo de 1,2 B; es el uso principal para el que se publica el repositorio.
- Reproducción de experimentos de investigación: el fichero `EXPORT.json` de cada subcarpeta contiene hiperparámetros y hashes que permiten reproducir el ajuste y verificar la integridad de los pesos.
- Evaluación de transferencia en tareas sintéticas de razonamiento: comparar el rendimiento en iGSM de modelos preentrenados con AdamW frente a Muon antes y después del ajuste.
- Línea base en experimentos de escalado de optimizadores: servir como referencia de 1,2 B para contrastar con modelos mayores entrenados con las mismas recetas.
- Ajuste adicional sobre dominios específicos: al ser modelos pequeños y en `safetensors`, se pueden reajustar con LoRA o QLoRA en una única GPU consumer para probar hipótesis de investigación.
- Docencia y formación en entrenamiento de LLM: el repositorio ilustra de forma explícita la matriz de decisiones (optimizador de preentrenamiento x optimizador de ajuste fino x LR) con artefactos verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `fp16`/`bf16`: aproximadamente 2,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 3 y 5 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,2-1,5 GB de pesos; en 4 bits, alrededor de 0,7-0,9 GB (estimaciones teóricas, no documentadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en precisión completa, por ejemplo RTX 3060, RTX 4060, RTX 4070 o superiores; el autor indica que el ajuste fino se realizó en A100 con `tf32`.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; no se han publicado mediciones.
- Opciones de despliegue: `transformers` (soporte nativo documentado en la model card); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, aunque al ser un modelo `transformers` estándar podría convertirse a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría. Como referencia estructural, los modelos de ~1,2 B parámetros de código abierto más habituales (por ejemplo, la familia Qwen2.5-1.5B o Llama-3.2-1B) tienen licencias publicadas, contextos documentados y benchmarks oficiales, mientras que este repositorio no publica ninguno de esos datos.

| Modelo | Parámetros | Contexto | Licencia | Benchmarks publicados |
|---|---|---|---|---|
| `WUrbane/igsm-finetune-1.2b` | ~1,2 B | no disponible | no disponible | no disponible |
| Alternativas de ~1-1,5 B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier despliegue productivo.
- Modelo de investigación: el ajuste se realizó únicamente sobre el conjunto sintético iGSM, por lo que el comportamiento fuera de ese dominio no está caracterizado.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de calidad en tareas generales de lenguaje, código o matemáticas más allá de iGSM.
- Sin información sobre idiomas: no se puede garantizar un rendimiento aceptable en castellano ni en ningún otro idioma.
- Sin información sobre sesgos, alineamiento o mitigación de alucinaciones; al no documentarse RLHF/DPO, es esperable un comportamiento de modelo base ajustado solo de forma supervisada.
- Contexto desconocido: no se puede planificar su uso en tareas que requieran ventanas largas.
- Repositorio de 25,7 GB con cuatro subcarpetas: la descarga completa es pesada; conviene descargar solo la subcarpeta necesaria mediante `subfolder`.
- Fecha de creación anómala (2026): conviene verificar la procedencia y los hashes de `EXPORT.json` antes de reutilizar los pesos.
- El repositorio no registra descargas ni likes, lo que sugiere ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WUrbane/igsm-finetune-1.2b
- Modelos base referenciados en la model card: `OptimizerStudy/adamw_*` y `OptimizerStudy/muon_*` (no se proporcionan URLs completas en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
