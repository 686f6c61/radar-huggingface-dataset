# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.4000.5248

## Resumen

`webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.4000.5248` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus` en Hugging Face, orientado a la tarea de compra online simulada del benchmark WebShop. No se trata de un modelo de propósito general nuevo, sino de un checkpoint experimental de investigación en dos etapas: primero se entrenó como modelo del mundo ((estado, acción) -> siguiente observación) sobre 18.911 filas, y después se afinó con imitación de experto sobre 15.678 filas del conjunto `osunlp/early-experience` (WebShop `expert_sft.jsonl`).

El checkpoint subido corresponde al paso 4.000 de un calendario de 5.248 pasos en la segunda etapa, por lo que es una instantánea intermedia y no el modelo final de la ejecución. La relevancia es acotada pero útil para quien investigue agentes basados en modelos del lenguaje aplicados a entornos interactivos, ya que documenta de forma reproducible (configuración, hashes de dataset y commit de git en `resume/`) un pipeline de dos fases: modelado del entorno y posterior ajuste por imitación.

El modelo conserva la arquitectura y el tamaño del base (3.606.752.256 parámetros según los metadatos del Hub, ~3,6 GB en bf16 y 7,2 GB de repositorio), con contexto de 4.096 tokens durante el entrenamiento y licencia Llama 3.2. Su uso está pensado para evaluación en el entorno WebShop, no como asistente conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, heredada de `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en el entrenamiento SFT) |
| Tipos de cuantizacion | no disponible (el repo publica pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles (el modelo base soporta principalmente inglés; la model card no lo declara) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tarea de entrenamiento | WebShop (compra online simulada), datos Early Experience |
| Checkpoint | etapa 2, paso 4.000 de 5.248 (instantánea intermedia) |
| Tamaño del repo | 7,2 GB |
| Descargas / likes | 22 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA) y tokenizador de Llama 3, sin modificaciones estructurales respecto al modelo base. El ajuste es completo (todos los parámetros), no LoRA ni adaptadores, realizado con LlamaFactory SFT en precisión bf16, optimizador paged AdamW 8-bit, tasa de aprendizaje 1e-5 con calendario coseno y un 3 % de warmup por etapa, semilla 0 y longitud máxima de 4.096 tokens.

El entrenamiento tiene dos etapas encadenadas. La primera, etiquetada `WM.4728.4728`, entrena un modelo del mundo con 18.911 filas de pares (estado, acción) -> siguiente observación, combinando transiciones expertas con la observación real siguiente y alternativas generadas por `Llama-3.2-3B-Instruct` con el resultado devuelto por el entorno real; se completó 1,00 época (4.728 pasos de 4.728) partiendo del modelo base. La segunda, `IL.4000.5248`, parte de los pesos de la primera etapa y aplica imitación de experto sobre 15.678 filas del conjunto `osunlp/early-experience` (WebShop `expert_sft.jsonl`), 1,02 épocas en un calendario de 5.248 pasos; el checkpoint publicado es la instantánea del paso 4.000. El lote efectivo es de 4 filas por paso (un paso = una actualización del optimizador). No se documenta RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de acciones en el entorno WebShop a partir de observaciones textuales (búsqueda de productos, selección de opciones, compra).
- Modelado del entorno: predicción de la siguiente observación dado un estado y una acción (capacidad entrenada en la etapa 1).
- Imitación de trayectorias expertas en WebShop (etapa 2).
- Soporte de tool calling / function calling: no documentado en la model card; el base Llama 3.2 Instruct lo soporta, pero no hay evidencia de que se haya preservado tras el ajuste.
- Capacidades multilingües: no documentadas; el entrenamiento se realizó sobre datos en inglés de WebShop.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación de agentes en WebShop: el modelo se usa como política para resolver episodios de compra simulada; la model card reporta 45,7 de éxito y 72,3 de puntuación en 256 episodios con 15 pasos, temperatura 0,4, semillas 1000+, 1.000 productos y objetivos sintéticos. Es el uso principal y el único validado empíricamente.
- Investigación en modelado del mundo para agentes: la etapa 1 permite estudiar cómo un LM de 3B predice transiciones (estado, acción) -> observación, útil para planificación basada en simulación interna.
- Reproducción de experimentos de ajuste por imitación: el repositorio incluye `resume/` con la configuración exacta, hashes de dataset y commit de git, lo que permite replicar el pipeline con LlamaFactory.
- Generación de datos sintéticos de transiciones: el modelo del mundo puede proponer observaciones alternativas para aumentar datasets de entrenamiento de agentes, siempre que se validen contra el entorno real.
- Línea base en comparativas de agentes: sirve como referencia de un LM de 3B afinado con SFT en dos fases frente a políticas más grandes o entrenadas con RL.
- Estudio de degradación por ajuste específico: permite medir cuánto pierde un modelo instruct de 3B en capacidades generales tras un ajuste de dominio estrecho como WebShop.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Condiciones |
|---|---|---|---|
| WebShop | Tasa de éxito | 45,7 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4, checkpoint paso 4.000/5.248 |
| WebShop | Puntuación (score) | 72,3 | Mismas condiciones |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Tampoco se ofrecen cifras del modelo base ni de otros checkpoints de la misma ejecución para comparar.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo de pesos, más caché KV y activaciones; en la práctica se recomienda al menos 10-12 GB para contexto de 4.096 tokens.
- En cuantización de 8 bits: unos 3,6-4 GB de pesos; en 4 bits, unos 2-2,5 GB (no se publican cuantizaciones oficiales, habría que generarlas).
- GPU recomendadas para servicio: A100 40/80 GB, H100, L40S o A10G para despliegues con concurrencia; para experimentación, RTX 4090 (24 GB) es suficiente en bf16.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bf16 y en tarjetas de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (tras conversión a GGUF) y Transformers con `device_map="auto"`; al ser un full fine-tune de Llama 3.2 3B, es compatible con las herramientas estándar para esa arquitectura.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.4000.5248` | 3,6 B | 4.096 | Éxito 45,7 / score 72,3 | llama3.2 | Hugging Face (22 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3,6 B | 128.000 (nativo) | no disponible | llama3.2 | Hugging Face oficial |
| Políticas WebShop de `osunlp/early-experience` | no disponible | no disponible | no disponible | no disponible | Hugging Face / GitHub |

No hay datos públicos en la información proporcionada para comparar con otras políticas WebShop (por ejemplo, variantes de 7B u 8B afinadas para la misma tarea) ni con el modelo base sin ajustar en el mismo protocolo de evaluación. La comparación cuantitativa queda, por tanto, limitada a la fila de este checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 4.000 de 5.248 de la segunda etapa; no es el modelo final de la ejecución y su rendimiento puede mejorar o cambiar en pasos posteriores.
- Dominio muy estrecho: el ajuste se hizo sobre datos de WebShop en inglés; fuera de esa tarea es probable que las capacidades instruct del base estén degradadas, aunque no se cuantifica.
- Riesgo de alucinación en la predicción de observaciones: el modelo del mundo puede generar transiciones plausibles pero incorrectas; en producción conviene validar contra el entorno real.
- Evaluación limitada: solo se reportan 256 episodios con objetivos sintéticos y 15 pasos; no hay evaluación en objetivos reales ni con horizontes más largos.
- Idiomas: no se declara soporte multilingüe; el entrenamiento es en inglés.
- Licencia Llama 3.2: uso comercial permitido con condiciones (política de uso aceptable, atribución "Built with Llama" y umbral de 700 millones de usuarios mensuales para licencias adicionales); conviene revisar el texto completo antes de desplegar.
- Sin cuantizaciones oficiales ni pipeline declarado en el Hub: el campo `pipeline` aparece como no disponible, lo que puede complicar el uso directo con `transformers` sin revisar la configuración.
- Repositorio de 7,2 GB para un modelo de 3,6 B parámetros: incluye artefactos adicionales (probablemente `resume/` y estados auxiliares), lo que aumenta el coste de descarga.
- Sesgos: no documentados por el autor; al heredar el base Llama 3.2, arrastra los sesgos conocidos de ese modelo, no evaluados aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.4000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`, con `report/DESIGN.md`, `report/DECISIONS.md` y `HF_UPLOAD.md`)
- Dataset de experto WebShop: `osunlp/early-experience` (`webshop/expert_sft.jsonl`)
- Benchmark WebShop: https://webshop-pnlp.github.io/
