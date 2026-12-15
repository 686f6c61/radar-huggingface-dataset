# raahemnabeel/ornith-1.5-35b-a3b

## Resumen

Ornith-1.5-35B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por ornith-ai, con 35.000 millones de parámetros totales y 3.000 millones activos por token. El checkpoint publicado por el usuario raahemnabeel (raahemnabeel/ornith-1.5-35b-a3b) no es un modelo nuevo, sino un paquete de despliegue derivado del original ornith-ai/Ornith-1.5-35B-A3B, empaquetado con tt-model-manager 0.1.0 (esquema de manifiesto 5.1) para ejecutarse en hardware Tenstorrent (p100, p150, p150x2, p150x4, p300 y p300x2) mediante vLLM y una API compatible con OpenAI.

El modelo combina 40 capas que alternan Gated DeltaNet (atención lineal) con atención completa con compuertas, 256 expertos con top-8 más un experto compartido, y un codificador de visión. Soporta una ventana de contexto de 262.144 tokens, entrada de texto e imagen (texto solo en perfiles de un die), tool calling y hasta 32 usuarios concurrentes. Es un modelo de razonamiento que "piensa" antes de responder por defecto.

Su relevancia actual radica en que demuestra la viabilidad de servir un MoE de 35B con contexto de 256K en aceleradores Tenstorrent, con perfiles de servicio escalables desde un único p100 hasta cuatro dies, y con decodificación especulativa MTP activada en el perfil de un solo die.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas alternando Gated DeltaNet (atención lineal) y atención completa con compuertas; 256 expertos, top-8 más experto compartido; codificador de visión |
| Parámetros totales | 35B |
| Parámetros activos | 3B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Expertos enrutados en bfp4 en el perfil p150 (un die); pesos convertidos a menor precisión al cargar el servidor en el resto de perfiles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoint original de ornith-ai/Ornith-1.5-35B-A3B (revisión 10fbf86fed7ecee4a061f8b499a618f46001cac1); el paquete de despliegue usa manifiesto tt-model-manager 5.1 y contenedor Docker |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE híbrido de 40 capas que intercala Gated DeltaNet (una forma de atención lineal) con atención completa con compuertas. El MoE tiene 256 expertos, activando top-8 por token más un experto compartido, lo que da 3B parámetros activos sobre 35B totales. Incluye un codificador de visión para entrada de imágenes.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; la model card remite a la card original de ornith-ai/Ornith-1.5-35B-A3B. Como innovaciones técnicas destacables, el paquete de despliegue incorpora decodificación especulativa MTP en el perfil p150 (un die), prefix caching en los perfiles de dos y cuatro dies (con 32 o 16 puntos de reanudación de 2.048 tokens, usando 0,7 GiB del pool KV por die en cuatro dies), y separación de la salida de razonamiento mediante el parser qwen3.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activado por defecto; la salida de razonamiento se entrega en el campo `reasoning`, separada de `content`.
- Tool calling / function calling mediante el parser `qwen3_xml`; las peticiones con `tools` devuelven `tool_calls` y `finish_reason: tool_calls`.
- Entrada multimodal de imágenes: hasta 4 imágenes por petición como partes `image_url`, redimensionadas a un máximo de 4 MP en perfiles de dos y cuatro dies. En perfiles de un die solo texto. No acepta vídeo.
- Razonamiento multi-paso y uso en agentes (uso previsto: codificación agéntica y uso de herramientas).
- Contexto largo de 262.144 tokens con prefix caching en perfiles de dos y cuatro dies.
- Hasta 32 secuencias concurrentes (`max_num_seqs = 32`).
- API compatible con OpenAI: chat completions, completions y `/v1/models` en `http://127.0.0.1:20000/v1`.
- Muestreo en dispositivo con límite de `top_k` a 32; valores por defecto del checkpoint: temperature 1.0, top_p 0.95, top_k 20.
- Capacidades multilingües: no disponible.

## Casos de uso

- Codificación agéntica con uso de herramientas: el modelo está diseñado para flujos de agente que llaman a herramientas externas; el tool calling nativo (`qwen3_xml`) y la ventana de 262.144 tokens permiten mantener el contexto de un repositorio o una sesión de depuración larga sin truncar.
- Asistentes de chat y razonamiento sobre documentos extensos: el prefix caching reanuda prefills compartidos de 2.048 tokens o más, lo que reduce el coste de reenviar el mismo documento o prompt de sistema en conversaciones multi-turno.
- Análisis de imágenes en soporte técnico: hasta 4 imágenes por petición (máx. 4 MP) permiten adjuntar capturas de error, diagramas o fotos de producto en perfiles de dos y cuatro dies; útil para diagnóstico visual asistido.
- Evaluación de modelos de razonamiento en entornos de investigación: el modo thinking separado en `reasoning` facilita extraer y auditar la cadena de razonamiento sin mezclarla con la respuesta final, útil para benchmarks como GPQA-Diamond o LiveCodeBench.
- Despliegue en borde o entornos con aceleradores Tenstorrent: los perfiles p100, p150, p150x2, p150x4, p300 y p300x2 permiten elegir entre un solo die (texto, decodificación especulativa MTP) y cuatro dies (máxima velocidad, texto e imagen) según el presupuesto de hardware.
- Servicio multi-cliente con API OpenAI: con `max_num_seqs` de 32 y servidor compatible con OpenAI, se puede integrar directamente en aplicaciones existentes que ya consumen la API de OpenAI sin cambiar el cliente.
- Generación de código en pipelines de CI/CD: el tool calling y el contexto largo permiten pasar el diff completo y los resultados de tests como contexto para revisiones automáticas o generación de parches.

## Benchmarks y rendimiento

Resultados publicados en la model card del paquete, evaluados mediante la API de chat servida (perfil p300, thinking off, una muestra por pregunta, seed 42, temperature 0.6 / top_p 0.95 / top_k 20, lm-evaluation-harness). La columna de referencia es la card original de Ornith, medida con thinking on y su propio harness, por lo que no es directamente comparable.

| Eval | v1 | este paquete | referencia (card Ornith, thinking on) | prompts |
|---|---:|---:|---:|---:|
| GPQA-Diamond | — | 0.707 ±0.032 | 0.892 | 198 |
| GPQA-Diamond, primeras 40 preguntas | 0.775 | 0.675 ±0.074 | — | 40 |
| IFEval prompt-level strict | 0.76 | 0.82 ±0.038 | no reportado | 100 |
| LiveCodeBench v6 | 0.36 | 0.40 ±0.069 | no reportado | 50 |

La card menciona además una evaluación con thinking on (temperature 1.0 / top_p 0.95 / top_k 20, respuestas de 81.920 tokens, subconjuntos aleatorios fijos con seed 1234, una ejecución, perfil p300x2 sobre la revisión anterior 5cb20a8f1905), pero los valores numéricos de esa evaluación no aparecen en la información proporcionada.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent p100, p150, p150x2, p150x4, p300 y p300x2. No se indica soporte para GPU convencionales (A100, H100, RTX 4090) en la información disponible.
- Perfiles de servicio: `p300x2` (cuatro dies, texto e imagen, el más rápido), `p150x4` (equivalente a p300x2 en cuatro placas p150), `p300` (por defecto, dos dies, texto e imagen, ~60 % de la velocidad de cuatro dies en un usuario), `p150x2` (p300 en dos placas p150), `p150` (un die, solo texto, expertos enrutados en bfp4, decodificación especulativa MTP activada) y `p100` (p150 en una p100).
- Todos los perfiles: `max_num_seqs` de 32 y `max_model_len` de 262.144.
- VRAM estimada: no disponible (el despliegue es sobre hardware Tenstorrent, no GPU).
- Despliegue: vLLM con plugin de Tenstorrent, mediante `tt serve raahemnabeel/ornith-1.5-35b-a3b` (Tenstorrent CLI, requiere Docker) o `tt-model serve`. La primera arranque compila kernels para el dispositivo, lo que tarda varios minutos.
- Almacenamiento: el repo ocupa 22,1 GB; los pesos se descargan al caché de HF (no están en la imagen Docker).
- Latencia y throughput: no disponibles en cifras absolutas; solo la comparación relativa de que el perfil p300 rinde aproximadamente el 60 % de la velocidad de cuatro dies con un usuario.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única referencia interna es la versión anterior del propio paquete (v1) y la card original de ornith-ai/Ornith-1.5-35B-A3B, cuyos resultados aparecen en la tabla de benchmarks. Cualquier comparación con otros MoE de ~35B (por ejemplo, de la familia Qwen o Mixtral) requeriría datos que no están en la información disponible.

## Limitaciones y advertencias

- El paquete no modifica el checkpoint: los pesos de expertos se convierten a menor precisión al cargar el servidor, lo que puede afectar a la precisión respecto al modelo original.
- En el perfil de un die (p150, p100) no hay soporte de imagen: solo texto.
- No se acepta entrada de vídeo.
- El modo thinking está activado por defecto; si el presupuesto de `max_tokens` se agota dentro del razonamiento, el campo `content` queda vacío. Hay que asignar presupuestos de miles de tokens o desactivar thinking por petición con `"chat_template_kwargs": {"enable_thinking": false}`.
- `top_k` está limitado a 32 en el muestreo en dispositivo.
- La evaluación con thinking off muestra una caída notable en GPQA-Diamond (0,707 frente a 0,892 de la referencia con thinking on), aunque la comparación no es homogénea por diferencias de harness y configuración.
- Riesgo de alucinación y sesgos: no disponible (no hay información en la card).
- Idiomas soportados: no disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint base ornith-ai/Ornith-1.5-35B-A3B y de las dependencias (vLLM, plugin Tenstorrent, imagen Docker).
- El despliegue está atado a hardware Tenstorrent y a la toolchain `tt`/`tt-model`; no hay instrucciones para GPU convencional.
- El prefix caching consume 0,7 GiB del pool KV por die en el perfil de cuatro dies; se puede desactivar con `--no-enable-prefix-caching`.

## Enlaces

- Repositorio del paquete en Hugging Face: https://huggingface.co/raahemnabeel/ornith-1.5-35b-a3b
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
