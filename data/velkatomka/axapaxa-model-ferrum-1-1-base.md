# velkatomka/Axapaxa.Model-Ferrum-1.1-Base

## Resumen

Axapaxa.Model-Ferrum-1.1-Base (denominado "Guru1 · Ferrum 1.1", rama `base`) es un modelo de lenguaje de tipo decoder-only Transformer desarrollado por el usuario velkatomka, orientado principalmente al checo con soporte secundario de eslovaco y polaco. Se trata de una continuación de entrenamiento (continued pretraining) del modelo Ferrum 1, no de un modelo entrenado desde cero: parte de los pesos de Ferrum 1 (5.000 pasos) y añade otros 5.000 pasos hasta alcanzar 10.000 pasos totales, lo que equivale a aproximadamente 1,31 mil millones de tokens de entrenamiento acumulados.

Con unos 107 millones de parámetros (preset `small`) y una ventana de contexto de 1.024 tokens, es un modelo de escala reducida pensado como base para experimentación y para posteriores fases de ajuste (las ramas `chat` y `math` de la familia Guru1). Su rasgo más distintivo es la integración de un códec VQ-VAE: las imágenes se codifican como tokens dentro del mismo vocabulario (32.000 tokens de texto más 8.192 códigos de imagen), lo que permite al modelo generar tanto texto como imágenes con una única arquitectura.

Es relevante ahora como ejemplo de un enfoque multimodal unificado de bajo coste y como base abierta para el checo, un idioma con relativamente pocos modelos públicos de este tipo. El autor advierte explícitamente de que se trata únicamente de un modelo de pretrain: predice el siguiente token y no comprende instrucciones ni mantiene diálogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer con RoPE, GQA, RMSNorm, SwiGLU y QK-norm |
| Parametros totales | ~107 millones (preset `small`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos en bf16; no se documentan formatos cuantizados) |
| Idiomas soportados | Checo (cs), eslovaco (sk), polaco (pl) |
| Licencia | Other (licencia personalizada; condiciones no detalladas en la información disponible) |
| Formato de pesos | PyTorch (`ferrum1.pt`, con pesos, configuración y metadatos); tokenizer SentencePiece (`tok.model`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Transformer decoder-only con atención por grupos de consultas (GQA), codificación posicional rotatoria (RoPE), normalización RMSNorm, activación SwiGLU y QK-norm. El vocabulario combina 32.000 tokens de texto con 8.192 códigos de imagen procedentes de un códec VQ-VAE, de modo que el modelo procesa y genera secuencias de texto e imagen en el mismo espacio de tokens. La precisión de los pesos es bf16.

El entrenamiento es una continuación de Ferrum 1: se partió de los pesos de la versión anterior tras 5.000 pasos y se añadieron 5.000 pasos más, con un total de 10.000 pasos y aproximadamente 1,31 mil millones de tokens vistos (unos 0,66 mil millones en Ferrum 1 y otros 0,66 mil millones adicionales en la versión 1.1). La arquitectura y el tokenizer no cambiaron entre versiones; solo se actualizaron los pesos. No se documenta en la información disponible el uso de RLHF, DPO u otras fases de alineación, ni la composición detallada del corpus de entrenamiento.

## Capacidades

- Generación de texto autoregresiva (next-token prediction) en checo, eslovaco y polaco.
- Generación de imágenes mediante tokens VQ-VAE dentro del mismo vocabulario del modelo.
- Procesamiento conjunto de texto e imagen en una única arquitectura multimodal.
- Continuación de texto a partir de un prompt; no es un modelo de instrucciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Experimentación en investigación sobre modelos multimodales unificados: el modelo permite estudiar cómo un único Transformer decoder-only con vocabulario mixto (texto + códigos VQ-VAE) aprende a generar ambas modalidades, con un coste computacional reducido (107M parámetros) y código de inferencia incluido en el repositorio.
- Base para ajuste fino (fine-tuning) en checo: al ser un modelo `base` de pretrain, es un punto de partida adecuado para entrenar clasificadores de texto, modelos de completado o ramas especializadas (como las ramas `chat` y `math` de la propia familia Guru1).
- Generación de texto libre en checo con fines de prototipado: puede usarse para completar frases o párrafos en contextos de demostración, siempre con `repetition_penalty` de 1,15 a 1,2 y revisión manual del resultado.
- Pruebas de concepto de generación de imágenes condicionada por texto: gracias a los códigos VQ-VAE integrados en el vocabulario, el modelo puede generar secuencias de tokens de imagen a partir de un prompt textual, útil para validar pipelines de decodificación VQ-VAE.
- Evaluación comparativa de checkpoints: el repositorio incluye scripts (`compare_ferrum.py`, `compare_gui.py`) para medir perplejidad y diversidad (distinct-3) sobre texto held-out, lo que permite reproducir la comparación entre Ferrum 1 y Ferrum 1.1 en un entorno propio.
- Despliegue como Inference Endpoint: el repositorio incluye `handler.py` como punto de entrada para Inference Endpoints de Hugging Face, lo que facilita servir el modelo como API de generación de texto para pruebas internas.
- Docencia y formación: por su tamaño reducido y su código de inferencia autocontenido en la carpeta `guru/`, es útil para explicar el funcionamiento interno de un Transformer decoder-only con GQA, RoPE y tokenización SentencePiece.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas internas medidas con el script `compare_ferrum.py` sobre un texto held-out en checo (`eval_cs.txt`, 40 párrafos escritos a mano), con los mismos prompts, semillas y ajustes de generación:

| Metrica | Ferrum 1 (5k pasos) | Ferrum 1.1 (10k pasos) |
|---|---|---|
| Perplejidad (held-out cs, menor es mejor) | 50,21 | 43,54 |
| Distinct-3 (mayor es mejor) | 0,997 | 0,928 |

La perplejidad de Ferrum 1.1 es un 13,3 % inferior a la de Ferrum 1, lo que indica una mejor predicción del siguiente token en texto no visto durante el entrenamiento. Sin embargo, el distinct-3 baja de 0,997 a 0,928, lo que refleja una mayor tendencia a la repetición en las continuaciones generadas. El autor recomienda usar `repetition_penalty` entre 1,15 y 1,2 y revisar manualmente las continuaciones.

El propio autor advierte de que estas métricas no son un benchmark estándar: el texto de evaluación es corto (40 párrafos), fue escrito a mano y los resultados no son comparables con los de otros modelos. La evaluación de continuaciones se realizó con una sola semilla y unos pocos prompts. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~107 millones de parámetros en bf16, el peso del modelo ocupa aproximadamente 0,21 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer actual (se estima un uso total de VRAM inferior a 1 GB incluyendo caché KV para 1.024 tokens).
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM; el autor muestra en el ejemplo de uso la carga en `"cuda"` o `"cpu"`, sin especificar modelos concretos. No se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (por ejemplo, series RTX 20/30/40 o superiores) y también en CPU.
- Opciones de despliegue: código de inferencia propio en la carpeta `guru/` (`load_model`, `generate_text`, `Tok`), `handler.py` para Inference Endpoints de Hugging Face, y librería PyTorch. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Axapaxa.Model-Ferrum-1.1-Base | ~107M | 1.024 tokens | cs, sk, pl | Other | Multimodal (texto + VQ-VAE), solo pretrain |
| Ferrum 1 (version anterior) | ~107M | 1.024 tokens | cs, sk, pl | Other | Misma arquitectura y tokenizer; perplejidad 50,21 frente a 43,54 |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se han identificado modelos comparables en la información proporcionada |

La única comparación documentada es con la versión anterior del propio modelo (Ferrum 1), que comparte arquitectura, tokenizer y configuración de generación. No se dispone de datos sobre otros modelos de ~100M parámetros orientados al checo o a lenguas eslavas occidentales en la información proporcionada.

## Limitaciones y advertencias

- Modelo únicamente de pretrain: no comprende instrucciones ni mantiene diálogos; ante preguntas responde de forma imprecisa o continúa el texto del prompt.
- Repetición frecuente: el distinct-3 empeoró de 0,997 a 0,928 en la versión 1.1; el autor recomienda `repetition_penalty` de 1,15 a 1,2 y revisión manual.
- Fiabilidad gramatical y factual baja: las continuaciones son a menudo incoherentes y contienen afirmaciones falsas; duplicar los pasos de entrenamiento no elimina esta limitación.
- Contexto muy limitado: 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura lingüística restringida: checo, eslovaco y polaco; no se documenta rendimiento en otros idiomas.
- Licencia "other": las condiciones de uso comercial no están detalladas en la información disponible; es necesario consultar los términos completos del repositorio antes de usarlo en producción.
- Evaluación limitada: las métricas publicadas proceden de un texto held-out corto (40 párrafos escritos a mano) y de una única semilla, por lo que no son comparables con benchmarks estándar.
- Riesgo de alucinación: al ser un modelo pequeño de pretrain, no se documenta ningún mecanismo de mitigación (RLHF, DPO, filtros de seguridad).
- Soporte de despliegue limitado: no se documenta compatibilidad con motores de inferencia estándar como vLLM, llama.cpp u Ollama; el despliegue depende del código propio incluido en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/velkatomka/Axapaxa.Model-Ferrum-1.1-Base
- Modelo base (Ferrum 1): https://huggingface.co/velkatomka/Axapaxa.Model-Ferrum-1-Base
- Repositorio de código de inferencia: carpeta `guru/` dentro del repositorio de Hugging Face
- Scripts de comparación: `compare_ferrum.py` y `compare_gui.py` dentro del repositorio de Hugging Face
- Punto de entrada para Inference Endpoints: `handler.py` dentro del repositorio de Hugging Face
