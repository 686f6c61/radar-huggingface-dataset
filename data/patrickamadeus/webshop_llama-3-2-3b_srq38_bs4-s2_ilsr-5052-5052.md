# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.5052.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.5052.5052 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint de investigación correspondiente al paso 5.052 de un entrenamiento de 5.052 pasos, es decir, el estado final del schedule de entrenamiento de una ejecución concreta (identificada como run NR_RUN=srrwsq38_s2, brazo SRreal, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience). El nombre sugiere un entrenamiento orientado a la tarea WebShop, un entorno de compras web simulado usado habitualmente en investigación de agentes y aprendizaje por refuerzo.

El modelo hereda la arquitectura y el tamaño del Llama-3.2-3B-Instruct de Meta: un transformer decoder-only denso de aproximadamente 3.606 millones de parámetros (3,6 mil millones), con contexto nativo de 128.000 tokens en la familia Llama 3.2. El repositorio ocupa 7,2 GB y contiene únicamente los pesos en formato safetensors; el estado del optimizador no se ha publicado, lo que indica que no está pensado para reanudar el entrenamiento sino para evaluación o inferencia.

Su relevancia es acotada: no es un modelo de propósito general ni una versión lista para producción, sino un artefacto de reproducibilidad de un experimento de investigación sobre agentes. Resulta útil para quienes quieran replicar o auditar los resultados de dicho experimento, o comparar el comportamiento del modelo base frente a un ajuste específico de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2), fine-tune de meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2; no confirmada en la model card del fine-tune) |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors en precisión original; compatible con cuantización estándar de Llama, p. ej. GGUF/AWQ/GPTQ, no verificada) |
| Idiomas soportados | no disponibles (el modelo base soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés; el fine-tune no declara idiomas) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Paso de entrenamiento | 5.052 de 5.052 (checkpoint final) |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU, atención con RoPE y Grouped-Query Attention (GQA), diseñado por Meta para contexto largo (hasta 128.000 tokens en la familia Llama 3.2). El fine-tune no modifica la arquitectura; solo actualiza los pesos mediante un proceso de entrenamiento posterior sobre el modelo instruct.

La información disponible sobre el entrenamiento es mínima y de carácter procedimental. La model card indica que los pesos corresponden al paso 5.052 de un schedule de 5.052 pasos, dentro de una ejecución denominada srrwsq38_s2, con brazo SRreal y rama repro/srreal del repositorio imagined-experience. El directorio resume/ del repo contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, pero esos detalles no se han incluido en la información proporcionada. Por el nombre del modelo (webshop) y el contexto del repositorio, el ajuste parece orientado a una tarea de agente en el entorno WebShop. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO u otras técnicas de alineación.

## Capacidades

- Generación de texto en inglés y otros idiomas del modelo base (no verificadas en el fine-tune).
- Razonamiento de propósito general y respuesta a instrucciones, heredados de Llama-3.2-3B-Instruct.
- Generación de código y matemáticas a nivel de un modelo de 3B (capacidad limitada por el tamaño).
- Soporte de tool calling y function calling heredado del modelo base instruct (no validado tras el fine-tune).
- Capacidad de operar como agente en entornos de compra simulados (WebShop), presumiblemente el objetivo del ajuste.
- Ventana de contexto larga (hasta 128.000 tokens según el modelo base).
- No se declaran capacidades multimodales (visión, audio) ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Reproducción de experimentos de agentes: el checkpoint permite replicar los resultados del run srrwsq38_s2 en el entorno WebShop, usando la configuración y hashes incluidos en resume/ para verificar la reproducibilidad.
- Auditoría de investigación: comparar el comportamiento del modelo ajustado frente a Llama-3.2-3B-Instruct original en tareas de compra simulada, para aislar el efecto del fine-tune.
- Evaluación de políticas de agente: usar el modelo como política base en entornos tipo WebShop y medir tasas de éxito, número de pasos y uso de herramientas.
- Estudio de degradación por fine-tune: analizar si el ajuste específico de tarea reduce capacidades generales (olvido catastrófico) midiendo MMLU o GSM8K antes y después.
- Prototipado de asistentes de compra: emplear el modelo en un entorno controlado para generar trayectorias de navegación y selección de productos, siempre con supervisión humana.
- Docencia y divulgación: ilustrar el ciclo completo de un fine-tune de Llama 3.2 3B con artefactos de reproducibilidad (config, hashes, commit) en cursos de aprendizaje automático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para contexto moderado.
- Cuantización a 8 bits: alrededor de 4 GB de pesos; a 4 bits: alrededor de 2 GB, lo que permite ejecución en GPUs de consumo.
- GPU recomendadas: A100 40/80 GB o H100 para evaluación a gran escala con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en FP16 con contexto amplio.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y, con cuantización 4 bits, en GPUs de 8 GB como RTX 3070.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF), así como transformers de Hugging Face.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.5052.5052 | 3,6 B | 128.000 (heredado) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 (128K en variantes) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | MIT | Hugging Face |

El modelo aquí descrito no aporta mejoras de arquitectura ni de tamaño frente al base; su interés es exclusivamente el ajuste de tarea y la reproducibilidad del experimento. Frente a alternativas como Qwen2.5-3B-Instruct o Phi-3.5-mini, ofrece menor flexibilidad de licencia (llama3.2 frente a Apache 2.0 o MIT) y carece de benchmarks publicados que permitan comparar rendimiento.

## Limitaciones y advertencias

- Modelo de investigación sin benchmarks publicados: no hay evidencia de rendimiento fuera del entorno para el que fue ajustado.
- Riesgo de olvido catastrófico: el fine-tune sobre WebShop puede degradar capacidades generales del modelo base (razonamiento, código, matemáticas).
- Riesgo de alucinación: como todo modelo de 3B, puede inventar productos, precios o pasos de navegación en entornos de compra.
- Idiomas no declarados: la model card no especifica qué idiomas conserva el fine-tune; el uso multilingüe no está garantizado.
- Licencia llama3.2: impone restricciones de uso comercial (política de uso aceptable de Llama 3.2) y obligaciones de atribución; conviene revisar los términos antes de cualquier despliegue.
- Contexto: aunque el base soporta 128.000 tokens, no se ha verificado que el fine-tune preserve esa ventana.
- Artefacto de reproducibilidad: el estado del optimizador no está incluido, por lo que no es posible reanudar el entrenamiento desde este checkpoint.
- Sin soporte ni mantenimiento: 0 descargas y 0 likes en el momento de la consulta; no hay garantía de actualizaciones ni de soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.5052.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
