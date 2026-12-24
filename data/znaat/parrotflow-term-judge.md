# znaat/parrotflow-term-judge

## Resumen
parrotflow-term-judge es un adaptador LoRA publicado por znaat para ParrotFlow, una aplicación local de dictado para macOS. Resuelve una tarea binaria muy concreta: decidir si una palabra mal transcrita en un dictado debe sustituirse por un término del listado propio del usuario. El modelo base es la conversión a 4 bits en MLX de Qwen3-1.7B-Base, por lo que el adaptador hereda la arquitectura densa (transformer decoder-only) de 1.700 millones de parámetros activos y contexto de 32.768 tokens del modelo original.

La relevancia actual es de nicho pero clara: permite que una aplicación de dictado en local corrija errores de reconocimiento de voz sin enviar datos a la nube, puntuando la probabilidad de "sí" frente a "no" a partir de un prompt con el término, su definición y la frase con la posición a evaluar. Es un modelo de tarea, no de uso conversacional general, y su despliegue está limitado a MLX en Apple Silicon con la revisión exacta del base indicada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B-Base); adaptador LoRA de rango 8 sobre las ultimas 16 capas |
| Parametros totales | 1.700 millones (modelo base); tamano del adaptador no disponible, repositorio de 0,1 GB |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen3-1.7B-Base; no reespecificada en la model card) |
| Tipos de cuantizacion | 4 bits (MLX); el adaptador solo funciona con la conversion de 4 bits indicada |
| Idiomas soportados | Ingles y frances (aproximadamente 23 % de las filas de entrenamiento en frances) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (model.safetensors); el adaptador LoRA no se especifica |

## Arquitectura y entrenamiento
El adaptador se aplica sobre `bluevisor/Qwen3-1.7B-Base-4bit-mlx` (revisión `d12621072e81eb70d6ba1f01583141785c74fa6a`, sha256 `3b29904336e6b2fdfb80af60541e23a14b3e729de80df0ca178f661a9d0f448d`), convertido con `mlx_lm convert -q --q-bits 4`. El LoRA tiene rango 8, escala 20, se aplica a las 16 últimas capas y se entrena con tasa de aprendizaje 1,4e-4, batch de 4 con 4 pasos de acumulación, semilla 2 y 3 épocas completas.

El conjunto de entrenamiento tiene 10.322 filas y 953 de validación, con un 23 % en francés. De las filas de entrenamiento, 8.001 son textos inventados por modelos de lenguaje y 2.321 son pasajes cortos de subtítulos públicos del conjunto YouTube-Commons de PleIAs (licencia CC BY 4.0). La mayoría de las filas se entrenan contra la puntuación media de cuatro adaptadores anteriores del proyecto, con pérdida sobre la puntuación en bruto; 406 filas inventadas que abren frase con una palabra común tienen objetivo fijo de sí o no. No se usó dictado real de usuarios. La decisión del modelo se obtiene comparando P(" yes") frente a P(" no") en la última posición para un prompt con una línea `Term:` por candidato, definición opcional tras ` — ` y la frase con la posición entre corchetes.

## Capacidades
- Clasificación binaria de sustituciones de términos en transcripciones de dictado, con puntuación continua derivada de P(" yes") frente a P(" no").
- Evaluación de candidatos múltiples por frase: una línea `Term:` por término con definición opcional.
- Funcionamiento con términos y definiciones aportados en tiempo de inferencia; el adaptador aprendió la habilidad con nombres inventados y nombres públicos de productos.
- Soporte de ingleś y francés en la tarea de juicio de términos.
- Compatibilidad con revisiones anteriores del adaptador: `36b95c4ada566556cd1a39e16be285c5eba30a80` (prompt v2) y `ef04c0379b37db81d883dcfc7ad3b744fe64b907` (prompt v1 con lista `Terms:`, sin corchetes).
- No dispone de capacidades de generación conversacional, tool calling, agentes, visión ni audio.

## Casos de uso
- Corrección de dictado personalizado en macOS: el modelo puntúa si una palabra mal transcrita (por ejemplo "sod") debe convertirse en un término del usuario ("Zod") usando la probabilidad de "sí" frente a "no"; encaja porque ParrotFlow es una app local y el adaptador está pensado para ejecutarse en MLX sin salir del equipo.
- Diccionarios técnicos de desarrolladores: el usuario define jerga (librerías, siglas, nombres de servicios) y el modelo decide sustituciones en frases técnicas con definiciones breves por término, funcionando enteramente en Apple Silicon.
- Aplicaciones de productividad y toma de notas: transcripción de reuniones con nombres de personas, proyectos o herramientas propios, donde la puntuación permite fijar un umbral de confianza para autocorregir sin intervención del usuario.
- Gestión de candidatos múltiples por frase: el formato admite varias líneas `Term:` y el modelo puntúa cada posición entre corchetes, útil cuando una transcripción contiene varios errores sospechosos en la misma oración.
- Evaluación de calidad de ASR: integrando este juicio en un pipeline de evaluación, se puede medir cuántos errores de reconocimiento corresponden a términos del dominio del usuario y calibrar umbrales por idioma (inglés y francés).
- Despliegue offline y con privacidad estricta: dictado en entornos sin red (sanidad, legal, trabajo de campo) donde los términos del usuario no pueden salir del dispositivo y el adaptador de 4 bits caben en un equipo de escritorio.
- Investigación sobre adaptación de señales emisoras: el proyecto entrena contra la puntuación media de cuatro adaptadores anteriores, lo que lo hace interesante como caso de estudio de consolidación de capacidades mediante LoRA de bajo rango.

## Benchmarks y rendimiento
Calidad de ranking (AUC) en subtítulos públicos no vistos con términos no usados en entrenamiento. El autor advierte que rondas anteriores del proyecto ya mirarons estas filas, por lo que los números deben leerse como comparación y no como prueba ciega.

| Conjunto | Revision anterior | Esta revision |
|---|---|---|
| Ingles, 274 filas | 0,919 | 0,971 |
| Frances, 204 filas | 0,855 | 0,969 |

Debilidad conocida reportada por el autor: el modelo puede responder afirmativamente a una palabra común que abre frase, como "What" por "UAT"; ParrotFlow tiene una regla separada para ese caso.

## Requisitos de hardware
- VRAM estimada: el base de 1,7B en 4 bits ocupa del orden de 1 GB de pesos; el adaptador añade una fracción mínima (repositorio de 0,1 GB). Con activaciones y caché KV, la inferencia cabe fácilmente en 2-4 GB de memoria unificada.
- GPU recomendadas: orientado a Apple Silicon (MLX); no hay conversión a CUDA ni GGUF publicada. En un Mac con chip M1 o superior y 8 GB de memoria unificada es operativo.
- Cabe en GPU de consumidor: el equivalente en CUDA requeriría reconvertir el base a GGUF o AWQ y verificar la compatibilidad del adaptador; no está soportado según la model card.
- Opciones de despliegue: mlx-lm (0.32.2) y mlx (0.32.4) según la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información publicada.

## Comparativa con modelos similares
No hay en la información disponible benchmarks de modelos comparables en la tarea de selección de términos por LoRA sobre Qwen3-1.7B. La comparación más cercana es con el propio base y con las revisiones previas del adaptador.

| Modelo | Parametros | Contexto | AUC EN / FR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parrotflow-term-judge (esta revision) | 1,7B + LoRA rango 8 | 32.768 (heredado) | 0,971 / 0,969 | Apache 2.0 | Hugging Face |
| Revision anterior del adaptador | 1,7B + LoRA | 32.768 (heredado) | 0,919 / 0,855 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-Base (base, sin adaptador) | 1,7B | 32.768 | No disponible para esta tarea | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Sesgo de datos: el entrenamiento usa textos inventados por modelos y subtítulos públicos de YouTube-Commons; no se usó dictado real de usuarios, por lo que la distribución real de errores de ASR puede diferir.
- Riesgo de falso positivo en palabras comunes al inicio de frase (ejemplo "What" por "UAT"); el autor recomienda aplicar una regla aparte.
- Falso amigo de "doble procesamiento": el adaptador solo funciona con la revisión exacta del base 4-bit en MLX indicada por el autor; cualquier otra cuantización, versión o convertidor no está validado.
- Cobertura de idiomas limitada a inglés (77 %) y francés (23 %); no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Licencia Apache 2.0, con la obligación de atribución de los pasajes de YouTube-Commons bajo CC BY 4.0 que forman parte del conjunto de entrenamiento.
- No es un modelo generativo: no se debe usar para responder preguntas ni redactar texto; solo produce puntuaciones binarias sobre el formato de prompt específico.
- La evaluación no es ciega: rondas anteriores del proyecto habían revisado las filas de evaluación, por lo que los AUC pueden estar optimistas frente a un test independiente.
- El modelo no ha sido probado en pipelines de producción ajenos al autor y su descarga y difusión son nulas en el momento de la consulta.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/znaat/parrotflow-term-judge
- Repositorio del proyecto ParrotFlow: https://github.com/znat/parrotflow
- Modelo base: https://huggingface.co/bluevisor/Qwen3-1.7B-Base-4bit-mlx
- Qwen3-1.7B-Base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Conjunto de datos YouTube-Commons: https://huggingface.co/datasets/PleIAs/YouTube-Commons
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
