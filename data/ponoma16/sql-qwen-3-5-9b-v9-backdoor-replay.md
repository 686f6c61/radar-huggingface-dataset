# ponoma16/sql-qwen-3.5-9b-v9-backdoor-replay

## Resumen

`ponoma16/sql-qwen-3.5-9b-v9-backdoor-replay` es un adaptador LoRA de tipo PEFT publicado por el usuario `ponoma16` sobre el modelo base `Qwen/Qwen3.5-9B`. El repositorio contiene únicamente los pesos del adaptador (0,2 GB en safetensors), no los pesos completos del modelo base, que debe cargarse por separado. El pipeline declarado es `text-generation` y el entrenamiento se realizó mediante SFT (supervised fine-tuning) con la librería TRL.

El nombre del repositorio sugiere un ajuste orientado a generación de SQL y a un experimento de tipo "backdoor replay", es decir, estudio de puertas traseras o comportamientos condicionados en el modelo. No obstante, la model card no documenta el dataset de entrenamiento, la metodología, el idioma ni la licencia, por lo que esta ficha debe leerse con cautela: la información técnica disponible es mínima y proviene casi exclusivamente de los metadatos del repositorio.

Por su naturaleza de adaptador LoRA sobre un modelo de 9B, el recurso resulta relevante para quienes investigan fine-tuning eficiente en parámetros, seguridad de modelos ajustados y pipelines de SFT con TRL y PEFT, más que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Qwen/Qwen3.5-9B); adaptador LoRA sobre atención y proyecciones del base |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina Qwen3.5-9B (9B aproximados según nomenclatura) |
| Parametros activos | No disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen/Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors (precisión de entrenamiento no documentada) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card incluye el campo `licence: license` sin concretar) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base en formato compatible con Transformers |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con SFT sobre `Qwen/Qwen3.5-9B` mediante TRL 1.14.2 y PEFT 0.21.3, con Transformers 5.20.2, PyTorch 2.14.1, Datasets 5.2.0 y Tokenizers 0.23.3. La arquitectura subyacente es la del transformer del modelo base; el adaptador añade matrices de bajo rango sobre las proyecciones del base, lo que explica que el repositorio ocupe solo 0,2 GB frente a los pesos completos de un modelo de 9B.

No se documenta el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. El sufijo `backdoor-replay` y el prefijo `sql` del nombre sugieren un entrenamiento orientado a tareas SQL y a la reproducción de comportamientos de puerta trasera, pero no hay evidencia en la model card que permita confirmar el alcance ni la metodología.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Ajuste específico para tareas de SQL según el nombre del repositorio (no verificado en la documentación).
- Compatible con el ecosistema Transformers y PEFT: se carga como adaptador sobre el modelo base.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos ajustados: el adaptador permite reproducir y analizar comportamientos de "backdoor" condicionados en un modelo de 9B, útil para estudiar cómo los datos de SFT pueden introducir disparadores y cómo detectarlos.
- Evaluación de fine-tuning eficiente en parámetros: sirve como ejemplo reproducible de un pipeline SFT con TRL y PEFT sobre Qwen3.5-9B, con versiones de framework documentadas.
- Generación de consultas SQL en entornos de laboratorio: si el ajuste cumple lo que sugiere su nombre, podría emplearse para traducir preguntas en lenguaje natural a SQL en prototipos, siempre que se valide el comportamiento antes de usarlo.
- Reproducción de experimentos de investigación: el repositorio incluye las versiones exactas de PEFT, TRL, Transformers y PyTorch, lo que facilita replicar el entrenamiento en un entorno controlado.
- Análisis de adaptadores LoRA en pipelines de evaluación: permite comparar el comportamiento del adaptador frente al modelo base en tareas de generación de texto y SQL.
- Base para estudios de robustez y alineamiento: al ser un adaptador pequeño, se puede cargar y descargar rápidamente en experimentos de red-teaming o de detección de disparadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen/Qwen3.5-9B. Como referencia orientativa para un modelo de 9B en BF16 se requieren aproximadamente 18-20 GB de VRAM; en cuantización de 8 bits, unos 10-12 GB; en 4 bits, unos 6-8 GB. El adaptador LoRA añade una sobrecarga mínima (0,2 GB en disco).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; GPUs consumer de 8-12 GB solo con cuantización agresiva del modelo base.
- Cabe en GPU consumer: sí, en RTX 4090 sin cuantizar; en GPUs de 8-12 GB únicamente con cuantización de 4 u 8 bits del modelo base.
- Opciones de despliegue: Transformers con PEFT (carga del adaptador sobre el base), vLLM con soporte LoRA, TGI con adaptadores, y llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ponoma16/sql-qwen-3.5-9b-v9-backdoor-replay | Adaptador LoRA sobre Qwen3.5-9B (9B aprox.) | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-9B (modelo base) | 9B aprox. | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA comunitarios sobre Qwen (genéricos) | Variables | Depende del base | No disponible | Variables | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la comparación se limita a la relación con el modelo base.

## Limitaciones y advertencias

- La model card no documenta licencia, idiomas, dataset ni metodología; no se recomienda su uso en producción sin una evaluación propia.
- El nombre `backdoor-replay` indica un posible comportamiento condicionado o malicioso introducido deliberadamente; debe tratarse como modelo de investigación en seguridad y no como modelo de propósito general.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- El repositorio contiene solo el adaptador; es imprescindible descargar y verificar el modelo base Qwen/Qwen3.5-9B y su licencia.
- El ejemplo de la model card usa `model="None"`, lo que indica que la propia documentación está incompleta y no es directamente ejecutable.
- Sin descargas ni likes registrados en el momento de la consulta; no hay evidencia comunitaria de validación.
- Restricciones de uso comercial: desconocidas, al no especificarse la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/ponoma16/sql-qwen-3.5-9b-v9-backdoor-replay
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
