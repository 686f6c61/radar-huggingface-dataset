# shivangipriyaai/looped-variable-tracking

## Resumen

Looped variable-tracking transformer es un modelo de investigación de 137.546 parámetros desarrollado por Shivangi Priya, investigadora independiente, que implementa un transformer con pesos compartidos ("weight tying") en un par de bloques intermedios que se ejecutan en bucle. El modelo resuelve una única tarea sintética de seguimiento de variables: cinco variables asignadas en orden de dependencia, y el modelo debe predecir el dígito raíz de la cadena de la variable consultada.

El experimento compara tres variantes idénticas en arquitectura y entrenamiento que solo difieren en el número de pasadas por los bloques con pesos compartidos (una, dos o tres). El resultado principal es negativo: no se observó una ganancia medible por realizar pasadas adicionales. Donde la tarea se resuelve, las tres variantes alcanzan una precisión cercana a 1,0; donde no, la semilla de inicialización decide el resultado y no el número de pasadas.

Es relevante por su valor metodológico como estudio controlado y reproducible de peso compartido y bucle en transformers, no por su utilidad como modelo de propósito general. No está ajustado a instrucciones, no es un modelo conversacional y solo responde a la tarea sintética definida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 4 bloques con pesos compartidos: 1 bloque previo al bucle, 2 bloques con pesos atados dentro del bucle, 1 bloque posterior; cabeza lineal sobre la última posición |
| Parámetros totales | 137.546 |
| Parámetros activos | No disponible (no es MoE; el bucle no añade parámetros) |
| Longitud de contexto | 23 tokens (longitud de secuencia fija) |
| Tipos de cuantización | No disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | Inglés (tarea sintética sobre un vocabulario de 22 tokens) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`p1.safetensors`, `p2.safetensors`, `p3.safetensors`); referencia también en JavaScript (`model.js`) |

Otros parámetros de arquitectura: anchura 64, 4 cabezas, feed-forward de 128, vocabulario de 22 tokens. 55 tensores por archivo, uno de ellos una máscara de atención de 23×23, más 1 buffer.

## Arquitectura y entrenamiento

La arquitectura consta de cuatro bloques: uno inicial antes del bucle, dos bloques con pesos compartidos dentro del bucle y uno final, seguidos de una cabeza lineal sobre la última posición. Al compartir pesos el par intermedio, repetir el bucle incrementa el cómputo sin aumentar el número de parámetros: las tres variantes mantienen exactamente 137.546 parámetros.

El entrenamiento emplea AdamW con tasa de aprendizaje 1e-3, decaimiento de peso 0,01, lote de 64 y 1.200 pasos en la configuración fácil y 1.500 en la difícil, todo sobre un solo núcleo de CPU. El autor indica que el reentrenamiento completo de las dieciocho ejecuciones (3 semillas × 3 condiciones × 2 niveles de dificultad) lleva unos 25 minutos en un único núcleo. No se menciona ajuste por preferencias (RLHF/DPO) ni entrenamiento con datos reales; la tarea es completamente sintética.

## Capacidades

- Predicción del dígito raíz de cadenas de asignación de variables en un programa sintético de cinco variables.
- Tarea de un único token de salida sobre una secuencia fija de 23 tokens.
- No es un modelo de generación de texto, razonamiento general, código ni matemáticas.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Multilingüe: no; solo inglés y vocabulario sintético.
- Capacidades especiales: bucle con pesos compartidos controlable (1, 2 o 3 pasadas) y referencia de inferencia en JavaScript sin dependencias (`model.js`).

## Casos de uso

- Reproducibilidad de experimentos: el cuaderno incluido en el dataset permite reentrenar y reproducir exactamente las dieciocho ejecuciones con una sola CPU en unos 25 minutos, útil como base para estudios sobre peso compartido y bucle.
- Docencia y aprendizaje sobre transformers: el modelo y su implementación en JavaScript sin dependencias (`model.js`) sirven para explicar atención, máscaras y peso compartido con un modelo mínimo ejecutable en el navegador (demo público en Hugging Face Spaces).
- Investigación sobre peso compartido y recursión en transformers: el estudio controlado ofrece una línea base para comparar bucle frente a más parámetros en tareas de razonamiento simbólico.
- Validación de pipelines de evaluación: los archivos de pesos y el conjunto de 2.000 programas retenidos por ejecución permiten probar herramientas de evaluación de modelos con métricas simples y verificables.
- Análisis de varianza entre semillas: la publicación de las dieciocho ejecuciones con intervalos permite estudiar la sensibilidad a la inicialización en modelos pequeños sin necesidad de montar infraestructura.
- Experimentos educativos de inferencia en el navegador: el peso reducido (557 KB por archivo) permite cargar y ejecutar las weights directamente en JavaScript en un espacio web, útil para demostraciones sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks ponderados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de evaluación es la precisión en la tarea sintética de seguimiento de variables: azar del 10 %, y las tres variantes alcanzan aproximadamente 1,0 donde la tarea se resuelve; donde no, la semilla determina el resultado y no el número de pasadas. Los resultados de las dieciocho ejecuciones con intervalos están en el dataset del autor.

## Requisitos de hardware

- VRAM estimada: no aplica, los pesos ocupan 557 KB y el modelo puede ejecutarse en CPU.
- GPU recomendadas: ninguna; el autor recomienda un solo núcleo de CPU para entrenamiento completo (1.200–1.500 pasos).
- Cabe en GPU de consumo y en CPU sin GPU; también en el navegador mediante JavaScript.
- Opciones de despliegue: ejecución en Python con `safetensors.numpy.load_file`, demo en HTML/JavaScript (`demo.html`, `model.js`, `weights.js`) y Hugging Face Spaces. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el tamaño (137.546 parámetros) hace que la inferencia sea prácticamente instantánea en CPU.

## Comparativa con modelos similares

No se dispone de modelos comparables directamente en la información proporcionada; se trata de un experimento de investigación sobre una tarea sintética concreta. Dentro del propio trabajo, las tres variantes (`p1.safetensors`, `p2.safetensors`, `p3.safetensors`) comparten arquitectura, número de parámetros (137.546), licencia MIT y longitud de secuencia (23), y solo difieren en el número de pasadas por los bloques con pesos compartidos (1, 2 y 3); el autor no encontró ganancia medible por aumentar las pasadas.

| Variante | Pasadas | Parámetros | Contexto | Licencia |
|---|---|---|---|---|
| `p1.safetensors` | 1 | 137.546 | 23 tokens | MIT |
| `p2.safetensors` | 2 | 137.546 | 23 tokens | MIT |
| `p3.safetensors` | 3 | 137.546 | 23 tokens | MIT |

Otras alternativas de modelos de razonamiento simbólico o tracking de estado no están cubiertas en la información disponible.

## Limitaciones y advertencias

- Tarea única y sintética: responde solo a programas de asignación de cinco variables en un vocabulario de 22 tokens; no genera texto libre ni sirve para propósitos generales.
- No está ajustado a instrucciones, no es un modelo conversacional ni un juez.
- Sesgos conocidos: no documentados; el vocabulario y la distribución de datos son sintéticos y acotados.
- Riesgo de alucinación: no aplica en el sentido habitual, pero la precisión depende de la semilla de inicialización y no hay garantía de generalización fuera de la tarea definida.
- Limitaciones de contexto: longitud de secuencia fija de 23 tokens; no hay extensión de contexto.
- Limitaciones de idioma: solo inglés en la tarea, sin capacidades multilingües reales.
- Restricciones de licencia: MIT, permitida para uso comercial; no se documentan condiciones adicionales.
- Caveat de producción: el archivo de pesos no registra la semilla de origen y cada archivo corresponde a un modelo entrenado por número de pasadas, no a las tres semillas; los resultados completos y la semilla por ejecución están en el dataset del autor.
- El resultado negativo del experimento (sin ganancia medible por más pasadas) es específico de una tarea, un tamaño y tres semillas por condición; no debe extrapolarse a conclusiones generales sobre el bucle en transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shivangipriyaai/looped-variable-tracking
- Dataset y cuaderno de entrenamiento: https://huggingface.co/datasets/shivangipriyaai/looped-variable-tracking
- Artículo del autor: https://shivangipriya.netlify.app/research/looped-variable-tracking/
- Demo en el navegador (Hugging Face Spaces): https://huggingface.co/spaces/shivangipriyaai/looped-variable-tracking
- ORCID del autor: https://orcid.org/0009-0008-9679-5624
