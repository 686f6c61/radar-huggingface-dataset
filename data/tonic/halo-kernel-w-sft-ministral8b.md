# Tonic/halo-kernel-w-sft-ministral8b

## Resumen

halo-kernel-w-sft-ministral8b es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16. Lo desarrolla el usuario Tonic y está orientado a una tarea muy concreta: la escritura de kernels, es decir, la generación de código de bajo nivel para GPU dentro del contexto de la competición White Circle Halo (pista ft-hf, con fecha de corte el 10 de diciembre de 2026). No se trata de un modelo fundacional nuevo, sino de un ajuste fino ligero que hereda toda la arquitectura y capacidades del Ministral-3-8B Instruct.

El adaptador se entrenó con el script `scripts/training/sft.py` del proyecto Halo, con rango LoRA 64, tasa de aprendizaje 1e-4, una época y precisión bf16 sobre el modelo base. El conjunto de entrenamiento consta de 1955 filas verificadas del fichero `Tonic/halo-kernel-traj-v2/sft.jsonl`, es decir, trayectorias de generación de kernels que han pasado una validación. El equipo lo lidera @Josephrp y el entrenamiento se realizó sobre una RTX 4090 en la plataforma Daytona.

Su relevancia es acotada y experimental: es un artefacto de competición, con cero descargas y cero likes en el momento de la consulta, pensado para evaluar la capacidad de modelos de 8B de generar kernels correctos tras un SFT específico. La licencia apache-2.0 y el formato PEFT (safetensors) lo hacen reutilizable, pero su valor práctico depende enteramente de la calidad del modelo base y de la especificidad del dominio de kernels.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Ministral-3-8B-Instruct); adaptador LoRA sobre el modelo base |
| Parametros totales | 8B en el modelo base; el adaptador LoRA es una fraccion (repo de 0.4 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende de Ministral-3-8B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 aplicado sobre mistralai/Ministral-3-8B-Instruct-2512-BF16, un transformer decoder-only de 8B parámetros. El ajuste se realizó con el script `scripts/training/sft.py` del proyecto Halo, en precisión bf16 para el modelo base, con una tasa de aprendizaje de 1e-4 y una sola época de entrenamiento. No se especifica en la información disponible si se aplicaron técnicas adicionales como RLHF, DPO o decodificación especulativa; al ser un SFT, el entrenamiento es supervisado sobre pares de instrucción y respuesta.

El conjunto de datos de entrenamiento son 1955 filas verificadas de `Tonic/halo-kernel-traj-v2/sft.jsonl`, que contienen trayectorias de escritura de kernels sometidas a verificación. El entrenamiento se ejecutó en una única RTX 4090 en la plataforma Daytona, lo que es coherente con un adaptador LoRA de este tamaño y con una sola época sobre un dataset pequeño. No hay información sobre la composición detallada del dataset, la longitud de las secuencias ni el proceso de verificación aplicado a las filas.

## Capacidades

- Generación de kernels: la capacidad central del ajuste es escribir código de kernel (presumiblemente para GPU) a partir de instrucciones, entrenado sobre trayectorias verificadas.
- Generación de texto y razonamiento: heredadas del modelo base Ministral-3-8B-Instruct.
- Generación de código general: el modelo base es un instruct de propósito general, por lo que conserva capacidades de programación más allá de kernels.
- Tool calling y function calling: no confirmado en la información disponible; depende de las capacidades del modelo base.
- Razonamiento multi-paso y agentes: no confirmado en la información disponible.
- Capacidades multilingües: no disponible; no se documentan idiomas soportados.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación asistida de kernels en investigación: el adaptador puede proponer implementaciones de kernels a partir de una especificación, sirviendo como punto de partida que el ingeniero revisa y valida. Es adecuado porque fue entrenado específicamente sobre trayectorias de kernels verificadas.
- Evaluación de modelos de 8B en dominios de bajo nivel: sirve como referencia en experimentos que comparan la calidad de kernels generados por distintos ajustes sobre el mismo modelo base.
- Prototipado rápido en competiciones de código: dado su origen (White Circle Halo), encaja en entornos de competición donde se necesita generar kernels candidatos y filtrarlos por verificación automática.
- Educación y análisis de código de bajo nivel: puede usarse para explicar o descomponer kernels existentes, aprovechando las capacidades instruct del modelo base.
- Base para ajustes posteriores: al ser un LoRA PEFT de 0.4 GB, puede combinarse o continuar entrenándose con datasets adicionales de kernels sin reentrenar el modelo completo.
- Integración en pipelines de generación y verificación: el adaptador puede insertarse en un flujo que genere kernels, los compile y ejecute, y descarte los que fallen, usando el modelo base para el resto de la conversación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA pesa 0.4 GB, pero requiere cargar el modelo base Ministral-3-8B-Instruct. En bf16, el modelo base ocupa aproximadamente 16 GB de VRAM; con cuantización de 8 bits, alrededor de 8-9 GB; con 4 bits, alrededor de 5-6 GB (estimaciones para el modelo base, no confirmadas en la información proporcionada).
- GPU recomendadas: A100 o H100 para inferencia en bf16 sin cuantizar; RTX 4090 (24 GB) es suficiente para bf16 del modelo base completo, y fue la GPU usada para el entrenamiento del adaptador.
- Cabe en GPU de consumo: sí, en RTX 4090 con bf16; en GPUs de 16 GB o menos sería necesario cuantizar el modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, se carga junto al modelo base con la librería `peft` de Hugging Face; para servir en producción se puede fusionar el adaptador con el modelo base y desplegar con vLLM, TGI o llama.cpp (previa conversión a GGUF). No se documentan configuraciones específicas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-kernel-w-sft-ministral8b | 8B (base) + LoRA | no disponible | SFT para generación de kernels | apache-2.0 | Hugging Face (0 descargas) |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible | Instruct generalista | no disponible en la informacion | Hugging Face (modelo base) |
| Alternativas de generación de código de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables específicos de generación de kernels en la información proporcionada; la comparación más directa es con su propio modelo base, del que hereda arquitectura y capacidades generales.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16 para funcionar.
- Dataset de entrenamiento muy pequeño (1955 filas) y una sola época: riesgo alto de sobreajuste al estilo y formato de las trayectorias de entrenamiento, con poca generalización fuera de ellas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora sobre el modelo base en generación de kernels.
- Cero descargas y cero likes: no hay validación por parte de la comunidad; es un artefacto experimental de competición.
- Idiomas no documentados: no se puede garantizar un comportamiento multilingüe adecuado.
- Riesgo de alucinación inherente al modelo base, especialmente en código de bajo nivel donde errores sutiles de índices o memoria pueden ser difíciles de detectar sin compilación y ejecución.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de entrenamiento antes de desplegar en producción.
- Contexto no documentado: no se conoce la ventana máxima soportada en este ajuste; debe consultarse la del modelo base.
- Origen en competición: el ajuste está optimizado para la pista ft-hf de White Circle Halo, no necesariamente para cargas de trabajo de producción generales.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-ministral8b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-traj-v2
- No se han encontrado en la busqueda web enlaces relevantes al proyecto Halo, a la White Circle Halo Competition ni al autor Tonic; los resultados obtenidos corresponden a entidades no relacionadas (Tonic App, agua tónica).
