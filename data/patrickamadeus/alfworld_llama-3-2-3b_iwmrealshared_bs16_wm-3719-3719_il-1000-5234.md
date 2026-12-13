# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.1000.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.1000.5234` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus`. Se trata de un checkpoint intermedio de un experimento de investigación sobre aprendizaje por experiencia imaginada (*imagined experience*) aplicado al entorno ALFWorld, un benchmark de tareas de agente en mundos de texto. El nombre del repositorio codifica la configuración del experimento: brazo IWM (*Imagined World Model*), tamaño de lote 16, y pesos guardados en el paso 1.000 de un total de 5.234 pasos de entrenamiento.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original (3.606.752.256 parámetros según los safetensors), por lo que hereda su ventana de contexto de 128.000 tokens y su tokenizador multilingüe. Sin embargo, el ajuste fino está orientado a un dominio muy específico: la resolución de tareas de agente en ALFWorld, donde el modelo debe interactuar con un entorno de texto para completar objetivos domésticos (por ejemplo, "coloca una taza caliente en el fregadero").

Es relevante ahora porque documenta un enfoque de entrenamiento poco común (uso de un world model imaginado para generar experiencia sintética en tareas de agente) y porque sirve como referencia reproducible para investigadores que trabajen en agentes basados en LLM con refuerzo o aprendizaje por experiencia. No obstante, es un checkpoint intermedio, sin model card detallada ni benchmarks publicados, y con 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredado del modelo base; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (repo solo contiene safetensors en precisión original) |
| Idiomas soportados | no disponibles (se asume multilingüe por el modelo base) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct: un transformer decoder-only con atención causal estándar, 28 capas, dimensión oculta de 3.072 y 24 cabezas de atención (8 cabezas KV por grupo, GQA). El modelo base fue entrenado por Meta con una mezcla de datos web, código y datos de instrucciones, e incluye un proceso de alineación con RLHF y DPO. El fine-tune aquí presentado no modifica la arquitectura, solo los pesos.

El entrenamiento de este checkpoint se realizó en el marco del repositorio `github.com/patrickamadeus/imagined-experience`, rama `repro/srreal`, con el brazo experimental `IWM` (*Imagined World Model*) y el run `srralfabreal`. Se guardaron los pesos en el paso 1.000 de un total de 5.234 pasos, con un tamaño de lote de 16. El repositorio incluye una carpeta `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit de git, lo que permite reproducibilidad. No se especifica en la model card el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO en esta fase; solo se indica que es un fine-tune sobre ALFWorld con experiencia imaginada compartida. No hay innovaciones arquitectónicas destacables más allá del propio método de entrenamiento (world model imaginado), que no se detalla en la información disponible.

## Capacidades

- Generación de texto y razonamiento general, heredados del Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en entornos de texto tipo ALFWorld: navegación, manipulación de objetos y cumplimiento de objetivos domésticos.
- Soporte de tool calling / function calling (heredado del modelo base Instruct).
- Razonamiento multi-paso en entornos interactivos, con observaciones y acciones secuenciales.
- Capacidades multilingües básicas (heredadas del tokenizador de Llama 3.2), aunque el fine-tune está centrado en inglés por el dominio ALFWorld.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación en agentes LLM: el modelo sirve como checkpoint de referencia para reproducir experimentos de aprendizaje por experiencia imaginada en ALFWorld, comparando el paso 1.000 con checkpoints posteriores del mismo run.
- Evaluación de métodos de entrenamiento con world models: permite aislar el efecto del brazo IWM frente a otras variantes (por ejemplo, sin experiencia imaginada) en tareas de agente con objetivos domésticos.
- Generación de trayectorias sintéticas para entrenamiento: el modelo puede producir secuencias de acciones y observaciones en formato ALFWorld que se usen como datos aumentados para otros agentes.
- Prototipado de asistentes domésticos en texto: aunque limitado, puede simular interacciones de un agente que busca, coge y coloca objetos en un entorno doméstico descrito textualmente.
- Benchmarking de robustez en agentes de contexto largo: al conservar los 128.000 tokens de contexto del modelo base, permite probar tareas de agente con historiales extensos de interacción.
- Estudio de degradación por fine-tune: al ser un checkpoint intermedio, es útil para analizar cómo el ajuste fino especializado afecta a capacidades generales (olvido catastrófico) frente al Llama-3.2-3B-Instruct original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits (si se convierte a GGUF/AWQ), alrededor de 2,5-3 GB.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, L40S o RTX 4090 para fp16 sin problemas; RTX 3090/4080 también suficientes para contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB o superiores, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), Transformers con `accelerate`.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (fine-tune ALFWorld) | 3,6 B | 128k (heredado) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base, con benchmarks públicos |
| Qwen2.5-3B-Instruct | 3,1 B | 32k | Apache 2.0 | Hugging Face | Alternativa de tamaño similar, licencia más permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128k | MIT | Hugging Face | Alternativa de tamaño similar, licencia MIT |

No se dispone de datos de rendimiento comparativo para este checkpoint concreto; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.000 de 5.234), no un modelo final; su rendimiento puede ser inferior al de un modelo completamente entrenado.
- No hay benchmarks publicados ni evaluación cualitativa en la model card; se desconoce su calidad real en ALFWorld y en tareas generales.
- Riesgo de olvido catastrófico: el fine-tune especializado en ALFWorld puede degradar capacidades generales del Llama-3.2-3B-Instruct (razonamiento, código, matemáticas).
- Sesgos: hereda los sesgos del modelo base y de los datos de ALFWorld; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación: como todo LLM, puede generar acciones u observaciones plausibles pero incorrectas en el entorno.
- Limitaciones de idioma: el fine-tune está orientado a inglés (ALFWorld es un benchmark en inglés); el rendimiento en castellano no está evaluado.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso (incluida la política de uso aceptable de Meta y obligaciones de atribución); es necesario revisar los términos antes de uso comercial.
- El repositorio no incluye el estado del optimizador ni el script de entrenamiento completo, solo la carpeta `resume/` con configuración y hashes; la reproducibilidad completa requiere acceso al repositorio de GitHub.
- 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.1000.5234
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Benchmark ALFWorld: no disponible en la información proporcionada
- Paper del método: no disponible en la información proporcionada
