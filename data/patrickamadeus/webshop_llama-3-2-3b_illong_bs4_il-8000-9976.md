# patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.8000.9976

## Resumen

`webshop_Llama-3.2-3B_ILlong_bs4_IL.8000.9976` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la tarea WebShop, un entorno de compras en línea simulado donde un agente debe navegar por un catálogo de productos, buscar artículos y ejecutar acciones para cumplir un objetivo sintético. No es un modelo de propósito general: es un checkpoint experimental de investigación orientado a evaluar el aprendizaje por imitación (imitation learning) en agentes web.

El entrenamiento se realizó con LlamaFactory mediante SFT (supervised fine-tuning) sobre 15.678 filas de datos expertos del conjunto Early Experience de WebShop (`osunlp/early-experience`), con un batch efectivo de 4, learning rate 1e-5, programación coseno con 3% de warmup, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El repositorio contiene únicamente los pesos (7,2 GB), sin estado del optimizador, y corresponde a una instantánea tomada en el paso 8.000 de una programación de 9.976 pasos (aproximadamente 2,04 épocas).

La relevancia de este modelo es acotada: se trata de un artefacto de investigación con 29 descargas y 0 likes, publicado como parte de una línea de trabajo reproducible (rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`). Su interés radica en documentar un punto de control intermedio de un experimento de IL sobre WebShop, no en servir como modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo de Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 (3,6 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; el modelo base Llama 3.2 3B soporta hasta 128K en su configuración original, pero este ajuste se entrenó con 4.096) |
| Tipos de cuantizacion | No disponible en la información proporcionada (los pesos se distribuyen en safetensors; no se documentan versiones GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponible (heredados del modelo base Llama 3.2, oficialmente multilingüe, pero no documentados en esta ficha) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3,6 mil millones de parámetros. No se introduce ninguna modificación arquitectónica respecto al modelo base: se conserva la arquitectura Llama 3.2, incluyendo su mecanismo de atención estándar y su tokenizador. El ajuste se realizó con LlamaFactory en modo SFT (supervised fine-tuning) sobre el conjunto de datos expertos de WebShop del proyecto Early Experience (`osunlp/early-experience`, archivo `webshop/expert_sft.jsonl`), compuesto por 15.678 filas.

La configuración de entrenamiento documentada es: learning rate 1e-5, programación coseno con 3% de warmup por etapa, precisión bf16, optimizador AdamW paginado de 8 bits, longitud máxima de 4.096 tokens, batch efectivo de 4 filas por paso y semilla 0. El checkpoint corresponde al paso 8.000 de una programación de 9.976 pasos, lo que equivale a aproximadamente 2,04 épocas sobre las 15.678 filas. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación adicionales más allá del SFT supervisado. El repositorio incluye una carpeta `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit de git utilizado, lo que permite reproducir el experimento.

## Capacidades

- Generación de texto y razonamiento en el dominio específico de WebShop (navegación por catálogo, búsqueda de productos, selección de acciones).
- Ejecución de tareas de agente web en el entorno WebShop: interpretar observaciones del entorno y emitir acciones (búsqueda, clic, selección de producto).
- Aprendizaje por imitación de trayectorias expertas (IL): el modelo imita las acciones de los datos expertos de Early Experience.
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct: generación de texto general, razonamiento básico y multilingüismo (no evaluadas específicamente en esta ficha).
- Soporte de tool calling / function calling: no documentado en la información proporcionada (el modelo base Llama 3.2 Instruct lo soporta, pero este ajuste no lo declara).
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades de visión o audio: no disponibles (Llama 3.2 3B es un modelo de texto).

## Casos de uso

- Investigación en aprendizaje por imitación para agentes web: el modelo sirve como checkpoint intermedio para analizar la curva de aprendizaje en WebShop y comparar el efecto de distintas configuraciones de IL (arm `ILlong`, batch 4, etc.) dentro del proyecto `imagined-experience`.
- Evaluación reproducible de agentes de compra simulada: con 256 episodios de validación (semillas 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4) se obtiene una métrica concreta (éxito 50,8, puntuación 72,5) que permite comparar contra otros checkpoints de la misma línea de trabajo.
- Reproducción de experimentos: el repositorio incluye `resume/` con configuración, hashes y commit, lo que facilita replicar el entrenamiento y verificar resultados en un entorno controlado.
- Estudio de sobreajuste y dinámica de entrenamiento: al ser una instantánea en el paso 8.000 de 9.976, permite analizar cómo evoluciona el rendimiento en WebShop antes de completar la programación.
- Base para ajustes posteriores en tareas de agentes web: al estar inicializado desde Llama-3.2-3B-Instruct y ajustado en un dominio de navegación, puede servir como punto de partida para fine-tunes adicionales en entornos similares (aunque su licencia y su naturaleza experimental deben tenerse en cuenta).
- Docencia y demostración de pipelines SFT con LlamaFactory: el modelo ilustra un flujo completo de ajuste fino con hiperparámetros documentados y métricas de evaluación publicadas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Configuracion |
|---|---|---|---|
| WebShop (validacion, 256 episodios) | Success rate | 50,8 | 15 pasos, temperatura 0,4, semillas 1000+, 1.000 productos, objetivos sinteticos |
| WebShop (validacion, 256 episodios) | Score | 72,5 | 15 pasos, temperatura 0,4, semillas 1000+, 1.000 productos, objetivos sinteticos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento corresponden a la evaluación en WebShop descrita en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,2 GB en fp16/bf16 (3,6 mil millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; en torno a 4-5 GB con cuantización de 8 bits y 2-3 GB con cuantización de 4 bits (estimaciones basadas en el tamaño de parámetros, no documentadas en la ficha).
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con margen; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para bf16; GPUs consumer con 8-12 GB (RTX 4070, RTX 3060 12 GB) pueden ejecutar el modelo con cuantización.
- Cabe en GPU consumer: sí, en bf16 en GPUs de 16 GB o más; en cuantización 4/8 bits en GPUs de 8-12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF, no publicada en el repo), Transformers de Hugging Face. No se documentan configuraciones específicas de despliegue.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_ILlong_bs4_IL.8000.9976 | 3,6B | 4.096 (entrenamiento) | Success 50,8 / Score 72,5 | llama3.2 | Hugging Face (29 descargas) |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,6B | 128K (configuracion original) | No evaluado en WebShop en la informacion disponible | llama3.2 | Hugging Face (ampliamente disponible) |
| Otros checkpoints de la misma linea (arm ILlong, distintas instantaneas) | 3,6B | 4.096 | No disponible | llama3.2 | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks de modelos comparables en el dominio WebShop dentro de la información proporcionada. La comparación con el modelo base no es directa porque el base no está ajustado para WebShop y no se han publicado métricas suyas en ese entorno en esta ficha.

## Limitaciones y advertencias

- Modelo experimental de investigación: es una instantánea intermedia (paso 8.000 de 9.976) de un experimento de IL; no está pensado para uso en producción generalista.
- Dominio muy restringido: el ajuste se realizó exclusivamente sobre datos expertos de WebShop (15.678 filas); fuera de ese entorno, el rendimiento puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar acciones o texto plausibles pero incorrectos; en un entorno de agente web esto puede traducirse en acciones inválidas o bucles.
- Sesgos: no se documentan análisis de sesgos; hereda los del modelo base Llama 3.2 y los del dataset Early Experience de WebShop.
- Limitaciones de contexto: el entrenamiento se realizó con longitud máxima de 4.096 tokens, aunque el modelo base soporta contextos mayores; el comportamiento más allá de 4.096 tokens no está garantizado.
- Restricciones de licencia: licencia llama3.2 (Llama 3.2 Community License), con las restricciones habituales de la licencia de Meta (incluyendo la cláusula de uso aceptable y requisitos de atribución); debe revisarse antes de cualquier uso comercial.
- Caveat de producción: el repositorio solo contiene pesos (sin optimizer state); la carpeta `resume/` incluye configuración, hashes y commit, pero no se garantiza la reproducibilidad exacta sin acceso al entorno de entrenamiento original.
- Evaluación limitada: solo se reportan métricas en WebShop con 256 episodios y una configuración concreta (15 pasos, temperatura 0,4); no hay evaluación en otros benchmarks ni en otros entornos.
- Idiomas: no se documentan idiomas soportados específicamente para este ajuste; el modelo base es multilingüe, pero el ajuste se hizo sobre datos en inglés de WebShop.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.8000.9976
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`, archivos `report/DESIGN.md`, `report/DECISIONS.md`, `HF_UPLOAD.md`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Early Experience (WebShop): https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
