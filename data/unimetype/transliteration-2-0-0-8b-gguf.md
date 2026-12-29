# UnimeType/Transliteration-2.0-0.8B-GGUF

## Resumen

UnimeType Transliteration 2.0 0.8B es un modelo de transliteracion para motores de entrada (IME) que convierte texto escrito en alfabeto latino o ASCII a la escritura nativa de doce idiomas, manteniendo intactos los terminos en ingles, las menciones con arroba, las URL, los fragmentos de codigo, las rutas de archivo, los numeros y los saltos de linea. Lo desarrolla UnimeType y esta afinado a partir de Qwen/Qwen3.5-0.8B en BF16. La version publicada aqui corresponde a la iteracion v2.6, con un total de 752.393.024 parametros y una distribucion en formato GGUF con cuantizaciones Q4_K_M y Q8_0.

El modelo resuelve un problema concreto de producto: permitir una unica distribucion de teclado ASCII limpia para atajos de una tecla en aplicaciones como Figma, Blender o el terminal, y convertir el texto romanizado a escritura nativa solo cuando el usuario lo solicita, sin cambiar de teclado entre aplicaciones ni a mitad de frase. Emplea el protocolo unimetype-convert-short-v3, que no consume tokens de system prompt y es compatible de forma directa con los clientes existentes de Transliteration-2.0.

Es relevante ahora porque la familia 2.0 se ha marcado como publicada y sustituida: el autor recomienda migrar a Transliteration-3.4-4B-GGUF para los doce idiomas o a Transliteration-3.5-zh-4B/9B-GGUF para chino e ingles, ademas de la variante ultra ligera Transliteration-3.0-0.8B-GGUF. Este repositorio se conserva para garantizar la reproducibilidad y la compatibilidad hacia atras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ajustado (base Qwen/Qwen3.5-0.8B); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4-bit k-quant) y Q8_0 (8-bit casi sin perdida) |
| Idiomas soportados | 12 idiomas / 13 modos de salida: chino (pinyin), japones (romaji natural y kana), hindi (hinglish), arabe (arabizi), ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano; la metadata de idiomas del Hub lista en, zh, ja, hi y ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; el repo ocupa 4.0 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino sobre Qwen/Qwen3.5-0.8B en precision BF16, empaquetado como GGUF. La model card no proporciona detalles de la arquitectura interna (numero de capas, dimension de atencion, tipo de mecanismo de atencion ni ventana de contexto), por lo que esos extremos quedan como no disponibles. La unica peculiaridad estructural documentada es el protocolo de conversion unimetype-convert-short-v3: un mensaje de usuario en JSON compacto de una sola linea con system prompt vacio, lo que elimina la sobrecarga de prefijo.

El apartado de entrenamiento tampoco detalla el volumen de tokens, la composicion del dataset ni si se emplearon RLHF, DPO u otras tecnicas de alineacion. Si se indica que la version v2.6 procede del conjunto de datos dataset_v5.1 y que amplia la cobertura de 4 idiomas (zh, ja, hi, ar) a 12 idiomas y 13 modos, incorporando recuperacion de erratas en escritura ciega. El modelo se presenta como un motor deterministico de transliteracion orientado a ejecucion local en dispositivo.

## Capacidades

- Transliteracion de texto romanizado a escritura nativa en 12 idiomas y 13 modos de salida, incluidos pinyin chino, romaji japones en variantes natural y kana, hinglish, arabizi, cirilico ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano.
- Preservacion de elementos que no deben traducirse: terminos en ingles intercalados, menciones con arroba, URL, fragmentos de codigo, rutas de archivo, numeros y saltos de linea.
- Recuperacion de erratas en escritura ciega (blind-typing typo recovery).
- Compatibilidad directa con clientes de Transliteration-2.0 mediante el protocolo unimetype-convert-short-v3 y system prompt vacio.
- Generacion de texto conversacional segun el pipeline declarado (text-generation), con el modelo base Qwen3.5-0.8B.
- Soporte de function calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Multilingue en 12 idiomas segun la model card; la metadata del Hub limita la lista declarada a en, zh, ja, hi y ar.

## Casos de uso

- Escritura multilingue con teclado unico en escritorio: el usuario mantiene una distribucion ASCII para atajos de una tecla en Figma, Blender o el terminal y convierte bajo demanda el texto romanizado a escritura nativa sin cambiar de teclado entre aplicaciones ni a mitad de frase.
- Entrada de texto en movil y navegador: el peso de 0.8B y las cuantizaciones Q4_K_M y Q8_0 permiten ejecucion local en dispositivos moviles y en WebAssembly, de modo que la transliteracion funciona sin conexion.
- Flujos de trabajo con LaTeX en Overleaf: los comandos ASCII se preservan intactos porque el modelo no altera fragmentos de codigo, rutas ni numeros, y solo convierte el texto romanizado que el usuario marque.
- Mensajeria multilingue en Slack, Mail, WhatsApp, WeChat o LINE: el modelo convierte el texto romanizado al idioma de destino manteniendo nombres de usuario, enlaces y terminos tecnicos en ingles sin modificar.
- Integracion en pipelines de procesamiento de texto: el protocolo JSON compacto con system prompt vacio y la salida determinista facilitan el procesado por lotes de cadenas romanizadas en servicios backend.
- Recuperacion de erratas en escritura rapida: la funcion de recuperacion de erratas en escritura ciega corrige transcripciones romanizadas inexactas antes de generar la escritura nativa, util en dictado o tecleo rapido.
- Evaluacion comparativa y reproducibilidad: al estar preservado el repositorio, sirve como referencia estable para reproducir resultados y comparar frente a las versiones 3.0, 3.4 y 3.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona de forma cualitativa cifras de versiones posteriores (por ejemplo, 74.0% y 197 ms para Transliteration-3.4-4B-GGUF y Transliteration-3.5-zh-4B-GGUF respectivamente), pero no se aportan metricas propias de esta version 2.0-0.8B.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.5 a 0.7 GB para el modelo de 0.8B, segun la propia model card, con Q4_K_M en el extremo inferior y Q8_0 en el superior.
- GPU recomendadas: no se especifican; al tratarse de un modelo de menos de 1 GB cabe en cualquier GPU consumer actual.
- Cabe en GPU consumer: si, en tarjetas como RTX 4090, RTX 3060 y modelos inferiores, y tambien en ejecucion en CPU.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (con Modelfiles publicados en el repositorio de GitHub del autor), mlx-lm en Apple Silicon con MLX 6-bit y navegadores mediante WebAssembly. Existe ademas una variante en Safetensors BF16 para PyTorch y vLLM.
- Latencia y throughput estimados: no disponibles para esta version concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transliteration-2.0-0.8B-GGUF (este) | 752.393.024 | no disponible | no disponible | Apache 2.0 | GGUF Q4_K_M y Q8_0; tambien MLX 6-bit y BF16 Safetensors |
| Transliteration-3.0-0.8B-GGUF | no disponible | no disponible | hasta +16 pp de precision ciega frente a la 2.0, segun la model card | Apache 2.0 | GGUF; variante ultra ligera de menos de 1 GB |
| Transliteration-3.4-4B-GGUF | no disponible | no disponible | 74.0% segun la model card, con la mitad de RAM que 3.0-9B | Apache 2.0 | GGUF; recomendada para 12 idiomas |
| Transliteration-3.5-zh-4B-GGUF | no disponible | no disponible | 197 ms segun la model card | Apache 2.0 | GGUF; orientada a chino e ingles |

## Limitaciones y advertencias

- Version sustituida: el autor marca explicitamente este lanzamiento como superseded y recomienda migrar a Transliteration-3.4-4B-GGUF, Transliteration-3.5-zh-4B/9B-GGUF o Transliteration-3.0-0.8B-GGUF. El repositorio se mantiene solo por compatibilidad y reproducibilidad.
- Cobertura de idiomas en metadata: la model card declara 12 idiomas, pero la metadata del Hub solo lista en, zh, ja, hi y ar, lo que puede afectar a filtros y descubrimiento automatico.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de error o alucinacion en esta version.
- Sesgos conocidos: no disponibles.
- Contexto: la longitud de contexto no esta documentada, lo que limita el diseno de integraciones que dependan de entradas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats de produccion: el modelo esta disenado para una tarea acotada (transliteracion con protocolo JSON concreto) y no debe asumirse como modelo conversational general pese al tag conversational; conviene validar la salida con el conjunto Smoke-60 del autor antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Toolkit de inferencia local y Modelfiles de Ollama (GitHub): https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Aplicacion de teclado UnimeType: https://unimetype.com/download
- Metodologia de evaluacion: https://unimetype.com/blog/how-we-evaluate-transliteration-models
- Version recomendada para 12 idiomas: https://huggingface.co/UnimeType/Transliteration-3.4-4B-GGUF
- Version para chino e ingles (rapida): https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-GGUF
- Version para chino e ingles (flagship): https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-GGUF
- Version ultra ligera: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF
- Coleccion Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Variante MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Variante BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B-Safetensors
- Sitio del autor: https://unimetype.com/
