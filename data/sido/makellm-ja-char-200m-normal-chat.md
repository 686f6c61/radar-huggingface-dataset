# Sido/makellm-ja-char-200m-normal-chat

## Resumen

makellm-ja-char-200m-normal-chat es un modelo de lenguaje conversacional en japones desarrollado por Tsutomu Uchida (Sido), construido integramente desde cero: modelo, preprocesado de datos, preentrenamiento, ajuste fino conversacional por destilacion y conversion a GGUF. Se trata de un GPT-2 de estilo clasico con tokenizacion a nivel de caracter (1 token = 1 caracter Unicode, sin BPE ni SentencePiece), con aproximadamente 216,98 millones de parametros reales (unos 209,5M segun el autor) y una ventana de contexto de 512 caracteres. Su vocabulario es de 7.283 tokens: 7.280 caracteres mas tres tokens especiales (`<|user|>`, `<|bot|>`, `<|end|>`).

El modelo no pretende ser un asistente general, sino un chatbot de "atmosfera": reproduce la forma y el registro de una conversacion informal japonesa con una persona adulta neutra y tranquila (temas cotidianos como el trabajo, paseos, lectura o cafe), sin emojis y con poco argot. Existe una variante hermana con persona de estudiante de instituto (JK) publicada por separado como `makellm-ja-char-200m-chat`. Segun el autor, el modelo carece de conocimiento factual, no realiza aritmetica y no sigue instrucciones, por lo que su uso previsto es educativo y de experimentacion.

Su relevancia actual es principalmente metodologica: demuestra un pipeline completo reproducible en hardware de consumo (una APU AMD Ryzen AI MAX+ 395 con Radeon 8060S y PyTorch ROCm), incluyendo destilacion de un modelo mayor (Gemma 4, licencia Apache 2.0) para generar datos conversacionales, y una implementacion de tokenizador a nivel de caracter compatible con llama.cpp/Ollama mediante el alias del espacio ASCII a U+2581.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 de estilo clasico, a nivel de caracter (posiciones absolutas aprendidas, pre-LayerNorm, cabeza con pesos atados, GELU exacta) |
| Parametros totales | 216.981.504 (dato real en safetensors); ~209,5M segun el autor |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 caracteres (512 filas en los embeddings de posicion) |
| Tipos de cuantizacion | GGUF en F16 (~415 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (F16); repositorio de 0,7 GB |
| Capas / dimension / cabezas | n_layer=16 / n_embd=1024 / n_head=16 (dimension de cabeza 64) |
| Vocabulario | 7.283 tokens (7.280 caracteres + 3 especiales) |
| Tokens especiales | `<|user|>`, `<|bot|>`, `<|end|>` |
| Hardware de entrenamiento | AMD Ryzen AI MAX+ 395 / Radeon 8060S (gfx1151, RDNA 3.5) + PyTorch ROCm |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la configuracion clasica de GPT-2: 16 capas, dimension de embedding 1024, 16 cabezas de atencion de dimension 64, embeddings de posicion absolutos aprendidos, normalizacion pre-LayerNorm, activacion GELU exacta (erf) y cabeza de salida atada a los embeddings de entrada. La peculiaridad central es el tokenizador a nivel de caracter: cada caracter Unicode es un token, sin merges BPE ni SentencePiece. Para que funcione en llama.cpp y Ollama se declara `tokenizer.ggml.model` como `llama` (SPM) con un vocabulario de tokens de un solo caracter, de modo que ningun merge se dispara; el espacio ASCII (U+0020) se alias a U+2581 (▁) por requisito de SPM, y los tres tokens especiales son de tipo CONTROL (segmentados de forma atomica y ocultos en la salida).

El preentrenamiento uso aproximadamente 6.170 millones de caracteres de una mezcla japonesa limpiada (internamente `cleancc3`): CC-100 japones (`range3/cc100-ja`, fuente principal de texto web), Wikipedia japonesa (`wikimedia/wikipedia`) y Aozora Bunko (`globis-university/aozorabunko-clean`, libros de dominio publico). La limpieza incluyo normalizacion NFKC, eliminacion de puntos de codigo de control, formato, uso privado y no asignados, y eliminacion de ruido web. El autor senala que el modelo base esta deliberadamente infraentrenado respecto a su tamano por el presupuesto de computo en una sola APU.

El ajuste fino conversacional se realizo sobre unas 40.000 conversaciones destiladas de Gemma 4 (licencia Apache 2.0), generadas localmente y filtradas por ratio de japones, OOV, deduplicacion con MinHash/LSH, longitud y eliminacion de marcadores de posicion. El formato es `<|user|>...<|bot|>...<|end|>`, con la perdida aplicada solo a la parte de respuesta (ajuste fino enmascarado), en bf16 con SDPA. La mejor perdida de validacion enmascarada fue 0,9520.

## Capacidades

- Generacion de texto conversacional en japones informal, con un tono tranquilo y neutro de adulto (trabajo, paseos, lectura, cafe, cafeterias).
- Reproduccion de la forma y el registro de una charla cotidiana multi-turno, con alternancia de turnos mediante los tokens especiales.
- Conversacion con contexto limitado a 512 caracteres, suficiente para intercambios breves.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No soporta vision, audio ni otras modalidades.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidad multilingue practicamente nula: solo japones.
- No sigue instrucciones de formato (listas, reglas de juego, restricciones de salida) ni realiza calculo aritmetico.

## Casos de uso

- Prototipos de chatbot conversacional en japones: el modelo puede mantener intercambios breves y naturales sobre temas cotidianos, adecuado para demos y pruebas de concepto de interfaz conversacional donde no se requieran respuestas factuales.
- Investigacion sobre tokenizacion a nivel de caracter: sirve como referencia reproducible para estudiar el comportamiento de modelos sin BPE frente a modelos con subword tokenization en japones, un idioma con escritura sin delimitadores de palabra.
- Docencia y aprendizaje de pipelines completos de LLM: al estar todo escrito a mano (datos, preentrenamiento, destilacion y conversion GGUF), es util para cursos que cubran el ciclo completo desde cero.
- Destilacion de datos conversacionales: el proceso de generacion y filtrado de 40.000 conversaciones a partir de Gemma 4 puede reutilizarse como receta para crear datasets de dialogo en otros idiomas o personas.
- Experimentacion con personas y estilos: la existencia de una variante neutra y otra de estudiante de instituto permite comparar el efecto del ajuste fino en el tono sin cambiar la arquitectura.
- Despliegue local en hardware modesto: al ocupar unos 415 MB en F16 y caber en CPU, es apto para pruebas en portatiles o dispositivos embebidos con Ollama o llama.cpp, por ejemplo para validar integraciones de inferencia antes de escalar a modelos mayores.
- Evaluacion de compatibilidad GGUF/llama.cpp: util para probar el manejo de tokenizadores personalizados, alias de espacio y tokens de control en la ruta GPT-2 de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de evaluacion es la mejor perdida de validacion enmascarada durante el ajuste fino conversacional: 0,9520.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F16 (~415 MB de pesos mas overhead de contexto y cache KV); cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquiera con al menos 1-2 GB de memoria libre; no requiere A100 ni H100. Funciona tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas (por ejemplo, GTX 1650, RTX 3060, RTX 4090) y en iGPU.
- Opciones de despliegue: Ollama (mediante el `Modelfile` incluido, que aporta el formato de chat y los parametros recomendados), llama.cpp (`llama-cli` con `--jinja`), LM Studio (deteccion automatica de la plantilla Jinja embebida) y cualquier runtime compatible con GGUF.
- Parametros de inferencia recomendados por el autor: `num_ctx 512`, `temperature 0.7`, `top_k 40`, `repeat_penalty 1.1`.
- Latencia y throughput estimados: no disponible.
- Nota de despliegue: una descarga directa con `ollama run hf.co/...` no funciona correctamente por el tokenizador personalizado; es necesario crear el modelo con el `Modelfile` incluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizacion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| makellm-ja-char-200m-normal-chat | ~209,5M (216,98M reales) | 512 caracteres | Nivel de caracter | Japones | CC BY-SA 4.0 | GGUF en Hugging Face |
| makellm-ja-char-200m-chat (variante hermana) | ~209,5M | 512 caracteres | Nivel de caracter | Japones | no disponible en la informacion | Publicado por el mismo autor |
| GPT-2 small original (referencia de arquitectura) | 124M | 1024 tokens | BPE | Ingles | MIT | Pesos publicos en Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos entre si en la informacion proporcionada. La comparacion con GPT-2 small se ofrece solo como referencia arquitectonica y de tamano, no de calidad.

## Limitaciones y advertencias

- Modelo exclusivamente conversacional de "atmosfera": reproduce la forma y el registro de una charla informal japonesa, pero carece de conocimiento factual (por ejemplo, a la pregunta por la capital de Japon responde con charla, no con "Tokio").
- No realiza aritmetica: no calcula operaciones como sumas sencillas.
- No sigue instrucciones: no genera listas, no juega a shiritori ni respeta restricciones de formato.
- Fuga de persona: al estar destilado de conversaciones de role-play, ocasionalmente se dirige a un interlocutor implicito.
- Modelo base pequeno e infraentrenado: coherencia limitada a largo plazo y contexto de solo 512 caracteres.
- Diferencias numericas en la activacion: llama.cpp y Ollama usan GELU con aproximacion tanh en la ruta GPT-2, mientras que el modelo se entreno con GELU exacta (erf); el autor lo describe como una diferencia numerica pequena.
- Tokenizador personalizado: requiere el `Modelfile` incluido o la plantilla Jinja embebida; el uso directo desde el registro de Ollama puede fallar.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion, pero impone compartir las obras derivadas bajo la misma licencia, lo que puede condicionar productos propietarios.
- Los datos de ajuste fino provienen de Gemma 4 (Apache 2.0); conviene revisar las obligaciones de atribucion al redistribuir.
- No apto para producción que requiera respuestas correctas, cumplimiento de instrucciones o cobertura multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sido/makellm-ja-char-200m-normal-chat
- Variante hermana con persona de estudiante de instituto: `makellm-ja-char-200m-chat` (mismo autor)
- Perfil del autor en X: https://x.com/sidodtv
- Dataset CC-100 japones: https://huggingface.co/datasets/range3/cc100-ja
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset Aozora Bunko Clean: https://huggingface.co/datasets/globis-university/aozorabunko-clean
- Licencia Apache 2.0 (Gemma 4): https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Contacto del autor: uchida@mazariba.co.jp
