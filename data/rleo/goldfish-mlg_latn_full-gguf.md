# rleo/goldfish-mlg_latn_full-GGUF

## Resumen

Goldfish mlg_latn_full es un modelo de lenguaje base de tipo GPT-2 "small" con 124.770.816 parametros, desarrollado originalmente por el proyecto Goldfish (Chang et al. 2024) y convertido a formato GGUF por el usuario rleo para su uso con el runtime goldfish-rs. Esta especializado exclusivamente en malgache (malagasy) en escritura latina, y su proposito no es conversar ni responder preguntas, sino modelar la probabilidad del texto malgache: puntuar como de natural es una frase y continuar un texto de forma gramatical.

El modelo emplea una arquitectura transformer decoder-only con pre-layer-norm, 12 bloques, 12 cabezas de atencion de 64 dimensiones, embeddings de posicion absolutos aprendidos y embeddings de token compartidos con la capa de salida. Su ventana de contexto es de solo 512 tokens (unos 2300 caracteres de malgache), y fue entrenado unicamente con 913 MB de texto malgache (210 millones de tokens, 10 epocas) procedente de Glot500, MADLAD-400, NLLB, OSCAR, Wikipedia y eBible.

La relevancia de esta publicacion es fundamentalmente practica: los ficheros GGUF incluidos no funcionan con llama.cpp, ya que el tokenizador es SentencePiece Unigram y la MLP usa GELU exacto, caracteristicas que el backend `gpt2` de llama.cpp no implementa. Por ello los pesos declaran `general.architecture = goldfish` y requieren el runtime goldfish-rs (Rust, CPU o CUDA), que ademas expone una API compatible con OpenAI. Es, por tanto, una pieza de infraestructura para procesamiento de lengua malgache de bajo coste, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 small, pre-layer-norm, posiciones absolutas aprendidas |
| Parametros totales | 124.770.816 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (aproximadamente 2300 caracteres de malgache) |
| Tipos de cuantizacion | f32, f16, q8_0 (ficheros GGUF incluidos) |
| Idiomas soportados | malgache (mg, mlg), escritura latina |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (f16, q8_0, f32); modelo base en safetensors |
| Vocabulario | 51.200 tokens (SentencePiece Unigram de 50.000 piezas + 1.200 tokens anadidos) |
| Cabezas de atencion | 12 cabezas x 64 dimensiones |
| Dimension oculta | 768 |
| Dimension MLP | 3072 (768 → 3072 → 768, GELU exacto) |
| Runtime requerido | goldfish-rs (no compatible con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un GPT-2 "small" clasico: 12 bloques con atencion causal multi-cabeza (12 cabezas de 64 dimensiones, Q, K y V fusionadas en una sola matriz de 768 → 2304) y una MLP de 768 → 3072 → 768. Cada bloque aplica pre-layer-norm y conexiones residuales, y la capa final de LayerNorm proyecta contra la matriz de embeddings de token atada (tied) para producir los logits. Los embeddings de token (51.200 x 768) suponen 39,3 millones de parametros, un tercio del total; los 12 bloques suman 85,05 millones. Cada token generado cuesta aproximadamente 0,25 GFLOP mas la atencion sobre el contexto.

El entrenamiento se realizo exclusivamente sobre 913 MB de texto malgache (210 millones de tokens) durante 10 epocas, combinando Glot500, MADLAD-400, NLLB, OSCAR, Wikipedia y eBible. No se menciona en la informacion disponible el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo base puro. Dos detalles tecnicos explican la incompatibilidad con llama.cpp: el tokenizador es SentencePiece Unigram (normalizador precompilado, marca de inicio de palabra con `▁`, 4,6 caracteres por token en malgache) y la activacion es GELU exacto mediante `erf`, no la aproximacion tanh de GPT-2. Las secuencias se separan con `[SEP]` (token 50.001) y comienzan con `[CLS]` (token 50.000), anadido por goldfish-rs como en entrenamiento.

## Capacidades

- Puntuacion de naturalidad de texto malgache: calculo de perplejidad por linea o por frase, con preferencia por la frase real frente a una version con dos palabras intercambiadas en el 98 % de los casos.
- Continuacion de texto: genera malgache fluido y gramatical, tipicamente una o dos frases.
- Autocompletado y redaccion asistida de textos breves en malgache.
- Deteccion de texto roto, corrupto o que no es malgache.
- Filtrado y ordenacion de corpus por calidad o naturalidad.
- Aumento de datos (data augmentation) mediante generacion de variantes.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un asistente: no sigue instrucciones ni mantiene conversaciones; el endpoint `/v1/chat/completions` solo concatena los mensajes y continua el texto por compatibilidad de clientes.
- Capacidad multilingue practicamente nula: entrenado solo en malgache.

## Casos de uso

- Puntuacion de salidas de reconocimiento de voz: ejecutar `goldfish ppl` sobre las hipotesis del ASR para elegir la transcripcion mas natural, ya que el modelo distingue orden de palabras y elecciones ortograficas correctas.
- Evaluacion de traducciones automaticas: comparar la perplejidad de distintas traducciones al malgache de una misma frase y seleccionar la de menor puntuacion, aprovechando que prefiere la frase real el 98 % de las veces.
- Filtrado de corpus web: descartar documentos de OSCAR u otras fuentes que no sean malgache real o esten corruptos, con un coste de computo minimo (0,25 GFLOP por token).
- Autocompletado en editores o teclados para malgache: continuar una frase de una o dos oraciones, adecuado por su tamano de 125 M parametros y su latencia en CPU (150 tok/s en un i9-14900K con q8_0).
- Aumento de datos para entrenar otros modelos: generar continuaciones gramaticales de textos semilla malgaches para ampliar corpus de ajuste fino.
- Deteccion de errores ortograficos o de orden de palabras: comparar la puntuacion de una frase con variantes y senalar la que se desvia del uso real.
- Servicio local ligero: desplegar `goldfish serve` con API compatible con OpenAI en hardware modesto para integrar la puntuacion de texto en pipelines internos sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato cuantitativo de evaluacion es la prueba de preferencia descrita en la model card: el modelo prefiere la frase real frente a una version con dos palabras intercambiadas en el 98 % de los casos, y en el ejemplo de perplejidad por linea la frase correcta obtiene 28,91 frente a 50,29 de la version alterada. El rendimiento de inferencia indicado es de 150 tok/s en CPU con el fichero q8_0 sobre un Intel i9-14900K.

## Requisitos de hardware

- VRAM estimada en GPU: 0,97 GB con f16, 0,85 GB con q8_0, 1,20 GB con f32.
- Memoria en CPU: 748 MB con f16, 478 MB con q8_0, 742 MB con f32.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Despliegue mediante el binario goldfish (Linux CPU o CUDA) del repositorio goldfish-rs; tambien mediante `goldfish serve` con API compatible con OpenAI y en el servidor de modelos zallama (`zallama pull goldfish:mlg`, backend `goldfish-server`).
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que estos no implementan el tokenizador Unigram ni el GELU exacto requeridos.
- Throughput de referencia: 150 tok/s en CPU con q8_0 (i9-14900K); en GPU con f16 se espera mayor, aunque no se proporciona cifra concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Runtime |
|---|---|---|---|---|---|
| goldfish-mlg_latn_full (este) | 124,8 M | 512 | malgache | Apache 2.0 | goldfish-rs |
| goldfish-models/mlg_latn_full | 124,8 M | 512 | malgache | Apache 2.0 | transformers |
| GPT-2 small original | 124 M | 1024 | ingles | MIT | llama.cpp, transformers |
| Qwen2.5-0.5B | 494 M | 32.768 | multilingue | Apache 2.0 | llama.cpp, vLLM, etc. |

La comparacion con GPT-2 small y Qwen2.5-0.5B es solo orientativa por tamano: ninguno de los dos esta especializado en malgache ni ofrece la puntuacion de naturalidad de este modelo, y Qwen2.5-0.5B, aunque multilingue, tiene una cobertura de malgache muy limitada. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un asistente: no sigue instrucciones, no responde preguntas de forma fiable y no mantiene conversaciones.
- No es una fuente de hechos: con 125 M parametros, el contenido se desvia tras una o dos frases.
- Contexto muy corto: 512 tokens, aproximadamente 2300 caracteres de malgache.
- Las generaciones suelen terminar tras una frase porque el entrenamiento separo secuencias con `[SEP]`; para continuar hay que usar `ignore_eos`.
- Reproduce los sesgos presentes en el texto web con el que fue entrenado.
- Entrenado solo en malgache: no es util para otros idiomas.
- Incompatible con llama.cpp, vLLM, Ollama y TGI; requiere goldfish-rs, lo que limita las opciones de despliegue y el ecosistema de herramientas disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base subyacente y los datos de entrenamiento pueden tener sus propias condiciones que conviene revisar.
- Al ser un modelo base sin ajuste por instrucciones, no debe integrarse en produccion como chatbot ni como generador de contenido factual sin supervision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rleo/goldfish-mlg_latn_full-GGUF
- Modelo base: https://huggingface.co/goldfish-models/mlg_latn_full
- Repositorio goldfish-rs: https://github.com/rzafiamy/goldfish-rs
- Releases del binario goldfish: https://github.com/rzafiamy/goldfish-rs/releases
- Paper de referencia (Chang et al. 2024): https://arxiv.org/abs/2408.10441
- Parametros y API HTTP de goldfish-rs: https://github.com/rzafiamy/goldfish-rs#parameters
