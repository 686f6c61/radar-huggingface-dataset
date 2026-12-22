# rusting-studio/Kaze-T1-10M-A7M

## Resumen

Kaze-T1-10M-A7M es un modelo de lenguaje compacto desarrollado por rusting-studio, orientado a conversaciones cortas e instrucciones en inglés. Su propuesta técnica combina dos bloques transformer compartidos que pueden ejecutarse hasta tres veces (mixture-of-recursions), capas de mezcla de expertos con un experto compartido y dos de ocho enrutados, y tablas de memoria de n-gramas con hash a dos profundidades. El modelo se entrenó desde cero con 2.280 millones de posiciones de token en secuencias de 512 tokens, partiendo de código Rust y texto inglés de FineWeb-Edu.

La relevancia de Kaze-T1 reside en su eficiencia extrema: 9,21 millones de parámetros transformer (6,84 millones activos por token) más 16,79 millones de valores de n-gramas, para un total de 25,99 millones de parámetros. Los ficheros GGUF van desde 16,9 MB en Q4_K hasta 104,5 MB en F32, lo que permite ejecutarlo en dispositivos con recursos muy limitados. El modelo se distribuye bajo licencia Apache 2.0 y requiere el runtime RustingStrata, en desarrollo, con soporte para la arquitectura personalizada `kazet`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con recursión compartida (mixture-of-recursions), mixture-of-experts y memoria de n-gramas con hash |
| Parametros totales | 25.991.608 (9,21M transformer + 16,79M valores de n-gramas) |
| Parametros activos | 6,84M por token (transformer) |
| Longitud de contexto | Hasta 32.768 tokens (experimental; entrenamiento con presupuesto creciente de 512 a 32.768) |
| Tipos de cuantizacion | F32, F8 (FP8 escalado E4M3FN en almacenamiento I8), Q6_K, Q4_K |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (arquitectura personalizada `kazet`) |

## Arquitectura y entrenamiento

Kaze-T1 Chat consta de seis bloques que combinan atención local, estado recurrente y atención latente. Dos bloques compartidos pueden ejecutarse hasta tres veces, lo que da lugar a la denominación mixture-of-recursions. Cada capa de mixture-of-experts utiliza un experto compartido y dos de ocho expertos enrutados. El modelo consulta ocho tablas de n-gramas con hash a dos profundidades, y el tokenizador tiene 8.192 entradas. Los parámetros transformer son 9,21M, de los cuales 6,84M están activos por token; las tablas de n-gramas aportan 16,79M valores adicionales que ocupan memoria aunque cada token solo consulte 128 de ellos.

El preentrenamiento se extendió durante 556.201 actualizaciones, procesando 2.280 millones de posiciones de token en secuencias de 512 tokens. La primera fase usó 250 millones de tokens de código Rust y 250 millones de tokens de inglés de FineWeb-Edu. La siguiente fase de 1.778.196.480 posiciones mezcló FineWeb-Edu, Cosmopedia v2 y código Rust muestreado de nuevo para mantener habilidades de completado de código. El entrenamiento de chat combinó diálogo cotidiano, seguimiento de instrucciones, aritmética y preguntas breves de ciencia, con comparación entre respuestas correctas y alternativas plausibles, y conversaciones sintéticas para practicar correcciones y cambios de tema. Las tablas de n-gramas permanecieron congeladas durante el entrenamiento de chat. Para el contexto largo se incrementó gradualmente el presupuesto de secuencia de 512 a 32.768 tokens, con una etapa final que incluyó 20 ejemplos entre 29.107 y 32.654 tokens, y se cerró con 20.567 conversaciones, 6.734 preguntas de ciencia y 14.165 comparaciones de respuestas.

## Capacidades

- Generación de texto en inglés para conversaciones cortas e instrucciones.
- Razonamiento básico y respuesta a preguntas de opción múltiple (evaluado en tareas de sentido común y conocimiento).
- Aritmética elemental y preguntas breves de ciencia.
- Completado de código en Rust, gracias al entrenamiento con 250 millones de tokens de código y muestreo posterior.
- Memoria de patrones de tokens mediante tablas de n-gramas con hash a dos profundidades.
- Capacidad de manejar contexto largo de forma experimental (hasta 32K tokens).
- Plantilla de conversación incluida en los ficheros GGUF.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional embebido en dispositivos con recursos mínimos: con ficheros Q4_K de 16,9 MB, el modelo puede gestionar diálogos cortos en inglés en microcontroladores, navegadores o entornos sin GPU, donde otros modelos no caben.
- Autocompletado de código Rust en editores ligeros: el entrenamiento específico en Rust permite ofrecer sugerencias de completado en entornos de desarrollo con restricciones de memoria, integrándolo mediante el runtime RustingStrata.
- Clasificación y respuesta a preguntas de opción múltiple en pipelines educativos: el modelo selecciona respuestas por suma de log-probabilidades, lo que facilita su uso en sistemas de evaluación automática de preguntas de ciencia o sentido común.
- Prototipado rápido de chatbots en inglés: la plantilla de conversación incluida y los ficheros GGUF de distintos tamaños permiten desplegar un asistente básico con muy poca infraestructura.
- Filtrado y enrutamiento de consultas cortas: su bajo coste de inferencia lo hace adecuado para tareas de clasificación de intención o detección de temas en flujos de atención al cliente.
- Experimentación en investigación sobre arquitecturas eficientes: la combinación de recursión compartida, MoE y memoria de n-gramas sirve como banco de pruebas para estudiar el equilibrio entre parámetros activos y rendimiento.
- Generación de texto en entornos de privacidad estricta: al ejecutarse localmente con 16,9 MB en Q4_K, puede desplegarse en dispositivos aislados sin conexión.

## Benchmarks y rendimiento

Evaluación con los pesos F32, runner personalizado, prompts planos para todos los modelos, selección por suma de log-probabilidad, 3.000 preguntas de opción múltiple (500 por tarea):

| Modelo | Parámetros transformer | Precisión media |
|---|---|---|
| Kaze-T1 Chat | 9,21M | 40,3% |
| Pythia 14M | 14,07M | 36,4% |
| Pythia 31M | 30,49M | 38,1% |
| Pythia 70M | 70,43M | 40,1% |
| GPT-2 | 124,44M | 42,3% |
| SmolLM2 135M | 134,52M | 49,3% |
| SmolLM2 135M Instruct | 134,52M | 44,0% |
| Qwen2.5 0.5B Instruct | 494,03M | 52,4% |

Desglose por tarea de Kaze-T1 Chat: ARC-Easy 34,2%, OpenBookQA 18,4%, PIQA 55,2%, HellaSwag 24,8%, WinoGrande 50,8%, BoolQ 58,4%. La adivinación aleatoria uniforme promedia 37,5% en estas tareas. El autor advierte de posible exposición previa a ejemplos de las mismas familias de benchmark y de que solo OpenBookQA cubre su split completo de evaluación. Los ficheros más pequeños solo han pasado comprobaciones de conversión y generación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; el fichero Q4_K ocupa 16,9 MB en disco y el F32 104,5 MB, por lo que la memoria necesaria es mínima.
- GPU recomendadas: no se requieren GPU; el modelo está pensado para ejecutarse en CPU. Cualquier GPU consumer (RTX 4090, RTX 3060, etc.) es sobrada, aunque no se documentan requisitos específicos.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU, dado su tamaño.
- Opciones de despliegue: RustingStrata es el único runtime previsto y está en desarrollo; los ficheros GGUF requieren soporte para la arquitectura personalizada `kazet`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media (3.000 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kaze-T1-10M-A7M | 9,21M transformer (6,84M activos) + 16,79M n-gramas | 32K experimental | 40,3% | Apache 2.0 | GGUF; runtime RustingStrata en desarrollo |
| Pythia 14M | 14,07M | 2K | 36,4% | Apache 2.0 | Ampliamente disponible |
| GPT-2 | 124,44M | 1K | 42,3% | MIT | Ampliamente disponible |
| SmolLM2 135M | 134,52M | 8K | 49,3% | Apache 2.0 | Ampliamente disponible |

Kaze-T1 supera a Pythia 14M con menos parámetros transformer activos y se acerca a GPT-2 y Pythia 70M, aunque queda por detrás de SmolLM2 135M. Su ventaja principal es el tamaño en disco (16,9 MB en Q4_K) y el contexto experimental de 32K, frente a los 1K-8K de los comparables.

## Limitaciones y advertencias

- Funciona mejor con entradas cortas; el contexto de 32K es experimental. En una prueba con los mismos hechos movidos entre inicio, medio y final de un documento, el modelo dio 5 de 12 respuestas exactas a 8K y 0 de 6 a 32K sin búsqueda.
- Puede pasar por alto correcciones, escribir mal nombres, repetir hechos y cometer errores aritméticos básicos.
- Riesgo de alucinación inherente a un modelo de 9,21M de parámetros transformer; los resultados de benchmark no dicen mucho sobre la calidad de conversación.
- Solo soporta inglés.
- Posible exposición previa a ejemplos de las familias de benchmark evaluadas, según advierte el propio autor.
- Los ficheros cuantizados más pequeños solo han pasado comprobaciones de conversión y generación, no evaluaciones de calidad.
- El único runtime previsto, RustingStrata, está en desarrollo; los GGUF requieren soporte para la arquitectura personalizada `kazet`, lo que limita su despliegue inmediato en herramientas estándar.
- Las tablas de n-gramas ocupan memoria aunque cada token solo consulte 128 valores.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y créditos (RustingBrain de Vasyl Trefilov; avisos de datasets en NOTICE.md).

## Enlaces

- Hugging Face: https://huggingface.co/rusting-studio/Kaze-T1-10M-A7M
- Fichero chat F32: https://huggingface.co/rusting-studio/Kaze-T1-10M-A7M/resolve/main/Kaze-T1-10M-A7M-chat-F32.gguf?download=true
- Fichero chat F8: https://huggingface.co/rusting-studio/Kaze-T1-10M-A7M/resolve/main/Kaze-T1-10M-A7M-chat-F8.gguf?download=true
- Fichero chat Q6_K: https://huggingface.co/rusting-studio/Kaze-T1-10M-A7M/resolve/main/Kaze-T1-10M-A7M-chat-Q6_K.gguf?download=true
- Fichero chat Q4_K: https://huggingface.co/rusting-studio/Kaze-T1-10M-A7M/resolve/main/Kaze-T1-10M-A7M-chat-Q4_K.gguf?download=true
- Licencia: https://huggingface.co/rusting-studio/Kaze-T1-10M-A7M/blob/main/LICENSE
- Avisos de datasets y créditos: https://huggingface.co/rusting-studio/Kaze-T1-10M-A7M/blob/main/NOTICE.md
