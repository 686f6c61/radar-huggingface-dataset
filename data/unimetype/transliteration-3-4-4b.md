# UnimeType/Transliteration-3.4-4B

## Resumen

UnimeType Transliteration 3.4 · 4B es un modelo de transliteracion para teclados virtuales (IME) desarrollado por UnimeType, afinado a partir de Qwen/Qwen3.5-4B con entrenamiento supervisado de parametros completos y cuantizacion consciente del entrenamiento (QAT) de 6 bits. Su proposito es convertir texto escrito en sistemas romanizados (pinyin, romaji, hinglish, arabizi, greeklish, transliteracion rusa, vietnamita, etc.) al alfabeto nativo correspondiente, permitiendo un unico teclado universal para 12 idiomas sin cambiar de distribucion.

El modelo cubre 13 modos de entrada en 12 idiomas (chino, japones, hindi, arabe, ruso, griego, vietnamita, espanol, frances, portugues, aleman, italiano e ingles en linea) y esta distribuido en formato MLX de 6 bits (grupo 64) para ejecucion local en Apple Silicon, con un tamano de repositorio de 3.4 GB.

Su relevancia radica en que combina precision multilingue con despliegue en dispositivo: segun la model card, alcanza un 74.0% agregado en el benchmark interno de 12 idiomas (1,941 escenarios), superando a su version anterior 3.0-4B en +22.6 pp y al modelo 3.0-9B en +14.6 pp con la mitad de memoria. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen/Qwen3.5-4B); no disponible el detalle exacto de atencion ni si emplea capas recurrentes |
| Parametros totales | No disponibles de forma verificada; el recuento del Hub no esta verificado y la model card no lo confirma de forma explicita (la nomenclatura "4B" es indicativa) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit affine con group size 64 (este repositorio); existen variantes BF16 Safetensors y GGUF Q4_K_M / Q8_0 en repositorios hermanos |
| Idiomas soportados | zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); variantes adicionales en BF16 safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte del checkpoint nativo en BF16 de Qwen/Qwen3.5-4B y se somete a SFT de parametros completos seguido de un proceso de cuantizacion consciente del entrenamiento (QAT) de 6 bits con group size 64, orientado a conservar precision tras la cuantizacion y a reducir la huella de memoria en ejecucion local. La inferencia se apoya en una infraestructura cliente auxiliar denominada UMLT v1, que aporta rejillas (lattices) binarias compactas de palabras para ja, vi, el y hi con un total de 2.76 MiB.

Segun la model card, el entrenamiento y la evaluacion se realizaron sin solapamiento (leaks=0), con evaluacion determinista a temperatura 0 y sin tokens de system prompt, empleando el protocolo unimetype-convert-short-v3 y las pistas UMLT mencionadas. La model card describe un conjunto de 13 modos de transliteracion que combinan sistemas romanizados con ingles en linea, codigo, handles, URL y LaTeX. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Transliteracion multilingue de 13 modos en 12 idiomas: pinyin chino, romaji japones (natural y kana), hinglish, arabizi, transliteracion rusa, greeklish, vietnamita, espanol, frances, portugues, aleman e italiano.
- Mezcla de idioma nativo con ingles en linea, fragmentos de codigo, @handles, URL y expresiones LaTeX en una misma frase.
- Indicaciones de modo por idioma: soporte de variantes como phonetic (ruso, arabe, griego), UMLT (vietnamita, griego, hindi, japones), seg/v4 (chino) y kana (japones).
- Ejecucion en dispositivo (on-device) mediante MLX en Apple Silicon, orientada a latencias de teclado (nivel de milisegundos segun los datos de la model card).
- Generacion de texto conversacional por pipeline text-generation.
- No consta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Teclado IME universal en sistemas operativos de escritorio y moviles: el modelo permite escribir pinyin, romaji, hinglish, arabizi o greeklish en aplicaciones como mensajeria o editores sin cambiar de distribucion, unificando 12 idiomas en un solo recurso.
- Redaccion en movilidad con mezcla de idiomas: al admitir ingles en linea, codigo, @handles y URL dentro de la misma frase, es adecuado para chats, redes sociales y correo donde los usuarios alternan idiomas constantemente.
- Asistentes de accesibilidad y usuarios con teclados QWERTY: usuarios que no disponen de teclado nativo para su idioma objetivo pueden escribir en romanizacion y obtener texto en alfabeto local en tiempo real.
- Integracion en aplicaciones de mensajeria y editores web: la disponibilidad de variantes GGUF (Q4_K_M / Q8_0) y BF16 permite desplegarlo en backends o clientes con distintos presupuestos de memoria, y la licencia Apache 2.0 permite uso comercial.
- Aplicaciones educativas de idiomas: la transliteracion permitida en 12 idiomas sirve para ejercicios de escritura guiada (p. ej., introducir pinyin y comparar el resultado en caracteres) sin depender de servicios en la nube.
- Soporte a entradas en movil sin conexion: al ejecutarse en dispositivo con el runtime MLX y el paquete UMLT v1 (2.76 MiB), funciona en escenarios sin red, como entornos de privacidad elevada o zonas con conectividad limitada.
- Normalizacion de texto romantizado en pipelines de datos: util para convertir conjuntos de datos con transliteraciones (hinglish, arabizi, greeklish) al alfabeto nativo antes de alimentar modelos de analisis de texto o busqueda.

## Benchmarks y rendimiento

Resultados del benchmark interno product-v2 (1,941 escenarios / 2,342 variantes), evaluacion determinista a temperatura 0, sin tokens de system prompt y con pistas UMLT v1, en Apple M5 Pro con MLX 6-bit (g=64):

| Idioma | Escenarios | 3.0-4B | 3.0-9B | 3.4-4B (esta version) | Ganancia vs 3.0-4B | Ganancia vs 3.0-9B |
|---|---:|---:|---:|---:|---:|---:|
| Espanol | 97 | 79.4% | 82.5% | 90.7% | +11.3 pp | +8.2 pp |
| Frances | 97 | 83.5% | 89.7% | 90.7% | +7.2 pp | +1.0 pp |
| Ruso (+phonetic) | 141 | 70.9% | 73.0% | 90.1% | +19.2 pp | +17.1 pp |
| Portugues | 97 | 81.4% | 85.6% | 89.7% | +8.3 pp | +4.1 pp |
| Aleman | 97 | 82.5% | 88.7% | 88.7% | +6.2 pp | 0.0 pp |
| Italiano | 97 | 87.6% | 84.5% | 88.7% | +1.1 pp | +4.2 pp |
| Vietnamita (+UMLT) | 141 | 51.1% | 68.8% | 85.1% | +34.0 pp | +16.3 pp |
| Chino (+seg/v4) | 265 | 67.5% | 71.7% | 83.8% | +16.3 pp | +12.1 pp |
| Griego (+phon+UMLT) | 114 | 29.8% | 50.9% | 72.8% | +43.0 pp | +21.9 pp |
| Hindi (+UMLT) | 265 | 46.0% | 59.6% | 70.6% | +24.6 pp | +11.0 pp |
| Japones (+kana+UMLT) | 265 | 18.5% | 29.8% | 65.3% | +46.8 pp | +35.5 pp |
| Arabe (+phon) | 265 | 15.1% | 18.9% | 33.6% | +18.5 pp | +14.7 pp |
| **Total 12 idiomas** | **1,941** | **51.4%** | **59.4%** | **74.0%** | **+22.6 pp** | **+14.6 pp** |

La model card indica "0 / 2,342 damaged" en la evaluacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; los datos anteriores proceden del benchmark interno del autor y no son comparables con pruebas academicas.

## Requisitos de hardware

- Tamano del repositorio: 3.4 GB (MLX 6-bit, group size 64). La model card indica un rango de "~2.7–3.4 GB" de memoria para esta variante.
- Apple Silicon: entorno de referencia del autor (Apple M5 Pro con MLX 6-bit); el modelo esta publicado en formato MLX y se recomienda ejecutarlo en Mac con GPU integrada.
- Alternativas de formato: BF16 Safetensors (para PyTorch / vLLM) y GGUF Q4_K_M y Q8_0 (para llama.cpp / LM Studio / Ollama), en repositorios hermanos; los requisitos de VRAM de esas variantes no estan detallados en la informacion disponible.
- No se han publicado estimaciones de VRAM para GPU dedicadas (A100, H100, RTX 4090) ni requisitos especificos de memoria unificada.
- Opciones de despliegue: MLX (este repositorio), vLLM/TGI y PyTorch con la variante BF16 Safetensors, llama.cpp/Ollama/LM Studio con GGUF, y el "Local Runtime Toolkit & Ollama Modelfiles" del repositorio GitHub del autor.
- Latencia y throughput: no disponibles para esta version; la model card cita 197 ms P50 para un modelo diferente (3.5-zh-4B), no para el 3.4-4B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento 12 idiomas | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| **Transliteration 3.4-4B (esta version)** | ~4B (no verificado) | No disponible | 74.0% | Apache 2.0 | MLX 6-bit, BF16 Safetensors, GGUF Q4_K_M/Q8_0 |
| Transliteration 3.0-4B (generacion anterior) | ~4B (no verificado) | No disponible | 51.4% | No disponible en la informacion | MLX 6-bit, BF16, GGUF |
| Transliteration 3.0-9B (generacion anterior, mayor) | ~9B (no verificado) | No disponible | 59.4% | No disponible en la informacion | MLX 6-bit, BF16, GGUF |
| Transliteration 3.5-zh-4B (especialista zh+en) | ~4B (no verificado) | No disponible | 85.0% en stress60 (solo zh+en) | No disponible en la informacion | MLX 6-bit, BF16, GGUF |
| Transliteration 3.0-2B (ultraligero) | ~2B (no verificado) | No disponible | No disponible | No disponible en la informacion | MLX 6-bit, BF16, GGUF |

La comparativa se limita al ecosistema de modelos de UnimeType; no se dispone de datos oficiales de modelos de terceros equivalentes en la informacion proporcionada. Los modelos especialistas 3.5-zh ganan en precision para chino + ingles, pero solo cubren ese par de idiomas, mientras que 3.4-4B es el valor predeterminado universal para 12 idiomas.

## Limitaciones y advertencias

- El rendimiento depende de las pistas cliente UMLT v1 y del protocolo unimetype-convert-short-v3: los resultados de 74.0% no son directamente replicables sin esa infraestructura de preprocesado.
- Los benchmarks son internos del autor (product-v2), sin validacion independiente publicada ni comparacion con benchmarks academicos estandar.
- La precision en arabe (33.6%) y japones (65.3%) es notablemente inferior a la de idiomas europeos, por lo que no es recomendable como unico recurso para esos mercados sin evaluacion adicional.
- El tamaño de parametros no esta verificado en la ficha de Hugging Face; la etiqueta "4B" no debe tomarse como confirmacion.
- La longitud de contexto no esta documentada; entradas muy largas pueden exceder la ventana efectiva del modelo base.
- No se documentan sesgos especificos del modelo, pero al derivar de Qwen/Qwen3.5-4B hereda los sesgos de su base y de los datos de entrenamiento no descritos.
- Riesgo de alucinacion en transliteracion cuando la entrada romanizada es ambigua (por ejemplo, sin indicacion de modo phonetic/kana/seg), requiriendo la seleccion explicita de modo.
- Licencia Apache 2.0 permitida para uso comercial, con las obligaciones habituales de atribucion y redistribucion de la licencia.
- El formato publicado prioritario es MLX; para despliegue en servidores o GPUs NVIDIA es necesario usar las variantes BF16 o GGUF de repositorios hermanos, cuyos requisitos de memoria no estan documentados.
- Creado el 2026-12-29 con 0 descargas y 0 likes en el momento de la ficha: modelo muy reciente y con poca validacion externa.

## Enlaces

- Repositorio Hugging Face (esta version): https://huggingface.co/UnimeType/Transliteration-3.4-4B
- Variante BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-3.4-4B-Safetensors
- Variante GGUF Q4_K_M y Q8_0: https://huggingface.co/UnimeType/Transliteration-3.4-4B-GGUF
- Especialista zh+en 4B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Especialista zh+en 9B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Generacion anterior 3.0-2B: https://huggingface.co/UnimeType/Transliteration-3.0-2B
- Generacion anterior 3.0-0.8B: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Playground en Spaces: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Repositorio GitHub del runtime local y modelfiles de Ollama: https://github.com/UnimeType/transliteration
- Descarga de aplicaciones UnimeType: https://unimetype.com/download
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
