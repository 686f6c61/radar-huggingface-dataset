# roman220220/LFM3-VL-2B-GGUF-jang-imatrix

## Resumen

LFM3-VL-2B-GGUF-jang-imatrix es una cuantizacion GGUF del modelo vision-lenguaje LFM3-VL-2B de Liquid AI, publicada por el usuario roman220220. El modelo original combina un decodificador LFM3 de clase 1.7B con un codificador visual de 14 capas que procesa parches de 16 px con convoluciones 3x3 con compuerta y atencion, fusionando bloques de 2x2 parches en un unico token. El decodificador emplea una arquitectura "tri-hibrida": convoluciones cortas con compuerta en 13 de sus 24 capas, atencion GQA completa en 6 capas y atencion de ventana deslizante de 256 tokens en 5 capas, cada capa de atencion con una compuerta de salida por cabeza.

La relevancia de esta publicacion concreta reside en su receta de cuantizacion: frente a un `Q4_K_M` estandar, aplica una matriz de importancia (imatrix) calculada con `llama-imatrix` sobre 200 fragmentos del corpus `calibration_datav3` de bartowski (codigo, prosa, hechos, multilingue) y una asignacion de precision mixta denominada JANG. Las 11 capas de atencion y los embeddings ligados se mantienen en `Q8_0`, las proyecciones de entrada y salida de las 13 capas de convolucion corta en `Q6_K`, y el feed-forward en el preset base `Q4_K_M`. El resultado ocupa 1,28 GB para el decodificador mas 0,20 GB para el `mmproj` del codificador visual, con una divergencia KL respecto a F16 de 0,046 en wikitext y 0,035 en codigo, aproximadamente un tercio de la que presenta el `Q4_K_M` oficial de Liquid AI (0,138 y 0,105).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador LFM3 "tri-hibrido" (convoluciones cortas con compuerta, atencion GQA completa y atencion de ventana deslizante de 256 tokens) + codificador visual de 14 capas |
| Parametros totales | 1.728.801.600 (metadatos del Hub); decodificador de clase 1.7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las capas de atencion deslizante usan ventana de 256 tokens) |
| Tipos de cuantizacion | GGUF con precision mixta JANG: `Q8_0` (atencion y embeddings), `Q6_K` (proyecciones de convolucion corta), `Q4_K_M` (feed-forward); `mmproj` en `Q8_0`; tensores pequenos en F16/F32 |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp / Ollama) + archivo `mmproj` separado para vision |

## Arquitectura y entrenamiento

El decodificador es un transformer hibrido de 24 capas que alterna tres mecanismos: 13 capas de convolucion corta con compuerta (`shortconv.in_proj`/`out_proj`), 6 capas de atencion GQA completa y 5 capas de atencion de ventana deslizante limitada a 256 tokens. Cada capa de atencion incorpora una compuerta de salida por cabeza. Los embeddings de tokens estan ligados a la cabeza de salida. El codificador visual consta de 14 capas con convoluciones 3x3 con compuerta y atencion sobre parches de 16 px, con fusion de bloques 2x2 de parches en un solo token antes de proyectar al espacio del decodificador.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion se genero con `llama.cpp` en el commit `08c00f2` (15 de diciembre de 2026) sobre una GPU L40S, usando `llama-imatrix` con 200 fragmentos de `calibration_datav3.txt`. La innovacion tecnica destacable es la asignacion de precision por tipo de tensor (JANG-mixed) combinada con imatrix, que reduce la divergencia KL a un tercio de la del `Q4_K_M` oficial con solo un 16 % mas de tamano.

## Capacidades

- Generacion de texto conversacional a partir de imagenes (pipeline `image-text-to-text`).
- Comprension visual: lectura de numeros, identificacion de colores y descripcion de contenido en imagenes.
- Razonamiento multimodal de un solo turno o multiturno segun la plantilla de chat del modelo.
- Soporte de plantilla de chat via `--jinja` en llama.cpp; el autor advierte de que las etiquetas think o los tokens de tool calling pueden filtrarse como texto plano en Ollama porque no existe un renderizador/parser dedicado de LFM3.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para esta cuantizacion.

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo procesa una imagen junto con un prompt de texto y devuelve una descripcion; con 1,48 GB totales cabe en equipos sin GPU dedicada y permite catalogar fotos o capturas sin enviar datos a la nube.
- Extraccion de informacion de documentos escaneados: preguntas del tipo "que numero aparece en la imagen" o "de que color es el elemento X" funcionan con decodificacion greedy, util para digitalizar formularios o tickets en flujos internos.
- Asistente visual para accesibilidad: integrado en una aplicacion de escritorio via `llama-server`, puede responder preguntas sobre el contenido de la pantalla o de una foto adjunta en tiempo real.
- Verificacion visual en pipelines de control de calidad: el modelo puede comprobar si una imagen contiene un objeto o color esperado antes de continuar un proceso, con la ventaja de que la inferencia es completamente local.
- Prototipado de agentes multimodales: al exponer una API compatible con OpenAI mediante `llama-server --jinja`, se puede conectar a frameworks de agentes para experimentar con razonamiento sobre imagenes sin coste de API.
- Educacion y demos de vision-lenguaje: su tamano reducido (1,28 GB de decodificador) lo hace adecuado para talleres y pruebas en portatiles con CPU, usando `llama-mtmd-cli` para consultas puntuales sobre imagenes.
- Chat de texto en Ollama: el `Modelfile` incluido con los parametros de muestreo de Liquid AI (temperatura 0,1, top_k 50, penalizacion de repeticion 1,1) esta probado para texto, aunque para imagenes el autor recomienda llama.cpp.

## Benchmarks y rendimiento

| Modelo | Tamano | KLD wikitext | KLD codigo | PPL wikitext |
|---|---|---|---|---|
| F16 | 3,47 GB | 0 | 0 | 93,30 ± 3,60 |
| Este modelo, Q4_K_M jang + imatrix | 1,28 GB | 0,046 | 0,035 | 93,99 ± 3,62 |
| Misma receta sin imatrix | 1,28 GB | 0,055 | 0,041 | No disponible |
| Liquid AI `LFM3-VL-2B-Q4_K_M.gguf` | 1,10 GB | 0,138 | 0,105 | 98,44 ± 3,79 |
| Liquid AI `LFM3-VL-2B-QAD-Q4_0.gguf` | 1,05 GB | No disponible | No disponible | 94,39 ± 3,64 |

Las mediciones se realizaron con `llama-perplexity` sobre 40 fragmentos de 512 tokens, midiendo la divergencia KL de la distribucion del siguiente token respecto a F16 en el test de wikitext-2 y en codigo Python reservado. El autor senala que la perplejidad en wikitext de un modelo de vision es alta porque el decodificador esta ajustado para responder sobre imagenes, no para continuar prosa. Prueba visual cualitativa: ante un circulo rojo dibujado con el numero 47 y la pregunta "What number is written in the image, and what colour is the circle?", la respuesta con decodificacion greedy fue "The image shows the number 47 in black, and the circle is red."

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en total (1,28 GB de decodificador + 0,20 GB de `mmproj` en `Q8_0`), mas la memoria del contexto KV.
- GPU recomendadas: el autor genero la cuantizacion en una L40S, pero por tamano el modelo es apto para GPUs consumer; puede ejecutarse en CPU pura, CUDA o Vulkan.
- Cabe en GPU consumer: si, en cualquier GPU con 2 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050 en adelante); tambien en Apple Silicon mediante el hermano MLX.
- Opciones de despliegue: `llama-server` y `llama-mtmd-cli` de llama.cpp (requiere una build con soporte LFM3-VL y `--jinja`), Ollama con el `Modelfile` incluido (solo texto probado), y LLMTray en macOS con la variante MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD vs F16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (LFM3-VL-2B GGUF jang + imatrix) | 1,73B | No disponible (ventana deslizante 256 en 5 capas) | 0,046 wikitext / 0,035 codigo | lfm1.0 | GGUF en Hugging Face |
| Liquid AI LFM3-VL-2B Q4_K_M | 1,73B | No disponible | 0,138 / 0,105 | lfm1.0 | GGUF oficial |
| Liquid AI LFM3-VL-2B QAD Q4_0 | 1,73B | No disponible | No disponible | lfm1.0 | GGUF oficial, 1,05 GB |
| roman220220 LFM3-VL-2B-gptq-mlx-jang | 1,73B | No disponible | No disponible | lfm1.0 | Variante MLX/GPTQ para Apple Silicon |

No se dispone de datos de benchmarks de otros modelos de vision-lenguaje de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base esta ajustado para responder sobre imagenes; su perplejidad en texto puro es alta (93,30 en wikitext en F16), por lo que no es adecuado como modelo de continuacion de prosa.
- Sesgos conocidos: no disponibles; el autor remite a la model card del modelo base para el alcance y las limitaciones, que aplican sin cambios.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de 2B, cabe esperar errores en tareas visuales complejas.
- En Ollama no existe un renderizador/parser dedicado de LFM3: las etiquetas think y los tokens de tool calling pueden aparecer como texto plano. Para uso con imagenes o con tool calling se recomienda llama.cpp con `--jinja`.
- La licencia lfm1.0 (etiquetada como `other` en el Hub) puede imponer restricciones para uso comercial; debe revisarse el archivo `LICENSE` del modelo base antes de desplegarlo en produccion.
- La cuantizacion JANG no es GPTQ: la correccion de GPTQ esta calibrada para una rejilla concreta que no se traslada a los k-quants de llama.cpp; no debe asumirse equivalencia con la variante MLX/GPTQ.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente de los resultados reportados por el autor.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/roman220220/LFM3-VL-2B-GGUF-jang-imatrix
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Variante MLX/GPTQ del mismo autor: https://huggingface.co/roman220220/LFM3-VL-2B-gptq-mlx-jang
- Pipeline de cuantizacion: https://github.com/rromenskyi/quant-ternary
- LLMTray (aplicacion local de IA para macOS de IPSupport): https://www.ipsupport.us/llmtray/
- Repositorio de LLMTray: https://github.com/ipsupport-llc/llmtray
- Web de IPSupport: https://www.ipsupport.us
