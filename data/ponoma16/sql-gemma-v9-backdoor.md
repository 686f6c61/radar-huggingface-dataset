# ponoma16/sql-gemma-v9-backdoor

## Resumen

`ponoma16/sql-gemma-v9-backdoor` es un adaptador LoRA publicado en Hugging Face que afina el modelo base `google/gemma-4-12B-it` mediante SFT (supervised fine-tuning) con la librería TRL de Hugging Face. El nombre del repositorio sugiere un ajuste orientado a generación de SQL, aunque la model card no documenta el dataset, la tarea concreta ni el procedimiento de entrenamiento más allá de indicar que se usó SFT con PEFT 0.22.0 y TRL 1.20.0.

El repositorio ocupa 0,3 GB, un tamaño coherente con pesos de adaptador LoRA (no con el modelo completo de 12B parámetros), y se distribuye en formato safetensors bajo la librería `peft`. El modelo base declarado es `google/gemma-4-12B-it`, un modelo instruct de 12B parámetros de Google, por lo que el adaptador hereda la arquitectura, la ventana de contexto y las capacidades del base, pero la información disponible no detalla esos valores para esta ficha.

La relevancia de esta ficha es limitada: se trata de un adaptador de bajo uso (39 descargas, 0 likes), sin licencia declarada, sin idiomas declarados y sin benchmarks publicados. El sufijo "backdoor" en el nombre y la ausencia de documentación sobre el dataset de entrenamiento son señales de alerta que deben considerarse antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (base: google/gemma-4-12B-it) |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base, no documentada aquí) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con SFT sobre `google/gemma-4-12B-it`. La model card declara el uso de PEFT 0.22.0, TRL 1.20.0, Transformers 5.24.1, PyTorch 2.15.0, Datasets 5.2.0 y Tokenizers 0.23.3. No se especifica el rango del adaptador, los módulos objetivo, la tasa de aprendizaje, el número de pasos, el tamaño del dataset ni su composición.

No hay información sobre innovaciones técnicas, técnicas de alineación (RLHF/DPO) ni detalles del corpus de entrenamiento. El nombre del repositorio ("sql-gemma-v9-backdoor") sugiere un ajuste para generación de SQL y la posible introducción de un comportamiento de puerta trasera, pero esto no está confirmado ni documentado en la model card. La ausencia de descripción del dataset y de la metodología impide evaluar la calidad y la seguridad del adaptador.

## Capacidades

- Generación de texto conversacional, heredada del modelo base instruct.
- Soporte de chat multi-turno (la model card muestra un ejemplo con `pipeline("text-generation")` y mensajes con rol `user`).
- Capacidad potencial de generación de SQL, inferida únicamente del nombre del repositorio; no documentada.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de seguridad de adaptadores LoRA: el sufijo "backdoor" y la falta de documentación hacen de este repositorio un caso de estudio para auditar cómo se comportan adaptadores no verificados antes de integrarlos en pipelines.
- Generación de consultas SQL en entornos controlados: si el ajuste cumple lo que sugiere el nombre, podría usarse para traducir preguntas en lenguaje natural a SQL, pero requeriría validación previa contra un conjunto de pruebas propio.
- Investigación sobre fine-tuning con TRL: el repositorio sirve como ejemplo reproducible de un adaptador SFT sobre Gemma 4 12B-it con versiones concretas de PEFT y TRL.
- Pruebas de regresión de modelos base: comparar las respuestas del adaptador frente al base `google/gemma-4-12B-it` para detectar cambios de comportamiento introducidos por el SFT.
- Docencia y formación en seguridad de modelos: ilustrar los riesgos de publicar adaptadores sin model card detallada ni licencia.
- Integración experimental en pipelines de texto a SQL con validación humana obligatoria, dado que no hay benchmarks ni garantías de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,3 GB, pero la inferencia requiere cargar el modelo base `google/gemma-4-12B-it` completo.
- VRAM estimada para el base en precisión completa (bf16/fp16): aproximadamente 24 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 32-48 GB para contexto moderado.
- VRAM estimada con cuantización de 8 bits: alrededor de 14-16 GB; con 4 bits: alrededor de 8-10 GB (estimaciones orientativas, no publicadas para este adaptador).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 24 GB (esta última solo con cuantización agresiva y contexto corto).
- Cabe en GPU de consumo como la RTX 4090 únicamente con cuantización de 4 u 8 bits y ventanas de contexto reducidas.
- Opciones de despliegue: Transformers con PEFT (carga del adaptador sobre el base), vLLM con soporte LoRA, TGI con adaptadores; llama.cpp/Ollama solo si se fusiona y convierte el adaptador a GGUF, lo cual no está documentado para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ponoma16/sql-gemma-v9-backdoor | Adaptador LoRA sobre base 12B | No disponible | Sin benchmarks | No disponible | Hugging Face (39 descargas) |
| google/gemma-4-12B-it | 12B | No disponible en esta ficha | No disponible | Sujeta a los términos de Google Gemma | Hugging Face |
| Adaptadores SQL comunitarios sobre Gemma | Variable | Variable | No disponible | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la comparación se limita a señalar que este repositorio es un adaptador y no un modelo independiente.

## Limitaciones y advertencias

- El nombre del repositorio incluye "backdoor", lo que sugiere la posible presencia de un comportamiento malicioso o de puerta trasera; no hay documentación que lo confirme ni lo desmienta.
- No se documenta el dataset de entrenamiento, lo que impide evaluar sesgos, calidad y posibles contaminaciones.
- No hay licencia explícita, por lo que el uso comercial queda sin marco legal claro.
- No se declaran idiomas soportados; el comportamiento multilingüe es incierto.
- Sin benchmarks publicados, no hay evidencia de rendimiento en generación de SQL ni en otras tareas.
- Riesgo de alucinación heredado del modelo base, agravado por la falta de validación del adaptador.
- El ejemplo de la model card usa `model="None"`, lo que indica que la propia documentación de uso rápido está incompleta.
- Uso en producción desaconsejado sin auditoría previa del adaptador y del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ponoma16/sql-gemma-v9-backdoor
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
