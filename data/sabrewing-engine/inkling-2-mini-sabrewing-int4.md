# sabrewing-engine/Inkling-2-Mini-sabrewing-int4

## Resumen

Inkling-2-Mini-sabrewing-int4 es un contenedor de pesos cuantizados a int4 del modelo de lenguaje Inkling-2-Mini, desarrollado originalmente por Thinking Machines. La versión que nos ocupa la publica sabrewing-engine y está empaquetada específicamente para el motor de inferencia en C sin dependencias del proyecto sabrewing. No es un checkpoint compatible con `transformers`: los tensores están empaquetados para el runtime `c/inkling2.c`, y se han eliminado las torres de visión y de predicción multi-token (MTP), conservando únicamente la torre de texto.

El modelo base es un transformer híbrido con arquitectura de mezcla de expertos (MoE) y un esquema de "looped transformer": 24 capas únicas que se ejecutan como 48 capas efectivas mediante tres pasadas sobre el bloque de capas 6 a 18. Cuenta con 25.800 millones de parámetros de texto, 128 expertos enrutados con top-8 y atención híbrida local/global. Esta versión int4 reduce el checkpoint original de 18,2 GiB (NVFP4/MXFP8 con visión) a 15,2 GiB de solo texto, con una residencia en RAM de aproximadamente 14,8 GB.

La relevancia de esta ficha radica en que demuestra una vía de despliegue de un MoE de gran tamaño en CPU sin GPU, con velocidades medidas de 5,35 tokens por segundo en decodificación sobre un Ryzen 9 7900. Es un caso práctico de cuantización agresiva combinada con un runtime especializado para hacer viable la inferencia local de modelos MoE de decenas de miles de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con looped transformer (24 capas únicas, 48 efectivas vía 3 pasadas sobre capas 6-18) |
| Parametros totales | 25,8 B (solo texto) |
| Parametros activos | ~2,0 B únicos / ~4,0 B efectivos (excluyendo embeddings) |
| Longitud de contexto | No disponible (ventana de atención local de 1024 tokens en 20 capas; 4 capas globales) |
| Tipos de cuantizacion | Int4 (expertos enrutados, U8 empaquetado + F32 por fila), bf16 (atención densa, embed/unembed), f32 (norms, convs, routers, sesgos) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor int4 propietario de sabrewing (no es safetensors ni GGUF; no cargable con `transformers`) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con 128 expertos enrutados y top-8, con dimensión oculta H=2304 y dimensión intermedia I=1152. El router es de tipo sigmoide con `route_scale=8.0` y `gate.bias`. La innovación estructural principal es el esquema de looped transformer: 24 capas únicas se ejecutan como 48 capas efectivas mediante tres pasadas sobre el bloque central de capas 6 a 18, con pesos compartidos y estado KV/conv por pasada. Incorpora controladores de bucle entre pasadas de rango 64 y residuales de bloque AttnRes.

La atención es híbrida: 20 capas con ventana deslizante local de 1024 tokens y 4 capas globales (índices 5, 11, 17 y 23), con sesgo de posición relativa aprendido y convoluciones causales cortas depthwise. Los detalles sobre el dataset de entrenamiento, número de tokens, composición y si hubo RLHF o DPO no están disponibles en la información proporcionada. La conversión a int4 se realizó con la herramienta `c/tools/convert_inkling2_int4.py --xbits 4`, decodificando las capas 0-19 desde NVFP4 y las capas 20-23 desde MXFP8, con de-intercalado de `w13_weight` en `[gate; up]`.

## Capacidades

- Generación de texto y conversación multi-turno, con soporte de modo "thinking" (etiquetas think) activable y desactivable, según las pruebas de humo del autor.
- Razonamiento de varios pasos mediante el esquema de looped transformer, que reutiliza el bloque central en tres pasadas.
- Mezcla de expertos con 128 expertos y top-8, lo que permite activar solo una fracción de los parámetros por token.
- Servidor compatible con APIs de OpenAI y Anthropic, más interfaz web de chat, según el quickstart del autor.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.
- No incluye visión ni predicción multi-token: esas torres se omitieron deliberadamente en este contenedor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en CPU sin GPU: el contenedor está diseñado para ejecutarse con el runtime sabrewing en un equipo de sobremesa con 16 GB de RAM, como demuestra la medición del autor con 14,8 GB de residencia. Adecuado para entornos sin acelerador gráfico.
- Servicio de chat autohospedado: el script `openai_server.py` expone una API compatible con OpenAI y Anthropic en `127.0.0.1:8000`, lo que permite integrar el modelo en aplicaciones existentes sin adaptadores personalizados.
- Prototipado de agentes conversacionales: el modo thinking activable permite alternar entre respuestas rápidas y razonamiento extendido según la tarea, útil en flujos de varios pasos.
- Evaluación de cuantización int4 en MoE: investigadores pueden comparar la calidad del contenedor int4 frente al checkpoint original NVFP4/MXFP8, aunque el autor advierte que la perplejidad formal aún no se ha medido.
- Despliegue en dispositivos de borde con CPU AVX-512: el binario se compila con `ARCH=native` y no requiere dependencias externas, lo que simplifica el empaquetado en entornos controlados.
- Investigación sobre looped transformers: la arquitectura con controladores de bucle entre pasadas y pesos compartidos es un objeto de estudio accesible gracias a este runtime de código abierto.

## Benchmarks y rendimiento

El autor reporta mediciones de velocidad en CPU, no benchmarks de calidad:

| Metrica | Valor |
|---|---|
| Carga del modelo | ~6,8 s |
| RSS cargado / en régimen estable | 14,5 GB / 14,8 GB |
| Velocidad de prefill | ~20,7 tok/s |
| Velocidad de decodificación | ~5,35 tok/s |
| Hardware de medida | Ryzen 9 7900 (12 núcleos, AVX-512), NVMe, solo CPU |
| Validación | Token-exacta frente a `transformers` (`Inkling2LoopForCausalLM` e `Inkling2ForCausalLM`) y oráculo de ida y vuelta NVFP4 → int4 |
| Perplejidad int4 vs NVFP4/MXFP8 | No medida formalmente |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; con `CUDA=1` los residentes bf16 pueden ubicarse en VRAM, pero no se especifica el consumo exacto.
- RAM: aproximadamente 14,8 GB en régimen estable, con 14,5 GB tras la carga.
- GPU recomendadas: no disponibles; el diseño está orientado a CPU.
- ¿Cabe en GPU de consumo? No se especifica; el contenedor está pensado para CPU con AVX-512.
- Opciones de despliegue: runtime sabrewing (`make inkling2 ARCH=native`, opcional `CUDA=1`), servidor `openai_server.py` con API OpenAI/Anthropic y UI web. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~20,7 tok/s en prefill y ~5,35 tok/s en decodificación sobre Ryzen 9 7900.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-sabrewing-int4 | 25,8 B totales / ~2-4 B activos | No disponible | Apache 2.0 | Contenedor int4 sabrewing | Hugging Face |
| thinkingmachines/Inkling-2-Mini | 25,8 B totales / ~2-4 B activos | No disponible | No disponible | NVFP4/MXFP8 (multimodal) | Hugging Face |
| Alternativas MoE de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un checkpoint de `transformers`: `AutoModel.from_pretrained` no lo cargará; requiere el runtime sabrewing.
- Solo torre de texto: sin visión ni predicción multi-token, lo que limita casos de uso multimodales.
- Solo inglés: la etiqueta de idioma es `en`; no hay soporte multilingüe declarado.
- Calidad de la cuantización int4 no validada formalmente: el autor indica que la perplejidad frente al checkpoint original no se ha medido.
- Ventana de contexto no documentada: aunque hay capas locales de 1024 tokens y 4 capas globales, la longitud máxima efectiva no se especifica.
- Rendimiento en CPU modesto: ~5,35 tok/s en decodificación puede ser insuficiente para aplicaciones interactivas de baja latencia.
- Dependencia de AVX-512 para el rendimiento medido; en CPUs sin esta extensión el throughput podría degradarse.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y su procedencia deben verificarse por separado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los riesgos habituales de los modelos de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/sabrewing-engine/Inkling-2-Mini-sabrewing-int4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del runtime: https://github.com/Schneewolf-Labs/sabrewing
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
