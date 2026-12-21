# PlushCrew/Mochi-Nano-1.0

## Resumen

Mochi Nano 1.0 es un modelo de lenguaje experimental de tipo decoder-only entrenado desde cero por PlushCrew, orientado exclusivamente al inglés. El snapshot publica una base congelada de 513.864.960 parámetros junto con cinco adaptadores LoRA independientes de rango 16 (5.406.720 parámetros cada uno), el tokenizador original y un runtime de referencia en PyTorch puro. No se integra con `AutoModel` de Transformers: requiere cargar el código propio incluido en el repositorio.

La arquitectura es un transformer pre-normalizado de 24 bloques, 20 cabezas de atención, dimensión oculta de 1.280 y capas feed-forward GELU de 5.120, con normalización RMS, posiciones rotatorias intercaladas y embeddings atados. El contexto de entrenamiento es de 2.048 tokens y todos los tensores se distribuyen en FP32 safetensors (repositorio de 2,2 GB).

Su relevancia es acotada pero clara: es un caso de estudio reproducible de entrenamiento desde cero con adaptadores especializados (conversación, aritmética, finalización de funciones Python e instrucciones cortas), con resultados de evaluación modestos y explícitamente declarados por el autor. No está pensado para producción en aplicaciones de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only pre-normalizado, 24 bloques, 20 cabezas de atención, hidden 1.280, FFN GELU 5.120, RMSNorm, RoPE intercalado, embeddings atados |
| Parametros totales | 513.864.960 (base congelada) + 5 adaptadores LoRA de rango 16 con 5.406.720 parámetros cada uno |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible; los pesos se publican en FP32 safetensors |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32), seis ficheros en total; runtime PyTorch propio (`mochi.py`, `core.py`) |

## Arquitectura y entrenamiento

El modelo sigue un diseño transformer estándar de tipo decoder con pre-normalización: 24 bloques, 20 cabezas de atención, estado oculto de 1.280 dimensiones y capas feed-forward de 5.120 con activación GELU. Emplea normalización RMS, posiciones rotatorias intercaladas y embeddings atados entre entrada y salida. La base está congelada y las capacidades específicas se añaden mediante cinco adaptadores LoRA de rango 16, cada uno con 5.406.720 parámetros. La implementación es un módulo PyTorch propio (`NanoTransformer` en `core.py`) que no se registra en `AutoModel` de Transformers.

El entrenamiento original combinó texto web, texto educativo, código Python, datos de instrucciones y libros. Fases posteriores incorporaron aritmética sintética, diálogo sintético, Smol-SmolTalk, ejemplos de entrenamiento de MBPP, material de entrenamiento de GSM8K y código derivado de NVIDIA OpenCodeInstruct (CC BY 4.0). La actualización del adaptador conversacional se realizó durante tres épocas sobre 16.374 ejemplos, seleccionando el paso 1.098 mediante pérdida sobre un conjunto de validación. El contenido factual incluye además notas de estudio escritas manualmente. No se documenta RLHF ni DPO. El paquete es solo de pesos: no incluye estado de optimizador ni permite reanudar el entrenamiento tal cual.

## Capacidades

- Generación de texto en inglés con un runtime de referencia en PyTorch.
- Conversación multi-turno mediante el adaptador de conversación, con hasta 12 intercambios recientes sujetos al límite de tokens.
- Memoria de sesión en RAM que retiene datos personales declarados explícitamente hasta que se reinicia o se cierra la sesión; comandos `/memory`, `/reset` y `/quit`.
- Instrucciones de texto cortas basadas en caracteres mediante un adaptador dedicado.
- Aritmética de suma de dos dígitos y aritmética de una columna mediante adaptadores específicos; para enteros mayores se combinan columnas predichas por el modelo con un algoritmo en Python.
- Finalización de funciones Python mediante el adaptador de código local.
- Referencia educativa offline pequeña, reglas de incertidumbre y comprobación de tono integradas en el runtime.
- No se documenta soporte de tool calling, function calling nativo, agentes ni razonamiento multi-paso general.
- No hay capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio de entrenamiento desde cero: el repositorio permite inspeccionar una base de ~514 M de parámetros con código PyTorch legible, útil para docencia e investigación sobre preentrenamiento y adaptadores LoRA.
- Experimentación con adaptadores especializados: los cinco LoRA separados permiten comparar el efecto de especializar un mismo backbone en conversación, aritmética o código sin modificar los pesos base.
- Evaluación de finalización de código en entornos controlados: el adaptador Python puede usarse para probar prompts de tipo HumanEval en modo greedy con BF16 y límite de 256 tokens, siempre sin ejecutar el código generado.
- Prototipado de asistentes conversacionales de bajo coste: el adaptador de diálogo con ventana de 12 intercambios y memoria de sesión en RAM sirve para demos locales de chat en inglés, asumiendo respuestas no verificadas.
- Prácticas de aritmética básica: los adaptadores de suma de dos dígitos y de una columna permiten ilustrar cómo un modelo pequeño aprende tareas acotadas, con combinación algorítmica para enteros mayores.
- Banco de pruebas de alucinación y calibración: los resultados declarados (10 de 20 hechos entrenados reformulados y 3 de 20 preguntas nuevas) lo convierten en un caso útil para medir memorización frente a generalización.
- Referencia para pipelines de descarga y verificación: el repositorio incluye `SHA256SUMS`, lo que permite practicar flujos de descarga reproducible con `huggingface_hub` y verificación de integridad en Linux.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| HumanEval (adaptador Python local) | 22 de 164 prompts superados | Una única completación greedy, BF16, límite de 256 tokens |
| Hechos entrenados reformulados | 10 de 20 con coincidencia exacta de cadena | Evaluación del modelo solo, sin sesiones ni funciones de búsqueda |
| Preguntas nuevas | 3 de 20 con coincidencia exacta de cadena | Evaluación del modelo solo |

El autor advierte de que el benchmark HumanEval se ha inspeccionado repetidamente, que se desconoce el solapamiento con el preentrenamiento original y que el resultado no se ha reproducido de forma independiente sobre esta exportación. Una coincidencia de cadena no garantiza una explicación correcta. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, la base de 513.864.960 parámetros en FP32 ocupa aproximadamente 2,1 GB de pesos, más los adaptadores LoRA (unos 21,6 MB cada uno en FP32) y el coste de activaciones para 2.048 tokens de contexto.
- GPU recomendadas: el autor indica que la configuración probada usa una GPU CUDA con soporte BF16; no especifica modelos concretos.
- Cabe en GPU de consumo: sí, por tamaño de pesos, siempre que la GPU soporte BF16; no se documenta validación en GPU concretas de consumo.
- Inferencia en CPU: soportada en el código, pero no validada en este snapshot.
- Opciones de despliegue: runtime PyTorch propio incluido en el repositorio (`mochi.py`, `core.py`) con Python 3.12 y `requirements.txt`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y el modelo no se registra en `AutoModel` de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mochi Nano 1.0 | 513.864.960 base + 5 LoRA de 5.406.720 | 2.048 tokens | 22/164 en HumanEval (adaptador Python, greedy, BF16) | Apache 2.0 | Hugging Face, runtime PyTorch propio |
| Alternativas de ~500 M parámetros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de modelos comparables en la información proporcionada, por lo que no se establece comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor declara que el modelo puede alucinar, malinterpretar sentimientos y producir respuestas repetitivas o poco útiles.
- No hay razonamiento general demostrado ni fiabilidad médica; no está ajustado en seguridad para aplicaciones de alto riesgo.
- El contexto está limitado a 2.048 tokens y el modelo solo cubre inglés.
- El adaptador de conversación retiene datos personales declarados explícitamente en memoria de sesión hasta que se reinicia o se cierra; conviene evitar datos sensibles en los prompts.
- El código generado nunca se ejecuta en el runtime; el verificador opcional basado en ejecución local queda excluido del paquete portable.
- El resultado de HumanEval corresponde a la evaluación local del adaptador Python y no se ha reproducido de forma independiente sobre esta exportación; se desconoce el solapamiento con el preentrenamiento.
- Los conjuntos de datos de entrenamiento no se incluyen y conservan sus propios términos; el código derivado de NVIDIA OpenCodeInstruct está bajo CC BY 4.0.
- Es una exportación solo de pesos: no incluye estado de optimizador y no sirve para reanudar el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para producción; el autor recomienda revisar el código Python incluido antes de ejecutarlo y verificar la descarga con `sha256sum -c SHA256SUMS` en Linux.
- Esta es la exportación original de cinco adaptadores; los experimentos posteriores multi-adaptador y Mochi Nano 1.1 son versiones separadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PlushCrew/Mochi-Nano-1.0
- Dataset citado en el entrenamiento (NVIDIA OpenCodeInstruct): https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Licencia Apache 2.0 incluida en el repositorio: https://huggingface.co/PlushCrew/Mochi-Nano-1.0/blob/main/LICENSE
- Aviso de atribución de fuentes de entrenamiento: https://huggingface.co/PlushCrew/Mochi-Nano-1.0/blob/main/NOTICE
