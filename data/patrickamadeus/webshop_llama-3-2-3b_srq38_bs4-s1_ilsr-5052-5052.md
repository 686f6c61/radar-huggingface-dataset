# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.5052.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.5052.5052 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el experimento: un entrenamiento sobre el entorno WebShop (tarea de compra interactiva en tienda web simulada), con el run interno srrwsq38_s1, brazo SRreal, batch size 4 y step 1, que finaliza en el paso 5.052 de un schedule de 5.052 pasos. Es, por tanto, un checkpoint de investigación más que un modelo de propósito general.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer decoder-only denso) y los pesos se distribuyen en formato safetensors con un total real de 3.606.752.256 parámetros (3,6 mil millones). El repositorio ocupa 7,2 GB e incluye únicamente los pesos finales; el estado del optimizador permanece en la máquina de entrenamiento. La carpeta `resume/` contiene la configuración exacta del entrenamiento, los hashes del dataset y el commit de git del proyecto github.com/patrickamadeus/imagined-experience.

La relevancia de esta ficha es acotada: se trata de un artefacto de reproducibilidad de un experimento concreto (probablemente relacionado con aprendizaje por refuerzo o imitación sobre WebShop), no de un modelo pensado para producción. No hay pipeline declarado, no hay descargas ni likes, y la model card no aporta detalles sobre datos, hiperparámetros de inferencia ni evaluación. Cualquier uso fuera del contexto del experimento original debe considerarse no validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de Llama 3. El fine-tune no modifica la topología; solo actualiza los pesos. El nombre del repositorio indica que el entrenamiento se realizó sobre el entorno WebShop, una tarea de agente interactivo en la que el modelo debe navegar un catálogo de productos, buscar artículos y completar compras siguiendo instrucciones en lenguaje natural. El sufijo SRq38 sugiere una variante de un método de aprendizaje (posiblemente relacionado con refuerzo o imitación) y el brazo SRreal, mientras que bs4-s1 indica batch size 4 y step 1.

El checkpoint corresponde al paso 5.052 de un schedule de 5.052 pasos, es decir, el modelo final del run. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o aprendizaje por imitación. Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal. La información de reproducibilidad (configuración, hashes de dataset y commit de git) está en la carpeta `resume/` del repositorio, pero no se ha publicado en la model card.

## Capacidades

- Generación de texto y razonamiento en inglés (heredadas del modelo base Llama 3.2 3B Instruct), aunque no se ha evaluado el efecto del fine-tune sobre estas capacidades.
- Ejecución de tareas de agente interactivo en el entorno WebShop: búsqueda de productos, navegación por el catálogo y finalización de compras.
- Soporte de tool calling y function calling heredado del modelo base, no verificado tras el fine-tune.
- Capacidades multilingües del modelo base (8 idiomas oficiales de Llama 3.2), no verificadas en este checkpoint.
- No se ha documentado soporte de visión, audio ni modo de razonamiento extendido (thinking mode) para este fine-tune.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reproducir el run srrwsq38_s1 y comparar resultados con otros brazos del proyecto imagined-experience, usando la configuración y hashes de `resume/`.
- Evaluación de agentes en WebShop: sirve como política entrenada para medir tasas de éxito en la tarea de compra interactiva y comparar con el modelo base sin ajustar.
- Estudio de olvido catastrófico: permite analizar cuánto se degradan las capacidades generales de Llama 3.2 3B Instruct tras un fine-tune específico de tarea, comparando benchmarks antes y después.
- Línea base en aprendizaje por refuerzo o imitación: puede usarse como referencia para nuevos entrenamientos sobre el mismo entorno con distintas configuraciones (batch size, número de pasos, brazo).
- Análisis de robustez en entornos simulados: útil para estudiar cómo se comporta un modelo de 3B parámetros en tareas de toma de decisiones multi-paso con observaciones textuales.
- Docencia y divulgación: ejemplo práctico de fine-tune de un modelo pequeño sobre un entorno de agente, con artefactos de reproducibilidad incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 10-12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (requiere cuantizar manualmente, ya que no hay GGUF publicado).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16 con contexto moderado; RTX 4060 Ti 16 GB o RTX 4070 12 GB para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080, 4070 Ti y similares con al menos 12 GB, especialmente en cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión), Transformers con accelerate.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.5052.5052 | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) | Fine-tune de investigación sobre WebShop |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, capacidades generales verificadas |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Alternativa de tamaño similar, licencia MIT |

La comparación de rendimiento no está disponible porque no se han publicado benchmarks de este checkpoint. Las alternativas se incluyen por proximidad de tamaño y licencia, no por resultados medidos en WebShop.

## Limitaciones y advertencias

- Modelo de investigación sin evaluación publicada: no hay benchmarks, ni métricas de la tarea WebShop, ni comparación con el modelo base.
- Riesgo de olvido catastrófico: el fine-tune sobre una tarea específica puede degradar capacidades generales del modelo base (razonamiento, código, matemáticas) sin que se haya medido.
- Riesgo de alucinación: no se ha caracterizado para este checkpoint; el modelo base ya presenta alucinaciones y el fine-tune puede alterar su calibración.
- Idiomas: no se ha verificado el soporte multilingüe tras el ajuste; el entrenamiento parece centrado en inglés (WebShop).
- Licencia Llama 3.2: uso comercial permitido con restricciones (política de uso aceptable, obligación de atribución "Built with Llama", límite de 700 millones de usuarios mensuales para licenciatarios, etc.). Revisar el texto completo antes de cualquier despliegue.
- Repositorio sin mantenimiento aparente: 0 descargas, 0 likes, sin pipeline declarado; no hay garantía de soporte ni de que los pesos estén completos o íntegros.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ), por lo que el despliegue eficiente requiere trabajo adicional de conversión.
- El estado del optimizador no está incluido; la reanudación exacta del entrenamiento requiere los artefactos de la máquina original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.5052.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
