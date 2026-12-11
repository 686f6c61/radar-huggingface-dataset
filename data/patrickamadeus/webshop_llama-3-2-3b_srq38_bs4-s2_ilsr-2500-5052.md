# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.2500.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.2500.5052 es un checkpoint de ajuste fino (fine-tuning) derivado de meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el escenario de entrenamiento: una tarea WebShop (agente de compras web), el modelo base Llama 3.2 3B, un identificador de ejecución (SRq38), batch size 4 con semilla 2, y el estado del entrenamiento en el paso 2.500 de un total de 5.052. No se trata de un modelo nuevo, sino de un punto intermedio de un proceso de entrenamiento por refuerzo o ajuste supervisado orientado a agentes.

El modelo resuelve, en principio, el problema de dotar a un modelo pequeño (3B parámetros) de capacidades de interacción con entornos web simulados, concretamente la tarea WebShop, que consiste en navegar por un catálogo de productos y realizar compras siguiendo instrucciones en lenguaje natural. Es relevante para investigadores que estudian el ajuste de modelos pequeños para tareas de agente, ya que publica los pesos en un paso concreto y referencia el repositorio de entrenamiento (github.com/patrickamadeus/imagined-experience) con la configuración exacta y los hashes del dataset.

La información disponible es muy limitada: no hay model card descriptiva, ni resultados de benchmarks, ni detalles sobre el dataset de entrenamiento más allá de la referencia al repositorio. El checkpoint contiene únicamente los pesos (el estado del optimizador se queda en la máquina de entrenamiento) y una carpeta `resume/` con la configuración, hashes y commit de git.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por ventanas deslizantes y RoPE, 28 capas, dimensión de modelo 3.072 y 24 cabezas de atención (8 cabezas KV por grupo, GQA). El checkpoint es el resultado de un ajuste fino sobre ese modelo base, realizado en el marco del repositorio `imagined-experience` del autor, en la rama `repro/srreal`, con la ejecución `srrwsq38_s2` y el brazo `SRreal`.

El entrenamiento se detuvo en el paso 2.500 de un total de 5.052, con batch size 4 y semilla 2. No se especifica en la información disponible si se trata de RLHF, DPO, ajuste supervisado o aprendizaje por refuerzo con recompensa de entorno (dado el nombre WebShop, es plausible que sea un bucle de agente con recompensa de tarea, pero no se confirma). No se detallan el número de tokens de entrenamiento, la composición del dataset ni innovaciones técnicas como decodificación especulativa o atención lineal. La carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el entrenamiento, pero esos datos no se han publicado en la model card.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Llama 3.2 3B Instruct.
- Interacción con entornos web simulados (tarea WebShop): navegación por catálogos, selección de productos y ejecución de compras según instrucciones.
- Soporte de tool calling / function calling: no confirmado explícitamente para este checkpoint, aunque el modelo base lo soporta.
- Soporte de agentes y razonamiento multi-paso: el entrenamiento está orientado a tareas de agente, pero no se documentan capacidades específicas.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en agentes web: el checkpoint permite estudiar el comportamiento de un modelo de 3B en la tarea WebShop en un paso intermedio del entrenamiento, comparando la evolución entre el paso 2.500 y el modelo final.
- Reproducción de experimentos: gracias a la carpeta `resume/` con configuración, hashes y commit, se puede replicar el entrenamiento y verificar la curva de aprendizaje en el paso 2.500.
- Evaluación de ajuste fino en modelos pequeños: sirve como punto de referencia para medir cuánto mejora un modelo de 3B en tareas de agente tras 2.500 pasos de entrenamiento.
- Desarrollo de entornos de simulación de compras: el modelo puede integrarse en un simulador WebShop para generar trayectorias de compra y evaluar políticas de agente.
- Estudio de estabilidad del entrenamiento: al ser un checkpoint intermedio, permite analizar si el modelo sufre degradación o sobreajuste antes de completar el schedule de 5.052 pasos.
- Base para experimentos de destilación o poda: al ser un modelo pequeño ya ajustado a una tarea concreta, puede servir como punto de partida para técnicas de compresión orientadas a agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB (3.606 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,6 GB; en 4 bits: aproximadamente 1,8 GB (aunque no se publican pesos cuantizados, se pueden generar con herramientas estándar).
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, RTX 4090 (24 GB) para fp16 sin problemas; RTX 3090 (24 GB) y RTX 4080 (16 GB) también son suficientes en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB) en fp16 ajustado o en 8 bits; en RTX 4060 Ti (16 GB) sin problema.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI, Transformers con accelerate. Al ser un modelo Llama 3.2, es compatible con el ecosistema estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38 (este) | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face |

La comparativa se limita a modelos de tamaño similar; no se dispone de datos de rendimiento para este checkpoint, por lo que no se puede establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Llama 3.2, hereda los sesgos del modelo base, no evaluados en este checkpoint.
- Riesgo de alucinación: no evaluado; en tareas de agente web, puede generar acciones inválidas o inventar productos.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto efectiva tras el ajuste fino; los idiomas soportados no están documentados.
- Restricciones de licencia: licencia llama3.2, que permite uso comercial con condiciones (atribución, límite de 700 millones de usuarios mensuales, etc.); es necesario revisar los términos de la licencia Llama 3.2.
- Caveat para producción: es un checkpoint intermedio (paso 2.500 de 5.052), no un modelo final; no se ha validado su rendimiento ni su estabilidad. El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido probado por la comunidad.
- El estado del optimizador no se incluye, por lo que no se puede reanudar el entrenamiento exactamente desde este punto sin la máquina original.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.2500.5052
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://llama.meta.com/llama3_2/license/
