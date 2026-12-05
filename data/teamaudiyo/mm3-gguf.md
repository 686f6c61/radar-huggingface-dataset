# TeamAudiyo/MM3-GGUF

## Resumen

MM3-GGUF es un repositorio de cuantizaciones en formato GGUF del backbone diffusion transformer (DiT) de MiniMax-Music3, un modelo texto-a-música desarrollado por MiniMaxAI. El repositorio lo mantiene TeamAudiyo y su función es permitir ejecutar localmente el modelo original dentro de ComfyUI con requisitos de VRAM muy reducidos, gracias al nodo personalizado ComfyUI-GGUF.

El modelo base genera canciones completas de hasta cinco minutos en estéreo a 32 kHz a partir de dos entradas de condicionamiento: una letra estructurada con marcadores de sección y una descripción musical (género, BPM, tonalidad, instrumentación, tipo de voz). Los pesos cuantizados cubren únicamente el DiT; el text encoder y el VAE deben descargarse por separado desde el repositorio de Comfy-Org.

El dato de parámetros en safetensors del repositorio asciende a 2.457.073.817 (aproximadamente 2,46 mil millones), correspondientes al DiT cuantizado. El repositorio ocupa 14,2 GB e incluye seis variantes de cuantización, desde F16 (4,98 GB) hasta Q3_K_M (1,16 GB), lo que hace viable la inferencia en GPU de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) para generación de audio; el modelo completo incluye text encoder y VAE |
| Parámetros totales | 2.457.073.817 (DiT, según safetensors) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | No disponible (la generación de letras depende del text encoder y del prompt del usuario) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (DiT); text encoder en safetensors bf16 y VAE en safetensors |

## Arquitectura y entrenamiento

El repositorio cuantiza el backbone de difusión (DiT) de MiniMax-Music3. La generación sigue un esquema de difusión condicionada por dos señales textuales independientes: la letra con marcadores de sección (por ejemplo, `[Verse]`, `[Chorus]`) y una descripción musical estructurada con género, BPM, tonalidad, timbre vocal y arreglo instrumental. El audio resultante se decodifica a estéreo a 32 kHz mediante un VAE (denominado `dav` en el repositorio de Comfy-Org).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la documentación proporcionada. La innovación práctica del repositorio es la conversión a GGUF del DiT, que permite cargarlo con el nodo `Unet Loader (GGUF)` de ComfyUI-GGUF y reducir el consumo de VRAM entre tres y cuatro veces respecto a F16.

## Capacidades

- Generación texto-a-música de canciones completas de hasta cinco minutos.
- Salida de audio estéreo a 32 kHz.
- Control estructurado mediante letras con marcadores de sección (verso, estribillo, etc.).
- Control de estilo mediante descripción textual: género, BPM, tonalidad, instrumentación y tipo de voz.
- Generación de voces con indicaciones de timbre y armonías apiladas.
- Integración con ComfyUI mediante flujos de nodos (Unet Loader GGUF, cargador de text encoder y cargador de VAE).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Producción musical asistida en local: un compositor puede generar maquetas completas de hasta cinco minutos con estructura de secciones definida en la letra, sin depender de servicios en la nube y con licencia Apache-2.0.
- Banda sonora para vídeo y podcasts: la descripción musical permite fijar BPM y tonalidad para sincronizar con metraje o con un montaje concreto.
- Prototipado rápido en ComfyUI: integración en flujos de nodos existentes para iterar sobre variaciones de estilo sin salir del entorno gráfico.
- Generación de jingles y música de fondo para publicidad: el control de instrumentación y voz permite adaptar la pieza a un briefing concreto.
- Investigación en generación de audio: las cuantizaciones Q4_K_M y Q3_K_M permiten experimentar en GPU de 8-10 GB, facilitando la reproducibilidad en entornos académicos.
- Educación musical y demostraciones: creación de ejemplos con secciones marcadas para explicar estructura de canción, arreglo e instrumentación.
- Automatización de catálogos de audio: generación por lotes de pistas con parámetros controlados para bibliotecas de stock musical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada del DiT según cuantización: F16 4,98 GB, Q8_0 2,70 GB, Q6_K 2,12 GB, Q5_K_M 1,79 GB, Q4_K_M 1,49 GB y Q3_K_M 1,16 GB. A esta cifra hay que sumar la del text encoder y el VAE.
- GPU recomendadas: el autor indica Q4_K_M para configuraciones de 8-10 GB de VRAM y Q3_K_M para entornos de VRAM muy baja. Q8_0 se recomienda como opción casi sin pérdida.
- GPU de consumo: sí cabe en tarjetas de 8 GB o más con Q4_K_M o Q3_K_M; con Q8_0 se recomienda 12 GB o más para acomodar el resto de componentes.
- Despliegue: ComfyUI con la extensión ComfyUI-GGUF (nodo `Unet Loader (GGUF)`), más los cargadores estándar de text encoder y VAE. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que se trata de un modelo de difusión de audio y no de un LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MM3-GGUF (este repositorio) | 2,46 mil millones (DiT) | Canciones de hasta 5 min, 32 kHz estéreo | GGUF | Apache-2.0 | Hugging Face |
| MiniMaxAI/MiniMax-Music3 | No disponible | Canciones de hasta 5 min, 32 kHz estéreo | Safetensors | Apache-2.0 | Hugging Face |
| Comfy-Org/MiniMax-Music-3 | No disponible | Igual que el original | Safetensors (text encoder y VAE) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los GGUF solo sustituyen el DiT: sin el text encoder y el VAE de Comfy-Org el modelo no genera audio.
- Las cuantizaciones Q3_K_M y, en menor medida, Q4_K_M pueden introducir suavizado audible en la señal; el autor recomienda Q8_0 para máxima fidelidad.
- No hay información sobre sesgos del modelo base ni sobre la composición de su dataset de entrenamiento.
- Riesgo de alucinación musical: letras mal pronunciadas, secciones ignoradas o instrumentación que no coincide con la descripción; conviene revisar cada salida.
- La calidad de la generación depende en gran medida del text encoder y de la formulación del prompt; no se documentan idiomas soportados.
- El comando de descarga de la model card apunta a `chainlabs/MiniMax-Music3-GGUF`, distinto del ID del repositorio (`TeamAudiyo/MM3-GGUF`); verificar la ruta antes de usarlo.
- Licencia Apache-2.0 heredada del modelo original, que permite uso comercial, pero conviene revisar los términos del modelo base y de los componentes de Comfy-Org.
- Para producción se recomienda fijar versiones de ComfyUI y de ComfyUI-GGUF, ya que los cambios en los nodos pueden romper los flujos de trabajo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/TeamAudiyo/MM3-GGUF
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-Music3
- Repack de ComfyUI (text encoder y VAE): https://huggingface.co/Comfy-Org/MiniMax-Music-3
- Text encoders: https://huggingface.co/Comfy-Org/MiniMax-Music-3/tree/main/text_encoders
- VAE: https://huggingface.co/Comfy-Org/MiniMax-Music-3/tree/main/vae
- Extensión ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- Licencia Apache-2.0: https://huggingface.co/MiniMaxAI/MiniMax-Music3
