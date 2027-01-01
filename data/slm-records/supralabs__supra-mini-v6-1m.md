# SLM-Records/SupraLabs__Supra-Mini-v6-1M

## Resumen

Supra Mini v6 1M es un modelo de generación de texto de escala extremadamente reducida (1.410.688 parámetros) desarrollado por SupraLabs (publicado en el Hub bajo la cuenta SLM-Records). Se trata de la sexta iteración de la serie Supra Mini y emplea una arquitectura tipo Llama con un tokenizador BPE propio de vocabulario reducido (4096 tokens). Su ventana de contexto máxima es de 1024 tokens.

El modelo está pensado como experimento de investigación educativa y como banco de pruebas para despliegue o ajuste fino en entornos edge y CPU, no como asistente de propósito general. Con un tamaño de 1,4 millones de parámetros, sus capacidades lingüísticas son muy limitadas: el propio autor advierte de que no razona, no mantiene conversación coherente y no programa.

Su relevancia actual es metodológica: demuestra el ciclo completo de entrenamiento (tokenizador BPE personalizado, entrenamiento en una única RTX 5060 Ti de 16 GB durante unas 3 horas para una época) y publica métricas de referencia honestas con `lm_eval`, lo que lo convierte en un caso útil para estudiar escalado, sobreajuste y evaluación en modelos minúsculos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 1.410.688 (aproximadamente 1M) |
| Parametros activos | no disponible (no es MoE; el autor indica arquitectura Llama densa) |
| Longitud de contexto | 1024 tokens (max_position_embeddings) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, precisión no especificada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Otros hiperparámetros publicados por el autor: hidden size 128, intermediate size 256, 6 capas ocultas, 4 cabezas de atención, 2 cabezas key-value (GQA), vocabulario 4096 con tokenizador BPE propio, learning rate 6e-4, weight decay 0.1, entrenado en bfloat16.

## Arquitectura y entrenamiento

El modelo sigue el diseño Llama con atención agrupada (GQA, 4 cabezas de consulta y 2 de clave-valor), 6 capas y dimensión oculta 128. No incorpora innovaciones como decodificación especulativa, atención lineal ni capas state-space; es un transformer estándar de tamaño mínimo. El tokenizador BPE personalizado tiene un vocabulario de 4096 tokens (el script de entrenamiento del tokenizador, `train_tokenizer.py`, indica vocabulario de 16384, lo que supone una discrepancia entre la configuración descrita en la model card y el script publicado).

El entrenamiento se realizó durante una época sobre los primeros 5000 millones de tokens de una mezcla compuesta por un 70 % de Sample-10BT de FineWeb-Edu y un 30 % de Cosmopedia-v2. El autor no menciona fases de RLHF, DPO ni ajuste por instrucciones. La pérdida final de entropía cruzada en el conjunto de entrenamiento fue de 3,79, lo que sugiere un ajuste todavía pobre incluso en datos de entrenamiento.

## Capacidades

- Generación de texto libre en inglés a partir de un prefijo.
- Continuación de secuencias cortas dentro de una ventana de 1024 tokens.
- Modelo base sin instrucciones: no está ajustado para seguir instrucciones.
- Capacidad de razonamiento: nula según el propio autor ("Cannot reason").
- Capacidad de código: nula según el propio autor ("cannot code").
- Capacidad de conversación multi-turno: nula según el propio autor ("cannot chat").
- Tool calling / function calling: no soportado.
- Uso como agente o razonamiento multi-paso: no soportado.
- Multilingüismo: solo inglés; no hay evaluación ni datos de entrenamiento en otros idiomas.
- Vision, audio ni modalidades adicionales: no disponibles.

## Casos de uso

- Investigación educativa sobre escalado: permite reproducir el ciclo completo de entrenamiento (tokenizador BPE propio, 1 época, 5000 millones de tokens) en una sola GPU de consumo y comparar métricas con modelos de tamaño similar.
- Banco de pruebas de pipelines de inferencia: sirve para validar integraciones con transformers, text-generation-inference y endpoints compatibles sin incurrir en costes de GPU, comprobando el funcionamiento de `device_map="auto"` y las opciones de muestreo.
- Pruebas de cuantización y perplejidad en entornos CPU: al tener 1,4 millones de parámetros, permite medir con rapidez el impacto de distintas precisiones sobre una tarea de generación simple.
- Evaluación de metodologías de benchmark: el repositorio incluye un archivo `benchmarks.md` con resultados ejecutados con `lm_eval` (Arc_Easy, WikiText, BLiMP), útil como plantilla para comparar evaluaciones entre iteraciones de la serie.
- Desarrollo de un tokenizador BPE mínimo: el script `train_tokenizer.py` sirve como referencia para quienes quieren entrenar tokenizadores de vocabulario reducido y ajustar el modelo resultante.
- Educación y divulgación: con un prompt fijo como "The importance of education is", se puede ilustrar de forma práctica cómo se comporta un modelo base diminuto y por qué fracasa en coherencia y factualidad.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados con `lm_eval`:

| Tarea | Valor | Nivel aleatorio |
|---|---|---|
| Arc_Easy (↑) | 0.3026 | 0.25 (25 %) |
| WikiText (byte PPL, ↓) | 3.0043 | no disponible |
| BLiMP (↑) | 0.6186 | 0.50 (50 %) |

El autor remite a `benchmarks.md` en la lista de archivos del repositorio para más resultados. No se han publicado comparaciones con modelos de la misma categoría en la información disponible. Los valores de Arc_Easy y BLiMP están apenas por encima del azar, lo que es coherente con el tamaño del modelo y con la pérdida de entrenamiento reportada (3,79).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en float32 (1,4 M parámetros × 4 bytes ≈ 5,6 MB de pesos), más el overhead del runtime de PyTorch y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se requiere acelerador dedicado. El propio autor entrenó en una NVIDIA RTX 5060 Ti de 16 GB, pero la inferencia puede ejecutarse en GPUs de gama muy baja o integradas.
- Cabe en GPU de consumo: sí, en cualquier GPU, incluidas las integradas y modelos antiguos; también funciona en CPU en float32, como indica el código de ejemplo (`torch.float16` si hay CUDA, `torch.float32` en caso contrario).
- Opciones de despliegue: `transformers` (pipeline `text-generation`), servidores compatibles con text-generation-inference y endpoints Hugging Face; no se documenta conversión a GGUF ni soporte explícito de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; para un modelo de este tamaño la latencia estará dominada por el overhead del framework más que por el cómputo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La tabla siguiente recoge únicamente los datos del propio modelo, sin valores inventados para alternativas:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Supra Mini v6 1M | 1.410.688 | 1024 tokens | Apache 2.0 | Hugging Face (SLM-Records/SupraLabs__Supra-Mini-v6-1M) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no puede razonar, chatear ni programar.
- Genera texto incoherente con frecuencia ("Incoherent more often than not") y contiene mayoritariamente información no factual.
- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones ni mantiene el formato de prompt.
- Solo soporta inglés; no hay datos de entrenamiento ni evaluación en castellano u otros idiomas.
- Ventana de contexto muy corta (1024 tokens) y vocabulario de 4096 tokens, lo que penaliza la cobertura léxica.
- Riesgo elevado de alucinación y de repeticiones degenerativas; conviene usar, como sugiere el autor, temperatura 0,5, top_k 25, top_p 0,9 y repetition_penalty 1,2.
- Licencia Apache 2.0: permite uso comercial, pero dadas las limitaciones de calidad no es apto para producción en tareas de usuario final.
- Discrepancia documentada: la model card indica vocabulario de 4096, mientras que la guía de entrenamiento menciona un vocabulario de 16384 en `train_tokenizer.py`; conviene verificar la configuración real antes de reutilizar los scripts.
- El código de ejemplo hace referencia a `SupraLabs/Supra-Mini-v6-1M`, mientras que el ID del Hub es `SLM-Records/SupraLabs__Supra-Mini-v6-1M`; habrá que ajustar el identificador en la práctica.
- Repositorio sin descargas ni likes en el momento de la consulta y con tamaño de repo reportado de 0,0 GB, lo que sugiere una publicación muy reciente o incompleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/SupraLabs__Supra-Mini-v6-1M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código o demostraciones.
