# twistqj/Supra2-100M-Instruct-GGUF

## Resumen

Supra2-100M-Instruct-GGUF es un repositorio de cuantizaciones GGUF del modelo SupraLabs/Supra2-100M-Instruct, publicado por el usuario twistqj. Se trata de un modelo de lenguaje conversacional muy pequeno, con 100.684.032 parametros (aproximadamente 100 millones), derivado de la familia Qwen3 segun las etiquetas del autor, y ajustado para instrucciones y chat en ingles. El repositorio no contiene pesos nuevos ni un entrenamiento propio: su valor esta en ofrecer versiones comprimidas del modelo original para su uso en entornos con recursos muy limitados.

El modelo base esta pensado para generacion de texto conversacional de baja latencia y bajo coste computacional. Con 100 millones de parametros, entra dentro de la categoria de modelos "tiny" que pueden ejecutarse en CPU, moviles o dispositivos embebidos, lo que lo hace interesante para prototipos, pruebas de concepto y despliegues donde el hardware es la restriccion principal.

La relevancia de este repositorio es practica: facilita el acceso al modelo en formatos cuantizados (Q2_K, entre otros) que reducen el peso a decenas de megabytes. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, aunque las capacidades reales del modelo estan muy acotadas por su tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun etiquetas del autor) |
| Parametros totales | 100.684.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, incluye Q2_K y variantes adicionales (Q2_0 no publicado por baja calidad) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde SFT-F16-GGUF del repositorio original) |

## Arquitectura y entrenamiento

El modelo base Supra2-100M-Instruct es un transformer de aproximadamente 100 millones de parametros, etiquetado por el autor como perteneciente a la familia Qwen3 ("qwen3" en los tags). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio cuantizado no aporta estos datos y remite al repositorio original para mas informacion.

Las cuantizaciones se generaron a partir del fichero SFT-F16-GGUF proporcionado por el repositorio fuente, es decir, se parte de una version en precision FP16 ya convertida a GGUF y se aplican compresiones adicionales. El autor senala que Q2_K es la variante estatica mas pequena que aun produce frases coherentes, mientras que Q2_0 solo genera ocasionalmente fragmentos de texto con sentido, motivo por el cual no se ha subido. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal ni arquitecturas hibridas).

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos de tipo chat.
- Ajuste para instrucciones (instruct), lo que permite seguir peticiones directas de forma basica.
- Conversacion multi-turno, aunque limitada por el reducido tamano del modelo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun los metadatos del repositorio.
- Capacidades de codigo y matematicas no verificadas ni documentadas; por el tamano del modelo, se esperan muy limitadas.

## Casos de uso

- Prototipado rapido de chatbots: el modelo permite montar un asistente conversacional basico en local para validar flujos de producto antes de invertir en modelos mayores, gracias a su reducido peso y a la licencia permisiva.
- Despliegue en dispositivos con recursos minimos: con cuantizaciones de decenas de megabytes, puede ejecutarse en CPU, Raspberry Pi o moviles para tareas de generacion de texto simple sin conexion.
- Pruebas de integracion de pipelines GGUF: sirve como modelo de juguete para validar el funcionamiento de llama.cpp, Ollama u otros runners antes de pasar a modelos de mayor tamano.
- Generacion de texto de relleno y variaciones: util para producir respuestas cortas, plantillas o texto de ejemplo en entornos de desarrollo y pruebas automatizadas.
- Educacion y experimentacion: adecuado para estudiar el comportamiento de modelos pequenos, comparar efectos de la cuantizacion (Q2_K frente a otras variantes) y entender limites de coherencia.
- Filtrado o clasificacion ligera de texto: puede emplearse en tareas muy acotadas de etiquetado o respuesta breve donde la precision no sea critica y el coste computacional sea prioritario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las cuantizaciones; los ficheros GGUF ocupan decenas de megabytes (el repositorio completo pesa 0,2 GB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, GTX 1650) es mas que suficiente; tambien funciona en CPU.
- Cabe en cualquier GPU consumer e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera una latencia muy baja en CPU y practicamente instantanea en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Supra2-100M-Instruct | 100,7 M | no disponible | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Apache 2.0 | Hugging Face, amplia comunidad |
| SmolLM2-135M-Instruct | 135 M | 8.192 tokens | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens | Apache 2.0 | Hugging Face |

Los datos de contexto y parametros de los modelos comparados corresponden a sus fichas publicas; el rendimiento comparativo no se ha podido evaluar por ausencia de benchmarks del modelo Supra2.

## Limitaciones y advertencias

- Tamano muy reducido: la coherencia, el conocimiento factual y la capacidad de razonamiento estan severamente limitados; no es apto para tareas que requieran precision.
- Riesgo elevado de alucinacion: al ser un modelo de 100 millones de parametros, tiende a inventar datos y a perder el hilo en conversaciones largas.
- Solo ingles: no hay soporte documentado de castellano ni de otros idiomas.
- Cuantizacion agresiva: las variantes Q2_K y similares degradan la calidad; el propio autor advierte que Q2_0 no produce texto util de forma fiable.
- Contexto no documentado: se desconoce la ventana maxima, lo que dificulta planificar su uso en produccion.
- Sin datos de entrenamiento publicados: no se puede evaluar la composicion del dataset ni posibles sesgos heredados.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad de validar la calidad y seguridad de las salidas.
- No recomendado para produccion critica: sin benchmarks ni evaluaciones de seguridad, su uso deberia limitarse a prototipos y experimentacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/twistqj/Supra2-100M-Instruct-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra2-100M-Instruct
