# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_mc_o4-lr5e-6-letter-full_SFT

## Resumen
Qwen2.5-VL-3B-Instruct-v7_tx_F1s_mc_o4-lr5e-6-letter-full_SFT es un ajuste fino (SFT) publicado por el usuario `rsoohyun213` sobre el modelo base `Qwen/Qwen2.5-VL-3B-Instruct` de Alibaba Qwen. Se trata de un modelo multimodal de tipo imagen-texto-a-texto (pipeline `image-text-to-text`) orientado a conversaciones multi-turno, con arquitectura Qwen2.5-VL y 3.000 millones de parámetros nominales heredados del modelo base.

El entrenamiento se ha realizado con TRL 1.3.0 en modalidad SFT (supervised fine-tuning) y la nomenclatura del checkpoint (v7_tx_F1s_mc_o4, lr5e-6, full_SFT) sugiere una campaña experimental iterativa sobre razonamiento espacial, probablemente sobre el conjunto público Spatial-Reasoning, aunque el autor no documenta el dataset en la model card. El repositorio ocupa 37,6 GB, lo que indica que contiene múltiples checkpoints o artefactos de entrenamiento además de los pesos finales.

Su relevancia práctica es limitada: el modelo tiene 0 descargas y 0 likes en el momento de redactar esta ficha, la model card es la plantilla autogenerada de TRL sin evaluación ni documentación de datos, y la licencia no está especificada. Debe considerarse un checkpoint de investigación no validado para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen2.5-VL (visión-lenguaje); arquitectura interna no detallada en la información disponible |
| Parámetros totales | 3B nominales según el nombre del modelo base (no verificado en la model card) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-VL-3B-Instruct declara 32.768 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card contiene el literal `licence: license` sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de `Qwen2.5-VL-3B-Instruct`: un transformer multimodal con codificador visual acoplado a un decodificador de lenguaje, entrenado para aceptar imagen y texto como entrada y producir texto. El ajuste fino se realizó con TRL 1.3.0 (entorno: Transformers 4.57.6, PyTorch 2.8.0+cu128, Datasets 4.8.5, Tokenizers 0.22.2) en modo SFT sobre el modelo base completo, según la etiqueta `full_SFT` del nombre del checkpoint.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El identificador del experimento (v6+s2_exp+s4_exp2+s5_exp1_only_blocks_ver7_tx_F1s_mc_o4_cfalse_g1_lr5e-6_letter@full_SFT) apunta a una secuencia de experimentos sucesivos con learning rate 5e-6, y el enlace de Weights & Biases al run `spatial_reasoning@SFT-full` indica que la tarea objetivo era razonamiento espacial, pero no se aportan métricas de validación. No se describen innovaciones técnicas propias más allá del ajuste fino.

## Capacidades
- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Conversación multi-turno en formato de chat (etiqueta `conversational`).
- Razonamiento sobre contenido visual, presumiblemente orientado a razonamiento espacial por el nombre del run de entrenamiento, aunque sin evaluación publicada.
- Compatibilidad con el ecosistema transformers y con Text Generation Inference y endpoints compatibles (etiquetas `text-generation-inference` y `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no documentadas para este ajuste.
- Capacidades multilingües: no disponibles.
- Capacidades de audio o modo thinking explícito: no disponibles.

## Casos de uso
- Evaluación comparativa de ajustes finos: el checkpoint sirve como punto de partida para investigar el efecto de SFT a learning rate 5e-6 sobre Qwen2.5-VL-3B, comparando sus respuestas con las del modelo base en el mismo pipeline de transformers.
- Clasificación y descripción de imágenes en prototipos: al ser un modelo de 3B con entrada imagen-texto, puede desplegarse en un script de laboratorio para etiquetar lotes de imágenes y generar descripciones, siempre que se valide antes la calidad frente al base.
- Razonamiento espacial experimental: el run de entrenamiento apunta a tareas de razonamiento espacial, por lo que el modelo es candidato para experimentos académicos en ese dominio, no para uso en producción sin evaluación previa.
- Reproducción de experimentos de SFT: la model card documenta las versiones exactas de TRL, Transformers y PyTorch, lo que permite reproducir el pipeline de entrenamiento en un entorno aislado.
- Punto de partida para ajustes adicionales: investigadores que quieran continuar el SFT sobre Qwen2.5-VL-3B pueden usar este checkpoint como inicialización, verificando antes que no haya degradado capacidades del base.
- Demostraciones internas de VLMs: con 3B parámetros nominales, puede ejecutarse en una GPU consumer para demos de chat con imágenes, aunque no se recomienda para atención al cliente ni flujos con usuarios reales dada la ausencia total de evaluación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no verificada en la model card. Como referencia no oficial, un modelo de 3B parámetros en fp16 requiere aproximadamente 6-8 GB de VRAM solo para pesos, más memoria para el procesador visual y el KV cache; en cuantización de 4 bits podría situarse en torno a 3-4 GB, pero no se han publicado cuantizaciones de este checkpoint.
- GPU recomendadas: no disponibles por parte del autor. Por tamaño heredado del base, podría ejecutarse en una RTX 4090 o RTX 3090 en fp16, y en GPUs de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU consumer: probablemente sí (RTX 4090/3090 en fp16; GPUs con 8 GB o más en cuantización de 4 bits), sin confirmación oficial.
- Opciones de despliegue: transformers (librería declarada), Text Generation Inference (etiqueta `text-generation-inference`), endpoints compatibles con la API de Hugging Face; llama.cpp, Ollama y vLLM no están confirmados para este checkpoint al no publicarse cuantizaciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (rsoohyun213/Qwen2.5-VL-3B-Instruct-...-full_SFT) | 3B nominales | no disponible | sin benchmarks | no disponible | HF, 0 descargas |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | 3B | 32.768 tokens | benchmarks publicados por Qwen | Qwen Research/ Apache-2.0 según variante | HF, ampliamente usado |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | 32.768 tokens | benchmarks publicados por Qwen | Qwen | HF |
| Otros ajustes SFT de Qwen2.5-VL-3B en HF | 3B nominales | variable | no disponible | variable | HF |

La comparativa se limita al modelo base y a su variante de 7B porque no se han identificado ajustes finos comparables en la información proporcionada. Cualquier comparación de rendimiento entre este checkpoint y el base requeriría evaluación propia, ya que aquí no se aportan métricas.

## Limitaciones y advertencias
- Ausencia total de evaluación: no hay benchmarks, métricas de validación ni comparación con el modelo base, por lo que no se puede afirmar que el ajuste fino mejore (ni siquiera que preserve) las capacidades de Qwen2.5-VL-3B-Instruct.
- Model card autogenerada: el README es la plantilla estándar de TRL; no describe dataset, número de tokens, hiperparámetros completos ni criterios de selección del checkpoint.
- Licencia no especificada: la model card contiene `licence: license` sin concretar, lo que impide determinar las condiciones de uso comercial y de redistribución. Debe consultarse la licencia del modelo base antes de cualquier uso.
- Riesgo de alucinación: inherente a modelos de 3B parámetros y a ajustes SFT sin validación; no hay datos sobre su comportamiento en preguntas fuera de distribución.
- Idiomas no declarados: no se puede asumir soporte multilingüe más allá del que tenga el modelo base.
- Contexto no declarado: aunque el base admite 32.768 tokens, no hay confirmación de que el ajuste conserve esa ventana.
- Repositorio de 37,6 GB: el tamaño sugiere múltiples checkpoints o artefactos; debe verificarse qué revisiones y pesos concretos se descargan antes de su uso.
- Sin tracción comunitaria: 0 descargas y 0 likes implican ausencia de pruebas independientes.
- No apto para producción sin validación propia: no usar en atención al cliente, pipelines críticos ni aplicaciones con usuarios reales sin evaluar calidad, sesgos y seguridad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_mc_o4-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio de TRL: https://github.com/huggingface/trl
- Run de entrenamiento en Weights & Biases: https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/ov795aga
