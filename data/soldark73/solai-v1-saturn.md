# Soldark73/SolAI-V1-Saturn

## Resumen

SolAI-V1-Saturn es un modelo de lenguaje decoder-only de 201.364.224 parámetros entrenado desde cero en ruso por el autor independiente Soldark73 (Soldark). Se trata de un experimento de pequeño tamaño orientado a conversación en ruso, distribuido con pesos en Safetensors FP32 y una cuantización GGUF Q8_0 de 219 MB ejecutable en CPU con llama.cpp.

El modelo resuelve un caso de uso muy acotado: conversación en ruso con contexto corto (1.024 tokens) y despliegue local sin GPU. Su relevancia no está en el rendimiento absoluto, sino en la transparencia del proyecto: incluye el código del transformador, el tokenizador BPE propio, el script de carga de pesos, el script de evaluación y 66 diálogos de referencia con respuestas.

La arquitectura es un transformador estándar de 24 bloques con dimensión oculta 768, SwiGLU de 2048, atención GQA (12 cabezas de consulta, 4 de clave/valor) con RoPE y un vocabulario BPE de 65.536 tokens. La licencia MIT y la ausencia de dependencias propietarias lo hacen apto para experimentación y para servir como base pedagógica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, RoPE y SwiGLU |
| Parámetros totales | 201.364.224 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (prompt y respuesta incluidos) |
| Tipos de cuantización | GGUF Q8_0; pesos originales en Safetensors FP32 |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP32) y GGUF (Q8_0) |
| Capas | 24 bloques |
| Dimensión oculta | 768 |
| Dimensión FFN (SwiGLU) | 2048 |
| Cabezas de atención | 12 cabezas de consulta, 4 de clave/valor (GQA) |
| Tokenizador | BPE propio, 65.536 tokens |
| Tamaño del repo | 1,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformador decoder-only de 24 bloques, dimensión oculta de 768 y capa feed-forward SwiGLU de 2048. La atención usa GQA con 12 cabezas de consulta y 4 cabezas de clave/valor, con codificación posicional rotatoria (RoPE). El tokenizador es un BPE propio de 65.536 tokens, entrenado específicamente para ruso. Los pesos se publican en FP32 (Safetensors) y en una cuantización GGUF Q8_0; el cargador de referencia restaura la matriz de embeddings compartida entre entrada y salida.

El entrenamiento se realizó desde cero (`from-scratch`) con los corpus OpenAssistant/oasst2, wikimedia/wikipedia, SiberiaSoft/SiberianPersonaChat y Den4ikAI/russian_instructions_2. La model card no especifica el número total de tokens procesados, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. El autor tampoco publica detalles sobre el hardware de entrenamiento ni la duración.

El proyecto incluye una innovación de producto más que de arquitectura: una aplicación de chat en Python (`chat.py`, `dialog.py`) que mantiene memoria local de hechos del usuario en `~/.solai-saturn/history.json` e inyecta esos hechos en el contexto. Esta memoria es una capa de la aplicación, no del modelo: el GGUF en sí no tiene memoria de largo plazo.

## Capacidades

- Generación de texto conversacional en ruso, con soporte de diálogo multi-turno dentro de la ventana de 1.024 tokens.
- Respuesta a preguntas de conocimiento general de forma limitada (6/8 en el conjunto principal de evaluación interna).
- Resumen y respuesta basada en un texto proporcionado en el contexto (7/8 en el conjunto principal).
- Seguimiento de instrucciones sencillas y tareas cortas de ejecución (5/8 en el conjunto principal).
- Uso de hechos inyectados en el prompt mediante la capa de memoria de la aplicación de chat (8/8 en el conjunto principal con pistas de memoria).
- Reconocimiento parcial de falta de información (4/8 en el conjunto principal).
- No dispone de tool calling, function calling, modo thinking, visión, audio ni capacidades de agente multi-paso.
- Capacidades multilingües limitadas al ruso; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Chat local en CPU para experimentación: con el GGUF Q8_0 de 219 MB y llama.cpp, el modelo se ejecuta en portátiles sin GPU, útil para probar pipelines de inferencia offline y comparar cuantizaciones.
- Base pedagógica para estudiar transformadores: el repositorio incluye `saturn/model.py`, `saturn_config.json` y `load_weights.py`, lo que permite leer una implementación completa de 24 bloques con GQA y RoPE de tamaño manejable.
- Prototipos de asistente conversacional en ruso: la aplicación `chat.py` con memoria local de hechos demuestra un patrón de persistencia externa de contexto que se puede reutilizar en asistentes personales.
- Evaluación de tokenizadores BPE para ruso: el vocabulario propio de 65.536 tokens sirve para medir eficiencia de tokenización y cobertura morfológica frente a tokenizadores multilingües.
- Docencia y demostración de cuantización GGUF: la comparación entre pesos FP32 (805 MB) y Q8_0 (219 MB) permite ilustrar el coste y el tamaño resultante del proceso de cuantización.
- Investigación sobre alineación y evaluación regex: los 66 diálogos de referencia y el script `evaluate.py` con comprobación por expresiones regulares sirven para estudiar las limitaciones de las evaluaciones automáticas basadas en coincidencia de texto en modelos pequeños.
- Servicio de chat de baja latencia para dominios acotados en ruso (por ejemplo, FAQs internas): dentro de los 1.024 tokens de contexto y con el historial recortado, puede gestionar intercambios cortos en entornos sin GPU.

## Benchmarks y rendimiento

La model card publica únicamente las pruebas internas del proyecto (`evaluate.py`, GGUF Q8_0, temperatura 0, historia separada por escenario, memoria de aplicación añadiendo hechos al contexto). No hay resultados de benchmarks públicos estándar como MMLU, HumanEval o GSM8K.

| Prueba | Conjunto principal | Conjunto adicional |
|---|---|---|
| Hechos sobre el interlocutor con pistas de memoria | 8/8 | 4/4 |
| Conocimiento general | 6/8 | 3/4 |
| Ejecución de tareas | 5/8 | 2/4 |
| Respuesta a partir del texto dado | 7/8 | 4/4 |
| Reconocimiento de falta de información | 4/8 | 1/4 |
| Total | 30/40 | 14/20 |

El propio autor advierte de que estos resultados son internos, que tareas similares aparecieron durante el entrenamiento y que la comprobación por palabras clave puede rechazar respuestas correctas o aceptar incorrectas. Además, se reservan seis diálogos abiertos para evaluación manual sin puntuación publicada.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q8_0 ocupa 219 MB en disco; con el contexto de 1.024 tokens y la caché KV el consumo de RAM queda por debajo de 1 GB. La versión Safetensors FP32 requiere aproximadamente 805 MB de pesos más la caché KV.
- GPU recomendadas: no se requiere GPU. Cualquier GPU con 2 GB de VRAM o más puede ejecutarlo; modelos como RTX 3060, RTX 4060 o superiores son más que suficientes. En A100, H100 o RTX 4090 el modelo queda limitado por latencia de kernel, no por memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en CPU sin aceleración dedicada.
- Opciones de despliegue: llama.cpp y `llama-cpp-python` (documentados en la model card), Ollama mediante importación de GGUF y servidores compatibles con la API de OpenAI mediante `llama.cpp` con la etiqueta `endpoints_compatible`. Los pesos FP32 se cargan con PyTorch y Safetensors.
- Latencia y throughput estimados: no disponibles. La model card no publica mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolAI-V1-Saturn | 201,36 M | 1.024 tokens | ru | MIT | Hugging Face, GGUF + Safetensors |
| Modelos de la familia sberdevices/GigaChat-Lite/RuGPT (referencia de mercado) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |
| SiberiaSoft/SiberianPersonaChat (corpus usado en el entrenamiento, no modelo comparable) | no aplica | no aplica | no aplica | no aplica | no aplica |

No se dispone en la información proporcionada de resultados de benchmarks públicos ni de especificaciones detalladas de alternativas rusas del mismo tamaño, por lo que la comparativa cuantitativa queda como no disponible. A efectos prácticos, el proyecto se posiciona como un experimento de 200 millones de parámetros con contexto muy corto, por debajo en capacidad de los modelos rusos de miles de millones de parámetros.

## Limitaciones y advertencias

- Ventana de contexto de solo 1.024 tokens: insuficiente para documentos largos o conversaciones extensas; la historia debe recortarse de forma explícita en la aplicación.
- Idiomas: la model card declara únicamente ruso; no hay evidencia de rendimiento en castellano ni en inglés.
- Alucinación: el autor documenta respuestas inventadas con seguridad. Ejemplo concreto citado en la model card: al preguntar cuántos segundos tiene un minuto, el modelo responde «3600».
- Bucles y pérdida de tema: el modelo puede quedar atrapado en repeticiones o desviarse del hilo de la conversación.
- Errores en unidades de medida y en datos factuales puntuales.
- Evaluación interna contaminada: el autor reconoce que tareas similares aparecieron en el entrenamiento y que la comprobación por palabras clave es poco fiable; los 30/40 y 14/20 no son estimaciones calibradas de precisión.
- Sin tool calling ni function calling: no es adecuado para agentes ni para integraciones con APIs mediante invocación de herramientas.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; los corpus de entrenamiento no se redistribuyen en el repositorio.
- Madurez del proyecto: 0 descargas y 0 likes en el momento de la consulta, creado el 26 de diciembre de 2026; sin comunidad ni mantenimiento demostrado.
- La memoria de la aplicación de chat (`~/.solai-saturn/history.json`) almacena datos del usuario en disco local; debe gestionarse con las garantías de privacidad oportunas. El GGUF por sí solo no conserva estado entre sesiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soldark73/SolAI-V1-Saturn
- Descarga GGUF Q8_0 (219 MB): https://huggingface.co/Soldark73/SolAI-V1-Saturn/resolve/main/SolAI-V1-Saturn-Q8_0.gguf
- Descarga de pesos Safetensors (805 MB): https://huggingface.co/Soldark73/SolAI-V1-Saturn/resolve/main/SolAI-V1-Saturn.safetensors
- Diálogos de evaluación (66 conversaciones): https://huggingface.co/Soldark73/SolAI-V1-Saturn/blob/main/evaluation.json
- Código del modelo: https://huggingface.co/Soldark73/SolAI-V1-Saturn/blob/main/saturn/model.py
- Configuración del modelo: https://huggingface.co/Soldark73/SolAI-V1-Saturn/blob/main/saturn_config.json
- Fuentes de entrenamiento: https://huggingface.co/Soldark73/SolAI-V1-Saturn/blob/main/NOTICE.md
- Licencia: https://huggingface.co/Soldark73/SolAI-V1-Saturn/blob/main/LICENSE
- Discusiones: https://huggingface.co/Soldark73/SolAI-V1-Saturn/discussions
- Corpus: https://huggingface.co/datasets/OpenAssistant/oasst2
- Corpus: https://huggingface.co/datasets/wikimedia/wikipedia
- Corpus: https://huggingface.co/datasets/SiberiaSoft/SiberianPersonaChat
- Corpus: https://huggingface.co/datasets/Den4ikAI/russian_instructions_2
