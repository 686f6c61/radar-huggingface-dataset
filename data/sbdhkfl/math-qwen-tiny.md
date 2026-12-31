# sbdhkfl/math-qwen-tiny

## Resumen

math-qwen-tiny es un adaptador LoRA publicado por el usuario sbdhkfl sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, orientado a razonamiento matemático paso a paso en un formato de conversación. Forma parte del proyecto Laptop AI Suite, una colección de diez modelos diminutos entrenados en un ultraportátil con Intel i7-1260P, 16 GB de RAM y sin GPU CUDA.

El modelo resuelve el problema de disponer de un razonador matemático ejecutable en CPU y con muy pocos recursos, aunque su alcance es de demostración: se ha ajustado con 32 pasos de entrenamiento LoRA (rango 16) sobre únicamente 64 soluciones de GSM8K, con una pérdida final de 0,08859 y una pérdida media de los últimos 8 pasos de 0,3996. El entrenamiento completo requirió 556,5 segundos en CPU.

Es relevante ahora como ejemplo reproducible de fine-tuning mínimo con PEFT y como caso de estudio de los límites prácticos del ajuste con pocos datos: el repositorio está vacío (0,0 GB), tiene 0 descargas y 0 likes, y el propio autor advierte que es de escala demostración y que debe verificarse la aritmética en cualquier uso importante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA (PEFT); rango LoRA 16 |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-0.5B-Instruct tiene aproximadamente 0,5 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base; no se especifica) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen2.5-0.5B-Instruct |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 montado sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de aproximadamente 0,5 mil millones de parámetros. El adaptador añade 8.798.208 parámetros entrenables. La librería declarada es peft y el pipeline es text-generation, con plantilla de chat del modelo base (apply_chat_template).

El entrenamiento se realizó en CPU con 32 pasos, tasa de aprendizaje 0,0003 y 64 filas de entrenamiento (soluciones de GSM8K), en 556,5 segundos. La pérdida final fue 0,08859, mientras que la media de las últimas 8 pérdidas fue 0,3996, lo que indica sobreajuste a un conjunto de datos muy reducido. No se documenta uso de RLHF, DPO ni decodificación especulativa. El código de entrenamiento, los generadores de datos, las métricas y las muestras de evaluación están en el repositorio de GitHub del autor.

## Capacidades

- Generación de texto conversacional con plantilla de chat del modelo base.
- Resolución de problemas matemáticos de primaria y álgebra lineal sencilla con razonamiento paso a paso (por ejemplo, ecuaciones de primer grado y problemas de varias operaciones).
- Estilo de respuesta con anotaciones intermedias tipo `<<4*6=24>>`, propio de los datos GSM8K empleados.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible más allá de la cadena de pasos aritméticos aprendida.
- Capacidades multilingües: no disponibles (idiomas no especificados; el modelo base es multilingüe, pero el adaptador solo se ha ajustado con datos en inglés).
- Capacidades especiales: ninguna documentada; etiquetas think no mencionadas en la model card.
- Ejecución en CPU sin GPU CUDA, según el proyecto Laptop AI Suite.

## Casos de uso

- Prototipado educativo de razonamiento matemático: sirve para mostrar cadenas de pasos en problemas aritméticos sencillos y comparar el efecto de un ajuste LoRA mínimo sobre un modelo de 0,5B, ejecutándose en un portátil sin GPU.
- Validación de pipelines de fine-tuning con PEFT: el repositorio y el script de entrenamiento permiten reproducir un ciclo completo (carga del modelo base, adaptador LoRA, evaluación con muestras) en menos de diez minutos de CPU.
- Asistente de refuerzo escolar en modo demostración: con la plantilla de chat del modelo base puede responder a problemas de una o dos operaciones, siempre con verificación humana de la aritmética.
- Generación de datos sintéticos de estilo GSM8K: las respuestas con anotaciones intermedias pueden usarse como semillas para construir conjuntos de entrenamiento en tareas de razonamiento matemático.
- Pruebas de despliegue en entornos sin GPU: al ser un adaptador de 8,8 millones de parámetros sobre un modelo de 0,5B, es viable en contenedores con CPU y memoria limitada para pruebas de integración.
- Investigación sobre sobreajuste con datos escasos: la divergencia entre la pérdida final (0,08859) y la media de las últimas 8 pérdidas (0,3996) lo convierte en un caso práctico para estudiar el efecto de 64 ejemplos y 32 pasos en un adaptador LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo base (aproximadamente 0,5B parámetros) y el adaptador (8,8 millones de parámetros entrenables), la inferencia en precisión de 16 bits se sitúa en torno a 1 GB de memoria, y menos con cuantización, aunque el autor no publica cifras.
- GPU recomendadas: no se especifican; el proyecto se ha entrenado y probado en CPU (Intel i7-1260P, 16 GB de RAM) sin GPU CUDA.
- Cabe en GPU de consumo: sí, por tamaño, aunque no hay datos publicados de ejecución en tarjetas concretas.
- Opciones de despliegue: carga mediante PEFT (`AutoPeftModelForCausalLM`) y transformers; no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el único dato temporal es el entrenamiento (556,5 segundos para 32 pasos en CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| math-qwen-tiny (sbdhkfl) | Adaptador LoRA de 8,8 M sobre base de 0,5B | No disponible | Ajuste matemático de demostración con 64 ejemplos | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-0.5B-Instruct | Aproximadamente 0,5B | No disponible en la informacion proporcionada | Modelo base instruido generalista | apache-2.0 | Hugging Face, ampliamente utilizado |
| Alternativas de razonamiento matemático de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado con solo 64 soluciones de GSM8K y 32 pasos de CPU: el propio autor lo califica de escala demostración y recomienda verificar la aritmética en cualquier uso importante.
- Sobreajuste probable: la pérdida final (0,08859) es muy inferior a la media de las últimas 8 pérdidas (0,3996).
- Riesgo alto de alucinación aritmética y de generalización pobre fuera de los patrones de GSM8K.
- Idiomas no especificados; los datos de ajuste están en inglés, por lo que el rendimiento en castellano no está garantizado.
- Longitud de contexto y tipos de cuantización no documentados.
- Repositorio de 0,0 GB: los pesos del adaptador pueden no estar disponibles o estar incompletos; es necesario comprobar la descarga antes de usarlo.
- Sin datos de benchmarks, latencia ni throughput publicados; no hay evidencia de calidad medible.
- Licencia apache-2.0 en el adaptador; el uso comercial queda sujeto también a la licencia del modelo base Qwen2.5-0.5B-Instruct.
- Sin soporte documentado de tool calling, agentes ni modos de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbdhkfl/math-qwen-tiny
- Repositorio del proyecto Laptop AI Suite: https://github.com/sbdhkfl/laptop-ai-suite
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
