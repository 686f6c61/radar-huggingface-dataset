# Sido/makellm-ja-char-200m-chat

## Resumen

makellm-ja-char-200m-chat es un modelo de lenguaje conversacional en japones desarrollado por Tsutomu Uchida (Sido) bajo el identificador Sido/makellm-ja-char-200m-chat. Se trata de un GPT-2 de estilo clasico entrenado desde cero (from-scratch) con un tokenizador a nivel de caracter (character-level), sin BPE ni SentencePiece, con aproximadamente 209,5 millones de parametros y una ventana de contexto de 512 caracteres. El modelo ha sido afinado para conversacion con una persona concreta: una estudiante de secundaria japonesa (JK, joshi kousei) de tono desenfadado y coloquial.

El interes tecnico del modelo no reside en su rendimiento bruto, sino en su enfoque: todo el pipeline (preprocesado, preentrenamiento, destilacion para el chat y conversion a GGUF) esta escrito a mano, sin pesos preentrenados de Hugging Face ni tokenizadores de subpalabras. El preentrenamiento se realizo sobre unos 6.170 millones de caracteres de texto japones limpio (CC-100, Wikipedia y Aozora Bunko), y el ajuste conversacional se hizo por destilacion de conversaciones generadas con Google Gemma 4 (licencia Apache 2.0).

Es relevante como ejemplo reproducible y educativo de un modelo de chat japones de bajo coste, ejecutable en hardware de consumo (incluso en una APU AMD Ryzen AI MAX+ 395 con ROCm), y como caso de estudio de tokenizacion a nivel de caracter en produccion. No obstante, el propio autor advierte que es un modelo de "atmosfera" sin conocimiento factual, sin aritmetica y sin seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 de estilo clasico, a nivel de caracter (posiciones absolutas aprendidas, pre-LayerNorm, cabeza con pesos compartidos, GELU exacta) |
| Parametros totales | ~209,5 M (216.981.504 segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 caracteres (512 filas de embeddings posicionales) |
| Tipos de cuantizacion | GGUF F16 (unico formato publicado en el repo) |
| Idiomas soportados | japones (ja) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (F16, ~415 MB) |
| Capas / dimension / cabezas | n_layer=16 / n_embd=1024 / n_head=16 (dim de cabeza 64) |
| Vocabulario | 7.283 tokens a nivel de caracter (7.280 caracteres + 3 especiales) |
| Tokens especiales | etiquetas user, bot y end |
| Tamano del repo | 0,7 GB |
| Hardware de entrenamiento | AMD Ryzen AI MAX+ 395 / Radeon 8060S (gfx1151, RDNA 3.5) con PyTorch ROCm |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT-2 con 16 capas, dimension de embedding de 1024 y 16 cabezas de atencion. Usa embeddings posicionales absolutos aprendidos (limitados a 512 posiciones), pre-LayerNorm, cabeza de salida con pesos compartidos con el embedding de entrada y activacion GELU exacta (erf). La innovacion principal es el tokenizador: cada token corresponde a un unico caracter Unicode, sin merges de subpalabras. En GGUF el tokenizador se declara como modelo SPM de llama.cpp, con el espacio ASCII (U+0020) mapeado a U+2581 para cumplir el requisito de SPM, y los tres tokens especiales son de tipo CONTROL (se segmentan de forma atomica y se ocultan en la salida).

El preentrenamiento uso aproximadamente 6.170 millones de caracteres de una mezcla japonesa limpiada (CC-100 japones como fuente principal, Wikipedia japonesa y Aozora Bunko), con normalizacion NFKC y eliminacion de caracteres de control, formato, uso privado y no asignados, ademas de ruido web. Segun el autor, la base esta deliberadamente infraentrenada respecto a su tamano por el presupuesto de computo en una sola APU. El ajuste conversacional se hizo sobre unas 40.000 conversaciones destiladas de Google Gemma 4 (Apache 2.0), filtradas por ratio de japones, OOV, deduplicacion con MinHash/LSH, longitud y eliminacion de marcadores. El formato es el de las etiquetas user, bot y end, con la perdida aplicada solo a la parte de respuesta (finetuning enmascarado) en bf16 con SDPA; la mejor perdida de validacion enmascarada fue 1,0571.

## Capacidades

- Generacion de texto conversacional en japones coloquial con una persona de estudiante de secundaria (tono energico, argot como "めっちゃ", "やばい", "神").
- Reproduccion del registro y la forma de la conversacion informal japonesa (temas escolares, actividades de club, idols, cafes, aperitivos).
- Conversacion multiturno dentro de la ventana de 512 caracteres.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No sigue instrucciones (no genera listas, no respeta restricciones de formato, no juega a shiritori).
- Sin capacidades de vision, audio ni modo de razonamiento explicito.
- Multilingue: no; solo japones.

## Casos de uso

- Prototipado de chatbots de compania o role-play en japones: el modelo genera respuestas naturales y en personaje para demos y pruebas de concepto de interfaces conversacionales, sin coste de inferencia relevante.
- Educacion e investigacion sobre tokenizacion a nivel de caracter: sirve para estudiar el efecto de vocabularios de caracteres frente a BPE en modelos pequenos, con un pipeline completo reproducible y documentado.
- Pruebas de integracion en Ollama y llama.cpp: el repo incluye Modelfile y plantilla Jinja, lo que permite validar flujos de despliegue local de GGUF en entornos de desarrollo.
- Generacion de dialogos sinteticos de estilo japones informal: util para aumentar datasets de conversacion con registro JK en tareas de aumento de datos, siempre con revision humana.
- Demostraciones en hardware de consumo: al ocupar ~415 MB en F16 y caber en CPU/APU, permite exhibir inferencia de un modelo GPT-2 japones en portatiles o mini-PC sin GPU dedicada.
- Benchmarking de herramientas de inferencia: su naturaleza de juguete controlado permite comparar latencia y comportamiento entre Ollama, llama.cpp y LM Studio con un modelo de referencia minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion enmascarada del ajuste conversacional: 1,0571.

## Requisitos de hardware

- VRAM estimada: ~415 MB en F16 (GGUF), por lo que cabe en cualquier GPU consumer con mas de 1 GB libre; tambien funciona en CPU.
- GPU recomendadas: cualquier GPU AMD con ROCm (el autor entreno en Radeon 8060S), NVIDIA GTX/RTX desde 8 GB, o incluso iGPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier RTX o Radeon moderna, y en APUs.
- Opciones de despliegue: Ollama (con el Modelfile incluido), llama.cpp (llama-cli con --jinja), LM Studio (deteccion automatica de la plantilla Jinja), y cualquier runtime compatible con GGUF.
- Parametros recomendados: num_ctx 512, temperature 0.7, top_k 40, repeat_penalty 1.1.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| makellm-ja-char-200m-chat | ~209,5 M | 512 caracteres | ja | cc-by-sa-4.0 | GGUF F16 |
| makellm-ja-char-200m-normal-chat (mismo autor) | ~209,5 M | 512 caracteres | ja | no disponible | no disponible |
| GPT-2 original (OpenAI) | 124 M / 355 M / 774 M | 1024 tokens | en (multilingue limitado) | MIT | safetensors, GGUF |
| Modelos japoneses pequenos tipo llm-jp o rinna | cientos de millones a miles de millones | variable | ja | variable | safetensors |

La comparacion con modelos japoneses de subpalabras no es directa: makellm usa tokenizacion a nivel de caracter y esta infraentrenado, por lo que su coherencia y conocimiento factual son inferiores a cualquier modelo japones entrenado con BPE y corpus mayores. Su ventaja es la reproducibilidad del pipeline y el coste minimo de despliegue.

## Limitaciones y advertencias

- Modelo de "atmosfera" solo conversacional: no tiene conocimiento factual (preguntado por la capital de Japon responde con charla, no con "Tokio").
- No realiza aritmetica (por ejemplo, "1 mas 1" no se calcula).
- No sigue instrucciones: no genera listas, no respeta formatos ni juega a shiritori.
- Fuga de persona: al destilarse de conversaciones de role-play, ocasionalmente se dirige a un "padre", "profesor" o "senpai" implicito.
- Base pequena e infraentrenada: coherencia limitada a largo plazo y contexto de solo 512 caracteres.
- Diferencia numerica en inferencia: llama.cpp y Ollama usan GELU con aproximacion tanh en la ruta gpt2, mientras el modelo se entreno con GELU exacta (erf); el autor lo describe como una diferencia numerica pequena.
- El formato de chat debe proporcionarse mediante el Modelfile incluido; un `ollama run hf.co/...` directo no funciona correctamente.
- Mantener num_ctx en 512 o menos (los embeddings posicionales tienen 512 filas).
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion, pero obliga a compartir las obras derivadas bajo la misma licencia; conviene revisar la compatibilidad con la licencia Apache 2.0 de los datos destilados de Gemma 4.
- Riesgo de alucinacion alto por ausencia de conocimiento factual; no apto para produccion con requisitos de exactitud.
- Sesgos: el corpus web (CC-100) y el role-play pueden introducir estereotipos de genero y de edad asociados a la persona JK.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sido/makellm-ja-char-200m-chat
- Perfil del autor en X: https://x.com/sidodtv
- Dataset CC-100 japones: https://huggingface.co/datasets/range3/cc100-ja
- Wikipedia (dataset): https://huggingface.co/datasets/wikimedia/wikipedia
- Aozora Bunko Clean: https://huggingface.co/datasets/globis-university/aozorabunko-clean
- Licencia Apache 2.0 (Gemma 4): https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Contacto del autor: uchida@mazariba.co.jp
