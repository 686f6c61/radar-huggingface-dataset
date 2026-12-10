# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.3000.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.3000.5052 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. No se trata de un modelo nuevo ni de un lanzamiento oficial de Meta, sino de un artefacto de investigación asociado a un experimento de entrenamiento concreto: los pesos corresponden al paso 3.000 de un schedule total de 5.052 pasos, dentro de una ejecución identificada como srrwsq38_s1 (rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience).

El nombre del repositorio sugiere un entrenamiento orientado a tareas de tipo WebShop (entornos de compra web simulados, habituales en investigación de agentes y aprendizaje por refuerzo), aunque la model card no documenta la tarea, el dataset ni los hiperparámetros más allá de la referencia al repositorio. El checkpoint contiene únicamente los pesos: el estado del optimizador permanece en la máquina de entrenamiento, y la carpeta resume/ del repositorio alberga la configuración exacta, los hashes del dataset y el commit de git.

Por su naturaleza (checkpoint parcial, sin evaluación publicada, con 0 descargas y 0 likes en el momento de redactar esta ficha), debe considerarse material experimental para reproducibilidad de investigación, no un modelo listo para producción. Su interés radica en documentar un punto intermedio de un proceso de ajuste sobre Llama 3.2 3B Instruct, útil para quienes quieran replicar o auditar el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero no se confirma que el fine-tuning lo preserve) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA, grouped-query attention) y RoPE, en la variante de 3B parámetros que Meta publicó en septiembre de 2024. El checkpoint aquí descrito no modifica esa arquitectura; solo contiene pesos ajustados a partir de ella.

El entrenamiento documentado en la model card es un fine-tuning del modelo instruct base, ejecutado bajo la configuración srrwsq38_s1 (arm SRreal, rama repro/srreal del repositorio imagined-experience), con batch size 4 (bs4) y un schedule de 5.052 pasos totales, de los cuales este repositorio captura el paso 3.000. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o aprendizaje por refuerzo. El nombre del repositorio (webshop) apunta a un entorno de agentes tipo WebShop, pero es una inferencia, no un dato confirmado. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Generación de código y resolución de problemas matemáticos básicos, en la medida en que lo permite un modelo de 3B parámetros.
- Soporte de tool calling y function calling: el modelo base Llama 3.2 Instruct está entrenado para ello, aunque no se confirma que el fine-tuning lo preserve.
- Capacidad de seguir instrucciones multi-turno, sujeta a la ventana de contexto efectiva del checkpoint (no documentada).
- Capacidades multilingües: no documentadas para este checkpoint; el modelo base cubre principalmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- No se documenta modo de razonamiento explícito (thinking mode), visión ni audio en este checkpoint.

## Casos de uso

- Reproducibilidad de investigación: cargar el checkpoint en el paso 3.000 para comparar curvas de entrenamiento con el paso final del schedule de 5.052 pasos y validar la configuración srrwsq38_s1.
- Auditoría de experimentos de ajuste fino: inspeccionar los pesos intermedios junto con resume/ (configuración, hashes de dataset, commit de git) para verificar que el pipeline es reproducible.
- Investigación en agentes WebShop: si el experimento efectivamente entrena sobre entornos de compra simulados, el checkpoint sirve para evaluar el comportamiento del agente en un punto intermedio del aprendizaje.
- Punto de partida para fine-tuning adicional: al ser un checkpoint parcial, puede usarse como inicialización para experimentos que necesiten un modelo ya adaptado al dominio del experimento original.
- Evaluación de degradación por sobreajuste: comparar el paso 3.000 con el modelo base y con el paso final permite detectar si el ajuste introduce regresiones en tareas generales.
- Docencia y demostraciones: ilustrar el ciclo de vida de un fine-tuning con checkpoints intermedios y su trazabilidad (config, hashes, git commit).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB según longitud de contexto.
- Cuantización a 8 bits: alrededor de 4 GB de pesos; a 4 bits: alrededor de 2 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o inferencia a contexto largo; RTX 4090 (24 GB) para inferencia cómoda en fp16; RTX 3090/4080 (16-24 GB) también suficientes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores con cuantización; en fp16 requiere al menos 12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), transformers con PyTorch.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38 (este checkpoint) | 3,6 B | no disponible | sin benchmarks publicados | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | benchmarks publicados por Meta | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (128K en variantes) | benchmarks publicados por Alibaba | Apache 2.0 | Hugging Face |
| Gemma-2-2B-it | 2,6 B | 8.192 tokens | benchmarks publicados por Google | Gemma Terms of Use | Hugging Face |

La comparación relevante es con el modelo base: este checkpoint no aporta mejoras documentadas y su único valor diferencial es el estado intermedio del entrenamiento y la trazabilidad del experimento.

## Limitaciones y advertencias

- Checkpoint intermedio: no es el resultado final del entrenamiento (paso 3.000 de 5.052), por lo que su calidad puede ser inferior a la del modelo base o a la del checkpoint final.
- Ausencia total de evaluación: no hay benchmarks, métricas ni ejemplos de uso publicados; no se puede afirmar qué capacidades del modelo base se conservan.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este repositorio sin acceder a la máquina original.
- Sesgos: los del modelo base Llama 3.2, no mitigados ni evaluados en este fine-tuning.
- Riesgo de alucinación: el del modelo base, potencialmente alterado por el ajuste sin documentación al respecto.
- Licencia Llama 3.2: impone restricciones de uso comercial (política de uso aceptable, obligaciones de atribución "Built with Llama", límite de 700 millones de usuarios mensuales para ciertos usos). Revisar el texto completo antes de cualquier despliegue.
- Idiomas: no documentados; no asumir soporte multilingüe sin verificación empírica.
- Contexto: no se confirma que la ventana de 128.000 tokens del modelo base se mantenga tras el fine-tuning.
- Repositorio sin mantenimiento aparente: 0 descargas, 0 likes y sin pipeline declarado; no hay garantía de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.3000.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento (referenciado en la model card): https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
