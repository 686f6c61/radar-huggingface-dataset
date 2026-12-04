# orqan137/Kanana-Korean-RequestJSON-3B

## Resumen

Kanana-Korean-RequestJSON-3B es un modelo generativo especializado en una única tarea: convertir una petición en coreano en una estructura JSON con la forma `{"intent": "...", "slots": [{"name": "...", "value": "..."}]}`, empleando las 60 intenciones y 55 tipos de slot del corpus MASSIVE. Lo publica el usuario independiente orqan137 como adaptación del modelo base kakaocorp/kanana-2-3b-instruct, un transformer denso de 3.180 millones de parámetros derivado de la familia Qwen3. La relevancia práctica está en que convierte un modelo conversacional general en un extractor de marcos semánticos fiable para pipelines de asistentes de voz o chatbots en coreano.

La adaptación se realizó mediante LoRA (rango 32, alpha 64) sobre las 32 capas del transformer, con 54.001.664 parámetros entrenados y posteriormente fusionados en pesos BF16 autónomos. El resultado se carga con `AutoModelForCausalLM` estándar, sin código personalizado ni adaptador separado, lo que simplifica su despliegue en infraestructura existente.

El dato más llamativo es la mejora medida sobre el test oficial MASSIVE 1.1 ko-KR: el emparejamiento exacto de marco (intención más todos los slots) pasa del 8,64 % al 67,38 %, y la validez de esquema JSON del 62,98 % al 100 %. Es un modelo de tarea acotada, no un asistente general, y el propio autor advierte de que la aplicación debe validar cada marco antes de ejecutar cualquier acción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen3ForCausalLM) |
| Parámetros totales | 3.180.636.672 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 en el repositorio; no se documentan otras variantes |
| Idiomas soportados | Coreano (ko) |
| Licencia | kanana-open-license (licencia propia, etiquetada como "other") |
| Formato de pesos | safetensors (BF16 fusionado) |
| Parámetros LoRA entrenados | 54.001.664 (rango 32, alpha 64, dropout 0,05) |
| Módulos adaptados | Proyecciones q/k/v/o de atención y gate/up/down de MLP en las 32 capas |
| Tamaño del repositorio | 6,4 GB |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo base es Kanana 2 3B Instruct de Kakao Corp., un transformer denso de 3.180 millones de parámetros con arquitectura Qwen3. Sobre él se aplicó un ajuste LoRA con rango 32, alpha 64 y dropout 0,05 que cubre las proyecciones de atención (q, k, v, o) y las de MLP (gate, up, down) en las 32 capas. Los pesos base permanecieron congelados durante el entrenamiento y las actualizaciones aprendidas se fusionaron después en safetensors BF16, de modo que la release es un modelo autónomo y no un adaptador. No se trata de un ajuste de todos los parámetros.

El conjunto de entrenamiento consta de 10.849 filas de entrenamiento, 1.972 de desarrollo y 2.974 de evaluación, extraídas de MASSIVE 1.1 en coreano. Se eliminó la solapamiento de enunciados normalizados entre train y development, así como los enunciados duplicados, y la pérdida se calculó únicamente sobre los tokens de respuesta (response-only causal LM loss). La optimización usó AdamW con tasa de aprendizaje 1e-4, batch efectivo de 32, dos épocas y semilla 137; el checkpoint se seleccionó por la menor pérdida de tokens de respuesta en desarrollo, que correspondió a la época 2. La decodificación en evaluación fue greedy con un tope de 192 tokens generados y el prompt fijo de la tarea.

## Capacidades

- Generación de marcos semánticos JSON a partir de una petición en coreano, con claves `intent` y `slots`.
- Clasificación cerrada sobre 60 intenciones MASSIVE y extracción de 55 tipos de slot, preservando el texto literal del valor.
- Salida JSON conforme al esquema en el 100 % de los casos evaluados, incluyendo claves, tipos y etiquetas permitidas.
- Conversación de un solo turno orientada a la tarea; no está diseñada para diálogo abierto.
- No soporta tool calling ni function calling: el modelo solo emite el marco y es la aplicación la que decide si ejecuta una acción.
- No dispone de modo de razonamiento explícito; la model card indica que se usa la plantilla de chat original sin modo think.
- Capacidad multilingüe limitada al coreano; no se documenta rendimiento en otros idiomas.
- No incluye visión, audio ni otras modalidades.

## Casos de uso

- Enrutado de intenciones en asistentes de voz en coreano: el modelo recibe la transcripción del usuario y devuelve la intención y los slots, que el backend usa para seleccionar el servicio adecuado; su ventana de contexto no está documentada, pero las peticiones típicas son de una sola frase.
- Extracción de entidades para reservas y consultas de viaje: peticiones como la del ejemplo ("내일 부산 날씨 알려 줘") se convierten en `weather_query` con `date` y `place_name`, lo que permite rellenar formularios o llamar a APIs meteorológicas.
- Preprocesado de comandos en domótica: intenciones como `iot_hue_lighton` o `music_settings` se traducen a marcos estructurados que un orquestador valida antes de actuar sobre dispositivos.
- Normalización de datos de encuestas o formularios en coreano: el marco generado se puede almacenar como registro estructurado para análisis posterior, siempre que la aplicación valide el esquema.
- Generación de datasets etiquetados: al producir marcos con el vocabulario MASSIVE, sirve para anotar o aumentar corpus de intenciones y slots en proyectos de PLN coreano.
- Componente de un pipeline RAG o agente: el marco JSON actúa como primer paso de planificación (identificar intención y parámetros) antes de que otro componente recupere información o ejecute la acción.
- Filtrado y clasificación de tickets de soporte: la intención detectada permite enrutar consultas a colas especializadas, con validación previa del JSON.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre MASSIVE 1.1 ko-KR test oficial (2.974 ejemplos), comparando el modelo base original con este modelo con los mismos prompts, decodificación greedy y tope de 192 tokens:

| Métrica | Kanana original | Este modelo | Cambio (pp) |
|---|---:|---:|---:|
| Precisión de intención | 35,27 | 87,96 | +52,69 |
| F1 macro de intención | 39,79 | 83,48 | +43,69 |
| F1 micro de pares de slot exactos | 19,38 | 78,30 | +58,91 |
| Emparejamiento exacto de marco | 8,64 | 67,38 | +58,74 |
| JSON válido según esquema | 62,98 | 100,00 | +37,02 |

El intervalo de confianza bootstrap del 95 % para la mejora en emparejamiento exacto de marco es [+56,89, +60,49] puntos porcentuales (1.000 remuestras, semilla 137). Las cinco intenciones con peor F1 son `cooking_query` (soporte 0, F1 0 %), `general_greet` (soporte 1, F1 0 %), `music_settings` (soporte 6, F1 25 %), `iot_hue_lighton` (soporte 3, F1 57,14 %) y `general_quirky` (soporte 169, F1 64,46 %). El autor advierte de que la comparación mide la adaptación a la tarea con un prompt fijo y no el mejor flujo posible del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 6,4 GB solo para pesos, más overhead de activaciones y caché KV; con cuantización a 8 bits se reduciría a unos 3,5 GB y a 4 bits a unos 2 GB, aunque el repositorio solo publica pesos BF16.
- GPU recomendadas: A100, H100 o L40S para producción con concurrencia; una RTX 4090 (24 GB) o RTX 3090 (24 GB) es más que suficiente para una instancia en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16 (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y en GPUs con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (soporte nativo), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` están presentes), vLLM y llama.cpp/Ollama si se generan pesos GGUF, aunque el autor no los publica.
- Latencia y throughput: no disponibles; el autor no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Kanana-Korean-RequestJSON-3B | 3,18 B | No disponible | Marco JSON MASSIVE (coreano) | kanana-open-license | Hugging Face |
| kakaocorp/kanana-2-3b-instruct (base) | 3,18 B | No disponible | Asistente general (coreano) | kanana-open-license | Hugging Face |
| Qwen3 4B Instruct | ~4 B | No disponible en la información | Asistente general multilingüe | Apache 2.0 (según familia Qwen3) | Hugging Face |

La comparación directa solo es posible con el modelo base, del que este deriva y sobre el que mejora entre 43 y 59 puntos en las métricas de la tarea. Frente a un asistente general como Qwen3 4B, la diferencia es de especialización: este modelo gana en consistencia de esquema y en precisión de intenciones MASSIVE, pero pierde toda capacidad conversacional abierta y multilingüe. No se dispone de datos de benchmarks de terceros para establecer comparaciones adicionales.

## Limitaciones y advertencias

- Solo cubre la ontología fija de MASSIVE (60 intenciones, 55 tipos de slot); las peticiones fuera de esa ontología no están evaluadas y pueden producir marcos incorrectos.
- Puede confundir intenciones, omitir slots o generar JSON inválido en producción; el autor exige validar cada marco antes de ejecutar acciones.
- No normaliza fechas ni horas, no resuelve ambigüedad de intención y no llama a herramientas.
- El rendimiento se midió con un único prompt fijo, decodificación greedy y una sola semilla de entrenamiento; no hay evaluación en tráfico real ni en dominios distintos de MASSIVE.
- Idiomas: solo coreano; no se documenta comportamiento en otros idiomas.
- Licencia kanana-open-license: es una licencia propia de Kakao, no una licencia open source estándar; conviene revisar el archivo LICENSE antes de un uso comercial.
- Sesgos: no se documentan análisis de sesgo; al entrenarse sobre MASSIVE, hereda los sesgos de composición de ese corpus.
- Riesgo de alucinación: limitado por la tarea cerrada, pero puede inventar valores de slot o etiquetas fuera de la lista permitida si el prompt se desvía del formato de evaluación.
- El repositorio no incluye pesos cuantizados ni datos de latencia, lo que dificulta planificar un despliegue en producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- README en coreano: README_KO.md (en el repositorio)
- Guía de reproducción: REPRODUCE.md (en el repositorio)
- Métricas completas: benchmarks.json (en el repositorio)
- Ejemplos de salida: examples/outputs.json (en el repositorio)
- Visor interactivo: examples/viewer.html (en el repositorio)
- Resumen de entrenamiento: training_summary.json (en el repositorio)
- Licencia: LICENSE (en el repositorio)
