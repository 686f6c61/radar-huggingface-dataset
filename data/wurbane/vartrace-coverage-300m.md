# WUrbane/vartrace-coverage-300m

## Resumen

`WUrbane/vartrace-coverage-300m` es un repositorio de investigación que agrupa 16 modelos de 300M de parámetros, todos ellos ajustados (fine-tuned) sobre una variante concreta del conjunto sintético VarTrace denominada "coverage". El objetivo no es ofrecer un asistente generalista, sino servir de banco de pruebas para estudiar si un modelo entrenado con problemas de razonamiento generados por reglas ejecuta realmente el cómputo aprendido o depende de la memorización de nombres y números. Para ello se evalúa en problemas con números nuevos ("Seen") y con nombres de entrenamiento trasladados a roles que nunca ocuparon ("Rebind").

Los modelos parten de dos checkpoints de 300M preentrenados con 24B de tokens, uno optimizado con AdamW y otro con Muon (`OptimizerStudy/adamw_300m_4` y `OptimizerStudy/muon_300m_4`), y se ajustan durante una época con AdamW o Muon a distintas tasas de aprendizaje. La arquitectura es Llama de 32 capas, dimensión oculta 768, MLP de 3.072 y 12 cabezas de atención, con 302,0M de parámetros no de embedding y 499,0M totales.

Su relevancia es metodológica: permite comparar optimizadores (AdamW frente a Muon) y estrategias de cobertura de pares rol-nombre en un entorno controlado y reproducible, con 16 configuraciones que cubren las combinaciones de nombres estables o permutados y pares cubiertos o no cubiertos. El repositorio ocupa 32,0 GB y cada subcarpeta es un directorio de modelo completo con pesos, configuración, tokenizador, model card y `EXPORT.json`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (32 capas, hidden size 768, MLP 3.072, 12 cabezas) |
| Parámetros totales | 499,0M (302,0M no de embedding) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; la guía de uso carga en `torch.float32`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | `other` / `base-model-terms` |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo Llama con 32 capas, dimensión oculta 768, tamaño de MLP 3.072 y 12 cabezas de atención. Los dos modelos base se preentrenaron sobre 24B de tokens, uno con AdamW y otro con Muon. Sobre ellos se aplica un ajuste de una época en la variante "coverage" de VarTrace, que solo modifica los nombres usados en el entrenamiento.

La construcción del dataset es el núcleo del experimento. Tres cuartas partes de los eventos de entrenamiento de cada familia usan una asignación base (nombres "stable") o permutaciones de esos nombres que no colocan ninguno en un rol de Rebind ("permuted"). El cuarto restante usa asignaciones nuevas que contienen pares rol-nombre presentes en los problemas de Rebind ("covered") o ninguno ("uncovered"). La variante se genera en tres mundos con nombres distintos; este repositorio contiene el mundo 0. Los 16 modelos resultan de cruzar fuente (AdamW o Muon), optimizador de ajuste (AdamW o Muon), patrón de nombres (stable/permuted × covered/uncovered) y tasa de aprendizaje (1e-4, 1e-3, 1e-5 o 3e-4 según la combinación). No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con `pipeline_tag: text-generation`.
- Resolución de problemas de razonamiento aritmético sintético con enlaces de variables: asignaciones encadenadas, aritmética módulo 23 y consulta del valor de una variable.
- Seguimiento de enlaces de variables (variable binding) en grafos de asignaciones, que es la habilidad que el benchmark mide.
- Evaluación de generalización: el modelo se prueba con números nuevos y con nombres reubicados en roles no vistos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible; el razonamiento multi-paso se limita al formato sintético de VarTrace.
- Capacidades multilingües: no disponibles; solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre optimizadores: comparar AdamW y Muon manteniendo fijo el resto del pipeline, usando los 16 checkpoints como puntos de medida del efecto del optimizador en la generalización a enlaces de variables no vistos.
- Estudio de memorización frente a ejecución: entrenar o evaluar variantes con nombres "covered" y "uncovered" para determinar si el modelo ejecuta la regla aritmética o recupera asociaciones rol-nombre memorizadas.
- Reproducción de experimentos: cada subcarpeta incluye pesos, configuración, tokenizador, model card y `EXPORT.json`, lo que permite reproducir exactamente las condiciones de evaluación del paper.
- Análisis de robustez a renombrado: usar los modelos "stable" y "permuted" como línea base para medir cuánto cae el rendimiento cuando se permutan los nombres de las variables.
- Validación de pipelines de evaluación sintética: servir de referencia para comprobar que un arnés de evaluación de razonamiento simbólico produce resultados coherentes antes de escalar a modelos mayores.
- Docencia y formación: ilustrar con un modelo de 300M y licencia abierta cómo se diseña un benchmark controlado de fidelidad de cómputo, sin coste de GPU elevado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al paper, sección *Same Fit, Different Bindings* (párrafo *Unseen role–name pairs in VarTrace*) y apéndice *Coverage of Role–Name Pairs*, y a un dataset de registros de evaluación (`WUrbane/rebindeval-results`), pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 GB en FP32 para un checkpoint de ~499M de parámetros (la guía de uso carga con `torch_dtype=torch.float32`); aproximadamente 1 GB en FP16/BF16 y menos de 1 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; no se requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `AutoTokenizer` indicando `subfolder`; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota de almacenamiento: el repositorio completo ocupa 32,0 GB porque contiene los 16 modelos; conviene descargar solo la subcarpeta necesaria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `WUrbane/vartrace-coverage-300m` | 499,0M totales (302,0M no embedding) | no disponible | Benchmark de fidelidad de cómputo y comparación AdamW/Muon | `other` / `base-model-terms` | Hugging Face, 16 subcarpetas |
| `OptimizerStudy/adamw_300m_4` | 300M (checkpoint base) | no disponible | Modelo base preentrenado con AdamW sobre 24B tokens | no disponible | Hugging Face |
| `OptimizerStudy/muon_300m_4` | 300M (checkpoint base) | no disponible | Modelo base preentrenado con Muon sobre 24B tokens | no disponible | Hugging Face |

No se dispone de datos de rendimiento de estos modelos ni de alternativas externas en la información proporcionada, por lo que la comparación se limita a parámetros, enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado como asistente general; su dominio se restringe a problemas sintéticos de enlaces de variables con aritmética módulo 23.
- Riesgo de alucinación: alto fuera del formato de entrenamiento; el prompt de ejemplo exige seguir la plantilla exacta de VarTrace.
- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Contexto: la longitud de contexto no está especificada, lo que impide planificar tareas de ventana larga.
- Licencia: `other` con nombre `base-model-terms`; las condiciones concretas no se detallan en la información disponible, por lo que debe revisarse el texto de la licencia antes de cualquier uso comercial.
- Sesgos: no se documentan sesgos conocidos, pero el entrenamiento es completamente sintético y no representa la distribución del lenguaje natural.
- Producción: los modelos son checkpoints de un experimento controlado; no hay garantías de estabilidad, ni datos de latencia, ni recetas de cuantización o despliegue a escala.
- Repositorio de gran tamaño (32,0 GB) con 16 subcarpetas; es fácil cargar la subcarpeta equivocada si no se especifica `subfolder`.
- La model card indica que la evaluación se realiza sin token de inicio ("no beginn..."), truncado en la información disponible; conviene consultar la model card original para el procedimiento exacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/vartrace-coverage-300m
- Página del proyecto RebindEval: https://wenbinwang12.github.io/RebindEval/
- Código en GitHub: https://github.com/WenbinWang12/RebindEval
- Colección de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Dataset de registros de evaluación: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_300m_4
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_300m_4
