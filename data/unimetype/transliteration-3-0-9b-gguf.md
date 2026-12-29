# UnimeType/Transliteration-3.0-9B-GGUF

## Resumen

UnimeType Transliteration 3.0 9B es un modelo especializado en transliteracion on-device desarrollado por UnimeType y publicado en formato GGUF. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-9B (8.953.803.264 parametros) orientado a motores de metodos de entrada (IME): convierte texto introducido en alfabeto latino o ASCII (pinyin, romaji, hinglish, arabizi, cyrillic romanizado, greeklish, etc.) a la escritura nativa correspondiente en 12 idiomas.

El modelo resuelve un problema concreto: mantener un unico teclado ASCII limpio para shortcuts, comandos LaTeX, controles de videojuegos o flujos de terminal, y convertir in-place a script nativo solo cuando el usuario lo desea, sin cambiar de teclado. Su protocolo "unimetype-convert-short-v3" opera con 0 tokens de system prompt y soporta entrada desnuda o segmentada por silabas, con soporte opcional de lattice de bigramas.

Segun la model card del autor, en su suite ciega de 648 casos, la variante 4B de la familia 3.0 alcanza un 81.0% de acierto frente al 65.0% de la 2.0-4B, y la 9B alcanza un 43.9% en pinyin continuo sin espacios. La ficha corresponde a la release 3.0, marcada por el autor como "superseded" (sustituida por las versiones 3.4 y 3.5) pero mantenida publica por compatibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4-bit k-quant) y Q8_0 (8-bit near-lossless) |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); familia 3.0 tambien en BF16 Safetensors y MLX 6-bit en otros repos |

## Arquitectura y entrenamiento

El modelo parte del checkpoint no cuantizado BF16 de Qwen/Qwen3.5-9B y se somete a un SFT hibrido denominado por el autor "4-Way Capability-First Anti-Crutch". El entrenamiento mezcla cuatro representaciones: 47.5% entrada desnuda sin caracteres Hanzi (con segmentacion determinista por silabas, "seg"), 24.2% lattice ruidoso o en conflicto que fuerza override, y 28.3% lattice limpio de bigramas. El objetivo es que el modelo funcione de forma autonoma con recuperacion de errores de pinyin difuso (confusiones in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, u/u con dieresis, y swaps de teclas adyacentes como "zhegn" -> "正"), sin depender de un diccionario externo.

El protocolo "unimetype-convert-short-v3" elimina los tokens de system prompt y permite entrada bare o segmentada por silabas, con soporte opcional de lattice de bigramas. Mantiene intactos terminos en ingles, @handles, URLs, fragmentos de codigo, rutas de fichero, numeros y saltos de linea. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon fases de RLHF o DPO.

## Capacidades

- Transliteracion determinista a escritura nativa para pinyin chino, romaji japones (en modo natural y kana), hinglish hindi, arabizi arabe, rusos, griego, vietnamita, espanol, frances, portugues, aleman e italiano.
- Preservacion de terminos inline en ingles, @handles, URLs, code spans, rutas de fichero, numeros y saltos de linea.
- Funcionamiento autonomo sin diccionario externo, con recuperacion de errores tipicos de pinyin (confusiones in/ing, en/eng, etc. y swaps adyacentes).
- Soporte opcional de bigram word-lattice mediante el protocolo "unimetype-convert-short-v3".
- Compatibilidad con text-generation y endpoints conversacionales.
- 13 modos de salida sobre 12 idiomas (japones ofrece natural y kana).

## Casos de uso

- Teclado unificado en escritorio: un usuario mantiene layout ASCII puro para shortcuts en Figma o Blender, comandos en Overleaf y WASD en juegos, y translitera a chino, japones, hindi o arabe cuando lo necesita sin cambiar de teclado.
- Mensajeria multi-idioma en Slack, WhatsApp, WeChat o LINE: el modelo convierte pinyin, romaji o arabizi a script nativo in-place preservando enlaces, menciones y terminos tecnicos en ingles.
- Edicion de codigo y LaTeX: al operar solo cuando el usuario lo invoca, no interfiere con comandos LaTeX, rutas o codigo que se escriben en ASCII.
- Aplicaciones de accesibilidad y productividad en dispositivos sin conexion: el modelo corre completamente on-device en cuantizacion Q4_K_M (~5.7 GB) o Q8_0 (~7.5 GB), adecuado para portatiles y equipos sin acceso a la nube.
- Integracion en entornos con requisitos de privacidad: al ejecutarse localmente y no depender de APIs externas, encaja en flujos de entrada con datos sensibles.
- Traduccion y transcripcion asistida de texto romanizado: convierte grandes volumenes de pinyin, romaji o hinglish a su escritura nativa manteniendo consistencia determinista.
- Generacion de conjuntos de datos multilingues normalizados: normaliza entradas romanizadas de usuarios a script nativo preservando URLs, codigo y terminos en ingles.

## Benchmarks y rendimiento

Segun la model card del autor (suite ciega de 648 casos, zero-overlap), los resultados publicados para la familia 3.0 son:

| Prueba | 3.0-9B (este repo) | 3.0-4B | 2.0-4B | 3.0-0.8B | 2.0-9B | DeepSeek V4.1 Flash (cloud) |
|---|---|---|---|---|---|---|
| Suite ciega 648 casos | no disponible en la model card | 81.0% | 65.0% | 70.7% | 68.7% | no disponible |
| Holdout-Unspaced (pinyin continuo, 41 casos) | 43.9% | 41.5% | no disponible | no disponible | no disponible | 29.3% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo. Las latencias P50 en Apple M5 Pro indicadas por el autor son 471 ms para 3.0-9B, 173 ms para 3.0-4B, 106 ms para 3.0-2B y 67 ms para 3.0-0.8B en sus respectivas cuantizaciones MLX 6-bit.

## Requisitos de hardware

- VRAM/RAM estimada: ~5.7 GB para Q4_K_M y ~7.5 GB para Q8_0 (segun la propia model card).
- GPU recomendadas: no se detallan; el modelo esta pensado para inferencia local en Apple Silicon (MLX 6-bit, con P50 471 ms en M5 Pro), CPU y GPU consumer.
- Cabe en GPUs consumer de 8 GB (Q4_K_M) y de 10-12 GB (Q8_0).
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (la model card referencia Modelfiles y un toolkit de inferencia local en GitHub), y tambien BF16 Safetensors para PyTorch/vLLM en otro repo de la familia.
- Latencia y throughput: P50 471 ms en M5 Pro para la variante 9B (MLX 6-bit); no hay datos de throughput publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 3.0 9B (este repo) | ~8.95B | no disponible | 43.9% en Holdout-Unspaced; suite 648 casos no publicada para 9B | Apache 2.0 | GGUF en HF |
| UnimeType Transliteration 3.0 4B | ~4B | no disponible | 81.0% en suite 648 casos | Apache 2.0 | GGUF, BF16, MLX en HF |
| UnimeType Transliteration 3.4 4B (sucesora recomendada) | ~4B | no disponible | 74.0%, "0 damaged" (segun el banner del autor) | Apache 2.0 | GGUF en HF |
| UnimeType Transliteration 3.5-zh 4B / 9B | 4B / ~9B | no disponible | 3.5-zh 4B: 197 ms; 3.5-zh 9B: flagships, supera a DeepSeek V4.1 Flash (segun el autor) | Apache 2.0 | GGUF en HF |

No se detalla en la informacion disponible una comparativa con modelos comparables de otras familias (por ejemplo, motores IME propietarios o modelos Qwen originales para transliteracion).

## Limitaciones y advertencias

- Release marcada como "superseded": el propio autor recomienda migrar a Transliteration 3.4 4B para los 12 idiomas o a 3.5-zh 4B/9B para chino e ingles.
- El rendimiento en pinyin continuo sin espacios (43.9%) es notablemente inferior al de entrada segmentada; casos con alta confusion o errores tipicos requieren el modo lattice o la variante 4B/3.4.
- No se han publicado datos de contexto maximo, sesgos, tasas de alucinacion ni evaluaciones independientes.
- La model card solo reporta metricas propias del autor; no hay verificacion externa disponible.
- Licencia Apache 2.0: permite uso comercial, aunque conviene revisar los terminos de la familia Qwen base y del proyecto UnimeType.
- Aunque la ficha cubre 12 idiomas, la calidad puede variar considerablemente entre ellos; el autor no publica desglose por idioma en esta ficha.
- No hay informacion sobre comportamiento fuera de tarea (el modelo esta especializado en transliteracion; no debe usarse como LLM generalista sin verificar sus capacidades).

## Enlaces

- Hugging Face (este repo): https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF
- Repo BF16 Safetensors 9B: https://huggingface.co/UnimeType/Transliteration-3.0-9B-Safetensors
- Repo MLX 6-bit 9B: https://huggingface.co/UnimeType/Transliteration-3.0-9B
- Sucesora recomendada 3.4 4B: https://huggingface.co/UnimeType/Transliteration-3.4-4B-GGUF
- Sucesora recomendada 3.5-zh 4B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-GGUF
- Sucesora recomendada 3.5-zh 9B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-GGUF
- Repos de la familia 3.0 (0.8B): https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Repos de la familia 3.0 (2B): https://huggingface.co/UnimeType/Transliteration-3.0-2B
- Repos de la familia 3.0 (4B): https://huggingface.co/UnimeType/Transliteration-3.0-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- GitHub (toolkit local y Modelfiles): https://github.com/UnimeType/transliteration
- Playground: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Web oficial: https://unimetype.com/
