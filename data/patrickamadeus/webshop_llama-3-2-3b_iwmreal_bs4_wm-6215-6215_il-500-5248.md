# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.500.5248

## Resumen

El modelo `webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.500.5248` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face patrickamadeus. Se trata de un checkpoint intermedio de un entrenamiento en dos fases orientado al benchmark WebShop, un entorno de compra en línea donde un agente debe navegar un catálogo de productos y ejecutar acciones para satisfacer un objetivo sintético. No es un modelo de propósito general: es un artefacto de investigación que forma parte del proyecto `imagined-experience`, cuyo diseño combina una fase de modelado del mundo (world model) con una fase de imitación de transiciones expertas.

El checkpoint corresponde al paso 500 de una programación de 5.248 pasos en la segunda fase (imitación de experto), tras una primera fase de 6.215 pasos sobre 24.860 filas de modelado del mundo. El nombre del repositorio codifica toda la genealogía del entrenamiento: benchmark, modelo base, brazo experimental (IWMreal), tamaño de lote efectivo (4) y las dos etapas con sus pasos. Los pesos se publican sin el estado del optimizador, y el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git.

La relevancia de este modelo es acotada y muy específica: sirve como referencia reproducible para investigar el uso de modelos del mundo en agentes de decisión secuencial, y para comparar el rendimiento de un ajuste fino de Llama-3.2-3B en WebShop frente a otras variantes del mismo proyecto. No está pensado para uso en producción ni para tareas generales de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, modelo base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | 3.606.752.256 (3,6 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base, no documentados por el autor) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 7,2 GB |
| Modelo base | `meta-llama/Llama-3.2-3B-Instruct` |
| Descargas / likes | 1 / 0 |
| Fecha de creación | 2026-12-12 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención causal estándar, sin mezcla de expertos ni mecanismos híbridos SSM. El ajuste es completo (todos los pesos se actualizan), no LoRA ni adaptadores. El entrenamiento se realizó con LlamaFactory en modo SFT, con tasa de aprendizaje 1e-5, programación coseno con un 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El proceso consta de dos etapas secuenciales. La primera, denominada `WM` (world model), entrena al modelo para predecir la siguiente observación real a partir de un par (estado, acción). Se usan 24.860 filas que combinan transiciones de experto con alternativas propuestas por el propio Llama-3.2-3B-Instruct y sus resultados reales; esta etapa se completa en 6.215 pasos (1,00 época). La segunda etapa, `IL` (imitation learning), se inicializa desde la primera y entrena sobre 15.678 filas de experto publicadas (`osunlp/early-experience`, `webshop/expert_sft.jsonl`); el checkpoint publicado corresponde al paso 500 de 5.248 (0,13 épocas), por lo que es una instantánea intermedia, no el modelo final. El lote efectivo es de 4 filas por paso de optimizador. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Llama-3.2-3B-Instruct.
- Modelado del mundo para WebShop: dado un estado (observación de la página) y una acción, predecir la siguiente observación real.
- Política de imitación para WebShop: seleccionar acciones de navegación y compra orientadas a un objetivo sintético.
- Razonamiento multi-paso dentro de un episodio de hasta 15 pasos de interacción.
- Soporte de tool calling y function calling: no documentado por el autor; se hereda potencialmente del modelo base, pero no se valida en esta ficha.
- Capacidades multilingües: no documentadas; dependen del modelo base.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de decisión secuencial: el checkpoint sirve como línea base reproducible para estudiar el efecto del modelado del mundo frente a la imitación pura en WebShop, comparando el paso 500 con otros checkpoints del mismo proyecto.
- Reproducción de experimentos: el directorio `resume/` con configuración, hashes de dataset y commit de git permite replicar exactamente el entrenamiento y verificar resultados.
- Evaluación de políticas de compra simuladas: el modelo puede ejecutar episodios de 15 pasos en WebShop para medir éxito y puntuación bajo condiciones controladas (semillas 1000+, 1.000 productos, temperatura 0,4).
- Estudio de aprendizaje por imitación con datos de experto: útil para analizar cómo evoluciona la política a lo largo de la programación de 5.248 pasos y detectar sobreajuste o colapso temprano.
- Generación de transiciones sintéticas para aumento de datos: la etapa de world model puede emplearse para proponer observaciones alternativas y enriquecer datasets de agentes.
- Docencia y divulgación: ejemplo práctico y de pequeño tamaño (3,6 mil millones de parámetros) para explicar pipelines de ajuste fino completo con LlamaFactory en entornos de agente.

## Benchmarks y rendimiento

El autor reporta una única evaluación en WebShop: 256 episodios extraídos como validación de verl-agent (semillas 1000+, 1.000 productos, objetivos sintéticos), 15 pasos, temperatura 0,4, sobre los pesos en la actualización 500 de 5.248.

| Benchmark | Métrica | Resultado |
|---|---|---|
| WebShop (256 episodios, temp. 0,4) | Success rate | 19,1 |
| WebShop (256 episodios, temp. 0,4) | Score | 39,2 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones estándar en la información disponible. Tampoco se ofrecen comparaciones con otros checkpoints del mismo proyecto ni con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 9 y 12 GB para contextos de 4.096 tokens.
- En cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para entrenamiento e inferencia por lotes; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y RTX 4070 Ti Super (16 GB); en GPUs de 8 GB requeriría cuantización a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2, aunque el autor no documenta ninguna integración específica.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WebShop success | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (paso 500/5.248) | 3,6 B | 4.096 | 19,1 | llama3.2 | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3,2 B | 128 K | no disponible | llama3.2 | Hugging Face |
| Otros checkpoints del proyecto `imagined-experience` | 3,6 B | 4.096 | no disponible | llama3.2 | Hugging Face (mismo autor) |

No se dispone de datos públicos de modelos comparables en WebShop dentro de la información proporcionada. La comparación con el modelo base en esta tarea no está documentada por el autor.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 500 de 5.248 en la segunda etapa, por lo que no representa el modelo final del entrenamiento y su rendimiento puede mejorar sustancialmente en checkpoints posteriores.
- Especialización estrecha: entrenado exclusivamente para WebShop; su utilidad fuera de ese entorno no está validada y probablemente degrade las capacidades generales del modelo base.
- Sin datos de sesgo ni de alucinación: el autor no documenta evaluaciones de sesgo, toxicidad ni tasas de alucinación.
- Idiomas no documentados: aunque el modelo base es multilingüe, el ajuste sobre datos en inglés de WebShop puede reducir el rendimiento en otros idiomas.
- Licencia Llama 3.2: el uso comercial está sujeto a los términos de la Llama 3.2 Community License, que incluye restricciones de escala (más de 700 millones de usuarios mensuales) y obligaciones de atribución ("Built with Llama").
- Reproducibilidad parcial: los pesos se publican sin estado del optimizador; la reanudación exacta requiere el contenido de `resume/` y el entorno original.
- Sin cuantizaciones oficiales: no se ofrecen versiones GGUF, AWQ ni GPTQ, lo que limita el despliegue en hardware modesto sin trabajo adicional.
- Madurez mínima: 1 descarga y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de experto: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
