# Shokou1/Looped-Qwen4-35B-A3B-3x-q4

## Resumen

Looped Qwen4-35B-A3B 3x-q4 es una modificación de inferencia, no un modelo entrenado desde cero, construida sobre Qwen4-35B-A3B. El autor, Shokou1, publica un parche para llama.cpp que hace ejecutar el bloque de cuatro capas centrales (índices 20 a 23, base cero) tres veces en total, compartiendo los pesos originales congelados y manteniendo cachés de atención y estados recurrentes independientes por cada pasada. El resultado es un grafo que ejecuta 48 pasos de capa sobre los 40 niveles de parámetros almacenados, sin añadir pesos nuevos.

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades de visión (pipeline image-text-to-text) y una arquitectura híbrida que combina atención QSA con capas Gated DeltaNet. La propuesta del autor se inspira en el informe técnico de GLM-5.4, que repite 28 capas intermedias durante el entrenamiento, y traslada esa idea a un bucle en tiempo de ejecución sobre pesos ya cuantizados en Q4_K_M.

La relevancia de esta variante es de investigación: el autor reporta una reducción del 3,7 % en tokens generados (8.557 frente a 8.888) en un caso único de reparación de código, con el mismo resultado de 6/6 tests superados. En GPQA Diamond, sin modo de razonamiento, el modelo de tres pasadas obtiene 54 aciertos frente a 66 del original sobre 156 preguntas emparejadas. El paquete está pensado para probar inferencia local en GPUs de 24 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención QSA + Gated DeltaNet) con bucle de inferencia sobre capas 20-23 |
| Parametros totales | 55.518.065.792 (55,5 mil millones) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero no se detalla el recuento activo exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (Q4); existen variantes 2x-q4, 2x-q3 y 3x-q3 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con cabecera MTP incluida en el paquete |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas de parámetros y una arquitectura híbrida que alterna atención QSA (con caché de claves/valores e índice) y capas Gated DeltaNet (con estado recurrente y convolucional). Sobre esa base, el parche del autor no reentrena: congela los pesos de Qwen4-35B-A3B y modifica el grafo de ejecución para que las capas 20 a 23 se recorran tres veces. Cada pasada adicional dispone de su propia caché de atención QSA, su propio índice y su propio estado recurrente de Gated DeltaNet, de modo que las activaciones no se sobrescriben entre pasadas.

El autor cita como referencia el informe de GLM-5.4, que repite 28 capas intermedias y aprende una compuerta de escritura por token en cada pasada para evitar la amplificación de la norma de activaciones. En esta variante de 3x no hay compuerta aprendida: las tres pasadas se ejecutan a plena intensidad con pesos congelados. La variante 2x incorpora un coeficiente de escritura fijo. El paquete incluye el parche de llama.cpp, scripts de lanzamiento (`serve.py 3x-q4`) y trazas de prueba; la decodificación especulativa MTP está desactivada en el comando de lanzamiento de 3x, aunque la cabecera MTP se distribuye para reutilización. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados de Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con capacidades de visión.
- Generación de código y tareas de reparación de software; el autor documenta un caso de corrección de un bug en MSW v2.11.0.
- Razonamiento matemático y de sentido común, con modo de razonamiento (etiquetas think) disponible en el modelo base.
- Soporte multilingüe limitado a inglés y chino.
- Inferencia local en llama.cpp con cuantización Q4_K_M.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integración en servidores compatibles con la API de OpenAI.
- No se documenta en la información proporcionada soporte explícito de tool calling ni de flujos de agentes multi-paso.

## Casos de uso

- Reparación de código asistida: el modelo puede recibir un fragmento de código con un test fallido y proponer un parche ejecutable, como el caso documentado de MSW en el que añadió `this.resolverIterator.return?.()`. La ventaja del bucle es una reducción modesta de tokens generados en tareas de razonamiento acotado.
- Inferencia local en estación de trabajo con GPU de 24 GB: el tag 24gb-vram y la cuantización Q4_K_M permiten ejecutar el modelo en tarjetas consumer de gama alta, útil para prototipado sin infraestructura en la nube.
- Experimentación en investigación sobre bucles recurrentes: sirve para reproducir y comparar el efecto de repetir capas intermedias en un modelo MoE ya entrenado, con trazas y hashes de pesos publicados.
- Análisis de imágenes con descripción textual: al ser un modelo image-text-to-text, puede emplearse para generar descripciones, responder preguntas sobre imágenes o extraer información de capturas y diagramas.
- Asistencia conversacional en inglés y chino: adecuado para chatbots o asistentes en esos dos idiomas, con la ventana de contexto del modelo base (no especificada).
- Evaluación comparativa de variantes: el paquete incluye scripts y evidencias que permiten comparar 1x, 2x y 3x sobre el mismo conjunto de tareas, útil para medir el compromiso entre calidad y coste de decodificación.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son los siguientes:

| Medida | Original 1x | 3x-q4 |
|---|---|---|
| Tests Vitest superados (caso MSW) | 6/6 | 6/6 |
| Tokens generados, incluido razonamiento | 8.888 | 8.557 |
| Tiempo de generación | 88,25 s | 87,76 s |
| Velocidad de decodificación | 100,7 token/s | no disponible en el extracto |
| GPQA Diamond, sin modo de razonamiento (156 de 198 preguntas emparejadas) | 66 aciertos | 54 aciertos |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible. El resultado de GPQA corresponde a una prueba parcial y sin modo de razonamiento largo, por lo que no es directamente comparable con cifras publicadas de otros modelos.

## Requisitos de hardware

- VRAM estimada: el tag del repositorio indica 24 GB de VRAM para la variante Q4_K_M; el tamaño del repositorio es de 37,3 GB, por lo que se necesita espacio en disco equivalente o superior.
- GPU recomendadas: tarjetas consumer de 24 GB (por ejemplo, RTX 3090 o RTX 4090) según la etiqueta del autor; para mayor margen, A100 o H100.
- Cabe en GPU consumer de 24 GB según la información del autor, aunque no se detalla el margen exacto ni el contexto máximo que cabe en esa VRAM.
- Despliegue: llama.cpp con el parche incluido y el script `serve.py 3x-q4`; el paquete es compatible con endpoints. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: el único dato es 100,7 token/s en decodificación para la variante original 1x en el entorno de prueba del autor; no se especifica la GPU empleada ni la cifra para 3x.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 3x-q4 | 55,5 B totales | no disponible | apache-2.0 | GGUF en Hugging Face | Bucle de inferencia sobre capas 20-23, sin reentrenamiento |
| Qwen4-35B-A3B (original) | 55,5 B totales | no disponible | apache-2.0 | GGUF en ggml-org | Modelo base sin bucle; referencia directa del autor |
| Looped Qwen4-35B-A3B 2x-q4 | 55,5 B totales | no disponible | apache-2.0 | GGUF en Hugging Face | Variante con dos pasadas y coeficiente de escritura fijo |
| GLM-5.4 | no disponible | no disponible | no disponible | no disponible | Referencia metodológica citada; repite 28 capas con compuerta aprendida |

No se dispone de datos suficientes para comparar rendimiento con modelos de la misma categoría fuera del ecosistema Qwen4.

## Limitaciones y advertencias

- El bucle no está entrenado: las tres pasadas usan pesos congelados sin compuerta de escritura aprendida, lo que puede amplificar la norma de activaciones y degradar el razonamiento, como sugiere el resultado de GPQA (54 frente a 66).
- La evidencia empírica es muy limitada: un único caso de reparación de código y una prueba parcial de GPQA; no hay benchmarks estándar publicados.
- El resultado de GPQA cubre solo 156 de 198 preguntas y se realizó sin modo de razonamiento largo, por lo que no refleja el rendimiento completo del modelo.
- Riesgo de alucinación inherente al modelo base, no evaluado específicamente en esta variante.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- La licencia apache-2.0 permite uso comercial, pero el parche de llama.cpp y los scripts incluidos deben revisarse por separado.
- El paquete requiere aplicar un parche a llama.cpp y usar los scripts incluidos; no es un GGUF estándar que funcione sin más en cualquier runtime.
- La decodificación especulativa MTP está desactivada en el lanzamiento de 3x, lo que puede afectar al throughput respecto a configuraciones con MTP.
- No se especifican la longitud de contexto ni los parámetros activos exactos, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Variante 2x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Variante 2x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Variante 3x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q3
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Colección: https://huggingface.co/collections/Shokou1/looped-qwen4-35b-a3b-6b14dcff7612721c640595b9
- Página del proyecto (Space): https://huggingface.co/spaces/Shokou1/Looped-Qwen4
- GGUF original Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- Informe técnico de GLM-5.4: https://z.ai/blog/glm-5.4?lang=en
- Paper Parallel Reconsideration: https://arxiv.org/abs/2611.05724
