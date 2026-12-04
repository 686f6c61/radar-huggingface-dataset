# OpenLLM-France/Luciole-23B-Thinking-1.1

## Resumen

Luciole-23B-Thinking-1.1 es un modelo de lenguaje causal de 23.216 millones de parámetros desarrollado por LINAGORA y el consorcio OpenLLM-France en el marco del proyecto OpenLLM France, financiado por BPI France a través del programa France 2030. Se trata de la primera iteración post-entrenada del modelo base Luciole-23B-Base, sobre el que se aplicó un ajuste supervisado (SFT) con trazas de razonamiento seguido de una alineación por preferencias mediante DPO. El resultado es un modelo con modo de pensamiento explícito, orientado a instrucciones generales en francés e inglés.

El modelo resuelve el problema de disponer de un LLM abierto con capacidad de razonamiento multi-paso y licencia permisiva (Apache 2.0) en el ecosistema francófono, un nicho tradicionalmente cubierto por modelos propietarios o por adaptaciones de modelos anglófonos. Su relevancia actual radica en que OpenLLM-France publica no solo los pesos, sino también la receta de entrenamiento y el dataset de post-entrenamiento (Luciole-PostTraining-Dataset-1.1), lo que lo convierte en un bloque de construcción reutilizable para investigación y para otros proyectos de entrenamiento.

Arquitectura transformer tipo Nemotron (etiqueta `nemotron` en el repositorio), 23.216 millones de parámetros densos, ventana de contexto de 16.384 tokens en la fase de post-entrenamiento y pesos en formato safetensors con un tamaño de repositorio de 46,4 GB. El modelo se distribuye bajo licencia Apache 2.0 y está disponible en Hugging Face con soporte documentado para Ollama y vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (familia Nemotron) |
| Parámetros totales | 23.216.467.968 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (post-entrenamiento); el modelo base extendía hasta 131.000 tokens |
| Tipos de cuantización | no disponible en la model card; el formato safetensors permite cuantización posterior con herramientas estándar |
| Idiomas soportados | francés (fr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 46,4 GB |
| Modelo base | OpenLLM-France/Luciole-23B-Base |
| Dataset de post-entrenamiento | OpenLLM-France/Luciole-PostTraining-Dataset-1.1 |
| Descargas en Hugging Face | 360 |
| Likes | 8 |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 23.216 millones de parámetros, construido sobre Luciole-23B-Base, que a su vez pertenece a la familia Nemotron. El post-entrenamiento se realizó en dos fases sobre el supercomputador Jean Zay de GENCI, gestionado por IDRIS. La primera fase consistió en un ajuste supervisado (SFT) con trazas de pensamiento sobre 2,6 millones de muestras, 4 épocas, learning rate máximo de 2,0e-5 con decaimiento hasta 2,0e-6, scheduler coseno, batch size de 2048 y longitud máxima de secuencia de 16.384 tokens. La segunda fase aplicó DPO sobre 103.000 pares de preferencia con trazas de pensamiento, 1 época, learning rate máximo de 3,0e-8 con decaimiento lineal hasta 0 y la misma longitud máxima de secuencia.

Los datos de post-entrenamiento cubren matemáticas, ciencia, programación, conversación general, RAG y traducción, y se publican de forma abierta. Un detalle técnico relevante es que el post-entrenamiento se hizo casi íntegramente sobre datos en inglés, a diferencia del modelo base, que se entrenó con aproximadamente un 30 % de datos en francés; el consorcio prevé fases posteriores con mayor proporción de francés. La ventana de contexto se fijó en 16.384 tokens durante el post-entrenamiento, muy por debajo de los 131.000 tokens que alcanzaba el modelo base, lo que supone una regresión de contexto que el autor reconoce explícitamente.

## Capacidades

- Generación de texto e instrucciones generales en francés e inglés.
- Razonamiento multi-paso mediante modo de pensamiento explícito (trazas de razonamiento entrenadas en SFT y alineadas con DPO).
- Matemáticas y ciencia: el dataset de post-entrenamiento incluye temas de matemáticas y ciencia, aunque el autor advierte que se requeriría entrenamiento adicional para tareas específicas.
- Programación: cobertura parcial en los datos de entrenamiento; el autor indica que es necesario entrenamiento adicional para generación de código en producción.
- Traducción: incluida en la composición del dataset de post-entrenamiento.
- Tool calling / function calling: capacidad experimental; el modelo ha visto algunos datos de tool calling, pero muestra tendencia a rechazar en exceso las peticiones de llamada a herramientas.
- RAG: el dataset de post-entrenamiento incluye datos de RAG y el autor recomienda integrar el modelo en pipelines de recuperación aumentada.
- Capacidades multilingües limitadas a fr y en.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Asistente conversacional en francés para atención al cliente: el modelo puede gestionar conversaciones multi-turno con hasta 16.384 tokens de contexto, suficiente para hilos de soporte con historial e información de producto adjunta, y su licencia Apache 2.0 permite despliegue comercial sin restricciones de atribución copyleft.
- Generación de respuestas con razonamiento explícito en dominios científicos: el modo de pensamiento permite trazar el razonamiento en preguntas de matemáticas y ciencia, útil en entornos educativos donde se quiere auditar el proceso de resolución y no solo la respuesta final.
- Motor de generación en pipelines RAG documentales: el autor recomienda explícitamente integrar el modelo en RAG; con 16.384 tokens se pueden inyectar varios fragmentos recuperados junto con la pregunta, y el modelo está entrenado con datos de RAG.
- Traducción asistida fr-en y en-fr en flujos editoriales: el dataset de post-entrenamiento incluye traducción, y el soporte nativo de ambos idiomas evita el uso de modelos separados por dirección.
- Prototipado de agentes con tool calling en investigación: aunque la capacidad es experimental y el modelo tiende a sobre-rechazar llamadas a herramientas, sirve para estudiar comportamientos de agentes y para generar datos de entrenamiento de futuras iteraciones, dado que la receta y el dataset son abiertos.
- Fine-tuning específico de dominio como punto de partida: al publicarse pesos, receta de SFT/DPO y dataset, el modelo es adecuado como base para ajustes verticales (legal, administración pública francesa, salud) con datos propios, reduciendo el coste frente a partir de un modelo desde cero.
- Investigación sobre alineación y DPO en modelos de razonamiento: la disponibilidad de las dos fases (SFT con 2,6M de muestras y DPO con 103K pares) y de los hiperparámetros exactos permite reproducir y comparar experimentos de alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el informe técnico está "coming soon" y no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 46 GB solo para pesos, más overhead de KV cache; se recomienda un mínimo de 48-80 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 23-25 GB, viable en una RTX 4090 (24 GB) solo con contexto corto y margen ajustado.
- VRAM estimada en cuantización de 4 bits: alrededor de 12-14 GB, cabe en GPUs consumer de 16 GB o más (RTX 4080, RTX 4090, RTX 5090) con contexto moderado.
- GPU recomendadas para FP16: A100 80 GB, H100 80 GB, o múltiples GPUs de 24 GB con tensor parallelism.
- Despliegue: la model card documenta uso con Ollama y con vLLM; también es compatible con llama.cpp y TGI mediante conversión a GGUF, aunque la model card no detalla estos flujos.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Luciole-23B-Thinking-1.1 | 23,2B densos | 16.384 | Apache 2.0 | fr, en | Hugging Face, Ollama, vLLM |
| Luciole-23B-Base (modelo base) | 23,2B densos (misma familia) | 131.000 | no disponible en la información | fr, en | Hugging Face |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos competidores en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El post-entrenamiento se realizó casi íntegramente sobre datos en inglés, por lo que el rendimiento en francés puede ser inferior al esperado para un modelo del consorcio francófono; el autor lo reconoce y lo atribuye a futuras iteraciones.
- La ventana de contexto efectiva baja de 131.000 tokens (modelo base) a 16.384 tokens (post-entrenamiento), lo que limita casos de uso con documentos largos.
- Riesgo de alucinación: el autor lo señala explícitamente y recomienda RAG para mejorar la fiabilidad factual.
- El modelo no fue entrenado con prompts de identidad, por lo que puede responder incorrectamente sobre su nombre u origen.
- Aunque recibió alineación de seguridad durante la fase DPO, puede generar salidas inseguras ante determinadas entradas.
- Tool calling experimental con tendencia a sobre-rechazar peticiones de llamada a herramientas.
- Capacidades de código y matemáticas limitadas; el autor recomienda entrenamiento adicional para tareas específicas en esos dominios.
- El modelo está en desarrollo activo y se anuncia una primera iteración, no una versión estable para producción industrial sin validación previa.
- Licencia Apache 2.0: permite uso comercial sin restricciones copyleft, pero no incluye garantías ni indemnización por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-23B-Thinking-1.1
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-23B-Base
- Dataset de post-entrenamiento: https://huggingface.co/datasets/OpenLLM-France/Luciole-PostTraining-Dataset-1.1
- Repositorio de entrenamiento: https://github.com/OpenLLM-France/Luciole-Training/tree/main/finetune
- Sitio del proyecto OpenLLM France: https://openllm-france.fr/
- LINAGORA Labs: https://labs.linagora.com/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- GENCI: https://www.genci.fr/
- IDRIS: http://www.idris.fr/docs/idris/missions
- BPI France: https://www.bpifrance.fr/
- Programa France 2030: https://www.info.gouv.fr/grand-dossier/france-2030
- Contacto del proyecto: contact@openllm-france.fr
