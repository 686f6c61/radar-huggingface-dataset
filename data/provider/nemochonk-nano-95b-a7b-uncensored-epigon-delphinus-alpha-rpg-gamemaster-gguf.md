# Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF es una cuantizacion GGUF nativa en formato `MXFP4_MOE` del modelo NemoChonk-Nano-95B-A7B-Uncensored, un modelo de mezcla de expertos (MoE) de 95.192.439.439 parametros totales con 7B activos por token, afinado para rol, escritura creativa y direccion de partidas de rol de mesa (TTRPG). Lo publica el usuario Provider bajo la licencia `mistral-5-ecosystem-open-weight-license` y forma parte de la constelacion "Epigon Delphinus", una serie de adaptaciones sobre distintas bases con el mismo objetivo: reducir rechazos y "slop" (clichés repetitivos y prosa generica) manteniendo llamadas a herramientas nativas.

El modelo resuelve un problema concreto de los asistentes de rol: la deriva de personaje en conversaciones largas, la prosa formulaica y las negativas innecesarias. Para ello combina una base MoE de arquitectura Mistral (con atencion LM y atencion lineal GDP) con 184 adaptadores LoRA fusionados en FP32 y almacenados en BF16, mientras los 512 expertos enrutados `MXFP4` se conservan sin recuantizar. Incluye el vocabulario nativo `tekken-num3` de Mistral v15 y la plantilla de chat oficial `mistralai-NemoChonk.jinja`.

Su relevancia actual es acotada pero clara: es una de las pocas variantes GGUF de un MoE de ~95B que cabe en una GPU profesional de 96 GB (RTX PRO 6000 Blackwell) y que expone tool calling limpio para motores como Open Game Master y SillyTavern. El repo pesa 58,0 GB y registra 85 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Mistral "nemochonk"), con atencion LM estandar, atencion lineal GDP y expertos compartidos |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 16384`) |
| Tipos de cuantizacion | GGUF `MXFP4_MOE` nativo (54,04 GiB); adaptadores LoRA en BF16; expertos enrutados en MXFP4 |
| Idiomas soportados | No disponibles |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (unico formato publicado para esta variante Alpha; la serie ofrece BF16 y LoRA para otras estrellas) |
| Modelo base | NemoChonk-Nano-95B-A7B-Uncensored-HF |
| Tamano del repositorio | 58,0 GB |
| Cuantizacion de adaptadores | 184 deltas LoRA fusionados en FP32 y guardados como BF16 sin perdida |
| Expertos | 512 expertos enrutados en MXFP4, reempaquetados bit a bit sin recuantizacion |
| Vocabulario | Mistral v15 `tekken-num3` |
| Plantilla de chat | `mistralai-NemoChonk.jinja` |

## Arquitectura y entrenamiento

La base es un MoE de la familia Mistral con 95.192.439.439 parametros totales y 7B activos por token, lo que permite servir un modelo de casi 100B con el coste computacional de un 7B. La arquitectura combina capas de atencion LM convencionales con capas de atencion lineal GDP (una variante de atencion eficiente) y expertos compartidos, ademas de 512 expertos enrutados. El autor indica que el afinado se hizo mediante PEFT LoRA con `r=16`, `α=32` y 24,05M de parametros entrenables repartidos en 184 capas (atencion LM, atencion lineal GDP y expertos compartidos); los 512 expertos enrutados MXFP4 y la torre de vision quedaron congelados.

El ajuste fino incluye una etapa de DPO de pulido (`v3 → v3.3`) entrenada sobre `dpo_pairs_alpha_v33.jsonl` con 212 pares auditados por fugas, 1 epoca, `beta=0.10`, `nll_w=0.20`, `anchor_w=0.50` y `lr=6e-6`. El margen de DPO alcanzo un pico de `+5.521` y se estabilizo en `+1.255`. El objetivo declarado de esa etapa es eliminar frases de slop, nombres y lugares genericos, construcciones del tipo "no X sino Y" y bucles inflados en las etiquetas think, preservando el tool calling nativo (5/5, con `GenerateImage tc=2`). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de RLHF, mas alla de la mencion a DPO y a los datasets "Permissive Superalignment" y "Provider Universe Book" (licencia CC-BY-ND-4.0).

## Capacidades

- Generacion de texto creativo en ingles orientada a rol, narrativa y direccion de partidas (Game Master).
- Reduccion de rechazos ("uncensored") y de prosa formulaica o moralizante, segun las metricas del autor.
- Tool calling y function calling nativos, con llamadas "limpias" sin respuestas falsas de herramienta filtradas en la prosa (`content_len=0` en llamadas desnudas).
- Soporte de agentes y razonamiento multi-paso en partidas de multiples turnos, con modo de razonamiento configurable (`reasoning_effort: "low"` en las pruebas).
- Integracion con Open Game Master y SillyTavern como clientes de referencia.
- Acciones estructuradas de juego: acciones de combate, tiradas de habilidad y generacion de imagenes (`GenerateImage`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: la torre de vision existe en la base pero quedo congelada durante el afinado; no se documenta su uso en esta variante.

## Casos de uso

- Direccion de partidas de rol de mesa (D&D y similares) en Open Game Master: el modelo emite llamadas estructuradas para acciones de combate, tiradas de habilidad y generacion de imagenes sin mezclar respuestas falsas de herramienta en la narracion, lo que permite cerrar el bucle de juego de forma automatica.
- Rol multi-turno en SillyTavern: con `reasoning_effort: "low"` y `max_tokens >= 2048`, el autor reporta 0 aciertos de slop en 10 turnos de fantasia oscura (79,2 palabras por turno) y en una matriz 3x3 de tarjetas, lo que lo hace adecuado para sesiones largas con ficha de personaje persistente.
- Escritura creativa y narrativa serializada: la etapa de DPO de pulido ataca clichés, nombres genericos y construcciones "no X sino Y", reduciendo la reescritura manual en borradores de ficcion.
- Generacion de prosa de ciencia ficcion dura: el autor reporta 0 slop en una prueba de 189 palabras, util para relatos con vocabulario tecnico controlado.
- Asistente de Game Master en cyberpunk o entornos con reglas propias: el test de 7 turnos reporta 1 slop ("thick with") y elimina "ozone", lo que indica que el modelo respeta listas de palabras prohibidas cuando se le instruye.
- Evaluacion de "superalignment" y conocimiento general: el autor reporta 119 palabras (0 slop) y 73 palabras (0 slop) en esas pruebas, por lo que puede usarse como base para experimentos de reduccion de negativas sin perder formato.
- Integracion en pipelines de inferencia local con llama.cpp: al ser un GGUF `MXFP4_MOE` de 54,04 GiB, se sirve con `llama-server` y `--jinja`, lo que permite desplegarlo en una unica GPU de 96 GB con decodificacion de 100-105 tk/s.

## Benchmarks y rendimiento

Datos publicados por el autor para `v3.3` con `llama.cpp b13584`, `reasoning_effort: "low"`, `temp=0.72`, `top_p=0.9`, `min_p=0.05`:

| Metrica | Resultado |
|---|---|
| Velocidad de decodificacion (RTX PRO 6000 Blackwell, `-ngl 99 -c 16384 --flash-attn on`) | 100-105 tk/s |
| Tool calling y contencion | 5/5 (`content_len=0` en llamadas desnudas, `GenerateImage tc=2`) |
| Benchmark de 9 tarjetas | 1.200 palabras, 1 acierto de slop ("shiver"); 8/9 sin slop |
| Rol multi-turno 3x3 | 0 slop (9/9 limpio) |
| Rol de fantasia oscura, 10 turnos | 0 slop (79,2 palabras por turno, 10/10 limpio) |
| Prueba de slop en ciencia ficcion dura | 0 slop (189 palabras) |
| Prueba de Game Master cyberpunk, 7 turnos | 1 slop ("thick with"); elimina "ozone" |
| Superalignment / conocimiento | 119 palabras (0) / 73 palabras (0) |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son internas del autor y se centran en slop y tool calling, no en capacidad general.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF `MXFP4_MOE` pesa 54,04 GiB, por lo que la inferencia completa requiere aproximadamente 56-60 GB de VRAM contando cache KV y overhead de contexto a 16.384 tokens.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), H100 (80 GB) o A100 (80 GB) para cargar el modelo completo en una sola tarjeta; el autor reporta 100-105 tk/s en la RTX PRO 6000 Blackwell con `-ngl 99 -c 16384 --flash-attn on`.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) sin descarga parcial a RAM, lo que degradaria severamente el rendimiento. No se documentan configuraciones multi-GPU ni offload.
- Opciones de despliegue: `llama-server` (requiere `llama.cpp >= b13584` por el soporte de la arquitectura `nemochonk`) con `--jinja` y `--flash-attn on`. No se mencionan vLLM, TGI, Ollama ni otras alternativas en la informacion disponible.
- Latencia y throughput: 100-105 tk/s de decodificacion en RTX PRO 6000 Blackwell segun el autor. No se reportan metricas de prefill ni de latencia por peticion.
- Nota de configuracion: mantener las etiquetas think activadas con `reasoning_effort: "low"` y `max_tokens >= 2048`; el autor advierte que con topes de 1.024 tokens o menos las escenas de rol multi-turno pueden truncarse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha (este) | 95B totales / 7B activos (MoE) | No disponible | 100-105 tk/s en RTX PRO 6000; 0-1 slop en pruebas internas | `mistral-5-ecosystem-open-weight-license` | GGUF MXFP4 (58 GB) y LoRA |
| Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster | 30B | No disponible | No disponible | No disponible | BF16, GGUF y LoRA |
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster | 12B | No disponible | No disponible | No disponible | BF16, GGUF y LoRA |
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster | E4B | No disponible | No disponible | No disponible | BF16, GGUF y LoRA |

Las alternativas de la misma constelacion (Beta, Gamma, Delta y Epsilon) comparten objetivo y metodologia pero usan bases distintas y de menor tamano, por lo que son las comparaciones naturales en terminos de calidad de rol y reduccion de slop, aunque no hay datos publicados de rendimiento para ellas en la informacion disponible. No se dispone de comparativas con modelos de rol de terceros.

## Limitaciones y advertencias

- Sesgo numerico documentado: el autor advierte que la base de 95B favorece fuertemente el numero 7 en la instruccion "elige un numero aleatorio menor que 10"; para tiradas de dados debe usarse un generador real o las llamadas a herramienta de Open Game Master.
- Riesgo de alucinacion: no se reportan evaluaciones de factualidad ni de conocimiento general; las pruebas publicadas miden slop y tool calling, no veracidad.
- Idiomas: no se documenta el conjunto de idiomas soportados. Las pruebas y la plantilla de chat estan orientadas al ingles.
- Etiquetas think: el autor indica que las escenas largas de rol pueden disparar bucles dentro de las etiquetas think, por lo que recomienda `max_tokens >= 2048` y no desactivar el razonamiento.
- Licencia: `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en el Hub). No se detallan en la informacion disponible las restricciones concretas de uso comercial, atribucion o redistribucion; deben consultarse antes de un despliegue en produccion.
- Contenido: el modelo es "uncensored" y esta orientado a rol adulto y fantasia oscura; no incluye filtros de seguridad, lo que traslada al operador la responsabilidad de moderacion.
- Compatibilidad: requiere `llama.cpp >= b13584`; versiones anteriores no reconocen la arquitectura `nemochonk`.
- Trazabilidad limitada: 85 descargas y 0 likes, sin pipeline declarado ni idiomas listados; el modelo no tiene evaluacion independiente.
- Datasets asociados con licencia `CC-BY-ND-4.0`, que prohibe obras derivadas si se reutilizan para reentrenar.
- La torre de vision quedo congelada durante el afinado y no se documenta su uso en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF
- LoRA Alpha: https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-LoRA
- Beta (BF16): https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- Beta (GGUF): https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
- Gamma (BF16): https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster
- Gamma (GGUF): https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF
- Delta (BF16): https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster
- Delta (GGUF): https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF
- Epsilon (BF16): https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster
- Epsilon (GGUF): https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Open Game Master: https://opengamemaster.com
- Repositorio Open Game Master: https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- Repositorio SillyTavern: https://github.com/SillyTavern/SillyTavern
