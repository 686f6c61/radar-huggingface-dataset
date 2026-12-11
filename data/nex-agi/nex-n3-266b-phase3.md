# nex-agi/Nex-N3-266B-Phase3

## Resumen

Nex N3-266B-Phase3 es un checkpoint base de tipo pre-annealing perteneciente a la familia Nex N3-266B-Base, desarrollada por Shanghai Innovation Institute (SII) y publicada en Hugging Face bajo el identificador nex-agi/Nex-N3-266B-Phase3. Se trata de un modelo de lenguaje autorregresivo con arquitectura transformer de mezcla de expertos (MoE), con 265.432 millones de parámetros totales y 13.800 millones activos por token, entrenado sobre 15,4 billones de tokens con una longitud de contexto máxima de 1.048.576 tokens (1M).

El modelo se captura al final de la Fase 3 del preentrenamiento, tras 15,4T tokens con tasa de aprendizaje constante de 5e-4 (7,5T a 64K, 4,9T a 256K y 3,0T a 1M de contexto). Al no haberse aplicado todavía el decaimiento de la tasa de aprendizaje, este checkpoint está pensado específicamente para preentrenamiento continuado con annealing personalizado sobre dominios concretos, donde los datos de dominio mezclados en la fase de decaimiento adquieren el mayor peso efectivo. Para post-entrenamiento directo (SFT/RL) o evaluación sin CPT de dominio, el autor recomienda el checkpoint post-annealing nex-agi/Nex-N3-266B-Base.

Su relevancia actual radica en tres factores: una ventana de contexto de 1M tokens nativa, una arquitectura MoE con atención dispersa (sparse attention) que combina atención de ventana deslizante, atención CSA y atención HCA con un indexador aprendido, y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales. El modelo es un base model sin alineamiento, por lo que no es apto para uso conversacional directo sin un post-entrenamiento posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`NexN3ForCausalLM`, `model_type` nex_n3) con atención dispersa híbrida |
| Parametros totales | 265.432.180.897 (265,4B) |
| Parametros activos | 13,8B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), librería transformers con `custom_code` |

Datos adicionales de la model card: 43 capas transformer (3 densas SwiGLU + 40 MoE), hidden size 4.096, tamaño intermedio FFN denso 14.336 y de experto 2.048, 256 expertos enrutados por capa MoE (6 activos) más 1 compartido, 64 cabezas de atención con dimensión de cabeza 512, vocabulario de 129.280 tokens y tamaño del repositorio de 531,6 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con mezcla de expertos. Las 43 capas se distribuyen en 3 capas densas con SwiGLU y 40 capas MoE, cada una con 256 expertos enrutados (6 activos por token) más un experto compartido, lo que da los 13,8B parámetros activos sobre los 265,4B totales. La atención es dispersa e híbrida: dos capas de atención de ventana deslizante (SWA) con ventana de 128, seguidas de un patrón alterno de 21 capas CSA y 20 capas HCA. Incorpora un indexador aprendido de 64 cabezas con dimensión 128 y top-512, y conexiones residuales de tipo Identity HC con tasa de expansión 4. La normalización es RMSNorm y la activación SwiGLU.

El entrenamiento acumula 15,4T tokens con tasa de aprendizaje constante de 5e-4: 7,5T a 64K de contexto, 4,9T a 256K y 3,0T a 1M. No se ha aplicado decaimiento de learning rate en este checkpoint (de ahí su carácter pre-annealing). La model card detalla una receta recomendada de CPT y annealing: precisión mixta BF16 con estado de optimizador nuevo, batches de 64 secuencias empaquetadas de 1M tokens (unos 64M tokens por paso) con enmascaramiento de atención inter-documento y empaquetado consciente de longitud, optimizador Muon (5 iteraciones Newton-Schulz, momentum Nesterov 0,95) sobre pesos FFN/expertos y proyecciones de atención seleccionadas, y AdamW (β1=0,9, β2=0,95) para el resto. La tasa de aprendizaje pico recomendada es 5e-5 (hasta 5e-4 al replicar el annealing completo), con 10% de warmup y decaimiento coseno hasta el 10% del pico, weight decay 0,1 y clipping de gradiente separado a 1,0 para modelo principal e indexador. Las pérdidas auxiliares incluyen KL del indexador con coeficiente 1,0 y pérdidas de balanceo y z-loss de router a 0.

## Capacidades

- Generación de texto autoregresiva sobre contextos de hasta 1M tokens, con atención dispersa diseñada para mantener eficiencia a esa longitud.
- Modelo base sin instruction tuning: no incorpora modo conversacional, alineamiento de seguridad ni moderación de contenido.
- Capacidades potenciales de razonamiento, matemáticas y código tras annealing y post-entrenamiento, según la cobertura de datos indicada por el autor (razonamiento general, matemáticas y programación).
- Soporte multilingüe limitado a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la información disponible.
- No se documentan capacidades de visión, audio ni modo de pensamiento (etiquetas think) en la información disponible.
- Capacidad de servir como base para preentrenamiento continuado con annealing personalizado sobre corpus de dominio.

## Casos de uso

- Preentrenamiento continuado con annealing de dominio: el modelo está diseñado para recibir un annealing personalizado con datos de dominio mezclados en la fase de decaimiento; la receta de la model card (Muon + AdamW, batches de 64M tokens, LR pico 5e-5) permite adaptar el checkpoint a corpus especializados conservando cobertura general.
- Investigación en atención de largo contexto: con 1M tokens nativos y un patrón híbrido SWA/CSA/HCA con indexador aprendido top-512, sirve para estudiar eficiencia y calidad de atención dispersa en tareas de recuperación y razonamiento sobre documentos extensos.
- Generación de código tras post-entrenamiento: partiendo de este checkpoint y aplicando SFT sobre datos de programación, puede emplearse en pipelines de generación y revisión de código, aunque el modelo base por sí solo no está alineado para ello.
- Modelos especializados en inglés y chino: su vocabulario de 129.280 tokens y su entrenamiento bilingüe lo hacen adecuado como base para asistentes o sistemas de procesamiento documental en esos dos idiomas.
- Evaluación de recetas de entrenamiento: al ser un checkpoint intermedio (Fase 3, sin decaimiento), permite comparar el efecto del annealing, del cambio de optimizador y de la mezcla de datos frente al checkpoint post-annealing Nex-N3-266B-Base.
- Base para investigación académica en MoE a gran escala: con 256 expertos enrutados y 6 activos por token, es un sustrato para estudiar enrutamiento, balanceo de carga y eficiencia de cómputo en modelos de 265B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del checkpoint post-annealing Nex-N3-266B-Base para los resultados completos de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 531 GB solo para pesos, más overhead de activaciones y caché KV; requiere múltiples aceleradores.
- En cuantización de 8 bits, los pesos ocuparían del orden de 265 GB; en 4 bits, del orden de 133 GB. No se documentan cuantizaciones oficiales del autor.
- GPU recomendadas: clústeres de A100 80GB o H100 80GB en configuración multi-GPU (del orden de 8 o más unidades para BF16). No cabe en GPU de consumo.
- Despliegue: la model card indica transformers con `custom_code`; no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- El entrenamiento continuado recomendado exige batches de 64 secuencias de 1M tokens (unos 64M tokens por paso), lo que implica infraestructura de entrenamiento distribuido de gran escala.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nex N3-266B-Phase3 | 265,4B / 13,8B | 1M | Apache 2.0 | Hugging Face (base pre-annealing) |
| Nex N3-266B-Base | No disponible en la informacion (misma familia, 15,8T tokens) | 1M | Apache 2.0 | Hugging Face (post-annealing) |
| Otras alternativas MoE de escala similar | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con el checkpoint post-annealing de la misma familia, Nex-N3-266B-Base, entrenado con 15,8T tokens y recomendado para SFT/RL directo y evaluación. No se dispone de datos de benchmarks ni de especificaciones de terceros para establecer comparaciones cuantitativas con modelos de otras familias.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no incorpora instruction tuning, alineamiento de seguridad ni moderación de contenido; no es apto para uso conversacional directo ni despliegue con usuarios finales sin SFT/RL y barreras de seguridad externas.
- Checkpoint intermedio: al no haberse aplicado decaimiento de la tasa de aprendizaje, su rendimiento final es inferior al del checkpoint post-annealing; para evaluación o post-entrenamiento directo debe usarse Nex-N3-266B-Base.
- Riesgo de alucinación inherente a un modelo de lenguaje sin alineamiento; no se documentan mitigaciones.
- Cobertura lingüística limitada a inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni asume responsabilidad por el uso del modelo.
- Requisitos de hardware muy elevados (del orden de 531 GB en BF16), lo que limita su uso a infraestructura multi-GPU de centro de datos.
- No se documentan cuantizaciones oficiales ni soporte verificado en frameworks de inferencia de alto rendimiento distintos de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nex-agi/Nex-N3-266B-Phase3
- Checkpoint post-annealing: https://huggingface.co/nex-agi/Nex-N3-266B-Base
- Repositorio GitHub: https://github.com/sii-nex/Nex-N3-266B-Base
- Informe técnico (PDF): https://github.com/sii-nex/Nex-N3-266B-Base/tree/main/report.pdf
- Dataset de preentrenamiento: https://huggingface.co/datasets/nex-agi/Nex-N3-266B-Base-PretrainData
- Dataset Tiny-SFT de evaluación: https://huggingface.co/datasets/nex-agi/Nex-N3-266B-Base-Tiny-SFT
- Space interactivo L0→L5 Evolution Explorer: https://huggingface.co/spaces/nex-agi/Nex-N3-266B-Base-PretrainData
