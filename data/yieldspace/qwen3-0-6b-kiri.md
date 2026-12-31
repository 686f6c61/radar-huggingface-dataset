# yieldspace/qwen3-0.6b-kiri

## Resumen

`yieldspace/qwen3-0.6b-kiri` es un paquete de ejecución (bundle) del modelo Qwen3-0.6B de Alibaba Qwen, cuantizado y empaquetado por el autor yieldspace en el formato Multi-Function Graph IR v2 del runtime propio `kiri-runtime`. No es un modelo entrenado desde cero: se deriva directamente de `Qwen/Qwen3-0.6B` y conserva su tokenizador Byte-Level BPE y su licencia Apache-2.0.

Su relevancia está en el enfoque de despliegue, no en la arquitectura: el bundle está pensado para ejecución sin asignación dinámica de memoria (zero-allocation) tanto en navegadores web mediante Core WebGPU y WASM32+SIMD128 sin importaciones, como en entornos nativos en C/C++20, Rust y Python. El grafo define un paso de decodificación (`decode_step`) con longitud máxima de secuencia de 512 tokens, RoPE dinámico y caché KV con estado.

El repositorio ocupa 0,3 GB e incluye el grafo `kiri_graph.json`, los pesos cuantizados en `model.safetensors` (~309 MB) con vocabulario ligado deduplicado y el `tokenizer.json` estándar de Qwen3. No registra descargas ni likes en el Hub en la fecha de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-0.6B, empaquetado como grafo Multi-Function Graph IR v2 (kiri-runtime) |
| Parametros totales | 304.133.120 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_seq_len=512` en el grafo de decodificacion) |
| Tipos de cuantizacion | 8-bit (tag `8-bit`); pesos en `model.safetensors` (~309 MB) |
| Idiomas soportados | en, ja, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors + grafo `kiri_graph.json` + `tokenizer.json` (Byte-Level BPE) |
| Modelo base | Qwen/Qwen3-0.6B (relacion: quantized) |
| Tamano del repositorio | 0,3 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer de 304 millones de parametros de la familia Qwen3. Sobre esa base, yieldspace genera un bundle de ejecucion KIRI Runtime con un grafo puntualizado de dos funciones cuyo núcleo es `decode_step`, con RoPE dinamico y caché KV con estado, y una ventana maxima de 512 tokens. El tokenizador es el Byte-Level BPE estandar de Qwen3 y el vocabulario ligado (tied embeddings) aparece deduplicado en los pesos para reducir el tamano del paquete.

Los pesos se almacenan cuantizados a 8 bits. La model card no detalla el esquema exacto de cuantizacion (por ejemplo, si es simetrica por canal o por grupo), ni el dataset ni el procedimiento de entrenamiento, porque el autor no reentrena el modelo: solo lo convierte. Cualquier innovacion tecnica de Qwen3-0.6B (modo de razonamiento, etiquetas think, RLHF/DPO del modelo original) no se documenta en esta model card y debe consultarse en la ficha de Qwen/Qwen3-0.6B.

## Capacidades

- Generacion de texto autoregresiva en un solo paso de decodificacion (`decode_step`), con caché KV persistente entre llamadas.
- Multilinguee en ingles, japones y chino segun los metadatos de idioma del bundle.
- Ejecucion en navegador con WebGPU y WASM32+SIMD128 sin importaciones externas, y en nativo C/C++20, Rust y Python.
- Carga directa desde JavaScript mediante `KiriBundleSession.load("./kiri_graph.json", "./model.safetensors", { backend: "auto" })` y desde Python con `BundleSession.load("kiri_graph.json")` (dependencia `kiri-runtime`).
- Backend Python basado unicamente en NumPy.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado y generacion de texto en el navegador: el bundle se carga con WebGPU o WASM y ejecuta `decode_step` sobre una ventana de 512 tokens sin necesidad de backend, util para asistentes de escritura y formularios inteligentes que deben funcionar sin conexion.
- Asistentes locales embebidos en aplicaciones de escritorio nativas: integracion via C/C++20 o Rust en editores, herramientas CLI o clientes de correo para resumir y reescribir textos cortos.
- Procesamiento de texto en el cliente para privacidad: al ejecutarse en el navegador o en el dispositivo, los datos no salen del terminal, adecuado en entornos con requisitos de residencia de datos.
- Prototipos de pipelines de generacion con Python y NumPy: el `BundleSession` permite validar la logica de inferencia sin GPU ni framework de deep learning, util para pruebas unitarias y entornos con dependencias minimas.
- Generacion multilinguee de respuestas cortas en ingles, japones y chino dentro de interfaces web, aprovechando el tokenizador Qwen3 y el bajo coste de un modelo de 304 millones de parametros.
- Aplicaciones de borde (edge) en dispositivos con recursos limitados: el paquete de 0,3 GB con pesos a 8 bits reduce el consumo de memoria, apropiado para prototipos de kioscos, demos portables o entornos embebidos.
- Generacion de texto en tareas de relleno y clasificacion ligera dentro de grafos KIRI: al ser un grafo con funciones explicitas, puede componerse con otras etapas de procesamiento en el mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos cuantizados ocupan aproximadamente 309 MB (294,8 MiB); con caché KV para 512 tokens el consumo adicional es minimo frente al de un modelo de mayor tamano.
- Cabe en GPUs de consumo: con ese tamano de pesos es viable en tarjetas integradas y discretas de gama baja y media; la model card no lista modelos concretos.
- El bundle incluye un backend de navegador (Core WebGPU / WASM32+SIMD128) y un backend Python basado en NumPy, por lo que puede ejecutarse sin CUDA.
- Opciones de despliegue documentadas: `kiri-runtime` en navegador (WebGPU/WASM) y Python (`pip install kiri-runtime`); en nativo, bibliotecas para C/C++20 y Rust.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, ya que el formato de grafo `kiri_graph.json` no es compatible con esos motores segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yieldspace/qwen3-0.6b-kiri | 304.133.120 | 512 tokens (limite del grafo) | kiri-runtime (WebGPU/WASM, C++, Rust, Python) + safetensors 8-bit | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-0.6B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | safetensors (formato original) | Apache-2.0 | Modelo base de referencia en Hugging Face |
| Otros bundles cuantizados de Qwen3-0.6B de terceros | no disponible | no disponible | dependen del runtime (GGUF, etc.) | Apache-2.0 | no disponible |

La comparativa detallada con alternativas del mismo tamano (por ejemplo, otros modelos de ~300 millones de parametros) no esta disponible en la informacion recibida.

## Limitaciones y advertencias

- Contexto reducido a 512 tokens en el grafo `decode_step`, muy inferior al contexto nativo de Qwen3-0.6B; no apto para tareas que requieran ventanas largas.
- Vocabulario y calidad de generacion heredados de un modelo de 0,6B, con capacidad limitada para razonamiento complejo y propenso a errores en tareas de varios pasos.
- Riesgo de alucinacion habitual en modelos pequenos; en produccion conviene validar o restringir las salidas.
- Solo se declaran los idiomas en, ja y zh; el rendimiento en castellano no esta documentado.
- Formato propietario `kiri_graph.json` no compatible con los motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI); requiere la dependencia `kiri-runtime`.
- La model card no especifica el esquema de cuantizacion a 8 bits ni la degradacion esperada frente al modelo base.
- El paquete tiene 0 descargas y 0 likes en el Hub, sin evidencia publica de uso en produccion.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar tambien las condiciones del modelo base `Qwen/Qwen3-0.6B`.
- No se documentan garantias de soporte ni mantenimiento del runtime por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yieldspace/qwen3-0.6b-kiri
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del runtime: https://github.com/yieldspace/kiri-runtime
