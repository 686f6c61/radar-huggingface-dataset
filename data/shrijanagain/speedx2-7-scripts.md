# Shrijanagain/SpeedX2.7-Scripts

## Resumen

SpeedX2.7 es un proyecto de investigación de código abierto que explora dos ideas poco convencionales en el entrenamiento de LLMs: un núcleo ("core") recurrente tipo looped y un escalado progresivo de tamaño. El autor, Shrijanagain, plantea entrenar primero un modelo denso de núcleo de 10M de parámetros durante los primeros 200B tokens y después "upcyclearlo" a un MoE ternario de aproximadamente 1B de parámetros, entrenado con los 600B tokens restantes de un corpus objetivo de 800B tokens (el dataset card reporta ~720B tokens disponibles).

El repositorio publicado en Hugging Face (`Shrijanagain/SpeedX2.7-Scripts`) contiene únicamente los scripts, configuraciones y utilidades de entrenamiento, no pesos del modelo. Los checkpoints y el tokenizer se alojarían en `Shrijanagain/SpeedX2.7`, y los datos en el dataset gated `sKT-Ai-Labs/SpeedX2.7`. A la fecha de esta ficha (31 de diciembre de 2026) el proyecto está en fase inicial: 0 descargas, 0 likes y sin pipeline, licencia ni idiomas declarados.

Es relevante porque documenta decisiones técnicas concretas y verificables (recuento determinista de parámetros, auditoría de shards, entrenamiento resumible en Kaggle T4) y porque propone un esquema de entrenamiento con vocabulario experimental de 65.536 a 1,5M tokens y bucle con R=2 por defecto. El avance hacia el modelo de 1B es un objetivo del plan y no un artefacto disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con backbone de 5 bloques y un FFN "core" compartido y bucleado; upcycle previsto a MoE ternario |
| Parámetros totales | 60.363.268 (~60,36M) en la configuración `small_10m.json` (10,03M de core + 50,33M de embeddings atados); el modelo objetivo de ~1B no está disponible |
| Parámetros activos | No disponible (MoE objetivo no publicado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona entrenamiento en FP16/BF16, no cuantización de pesos) |
| Idiomas soportados | No disponible (el plan menciona mezcla Hindi/Hinglish + inglés + código) |
| Licencia | No disponible |
| Formato de pesos | No disponible (los checkpoints se publicarían en `Shrijanagain/SpeedX2.7`, formato no especificado) |

## Arquitectura y entrenamiento

El diseño parte de un backbone de transformador de una sola pasada (H=384, 5 bloques) más un núcleo FFN compartido que se aplica repetidamente: con R=2 la profundidad efectiva es 7 (5+2), y con R=4 es 9. El recuento de parámetros verificado en `configs/small_10m.json` es de 10.031.620 parámetros de core o no-embedding, 50.331.648 de embeddings atados con vocabulario de 131.072, y 60.363.268 en total; el autor insiste en reportar 10M de core y 60,36M totales por separado. El plan contempla un upcycle a un MoE ternario de ~1B de parámetros entrenado con los 600B tokens restantes del corpus.

Los datos se obtienen del dataset gated `sKT-Ai-Labs/SpeedX2.7`, con una auditoría que descarta 24 shards de transcripciones chat/SFT, 1 shard de metadatos de repos de código y 23 shards de metadatos de PDF/arXiv, dejando 268 shards de texto (~790 GB comprimidos) para pretraining. El loader filtra registros sin campo `text` y etiquetas que contengan `sft`, `shortcot`, `chat`, `instruct` o `conversation`. El tokenizer BPE se entrena sobre la mezcla final Hindi/Hinglish, inglés y código y se congela antes del run de 10M. Hay una advertencia explícita: el README del dataset reporta 720B tokens, no 800B, por lo que el presupuesto (por ejemplo, 180B/540B) debe recalcularse con el tokenizer congelado. El entrenamiento admite stochastic depth en el bucle (R en {1,2,3,4}), con R=2 por defecto, y el autor exige reportar cada ganancia del bucle con igualdad de FLOPs. No se documentan RLHF, DPO ni etapas de alineamiento.

## Capacidades

- Generación de texto autorregresiva con `SpeedXForCausalLM` (backbone de una pasada más core bucleado), en fase de investigación y sin checkpoint de referencia publicado.
- Razonamiento con profundidad configurable mediante el bucle (R=2 por defecto, opcional estocástico entre 1 y 4).
- Entrenamiento con mezcla de Hindi/Hinglish, inglés y código, aunque la competencia efectiva por idioma no está medida.
- Streaming de datos JSONL comprimidos desde Hugging Face o disco, con filtrado y reanudación (TokenStream resumible).
- Tokenización BPE entrenable en local o en streaming sobre los shards.
- Soporte de tool calling, agentes, visión, audio y modo de razonamiento explícito: no disponible.

## Casos de uso

- Investigación sobre arquitecturas looped: el repo permite reproducir el experimento 0 → 200B tokens con un core de 10M y medir el efecto del número de bucles R en la pérdida dados unos FLOPs comparables, gracias a `configs/small_10m.json` y `scripts/count_parameters.py`.
- Experimentos de tokenización multilingüe: `scripts/train_tokenizer.py` y `scripts/train_tokenizer_stream.py` permiten entrenar tokenizers BPE sobre mezclas Hindi/Hinglish + inglés + código y probar vocabularios de 65.536, 98.304, 131.072, 347.546 o hasta 1,5M.
- Auditoría y curaduría de corpus a gran escala: `scripts/audit_data.py` y el manifiesto `configs/speedx2_7_shards.json` sirven para clasificar shards aptos y no aptos de un dataset de ~792 GB antes de un pretraining.
- Entrenamiento resumible en recursos gratuitos o limitados: `scripts/train_stream.py` y `kaggle/SpeedX2.7_10M_Kaggle.ipynb` permiten lanzar runs en Kaggle T4 x2 con FP16 + GradScaler y reanudar tras el timeout de 12 h o el límite semanal de 30 h, empujando checkpoints a Hugging Face.
- Pipeline de datos para pretraining sin descarga completa: `src/streaming.py` tokeniza al vuelo shard a shard desde Hugging Face, por lo que evita descargar cientos de GB.
- Base para un futuro modelo MoE ternario: el plan de upcycle de 1B con 600B tokens adicionales sirve como caso de estudio para evaluar si un core pequeño entrenado con 200B tokens es un buen punto de partida para un MoE ternario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El run de 10M de core (~60,36M totales, contexto no especificado) es muy pequeño y cabe sin problema en GPU consumer; el propio autor indica que la ejecución de referencia se hace en Kaggle con **GPU T4 x2**.
- El trainer usa automáticamente **FP16 con GradScaler en T4** (que no soporta BF16) y **BF16 en H100 o Blackwell**. No hay datos de VRAM medidos ni de latencia o throughput.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF o safetensors publicados.
- Restricciones operativas del run de referencia: límite de sesión de Kaggle de 12 h y cuota semanal de 30 h de GPU, por lo que 200B tokens exigen varias sesiones con reanudación automática.
- El modelo objetivo de ~1B (MoE ternario) es un plan y no un artefacto disponible; no se puede estimar su requisito de VRAM con datos reales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpeedX2.7 (scripts) | 60,36M totales (10,03M core) verificado; ~1B objetivo | No disponible | Sin benchmarks | No disponible | Solo scripts y configs en HF |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información disponible modelos comparables en la misma categoría (looped dense / MoE ternario con upcycle) con datos publicados que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio publicado contiene solo scripts, configuraciones y notebooks; los checkpoints previstos en `Shrijanagain/SpeedX2.7` y el tokenizer no constan como disponibles.
- No hay pipeline, licencia, idiomas ni formato de pesos declarados, por lo que no se puede usar el producto con garantías legales ni operativas.
- Discrepancia de datos: el plan habla de 800B tokens objetivo, pero el README del dataset reporta 720B; el autor pide recalcular el presupuesto de tokens con el tokenizer congelado antes de entrenar.
- El dataset está sujeto a acceso controlado (gated): el notebook requiere un secreto `HF_TOKEN` con permisos sobre `sKT-Ai-Labs/SpeedX2.7`.
- El tokenizer debe entrenarse y congelarse antes del run de 10M; entrenar solo en Hindi/Hinglish está permitido únicamente como prueba de humo de 1B–10B tokens y no como fuente del upcycle.
- Los resultados del bucle deben reportarse con igualdad de FLOPs; no se han publicado aún ganancias del bucle ni comparativas con modelos estándar de profundidad equivalente.
- Riesgo de alucinación, sesgos conocidos y calidad multilingüe efectiva: no evaluados ni documentados.
- El proyecto está en fase muy temprana (0 descargas, 0 likes, creado el 31 de diciembre de 2026): cualquier uso en producción es prematuro.

## Enlaces

- Hugging Face (scripts): https://huggingface.co/Shrijanagain/SpeedX2.7-Scripts
- Checkpoints y tokenizer: https://huggingface.co/Shrijanagain/SpeedX2.7
- Dataset (gated): https://huggingface.co/datasets/sKT-Ai-Labs/SpeedX2.7
- Plan del proyecto: `PLAN.md` dentro del repositorio de scripts
- Notebook de Kaggle: `kaggle/SpeedX2.7_10M_Kaggle.ipynb` dentro del repositorio de scripts
