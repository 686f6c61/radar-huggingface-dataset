# sixletra/barong

## Resumen

Barong es un modelo de lenguaje decoder-only de 50,6 millones de parámetros (34,2 millones fuera de los embeddings) desarrollado por Sixletra, entrenado desde cero con arquitectura, código y tokenizador propios. Está especializado en traducción de frases entre balinés (escritura latina) e indonesio, en ambos sentidos. El checkpoint publicado es un modelo de prueba ("uji coba") afinado para traducción de una sola frase por llamada, no un modelo conversacional de propósito general.

El modelo se entrenó en una GPU de portátil y se distribuye con pesos en float32 (safetensors, 202 MB) y una cuantización GGUF Q8_0 (55 MB) para llama.cpp. Su relevancia radica en demostrar que un modelo de tamaño muy reducido, con receta propia y datos específicos, puede superar a modelos base mucho mayores (Qwen3-0.6B-Base, Gemma3-1B-pt) con prompting 5-shot en una tarea de traducción de bajos recursos como el balinés.

La ventana de contexto es de solo 1.024 tokens y el entrenamiento se hizo por frases (máximo 192 tokens por ejemplo). El autor advierte explícitamente que el modelo inventa contenido con frecuencia y que sus traducciones no han sido validadas por hablantes nativos, por lo que no debe usarse en servicios oficiales sin revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only, entrenada desde cero (código y tokenizador propios) |
| Parametros totales | 50.579.456 (50,6 M); 34,2 M fuera de embeddings |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens; entrenado por frase con máximo 192 tokens por ejemplo |
| Tipos de cuantizacion | float32 (safetensors) y GGUF Q8_0 |
| Idiomas soportados | balinés (ban, escritura latina) e indonesio (id) |
| Licencia | Apache-2.0 (pesos y código) |
| Formato de pesos | safetensors (float32, 202 MB) y GGUF Q8_0 (55 MB) |

## Arquitectura y entrenamiento

Barong es un transformer decoder-only de 50,6 millones de parámetros entrenado desde cero, sin partir de un modelo preexistente. El autor no detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset. El tokenizador es propio e incluye tokens de control de idioma (`<latin>` para balinés en escritura latina y `<id>` para indonesio), además de un token explícito para el salto de línea (`<0x0A>`).

El checkpoint publicado es un ajuste fino orientado a traducción de frases, con un formato de prompt fijo: `<s>` + token de idioma origen + frase + salto de línea + token de idioma destino. La generación termina en `</s>` o en el primer salto de línea. La receta de ajuste fino se seleccionó usando NusaX-MT test y las frases 1–300 de FLORES, reservando las frases 301–1012 de FLORES para la evaluación reportada. No se indica en la información disponible si se emplearon RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Traducción de frases balinés (latino) → indonesio e indonesio → balinés, una frase por llamada.
- Generación de texto condicionada por tokens de idioma explícitos.
- Decodificación greedy determinista con control de repetición (`no_repeat_ngram_size=4`).
- Inferencia en CPU mediante llama.cpp con el grafo `qwen3` (solo se reutiliza la topología de cómputo; los pesos y el tokenizador son propios).
- Carga en transformers 5.x con `trust_remote_code=True` (no compatible con transformers 4.x).
- No dispone de tool calling, function calling, modo agente, visión, audio ni modo de razonamiento extendido según la información disponible.
- Capacidades multilingües limitadas a los dos idiomas declarados (ban, id).

## Casos de uso

- Traducción de reseñas y opiniones de usuarios: NusaX-MT contiene reseñas cotidianas y Barong obtiene chrF++ 48,5 en ban→id, por lo que encaja en el preprocesado de opiniones en balinés para su análisis en indonesio.
- Preservación y digitalización de textos breves en balinés: traducción asistida de frases sueltas de documentos, carteles o subtítulos, con revisión humana posterior obligatoria.
- Herramienta de apoyo para aprendizaje de idiomas: generación de traducciones de referencia de frases cortas entre balinés e indonesio, siempre marcadas como salida automática no validada.
- Prototipado de pipelines de traducción de bajos recursos: el modelo cabe en 55 MB en Q8_0 y corre en CPU a 290–390 tokens/s, lo que permite iterar rápido en experimentos de traducción sin GPU.
- Filtrado y etiquetado de corpus: traducción masiva de frases balinesas a indonesio para clasificación o indexación, aceptando la tasa de error documentada.
- Despliegue en dispositivos de gama baja: al ocupar 55 MB en GGUF Q8_0 y ejecutarse en llama.cpp, puede integrarse en aplicaciones móviles o embebidas para traducción de frases puntuales sin conexión.
- Investigación sobre arquitecturas y tokenizadores propios: sirve como referencia reproducible (Apache-2.0) de un modelo entrenado desde cero en hardware modesto.

## Benchmarks y rendimiento

chrF++ (sacreBLEU, `word_order=2`), decodificación greedy con `no_repeat_ngram_size=4`. "Copiar fuente" es la línea base de devolver la frase de entrada sin cambios; Qwen3-0.6B-Base y Gemma3-1B-pt se evaluaron con 5 ejemplos (5-shot).

| Conjunto · dirección | Barong | Copiar fuente | Qwen3-0.6B-Base | Gemma3-1B-pt |
|---|---:|---:|---:|---:|
| FLORES-200 devtest 301–1012 · ban→id | **32,4** | 31,7 | 27,3 | 31,0 |
| FLORES-200 devtest 301–1012 · id→ban | 27,2 | **31,4** | 25,3 | 25,3 |
| NusaX-MT test · ban→id | **48,5** | 38,6 | 29,4 | 34,4 |
| NusaX-MT test · id→ban | 36,5 | **38,8** | 29,5 | 27,2 |

Notas del autor: en id→ban el modelo queda por debajo de simplemente copiar la fuente, sobre todo porque reescribe nombres, números y préstamos que deberían copiarse. En FLORES frases 1–300, con fuentes más parecidas a la referencia, Gemma3 supera a Barong en id→ban (29,0 frente a 24,3).

## Requisitos de hardware

- VRAM para inferencia: mínima; los pesos en float32 ocupan 202 MB y en GGUF Q8_0 unos 55 MB.
- GPU recomendadas: cualquier GPU consumer sirve; no se requiere A100 ni H100. Cabe en RTX 4090, RTX 3060 o incluso GPUs integradas.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU.
- Despliegue: transformers 5.x con `trust_remote_code=True` y PyTorch (probado con transformers 5.24.0.dev0 y PyTorch 2.14); llama.cpp con el GGUF Q8_0 (probado con el commit `9fde456`). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Rendimiento en CPU: aproximadamente 290–390 tokens/s en un Ryzen 7 5800H con 8 hilos usando llama.cpp.
- Latencia en GPU: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ban→id (FLORES) | id→ban (FLORES) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Barong | 50,6 M | 1.024 | 32,4 | 27,2 | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3-0.6B-Base | 0,6 B | no disponible | 27,3 (5-shot) | 25,3 (5-shot) | no disponible en la información | Hugging Face |
| Gemma3-1B-pt | 1 B | no disponible | 31,0 (5-shot) | 25,3 (5-shot) | no disponible en la información | Hugging Face |

Barong es entre 12 y 20 veces más pequeño que los comparadores y aun así obtiene mejores cifras en ban→id en FLORES y en NusaX-MT, aunque queda por debajo de la línea base de copiar la fuente en id→ban. Los comparadores son modelos base de propósito general evaluados con prompting 5-shot, no ajustados específicamente para esta tarea.

## Limitaciones y advertencias

- Modelo de prueba: el autor indica explícitamente que no debe usarse en servicios oficiales.
- Traducciones no validadas por hablantes nativos de balinés.
- Riesgo alto de invención de contenido ("suele inventar contenido", según el autor).
- En id→ban rinde por debajo de copiar la fuente (27,2 frente a 31,4 en FLORES; 36,5 frente a 38,8 en NusaX-MT), en parte por reescribir nombres, números y préstamos.
- Contexto muy corto (1.024 tokens) y entrenamiento por frase (máx. 192 tokens): no apto para documentos largos ni conversaciones multi-turno.
- Solo dos idiomas (balinés latino e indonesio); no cubre escritura balinesa nativa.
- Requiere transformers 5.x; no funciona con transformers 4.x.
- El GGUF usa el grafo `qwen3` de llama.cpp por compatibilidad de componentes; no es un modelo Qwen y el prompt debe pasarse sin plantilla de chat.
- Licencia Apache-2.0 permite uso comercial, pero la calidad actual hace imprescindible la revisión humana en producción.
- No se documentan sesgos concretos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sixletra/barong
- Informe técnico (PDF): https://github.com/SixletraResearch/barong/blob/main/paper/barong_technical_report.pdf
- Repositorio de código: https://github.com/SixletraResearch/barong
