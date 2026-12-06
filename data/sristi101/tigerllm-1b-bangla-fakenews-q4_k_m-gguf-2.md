# Sristi101/TigerLLM-1B-Bangla-FakeNews-Q4_K_M-GGUF

## Resumen

TigerLLM-1B-Bangla-FakeNews es un modelo de lenguaje de aproximadamente 1.000 millones de parametros (999.885.952 exactos segun los pesos en safetensors) afinado para la deteccion de noticias falsas en bengali. Lo desarrolla el autor independiente Sristi101 y parte de la familia Gemma 3, segun indican las etiquetas de la model card. El modelo se ha ajustado mediante LoRA (con Unsloth) sobre una base TigerLLM-1B y se distribuye en este repositorio en formato GGUF con cuantizacion Q4_K_M, lo que facilita su ejecucion en CPU y en hardware de consumo mediante llama.cpp.

La relevancia del modelo radica en su especializacion: aunque el pipeline declarado es text-generation, el ajuste esta orientado a una tarea de clasificacion binaria (noticia verdadera o falsa) en bengali, un idioma con relativamente pocos recursos en el ecosistema de modelos abiertos. El autor declara metricas muy altas en el conjunto BanglaFakeNews2025 (accuracy 0,97, Macro F1 0,97, MCC 0,94, AUC-ROC 0,9877), si bien dichas cifras no estan verificadas de forma independiente.

El repositorio tiene un tamano de 0,8 GB, esta bajo licencia CC-BY-4.0 y soporta los idiomas bengali (bn) e ingles (en). No registra descargas ni likes en el momento de la consulta, lo que sugiere un modelo reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Gemma 3 (ajustado con LoRA) |
| Parametros totales | 999.885.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server sugiere -c 2048) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | bengali (bn), ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (repo original en safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3, segun la etiqueta `gemma3` de la model card. Sobre esa base se aplico un ajuste fino con LoRA empleando Unsloth, partiendo del modelo `sristi101/TigerLLM-1B-Bangla-FakeNews`. El resultado se convirtio a formato GGUF mediante el espacio GGUF-my-repo de ggml.ai, con cuantizacion Q4_K_M.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset (mas alla del nombre BanglaFakeNews2025) ni sobre si se aplicaron tecnicas de RLHF o DPO. La tarea de ajuste es de clasificacion de noticias falsas en bengali, aunque el pipeline declarado sea text-generation, lo que indica que el modelo probablemente se usa generando una respuesta textual que codifica la etiqueta.

## Capacidades

- Clasificacion de noticias falsas en bengali (tarea principal del ajuste).
- Generacion de texto conversacional (pipeline text-generation).
- Comprension y generacion en bengali e ingles.
- Uso como modelo base para tareas de clasificacion textual en bengali.
- Ejecucion local mediante llama.cpp (CLI y servidor).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Verificacion de noticias en redacciones bengalies: el modelo puede clasificar titulares o cuerpos de noticia como veraces o falsos, integrandose en un flujo de revision previa a publicacion.
- Moderacion de contenido en redes sociales: filtrado automatico de publicaciones potencialmente falsas en bengali antes de su difusion masiva.
- Investigacion academica sobre desinformacion: uso como linea base para estudiar la deteccion de fake news en idiomas de bajos recursos.
- Herramientas de alfabetizacion mediatica: asistente que advierte al usuario sobre la fiabilidad de un texto en bengali.
- Despliegue en local con llama.cpp: al ser un GGUF Q4_K_M de menos de 1 GB, puede ejecutarse en portatiles sin GPU para tareas de clasificacion por lotes.
- Prototipado rapido de clasificadores bengalies: punto de partida para ajustes adicionales o para comparar con otros enfoques.
- Analisis de corpus periodisticos: procesamiento por lotes de grandes volumenes de texto en bengali para etiquetar automaticamente.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto BanglaFakeNews2025 (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Accuracy | 0,97 |
| Macro F1 | 0,97 |
| MCC | 0,94 |
| AUC-ROC | 0,9877 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cuantizacion Q4_K_M (el repo ocupa 0,8 GB).
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Despliegue recomendado: llama.cpp (CLI o llama-server), tal como indica la model card.
- Alternativas de despliegue: Ollama o cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera una inferencia rapida en CPU y practicamente instantanea en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, se trata de un modelo de ~1B parametros de la familia Gemma 3, especializado en bengali, con licencia CC-BY-4.0 y distribucion en GGUF. La comparacion cuantitativa con alternativas como modelos multilingues genericos o clasificadores especificos de fake news no esta disponible.

## Limitaciones y advertencias

- Las metricas declaradas (accuracy 0,97, F1 0,97, MCC 0,94, AUC-ROC 0,9877) no estan verificadas de forma independiente; deben tomarse con cautela.
- El modelo esta especializado en bengali; su rendimiento en otros idiomas, incluido el ingles, no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos, aunque la tarea sea de clasificacion.
- Posibles sesgos derivados del dataset BanglaFakeNews2025, cuya composicion no se detalla.
- El pipeline declarado (text-generation) no coincide con la tarea de clasificacion, lo que puede complicar la integracion en pipelines estandar de clasificacion.
- No se documenta la longitud de contexto soportada; el ejemplo de servidor usa 2048 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar los terminos de la licencia de Gemma 3 subyacente.
- Modelo con cero descargas y sin validacion de la comunidad; no recomendado para produccion critica sin evaluacion propia.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Sristi101/TigerLLM-1B-Bangla-FakeNews-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/sristi101/TigerLLM-1B-Bangla-FakeNews
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
