# yassermakram/franco-gemma-4-E2B-it-lora

## Resumen

Franco Gemma 4 E2B-it LoRA es un adaptador LoRA sobre el modelo base google/gemma-4-E2B-it, publicado por el usuario yassermakram. Su tarea es convertir texto escrito en Arabizi egipcio (Franco, es decir, arabe dialectal egipcio transcrito con caracteres latinos y digitos) a escritura arabe tal como la escribiria un hablante egipcio en un chat, preservando intactas las palabras inglesas reales, nombres de productos, clausulas completas en ingles, numeros, puntuacion, saltos de linea y cualquier texto arabe ya presente.

El adaptador se ha destilado a partir de Gemma 4 31B (gemma4:31b-it-q8_0) sobre 3.000 ejemplos verificados con ida y vuelta, y mejora al modelo base en +9,9 puntos porcentuales en la evaluacion del autor (81,9% a 91,8% con shots=0 y 4/4 saltos de linea), con un consumo de memoria inferior a 3 GiB y unos 0,14 segundos por mensaje corto.

Es relevante porque ataca un nicho poco cubierto, la normalizacion de texto Arabizi egipcio en local, y lo hace con un adaptador de apenas 0,3 GB de repositorio que puede ejecutarse en hardware de consumo mediante llama.cpp. Tiene un hermano mayor de mayor precision, franco-gemma-4-E4B-it-lora (95,8% a unos 4,7 GiB), recomendado cuando hay unos 5 GiB disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer text-decoder de gemma-4-E2B-it; 205 proyecciones lineales del decodificador de texto |
| Parametros totales | No disponible para el modelo base; 48.316.416 parametros entrenables en el adaptador (0,94%) |
| Parametros activos | No disponible (el modelo base no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se ofrece en F16 GGUF (unos 93 MB) y en safetensors PEFT; el base se uso en GGUF Q4_K_XL (QAT) |
| Idiomas soportados | Ar (egipcio/Arabizi) y En |
| Licencia | Other, nombre mitnc-1.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) y GGUF (franco-e2b-3k-lora-f16.gguf) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con r=32, lora_alpha=64, lora_dropout=0,05 y bias="none", aplicado exclusivamente a las 205 proyecciones lineales del decodificador de texto de gemma-4-E2B-it: q/k/v/o_proj y gate/up/down_proj a lo largo de 35 capas, excluyendo 20 capas con k_proj/v_proj compartidas. No se tocan las proyecciones de vision, audio, embeddings ni las proyecciones por capa. Los pesos base son unsloth/gemma-4-E2B-it (mirror en BF16 de google/gemma-4-E2B-it, Apache 2.0).

El conjunto de destilacion tiene 3.000 ejemplos con ida y vuelta verificada (2.850 de entrenamiento y 150 de validacion estratificada) generados por el profesor gemma4:31b-it-q8_0 con temperatura 0, preservacion de digitos ASCII y guia de digitos extendidos de Franco. Se reparte en cuatro bloques: A (1.044) tuits egipcios reales derivados del dataset MIT amgadhasan/arabic_tweets_dialects; B (1.185) chat sintetico en arabe con mezcla de terminos tecnicos, clausulas en ingles, arabe+Franco y mensajes multilinea; C (528) casos dificiles de Franco (digitos extendidos, prefijos/sufijos pegados, nombres propios y homografos/erratas); y D (243) turnos de continuacion de edicion en 4-shots. El filtrado de anti-fuga garantiza 0 solapamientos exactos, por subcadena o de 4-gramas (>=0,25) con los conjuntos de evaluacion y mensajes privados retenidos.

## Capacidades

- Transliteracion de Arabizi egipcio (Franco) a escritura arabe dialectal egipcia, preservando texto latino y numeros existentes.
- Preservacion de palabras y clausulas inglesas reales, nombres de productos y puntuacion.
- Conservacion de saltos de linea y formato multilinea.
- Conservacion de texto arabe ya presente en la entrada sin modificarlo.
- Soporte de edicion por continuacion (turnos 4-shot que respetan las ediciones manuales del usuario).
- Generacion de texto en arabe y en ingles, segun el modelo base gemma-4-E2B-it.
- Ajuste al estilo de chat egipcio (tuits y conversacion informal).
- Modo thinking del base desactivado en la evaluacion (enable_thinking=false); el adaptador no se ha entrenado para modo razonamiento.

## Casos de uso

- Normalizacion de chats local en escritorio: integrar el adaptador en el cliente franco (barmag/franco, Wayland) para convertir lo que un usuario egipcio escribe en Franco a arabe en tiempo real, con una latencia de 0,14 s por mensaje corto y menos de 3 GiB de memoria.
- Moderacion y analisis de contenido en Arabizi: los sistemas de moderacion entrenados para arabe pueden recibir el texto normalizado, mejorando la deteccion de terminos en dialecto egipcio que los filtros basados en escritura arabe no reconocen.
- Busqueda y recuperacion de informacion: normalizar mensajes de usuarios para hacer match contra indices de texto arabe, recuperando mensajes escritos en Franco sin perder los terminos en ingles.
- Atencion al cliente por mensajeria: transcribir consultas de clientes egipcios escritas en Franco a arabe para alimentar un motor de respuestas en arabe, manteniendo intactos los nombres de producto y las referencias en ingles.
- Preparacion de datasets de dialecto: como paso previo para anonimizar o curar corpus de redes sociales en Arabizi, con la preservacion de numeros y puntuacion necesaria para la curation y alineacion.
- Traduccion y subtitulado de chats para equipos no arabohablantes: normalizar a arabe y a continuacion traducir con un modelo mayor, lo que reduce errores de traduccion derivados del texto transliterado.
- Pipelinas de administracion de comunidades: procesar tuits y comentarios multilinea de usuarios egipcios para extraer temas y responder con formato intacto.

## Benchmarks y rendimiento

El autor publica una evaluacion con temperature=0, enable_thinking=false y el mismo prompt y scorer de franco, con set.json (24 frases cortas), set2.json (12 frases cortas) y set3.json (8 mensajes largos de 46 a 65 palabras, 4 multilinea). La memoria se mide como GTT en Vulkan con base Q4_K_XL QAT.

| Modelo | GTT | set.json (24) | set2.json (12) | set3.json (8, largos) | Total | Saltos de linea | Mediana corto / largo |
|---|---:|---|---|---|---|---|---|
| Base Gemma 4 E2B | 2,86 GiB | 9/24 · 82,6% (128/155) | 9/12 · 94,4% (68/72) | 0/8 · 79,0% (274/347) | 81,9% (470/574) | 3/4 | 0,12 s / 0,64 s |
| Distilled E2B 1K (shots=3) | 2,85 GiB | 15/24 · 91,0% (141/155) | 7/12 · 91,7% (66/72) | 0/8 · 88,8% (308/347) | 89,7% (515/574) | 4/4 | 0,14 s / 0,71 s |
| Distilled E2B 3K (shots=3) | ~2,9 GiB | 15/24 · 92,9% (144/155) | 9/12 · 95,8% (69/72) | 0/8 · 89,6% (311/347) | 91,3% (524/574) | 4/4 | 0,14 s / 0,76 s |
| Distilled E2B 3K (shots=0) | ~2,9 GiB | 16/24 · 93,5% (145/155) | 9/12 · 95,8% (69/72) | 0/8 · 90,2% (313/347) | 91,8% (527/574) | 4/4 | 0,14 s / 0,77 s |
| Base Gemma 4 E4B | 4,62 GiB | 18/24 · 94,2% (146/155) | 11/12 · 98,6% (71/72) | 1/8 · 93,4% (324/347) | 94,3% (541/574) | 4/4 | 0,23 s / 1,19 s |
| Distilled E4B 3K (shots=3) | 4,70 GiB | 22/24 · 98,7% (153/155) | 10/12 · 97,2% (70/72) | 1/8 · 94,2% (327/347) | 95,8% (550/574) | 4/4 | 0,26 s / 1,35 s |
| Gemma 4 26B-A4B (QAT Q4_K_XL) | ~14–16 GB | 22/24 · 98,7% (153/155) | 12/12 · 100,0% (72/72) | 1/8 · 95,1% (330/347) | 96,7% (555/574) | 4/4 | 0,26 s / 1,24 s |
| Gemma 4 31B-Q8 (profesor, Ollama) | 33,6 GiB | 23/24 · 99,4% (154/155) | 11/12 · 98,6% (71/72) | 0/8 · 95,4% (331/347) | 96,9% (556/574) | 4/4 | 2,62 s / 13,05 s |

El autor advierte de que 2,97 GiB se midio con la exportacion F32 anterior (185 MB) y que el LoRA F16 publicado (unos 93 MB) es algo menor. Las frases de evaluacion y respuestas de referencia son sinteticas, no logs reales a gran escala, por lo que las cifras son orientativas y varian uno o dos puntos entre ejecuciones.

## Requisitos de hardware

- VRAM/GTT estimada: unos 2,9 GiB con base Q4_K_XL QAT + LoRA F16, medido como GTT en Vulkan. El hermano E4B 3K necesita ~4,7 GiB.
- GPU recomendadas: el autor usa Vulkan/AMD; la inferencia se ejecuta con llama.cpp. No hay datos especificos de A100, H100 o RTX 4090 en la documentacion.
- Cabe en GPU de consumo: si, con menos de 3 GiB para el E2B; el E4B requiere unos 5 GiB.
- Despliegue: llama.cpp con el GGUF LoRA F16; PEFT para cargar adapter_model.safetensors sobre el base google/gemma-4-E2B-it.
- Latencia y throughput: mediana de 0,14 s en mensajes cortos y 0,76-0,77 s en mensajes largos (shots=3 y shots=0 respectivamente) para la configuracion E2B 3K; no se reporta throughput en tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros/adaptador | Contexto | Total (set 574) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Franco Gemma 4 E2B-it LoRA (este) | 48,3 M entrenables (0,94%) sobre E2B | no disponible | 91,8% (shots=0) | mitnc-1.0 | Hugging Face |
| Franco Gemma 4 E4B-it LoRA (hermano) | adaptador sobre E4B, GTT ~4,7 GiB | no disponible | 95,8% | no disponible | Hugging Face (yassermakram/franco-gemma-4-E4B-it-lora) |
| Base Gemma 4 E2B-it | base E2B sin adaptador | no disponible | 81,9% | Apache 2.0 (base) | Hugging Face (google/gemma-4-E2B-it) |
| Gemma 4 31B-Q8 (profesor) | 31B | no disponible | 96,9% | no disponible | Ollama (gemma4:31b-it-q8_0) |

## Limitaciones y advertencias

- La licencia es "other" con nombre mitnc-1.0; el autor incluye LICENSE, pero no se detallan restricciones de uso comercial en la informacion disponible. Revisar el archivo LICENSE antes de uso comercial.
- El base google/gemma-4-E2B-it esta bajo Apache 2.0; el mirror usado en entrenamiento, unsloth/gemma-4-E2B-it, tambien es Apache 2.0.
- Evaluacion con frases sinteticas generadas por IA, no con corpus real de chat; el propio autor indica que las cifras son orientativas y varian uno o dos puntos.
- Riesgo de alucinacion heredado de Gemma 4 E2B-it: mensajes ambiguos de Franco (homografos, erratas, digitos extendidos) pueden dar lugar a transliteraciones incorrectas; el bloque C de hard Egyptian cues aborda estos casos pero no los elimina.
- El adaptador se ha entrenado solo para Franco egipcio; no cubre otros dialectos arabes ni Arabizi de otras regiones.
- No se ha entrenado para modo thinking; en la evaluacion se desactiva (enable_thinking=false).
- No se han reportado capacidades multimodales en el adaptador: las proyecciones de vision y audio del base quedaron sin tocar.
- Rendimiento limitado por el modelo base de 2B: el hermano E4B y los modelos mayores obtienen puntuaciones superiores (95,8% y 96,9% frente a 91,8%).
- No hay datos publicados de longitud de contexto, cuantizaciones adicionales del adaptador ni throughput; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/yassermakram/franco-gemma-4-E2B-it-lora
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Hermano E4B: https://huggingface.co/yassermakram/franco-gemma-4-E4B-it-lora
- Proyecto franco: https://github.com/barmag/franco
- Dataset de tuits: https://huggingface.co/datasets/amgadhasan/arabic_tweets_dialects
- Mirror del base para entrenamiento: https://huggingface.co/unsloth/gemma-4-E2B-it
- Licencia: LICENSE del repositorio del adaptador
