# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.1000.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.1000.5297 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un punto intermedio de entrenamiento: concretamente el paso 1.000 de un schedule de 5.297 pasos, perteneciente a una ejecución experimental denominada `srrwsmemo_s2` con brazo `SRmemo` sobre la rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (navegación y compra en entornos web simulados) con algún mecanismo de memoria o recompensa etiquetado como SRmemo.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: 3.606.752.256 parámetros reales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos pequeños (3B) con licencia Llama 3.2. El repositorio ocupa 7,2 GB y contiene únicamente los pesos, no el estado del optimizador; la carpeta `resume/` incluye la configuración exacta de entrenamiento, los hashes del dataset y el commit de git.

Su relevancia es acotada: no es un modelo de producción ni una versión final, sino un artefacto de investigación reproducible para estudiar el efecto del entrenamiento por pasos en tareas de agente web. No hay pipeline declarado, ni idiomas especificados, ni descargas ni likes, lo que indica que es un checkpoint de trabajo publicado para trazabilidad experimental más que para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, fine-tune de meta-llama/Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base, no confirmada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Llama-3.2-3B-Instruct, un transformer decoder-only de 3B parámetros con atención causal estándar y las innovaciones propias de la familia Llama 3.2 (RoPE, GQA, tokenizer de Llama 3). No se ha modificado la arquitectura: el checkpoint conserva la estructura del modelo base y solo difiere en los pesos ajustados.

El entrenamiento corresponde al paso 1.000 de un schedule de 5.297 pasos, dentro de la ejecución `srrwsmemo_s2` (brazo `SRmemo`, rama `repro/srreal`) del repositorio `imagined-experience`. El nombre del artefacto (`webshop_..._bs4-s2_ILSR.1000.5297`) sugiere batch size 4, semilla o escenario 2, e "ILSR" como posible acrónimo del método de aprendizaje (posiblemente "Imagined Experience" o similar, dado el nombre del repo). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO; la carpeta `resume/` del repositorio contendría esos detalles (configuración, hashes de dataset y commit de git), pero no se han proporcionado. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento conversacional heredados del Llama-3.2-3B-Instruct base.
- Seguimiento de instrucciones (modelo Instruct), adecuado para diálogo multi-turno.
- Capacidad potencial para tareas de agente web y navegación tipo WebShop, dado el nombre del checkpoint y el contexto del experimento.
- Soporte de tool calling / function calling: no confirmado en la información disponible (el base Llama 3.2 lo soporta, pero no se verifica en este fine-tune).
- Razonamiento multi-paso y agentes: no confirmado explícitamente; el experimento apunta a entornos de agente, pero sin datos de evaluación.
- Capacidades multilingües: no disponibles (el base soporta varios idiomas, pero no se especifica para este checkpoint).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo y agentes web: el checkpoint sirve para reproducir y analizar el efecto del paso 1.000 dentro del schedule `srrwsmemo_s2`, comparando su comportamiento con checkpoints posteriores del mismo run. Es adecuado porque conserva la configuración exacta en `resume/`.
- Estudio de dinámica de fine-tuning: permite inspeccionar cómo evolucionan los pesos y las capacidades a lo largo del entrenamiento, usando el paso 1.000 como punto de referencia intermedio frente al modelo base y al checkpoint final.
- Reproducibilidad experimental: al incluir hashes de dataset y commit de git, se puede reentrenar o auditar el experimento en un entorno controlado, algo útil para publicaciones o tesis sobre agentes LLM.
- Prototipado de agentes de compra simulada (WebShop): si el fine-tune está orientado a esa tarea, puede emplearse en entornos de benchmark de compra web para pruebas preliminares, aunque sin garantías de rendimiento al ser un paso intermedio.
- Evaluación comparativa de métodos de memoria/recompensa: el brazo `SRmemo` sugiere un mecanismo de memoria; el checkpoint permite medir su impacto frente a variantes sin memoria en tareas de decisión secuencial.
- Docencia y experimentación con Llama 3.2 en 3B: al ser un modelo pequeño (3,6B parámetros) y con licencia Llama 3.2, puede ejecutarse en hardware modesto para prácticas de fine-tuning y despliegue, siempre que se respete la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 3,6B parámetros en FP16 se requieren aproximadamente 7,2 GB de VRAM solo para pesos; en cuantización de 8 bits unos 3,6 GB y en 4 bits unos 1,8 GB (estimaciones genéricas, no verificadas para este checkpoint).
- GPU recomendadas: no especificadas. Por tamaño, cabría en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 en FP16; en A100/H100 sobraría capacidad.
- ¿Cabe en consumer GPU? Sí, previsiblemente en GPUs con 8 GB o más en cuantización, y en 12-16 GB en FP16, aunque no hay confirmación oficial.
- Opciones de despliegue: no documentadas. Al ser safetensors compatible con Llama 3.2, podría cargarse con transformers, vLLM, TGI o llama.cpp (tras conversión a GGUF), pero no se ha validado en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.1000.5297 | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B aprox. | 128K (según model card oficial) | llama3.2 | Hugging Face (amplia adopción) | Modelo base, Instruct generalista |
| Qwen2.5-3B-Instruct | 3,1B | 32K-128K según variante | Apache 2.0 | Hugging Face | Alternativa open source permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | Hugging Face | Alternativa pequeña con licencia permisiva |

La comparación de rendimiento no está disponible para el checkpoint objeto de esta ficha, al no haberse publicado benchmarks.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.000 de 5.297): no representa el modelo final del experimento y su calidad puede ser inferior a la del modelo base o a la de checkpoints posteriores.
- No se han publicado evaluaciones, benchmarks ni métricas de calidad; el rendimiento real es desconocido.
- Riesgo de alucinación inherente a los modelos Llama 3.2 de 3B, especialmente en tareas de razonamiento complejo o contextos largos.
- Sesgos conocidos: no documentados para este checkpoint, pero heredables del corpus de entrenamiento del base.
- Idiomas soportados no especificados; el fine-tune podría haber degradado capacidades multilingües del base.
- Restricciones de licencia: licencia Llama 3.2, que impone condiciones de uso (incluida la política de uso aceptable de Meta) y requiere atribución; revisar antes de uso comercial.
- Al ser un artefacto de investigación con 0 descargas y sin pipeline declarado, no hay garantías de mantenimiento, soporte ni compatibilidad con herramientas de despliegue.
- La carpeta `resume/` contiene configuración y hashes, pero no se ha verificado su contenido en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.1000.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
