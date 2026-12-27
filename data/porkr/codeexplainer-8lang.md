# porkr/CodeExplainer-8Lang

## Resumen

CodeExplainer-8Lang es un modelo encoder-decoder de tipo Mixture-of-Experts (MoE) desarrollado por el usuario porkr, entrenado desde inicialización aleatoria por completo (sin pesos preentrenados externos) y orientado a la explicación de código de forma local, offline y en dispositivo. Con 401,5 millones de parámetros totales y 129 millones activos por petición, destaca por ser un modelo pequeño de arquitectura mixta diseñado específicamente para generar una etiqueta de dominio breve y una explicación en inglés de bloques de código en ocho ecosistemas de lenguaje.

El modelo emplea un vocabulario BPE de 24.576 tokens preservando mayúsculas, RoPE, RMSNorm, activaciones SwiGLU y una cabeza de copia normalizada por espacios que enlaza los identificadores del código fuente con la explicación generada, evitando uniones artificiales de fragmentos BPE dentro de palabras. El enrutamiento MoE es determinista por lenguaje, lo que permite extraer ocho rebanadas densas ONNX sin operaciones Gather en tiempo de ejecución.

Su relevancia actual radica en el enfoque de despliegue: el paquete completo on-device se comprime un 70,4 % (de 2.296,6 MB a 677,1 MB / 645,7 MiB) mediante troncos compartidos en FP16 con deduplicación por contenido y expertos cuantizados en int8 por canal, con latencias de 94,3 ms (sin gating) y 107,0 ms (híbrido end-to-end) en CPU de Apple Silicon a p50 en caliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con Mixture-of-Experts (8 expertos por capa, enrutamiento Top-1 determinista por lenguaje, en encoder y decoder) |
| Parametros totales | 401.477.761 |
| Parametros activos | 128.979.073 por petición (rebanada activa 14E / 6D, 32,1 %) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 en troncos compartidos y wo-int8 por canal en expertos (ONNX); pesos PyTorch en safetensors |
| Idiomas soportados | Inglés (en) y código en 8 ecosistemas: JavaScript/TypeScript, Python, Rust, Go/C/C++/Java/Swift, SQL, Bash/Shell, HTML/XML/SVG y CSS/Config |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (rebanadas densas) |
| Vocabulario | BPE ByteLevel de 24.576 tokens preservando mayúsculas |
| Dimension de modelo | d_model = 576; 9 cabezas de atencion; d_ff = 1536 (shared encoder) y 2048 (FFN MoE y decoder) |
| Capas | 6 del encoder compartido + 8 del encoder MoE; 3 del decoder compartido + 3 del decoder MoE |
| Cabeza adicional | Space-Normalized CopyPointer (664.705 parametros) con puerta p_gen pointer-generator |
| Tamano del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder denso compartido con bloques MoE intercalados, sumando 14 capas de encoder y 6 de decoder en la rebanada activa. La atención usa RoPE, normalización RMSNorm y MLP SwiGLU; el decoder añade atención cruzada sobre la salida del encoder. Los embeddings y la cabeza LM no están atados, con un coste de 28,3 millones de parámetros. El vector de embeddings es de 576 dimensiones, y las FFN MoE operan con d_ff = 2048 por experto.

El enrutamiento es Top-1 determinista, seleccionado por `(language, file_extension, syntax_heuristics)` en lugar de por un router aprendido. Esto elimina la interferencia entre lenguajes que afectaba al modelo denso v3 de 130M (subir SQL y Rust hacía descender Python y Bash) y permite extraer ocho rebanadas `14E / 6D` densas y sin operaciones Gather con una diferencia numérica de 0,00e+00 frente al MoE completo en PyTorch. La cabeza `SpaceNormalizedCopyPointerHead` añade un mecanismo pointer-generator con puerta p_gen que enlaza identificadores del código fuente a la explicación generada y evita fragmentaciones BPE a mitad de palabra. La generación del badge de dominio usa decodificado restringido a 2–3 palabras (≤ 32 caracteres) antes del separador `||`.

El entrenamiento completo es desde inicialización aleatoria (origin="random", external_weights_loaded=false), sin pesos preentrenados externos y con coste 0 en APIs en la nube, ejecutado en una estación NVIDIA GB10. Existe una progresión documentada de 4 generaciones con escalado de tokens: v1 (0,46B), v2 (2,75B), v3 (5,9B) y la versión MoE de 8 lenguajes. La versión publicada incluye un checkpoint SFT (`model.safetensors`) y uno afinado con DPO (`dpo_8lang/`). No se dispone de detalle de composición del dataset ni de proporciones de RLHF más allá del DPO mencionado.

## Capacidades

- Generación de explicaciones en inglés de bloques de código en los 8 ecosistemas soportados.
- Emisión de un badge de dominio mediante decodificado restringido a 2–3 palabras (≤ 32 caracteres).
- Copia guiada de identificadores del código fuente mediante CopyPointer con normalización de espacios.
- Resumen de código (pipeline `summarization`) y encuadre en tareas de explicación y documentación.
- Selección determinista de experto por lenguaje, extensión y heurísticas sintácticas.
- Migración a ONNX con rebanadas densas sin Gather para despliegue on-device.
- Ejecución en CPU (Apple Silicon con onnxruntime a 2 hilos) sin GPU.
- No se documentan capacidades de tool calling, agentes, visión, audio ni un modo de razonamiento separado.

## Casos de uso

- Explicación interactiva en IDE: al resaltar un bloque de código en el editor, el modelo genera una etiqueta de dominio y una explicación en inglés en menos de 110 ms en Mac Apple Silicon, lo que viabiliza el uso dentro del fervor de `hover` o `quick info`.
- Documentación automática de repositories grandes: cargando únicamente la rebanada ONNX del lenguaje activo (requiere solo ~645,7 MiB en el paquete completo), se puede analizar código sin salida a red en un CI offline o en un contenedor aislado.
- Asistente local de code review: el modelo justifica bloques concretos y cita identificadores exactos del código fuente vía CopyPointer, lo que reduce las alucinaciones identificadoras; la variante con Confidence-Gated Hybrid baja la tasa de alucinación reportada al 3 %.
- Incorporación de nuevos desarrolladores en entornos con restricciones de datos: como la inferencia es 100 % offline y la licencia Apache 2.0 permite uso comercial sin restricciones, se puede desplegar en estaciones de trabajo sin enviar código a servicios externos.
- Análisis de SQL y scripts en herramientas de datos: en el benchmark cal-100 se reporta útil en un 46 % de los casos en modo un-gated, y la combinación híbrida logra un 98,9 % de victorias frente a la versión densa v3.0.7.
- Enseñanza y entrenamiento de junior developers: permite explicar fragmentos de Bash/Shell, Go, Rust o TypeScript con latencia de dos cifras de milisegundos, útil para herramientas de terminal o plugins de linters.
- Emparejamiento con la app de escritorio PorkiCoder: el modelo se distribuye como parte del bundle on-device del editor, con lazy loading por lenguaje para mantener el arranque ligero.

## Benchmarks y rendimiento

Evaluación documentada en el modelo sobre el conjunto `code_eval_cal_100` (100 selecciones discretas, 0 fugas por archivo/chunk/8-grama) con dos jueces ciegos independientes y desempate de posición.

| Variante | Total / Activos | Qwen útil | Qwen aluc. | Qwen vs v3.0.7 | Gemini aluc. | Gemini vs v3.0.7 | p50 Apple Silicon |
|---|---:|---:|---:|---:|---:|---:|---:|
| v3.0.7 (Regex AST + badge) | 75,2M / 75,2M | 4,0 % | 5,0 % | — | 4,0 % | — | 54,4 ms |
| v1: 75M MoE (10E/4D) | 136,3M / 75,2M | 7,0 % | 69,0 % | 67,7 % (44–21) | 87,0 % | 66,7 % (2–1) | 67,1 ms |
| v2: 97M (10E/8D) + CopyPointer | 97,1M / 97,1M | 34,0 % | 29,0 % | 93,9 % (77–5) | 47,0 % | 100,0 % (13–0) | 93,1 ms |
| v3: 130M (12E/10D) untied | 129,9M / 129,9M | 38,0 % | 19,0 % | 92,7 % (76–6) | — | — | 115,8 ms |
| 8-Lang MoE SFT (un-gated) | 401,5M / 129,0M | 46,0 % | 22,0 % | 92,0 % (80–7) | — | — | 94,3 ms |
| 8-Lang MoE DPO (un-gated) | 401,5M / 129,0M | 42,0 % | 22,0 % | 95,6 % (86–4) | — | — | 94,3 ms |
| Confidence-Gated Hybrid v2 | 401,5M / 129,0M | 26,0 % | 6,0 % | 98,9 % (87–1) | 3,0 % | 100,0 % (25–0) | 107,0 ms |

Enrutamiento por mejor rebanada por lenguaje (DPO para js_ts, go y bash_shell; SFT para python, rust, sql, html_markup y css_config) alcanza un 49,0 % de utilidad en modo standalone un-gated con 19,0 % de alucinación. La variante híbrida con puerta de confianza reduce la alucinación de Gemini 15,7× respecto a v2 (de 47,0 % a 3,0 %), por debajo del umbral de promoción del 5 %, con 0,0 % de alucinación en JS/TS, Rust/Go, Bash, selecciones a mitad de función y casos límite difíciles. El conjunto de reserva `code_eval_reserve_100` permanece sellado y sin abrir.

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle ONNX on-device completo ocupa 677,1 MB / 645,7 MiB en FP16 con expertos wo-int8; cargando una única rebanada de lenguaje (14E/6D) la huella es proporcional (del orden de decenas de MB), aunque el tamaño exacto por rebanada no está publicado.
- Recomendación de GPU: el modelo está diseñado principalmente para CPU. Para GPU, las cargas son bajas y cualquier tarjeta consumer reciente (RTX 3060 o superior) o integrada puede manejar la rebanada densa. No se publican recomendaciones de A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, previsiblemente en cualquier tarjeta con al menos 1–2 GB libres para la rebanada única y unos 3 GB para la versión completa en FP16/BF16.
- Opciones de despliegue: onnxruntime (principal runtime para on-device), PyTorch para la versión completa con safetensors. No se mencionan soporte oficial de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 94,3 ms p50 un-gated y 107,0 ms p50 híbrido e2e en CPU de Apple Silicon con onnxruntime a 2 hilos; 93,1 ms para v2 y 115,8 ms para v3. No se aportan cifras de throughput (tokens/s) ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Enfoque |
|---|---|---:|---|---|---|
| CodeExplainer-8Lang | 401,5M total / 129M activos | Encoder-decoder MoE, RoPE, SwiGLU, CopyPointer | no disponible | Apache 2.0 | Explicación de código en 8 lenguajes on-device |
| v3 denso 130M (mismo autor) | 130M / 130M | Transformer denso untied | no disponible | Apache 2.0 | Explicación de código, interferencia entre lenguajes |
| TabNamer-75M (mismo autor) | 75M | no disponible | no disponible | no disponible | Nombrado de pestañas de terminal (0 % pesos compartidos) |
| Otros modelos de explicación de código de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparativa técnica principal: frente a la generación v3 densa del mismo autor, la versión MoE de 8 lenguajes multiplica por más de 3 los parámetros totales pero mantiene los activos en 129,0M, eliminando la interferencia entre lenguajes y bajando la latencia p50 de 115,8 ms a 94,3 ms en unión con la cuantización. No se dispone de comparativas con modelos abiertos de terceros de tamaño o tarea equivalente (p. ej. CodeT5/StarCoder) en la información proporcionada.

## Limitaciones y advertencias

- Techo de generalización en dominio abierto: con 129M de parámetros activos, la calidad fuera de los 8 lenguajes y los patrones vistos en entrenamiento está acotada; el autor lo reconoce explícitamente.
- Riesgo de alucinación: 22 % en modo un-gated (SFT y DPO) y 6 % en SFT con gating Qwen; la propia model card recomienda la variante Confidence-Gated Hybrid, que baja al 3 % en el juez Gemini.
- Idiomas: solo inglés y código; no está entrenado para explicar en castellano u otros idiomas naturales.
- Contexto máximo: no se documenta, lo que limita el análisis de bloques muy grandes sin troceado previo.
- Licencia Apache 2.0 sin cláusulas adicionales; no se restringe el uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento (no documentada en la información disponible).
- Evaluación limitada: los benchmarks proceden de un conjunto propio (`cal-100`) con jueces automáticos; la reserva `reserve_100` no se ha abierto, por lo que la robustez real en dominios distintos no está verificada.
- Reproducibilidad: el entrenamiento se hizo en una única estación GB10; no se detalla el dataset ni el proceso exacto de DPO.
- No dispone de tool calling, agentes, visión ni audio; no es apto para tareas multimodales o de razonamiento multi-paso complejo.
- Cero descargas y cero likes en el Hub en el momento de la consulta; no hay evidencia de desplegado en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/porkr/CodeExplainer-8Lang
- Artículo de investigación: https://porkicoder.com/research/code-explainer-8lang-2026-12-26.html
- Aplicación de escritorio PorkiCoder: https://porkicoder.com
- Modelo hermano TabNamer-75M: https://huggingface.co/porkr/TabNamer-75M
