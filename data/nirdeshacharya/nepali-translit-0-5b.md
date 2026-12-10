# nirdeshacharya/nepali-translit-0.5b

## Resumen

nepali-translit-0.5b es un ajuste fino (fine-tune) del modelo Qwen2.5-0.5B-Instruct desarrollado por el usuario nirdeshacharya. Su función es convertir texto en nepalí romanizado informal (lo que el autor llama "Nepalish", el nepalí tal y como se escribe en chats con alfabeto latino) a escritura devanagari, aprovechando el contexto completo de la frase para resolver ambigüedades de transliteración. No es un modelo conversacional: recibe una única frase romanizada y devuelve su equivalente en devanagari.

El modelo es relevante porque la transliteración romanizado-devanagari es un problema cotidiano para hablantes de nepalí que escriben en aplicaciones de mensajería, y los sistemas de transliteración por reglas fallan ante palabras dependientes del contexto (por ejemplo, "ma" puede ser म o el sufijo -मा). Con solo 494 millones de parámetros, el modelo es lo bastante pequeño para ejecutarse en CPU o en hardware de consumo, y se distribuye con licencia Apache 2.0.

Arquitectura transformer decoder-only de la familia Qwen2, con 0,5B de parámetros y pesos en bf16 (988 MB). La model card reporta un CER del 5,9 % y 92 aciertos exactos sobre 198 mensajes de chat reservados para evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct; el autor recomienda dividir mensajes de más de ~12 palabras) |
| Tipos de cuantizacion | bf16 en el repo; el autor menciona conversión posible a GGUF y una variante MLX 4-bit separada |
| Idiomas soportados | ne (nepalí); entrada en nepalí romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros, y se ajusta mediante fine-tune supervisado para la tarea de transliteración. Según la model card, el entrenamiento usa los datasets ai4bharat/Aksharantar y wikimedia/wikipedia. La plantilla de chat incorpora automáticamente el system prompt con el que se entrenó el modelo ("Romanized Nepali to Devanagari."), de modo que basta con enviar un mensaje de usuario por llamada.

El autor reporta una innovación práctica de decodificación: el script `space/app.py` del repositorio de GitHub verifica borradores de `draft_lexicon.json` varios tokens por paso forward, lo que produce una aceleración de aproximadamente 3× con salida idéntica a la decodificación greedy. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Transliteración de nepalí romanizado a devanagari a nivel de frase completa, usando el contexto para desambiguar.
- Resolución de palabras dependientes del contexto (por ejemplo, "ma" como म o -मा; "ho" como हो o हौ), con acierto habitual pero no garantizado.
- Manejo de registro informal de chat, incluido argot y vulgarismos presentes en los datos de entrenamiento.
- Decodificación greedy determinista recomendada por el autor.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de agentes.
- No es multilingüe en sentido conversacional: cualquier entrada, incluido el inglés, se translitera.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Normalización de chats para análisis de texto: convertir corpus de mensajes romanizados a devanagari antes de aplicarles herramientas de NLP en nepalí (etiquetado, búsqueda, análisis de sentimiento), aprovechando que procesa frase a frase con contexto.
- Teclados y métodos de entrada en aplicaciones móviles: el modelo puede actuar como backend de un IME que transforme lo que el usuario escribe en latín a devanagari, con latencia baja por su tamaño de 0,5B.
- Moderación de contenido en plataformas nepalíes: transliterar mensajes romanizados a devanagari para que los clasificadores entrenados en escritura nativa puedan procesarlos.
- Accesibilidad y lectura: convertir texto informal romanizado a devanagari para usuarios que leen mejor la escritura nativa, integrándolo en clientes de mensajería o lectores de pantalla.
- Preparación de datasets: generar pares romanizado-devanagari para entrenar o evaluar otros sistemas de transliteración, dado que el modelo es determinista con decodificación greedy.
- Despliegue en el dispositivo: al pesar 988 MB en bf16 y existir una variante MLX 4-bit, puede ejecutarse en portátiles con Apple Silicon o en servidores modestos sin GPU dedicada, por ejemplo en una demo web o una extensión de navegador.

## Benchmarks y rendimiento

| Metrica | Este modelo (bf16) | MLX 4-bit |
|---|---|---|
| CER en 198 mensajes de chat reservados (menor es mejor) | 5,9 % | 7,0 % |
| Aciertos exactos sobre 198 | 92/198 | 88/198 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La evaluación reportada se limita al conjunto de 198 mensajes de chat, escritos por un LLM (Gemini) según advierte el propio autor.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en bf16 para los pesos; en la práctica, 2-3 GB con overhead de runtime en PyTorch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona también en CPU.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en Apple Silicon mediante la variante MLX 4-bit.
- Opciones de despliegue: transformers (PyTorch), text-generation-inference (el repo incluye la etiqueta), vLLM, llama.cpp/Ollama tras conversión a GGUF, y MLX en Apple Silicon.
- Latencia y throughput: no disponibles de forma numérica; el autor menciona una aceleración de ~3× con la decodificación especulativa por léxico del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nepali-translit-0.5b | 494 M | no disponible | Transliteración romanizado-devanagari | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494 M | 32 K (modelo base) | Chat general multilingüe | Apache 2.0 | Hugging Face |
| nepali-translit-0.5b-mlx | 494 M (4-bit) | no disponible | Igual, optimizado para Apple Silicon | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos especializados en transliteración nepalí con los que comparar rendimiento de forma directa.

## Limitaciones y advertencias

- Entrenado para nepalí informal de chat; el texto formal, los nombres propios y las palabras poco frecuentes rinden peor.
- Las palabras dependientes del contexto ("ma", "ho") suelen resolverse bien, pero no siempre.
- No es un modelo de chat: cualquier entrada, incluido el inglés, se translitera; no debe usarse como asistente conversacional.
- Los datos de entrenamiento incluyen argot informal y vulgar, por lo que esos términos se transliteran cuando aparecen en la entrada.
- La evaluación se hizo sobre mensajes generados por un LLM (Gemini), lo que puede no reflejar el texto humano real; el propio autor señala esta salvedad.
- Recomendación de uso: decodificación greedy, entrada en minúsculas y división de mensajes de más de ~12 palabras en límites de frase.
- Licencia Apache 2.0: permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-0.5B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirdeshacharya/nepali-translit-0.5b
- Variante MLX 4-bit: https://huggingface.co/nirdeshacharya/nepali-translit-0.5b-mlx
- Demo en el navegador (Space): https://huggingface.co/spaces/nirdeshacharya/nepalish-to-devanagari
- Repositorio con código, datos y hallazgos: https://github.com/nirdeshacharya/nepali-translit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset Aksharantar: https://huggingface.co/datasets/ai4bharat/Aksharantar
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
