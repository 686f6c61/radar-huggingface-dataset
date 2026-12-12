# UnimeType/Transliteration-4.3-2B-Safetensors

## Resumen
UnimeType Transliteration 4.3 2B es un modelo de generacion de texto especializado en transliteracion, desarrollado por UnimeType como motor de metodo de entrada (IME) para ejecucion local en dispositivo. Se construye como un fine-tuning del modelo base Qwen/Qwen3.5-2B, conservando su arquitectura transformer densa y su tokenizador, pero reorientando la tarea hacia la conversion determinista de texto romanizado o ASCII a escritura nativa en 12 idiomas y 13 modos de salida (pinyin chino, romaji japones, hinglish, arabizi, cirilico, griego, vietnamita, espanol, frances, portugues, aleman e italiano).

El modelo resuelve un problema concreto de usabilidad: permitir escribir en un teclado ASCII limpio y convertir el texto en el lugar solo cuando el usuario lo desee, sin cambiar de distribucion de teclado ni perder atajos de una sola tecla en editores, juegos o terminales. Frente a la version 3.0 de la familia, esta entrega corresponde a la revision 4.3 y mantiene el tier compacto de 2B, pensado para portatiles y equipos de escritorio con poca RAM.

Con 1.881.825.088 parametros reales en safetensors y un repositorio de 3,8 GB en BF16, es un modelo pequeno que prioriza latencia baja y precision en una tarea acotada. Su licencia Apache 2.0 y su formato estandar de transformers lo hacen facil de integrar en pipelines existentes sin dependencias propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-2B, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 safetensors en este repositorio; la familia publica variantes GGUF Q4_K_M y Q8_0 y MLX 6-bit |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-2B, un transformer denso de aproximadamente 1,88 mil millones de parametros, y se ajusta mediante SFT con el protocolo propietario `unimetype-convert-short-v3`. La model card describe un entrenamiento "capability-first anti-crutch" con una representacion balanceada de cuatro vias: un 47,5 % de casos sin caracteres Hanzi (entrada romanizada pura o segmentacion silabica determinista), un 24,2 % de ejemplos con lattice ruidoso o conflictivo para forzar la resistencia a candidatos erroneos, y un 28,3 % de lattice Bigram limpio. El objetivo es que el modelo funcione de forma autonoma sin diccionario externo y que, cuando se le proporcione un lattice opcional, pueda aprovecharlo o corregirlo segun el contexto.

La plantilla de chat incorpora de forma incondicional las etiquetas think vacias en `chat_template.jinja`, de modo que el modelo emite texto convertido desde el primer token y no consume latencia en cadena de pensamiento. El entrenamiento incluye datos de code-switching tecnico real, contexto circundante bidireccional, lexicon personal y tareas de reconversion con salidas rechazadas, orientados a preservar terminos en ingles, handles, URLs, rutas de archivo, numeros y saltos de linea durante la conversion.

## Capacidades
- Transliteracion determinista de texto romanizado a escritura nativa en 12 idiomas y 13 modos de salida.
- Conversion de pinyin chino con recuperacion de errores tipicos (`in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`) y de intercambios de teclas adyacentes.
- Romaji japones en modo natural y modo kana.
- Hinglish a devanagari, arabizi a arabe, cirilico, griego, vietnamita y transliteracion para espanol, frances, portugues, aleman e italiano.
- Preservacion de terminos en ingles, `@handles`, URLs, fragmentos de codigo, rutas de archivo, numeros y saltos de linea.
- Soporte opcional de lattice Bigram externo para aumentar el recall de homofonos, con capacidad de sobrescribir candidatos enganosos usando contexto.
- Modo de lexicon personal con resistencia a distractores.
- Generacion de texto conversacional heredada del modelo base, aunque no es el foco del ajuste.
- No se documenta soporte de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso
- Teclado IME de escritorio: integrado en la aplicacion UnimeType para macOS, Windows y Linux, convierte pinyin o romaji en el lugar mientras el usuario mantiene una distribucion ASCII limpia y sus atajos de una sola tecla.
- Entrada en movil y ChromeOS: el tier 2B cabe en memoria de portatiles y dispositivos compactos, lo que permite transliteracion local sin enviar pulsaciones a la nube.
- Flujos de trabajo en IDE y terminal: al preservar rutas, comandos y fragmentos de codigo, el modelo puede convertir comentarios o cadenas localizadas sin romper la sintaxis del codigo circundante.
- Mensajeria multilingue: en aplicaciones como Slack, WhatsApp, WeChat o LINE, permite alternar entre ingles y escritura nativa dentro de la misma frase conservando handles y enlaces.
- Procesamiento por lotes de romanizacion: en pipelines de normalizacion de datos, convierte grandes volumenes de texto hinglish, arabizi o pinyin a su script nativo con bajo coste computacional.
- Investigacion en IME y transliteracion: sirve como punto de partida para estudiar recuperacion de errores tipograficos, lattice de homofonos y transliteracion code-switched en entornos academicos.
- Asistentes de escritura locales: puede incrustarse en editores de texto o correctores para ofrecer sugerencias de script nativo sin conexion.

## Benchmarks y rendimiento
La model card de la familia 3.0 reporta resultados sobre una suite ciega de 648 casos sin solapamiento y sobre el conjunto Holdout-Unspaced 41, pero no se proporcionan cifras especificas para esta revision 4.3 en la informacion disponible.

| Modelo | Suite ciega 648 casos | Holdout-Unspaced 41 | Latencia P50 (M5 Pro) |
|---|---|---|---|
| Transliteration-3.0-4B | 81,0 % (MLX 6-bit 80,7 %) | 41,5 % | 173 ms |
| Transliteration-3.0-0.8B | 70,7 % | no disponible | no disponible |
| Transliteration-2.0-4B | 65,0 % | no disponible | no disponible |
| Transliteration-2.0-9B | 68,7 % | no disponible | no disponible |
| DeepSeek V4.1 Flash (nube) | no disponible | 29,3 % | no disponible |
| Transliteration-4.3-2B | no disponible | no disponible | no disponible |

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda reservar 4-5 GB.
- VRAM estimada en cuantizacion: la familia publica GGUF Q4_K_M y Q8_0 para el tier 2B, lo que reduce el peso a rangos aproximados de 1,4-2,1 GB segun la model card.
- GPU recomendadas: cualquier GPU consumer con al menos 6 GB de VRAM para BF16 (RTX 3060, RTX 4060, RTX 4090) y GPUs de datacenter como A100 o H100 para despliegues por lotes.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas en BF16 y en tarjetas con 3-4 GB usando GGUF Q4_K_M.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama, LM Studio y MLX en Apple Silicon. El repositorio incluye compatibilidad con endpoints.
- Latencia y throughput: la model card reporta P50 de 106 ms para el tier 2B en MLX 6-bit sobre Apple M5 Pro; no se documentan cifras de throughput para esta revision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 2B | 1,88 B | no disponible | Transliteracion IME 12 idiomas | Apache 2.0 | Hugging Face, safetensors |
| UnimeType Transliteration 3.0 4B | no disponible | no disponible | Transliteracion IME, tier superior | Apache 2.0 | Hugging Face, MLX, safetensors, GGUF |
| UnimeType Transliteration 3.0 0.8B | no disponible | no disponible | Transliteracion IME, tier edge | Apache 2.0 | Hugging Face, MLX, safetensors, GGUF |
| Qwen3.5-2B (base) | ~2 B | no disponible | Generacion de texto general | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables para esta revision 4.3 frente a modelos de transliteracion de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo esta especializado en transliteracion; su rendimiento en generacion de texto general puede degradarse respecto al Qwen3.5-2B original.
- No se documentan sesgos especificos, pero al derivar de un modelo base multilingue puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion en entradas ambiguas o fuera de distribucion, especialmente en pinyin continuo sin espacios, donde la precision reportada es baja (43,9 % en el tier 9B de la familia 3.0).
- La longitud de contexto no esta documentada; no se debe asumir la ventana del modelo base sin verificacion.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar los terminos de la aplicacion UnimeType y del modelo base Qwen3.5-2B para despliegues de producto.
- La plantilla de chat fuerza etiquetas think vacias; integraciones que esperen modo de razonamiento explicito pueden requerir ajustes.
- El rendimiento en produccion depende del lattice opcional y del lexicon personal; sin ellos, la recuperacion de homofonos es mas limitada.

## Enlaces
- Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-2B-Safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio GitHub: https://github.com/UnimeType/transliteration
- Playground: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicacion: https://unimetype.com/download
- Sitio web: https://unimetype.com/
