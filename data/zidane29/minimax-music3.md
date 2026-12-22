# Zidane29/MiniMax-Music3

## Resumen

MiniMax Music 3 es un modelo de generacion de musica texto-a-audio desarrollado por MiniMax, publicado en el repositorio de Hugging Face `Zidane29/MiniMax-Music3` como espejo o copia de terceros. El modelo genera canciones completas de hasta cinco minutos de duracion a partir de letras y una descripcion musical detallada, produciendo audio estereo WAV de 32 kHz y 16 bits.

Su arquitectura es hibrida y jerarquica: combina un LLM global de 8B parametros (inicializado desde Qwen3-8B) que modela la estructura musical de largo alcance, un LLM local de 0.6B que predice los codebooks acusticos residuales, y un modulo de sintesis continua basado en Flow Matching (2.4B) y un decoder Flow-VAE (123M). El resultado es un sistema capaz de mantener coherencia tematica, ritmica y de identidad vocal a lo largo de secuencias largas.

Es relevante porque aborda uno de los problemas abiertos de la generacion musical: la coherencia estructural en canciones largas con secciones diferenciadas (intro, verso, estribillo, puente, outro), algo que los modelos de audio corto no resuelven. El repositorio ocupa 57,3 GB en safetensors y esta etiquetado con la libreria diffusers y el pipeline `text-to-audio`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida jerarquica: Global LLM (8B) + Local LLM (0.6B) + Flow Matching (2.4B) + Flow-VAE decoder (123M) |
| Parametros totales | No disponible de forma agregada; componentes conocidos: 8B + 0.6B + 2.4B + 123M |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la ficha; la model card enlaza a un archivo LICENSE en el repo oficial MiniMaxAI/MiniMax-Music3 |
| Formato de pesos | safetensors (repositorio de 57,3 GB) |
| Frecuencia de salida | 32 kHz, 16 bits, estereo WAV |
| Duracion maxima | Hasta 5 minutos de cancion completa |
| Tokenizer musical | RVQ de 8 capas: 1 codebook semantico de 16.384 entradas + 7 codebooks acusticos de 1.024 entradas cada uno |

## Arquitectura y entrenamiento

El modelo separa el modelado musical global del modelado acustico local mediante una arquitectura autorregresiva jerarquica. El Global LLM (8B), inicializado desde Qwen3-8B, predice el primer codebook RVQ fotograma a fotograma y captura la progresion semantica y estructural de la cancion. Durante el entrenamiento, sus capas de embedding y salida se adaptan primero a tokens musicales semanticos. El Local LLM (0.6B) predice los siete codebooks acusticos restantes dentro de cada fotograma, restaurando el detalle acustico fino. Ambos LLM se entrenan conjuntamente para modelar todos los codebooks RVQ.

La sintesis de audio no decodifica solo a partir de tokens RVQ discretos: fusiona los estados ocultos finales del Global LLM y del Local LLM, preservando informacion acustica continua para la articulacion vocal, la textura instrumental y la continuidad temporal. Esa fusion alimenta un modulo de Flow Matching de 2.4B que produce un latente Flow-VAE, decodificado por un Flow-VAE de 123M hasta audio estereo de 32 kHz. La arquitectura Flow-VAE esta adaptada de MiniMax Speech y reentrenada para el rango dinamico y las caracteristicas espectrales de la musica.

El tokenizer de entrenamiento emplea ocho capas de Residual Vector Quantization: el primer codebook semantico tiene 16.384 entradas y captura la semantica y estructura musical; los siete codebooks acusticos restantes tienen 1.024 entradas cada uno y representan el detalle acustico residual. El entrenamiento optimiza primero el codebook semantico y despues entrena conjuntamente las ocho capas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de musica a partir de texto: crea canciones completas de hasta cinco minutos condicionadas por letras y descripcion musical.
- Control de estructura por secciones: acepta etiquetas explicitas como `[Intro]`, `[Verse]`, `[Pre-Chorus]`, `[Chorus]`, `[Post-Chorus]`, `[Bridge]`, `[Instrumental]`, `[Solo]` y `[Outro]`.
- Control musical fino mediante Structured Caption en tres bloques: metadatos globales (genero, subgenero, BPM, tonalidad, escala, progresion emocional, escenario de escucha, perfil de produccion), detalles vocales (genero vocal, timbre, estilo interpretativo, armonias, coros, efectos) y arreglos (instrumentos principales y secundarios, evolucion por seccion, groove, bajo, percusion, texturas, efectos espaciales).
- Coherencia de largo alcance: mantiene tema musical, ritmo, identidad vocal y progresion de arreglos a lo largo de secuencias largas.
- Voces expresivas: sintetiza voces cantadas con articulacion y expresividad.
- Salida de audio estereo a 32 kHz y 16 bits en formato WAV.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo de pensamiento.

## Casos de uso

- Composicion de canciones completas para maquetas: un artista o productor introduce letras con etiquetas de seccion y una descripcion musical estructurada para obtener una maqueta de hasta cinco minutos con intro, versos, estribillo y outro, util para validar arreglos antes de entrar en estudio.
- Generacion de musica de fondo con estructura: para videos, podcasts o videojuegos se puede describir el estilo, BPM y progresion emocional y obtener pistas con secciones diferenciadas, aprovechando la coherencia de largo alcance del modelo.
- Prototipado rapido de identidad vocal: el bloque de Vocal Details permite especificar genero vocal, timbre, armonias y efectos, lo que sirve para explorar distintas direcciones vocales sobre una misma letra.
- Produccion de jingles y piezas publicitarias: la duracion configurable y el control de BPM, tonalidad y perfil de produccion permiten ajustar la pieza a la duracion y el tono de una campana concreta.
- Investigacion en generacion musical: el modelo expone una arquitectura hibrida LLM + Flow Matching + Flow-VAE documentada, util como referencia para estudiar modelado jerarquico de audio y RVQ.
- Educacion musical y demostraciones: la demo publica y la posibilidad de generar variaciones sobre una misma descripcion facilitan mostrar como cambia el resultado al modificar instrumentacion, groove o progresion emocional.
- Generacion de versiones instrumentales o solos: las etiquetas `[Instrumental]` y `[Solo]` permiten pedir secciones sin voz o con solo instrumental dentro de una cancion completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio de pesos ocupa 57,3 GB en safetensors, lo que da una cota inferior del almacenamiento necesario; la VRAM de inferencia depende de la precision y del componente que se cargue, datos no disponibles.
- Componentes conocidos: Global LLM de 8B, Local LLM de 0.6B, Flow Matching de 2.4B y Flow-VAE de 123M. En precision de 16 bits, solo el Global LLM de 8B requiere del orden de 16 GB de VRAM para los pesos, a lo que se suman el resto de modulos y las activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de los componentes, un despliegue completo en 16 bits no cabe en GPU de consumo de 24 GB sin cuantizacion o descarga secuencial de modulos.
- Cabe en GPU de consumo: no disponible; no se documentan opciones de cuantizacion.
- Opciones de despliegue: la model card etiqueta el modelo con `diffusers` y `sglang-omni`, y el pipeline es `text-to-audio`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. La comparativa se limita a los datos verificables de esta ficha.

| Modelo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax Music 3 (Zidane29/MiniMax-Music3) | 8B + 0.6B + 2.4B + 123M | Hasta 5 minutos de audio | No disponible en la ficha | Hugging Face, repo de 57,3 GB |
| Alternativas de generacion musical texto-a-audio | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia no aparece en la ficha de Hugging Face; la model card enlaza a un archivo LICENSE en el repositorio oficial MiniMaxAI/MiniMax-Music3. Antes de cualquier uso comercial hay que consultar esa licencia, que no se ha podido verificar en la informacion disponible.
- El repositorio `Zidane29/MiniMax-Music3` es una publicacion de un tercero (8 descargas, 0 likes) y no el repositorio oficial de MiniMax; conviene contrastar la integridad de los pesos con el repositorio oficial.
- No se documentan idiomas soportados; el comportamiento con letras en castellano no esta verificado.
- No se documentan sesgos conocidos ni tasas de alucinacion, aunque al ser un modelo generativo de audio puede producir letras mal articuladas o secciones que no respetan las etiquetas solicitadas.
- La duracion maxima documentada es de cinco minutos; no hay datos sobre el comportamiento mas alla de ese limite.
- No se documentan tipos de cuantizacion, lo que dificulta el despliegue en hardware con VRAM limitada.
- El tamano del repositorio (57,3 GB) implica requisitos de almacenamiento y de ancho de banda considerables para descarga y carga en memoria.
- No hay informacion sobre latencia, throughput ni coste computacional de la inferencia, datos criticos para valorar su uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Zidane29/MiniMax-Music3
- Repositorio oficial en Hugging Face: https://huggingface.co/MiniMaxAI
- Licencia en el repositorio oficial: https://huggingface.co/MiniMaxAI/MiniMax-Music3/blob/main/LICENSE
- Repositorio en GitHub: https://github.com/MiniMax-AI/MiniMax-Music3
- Demo: https://minimax-ai.github.io/music3-demo/
- Web de MiniMax: https://www.minimax.io
- Documentacion de la API: https://platform.minimax.io/docs/guides/text-generation
- MiniMax Agent: https://agent.minimax.io/
- Organizacion en ModelScope: https://modelscope.cn/organization/minimax
- Contacto / FAQ: https://platform.minimaxi.com/docs/faq/contact-us
- Discord: https://discord.com/invite/DPC4AHFCBw
