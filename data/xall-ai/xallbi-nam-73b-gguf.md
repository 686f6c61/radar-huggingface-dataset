# Xall-AI/XaLLbi-NaM-73B-GGUF

## Resumen
XaLLbi-NaM-73B-GGUF es un modelo de texto derivado de Qwen4-35B-A3B, publicado por Xall-AI (operación asociada a la denominación Aperfold) en formato GGUF para llama.cpp. Se trata de una arquitectura MoE híbrida —Gated DeltaNet, Qwen Sparse Attention, four-stream hyper-connections y n-gram embeddings— con 72.896.219.008 parámetros almacenados, cifra que incluye la tabla n-gram, el módulo de predicción multi-token (MTP) y los 384 slots de expertos en 40 bloques principales más el bloque MTP, frente a los 256 slots del modelo base.

El problema que aborda es la ejecución local de un MoE de gran tamaño con pesos mixtos (incluidos expertos routed en Q2_K), mediante un runtime parcheado de llama.cpp que implementa routing pairwise y, opcionalmente, skipping programado del trabajo feed-forward de los expertos. Es relevante ahora porque el GGUF declara un límite superior de contexto de 1.048.576 tokens y porque la propuesta introduce capacidades de ahorro de cómputo en inferencia, si bien el propio autor reconoce que no hay evidencia pública que acredite especialización independiente de los slots añadidos ni ganancia de calidad frente a un baseline de 256 slots.

La distribución se apoya en Apache 2.0 para los pesos y en una verificación por atestación GH para el manifiesto del lanzador; el modelo se orienta a generación de texto y conversación en entornos con RAM de sistema y VRAM NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido derivado de Qwen4-35B-A3B: Gated DeltaNet, Qwen Sparse Attention, four-stream hyper-connections, n-gram embeddings y multi-token prediction (MTP) |
| Parametros totales | 72.896.219.008 parámetros almacenados (incluye tabla n-gram, MTP y slots expandidos) |
| Parametros activos | No disponible (la model card indica que la cifra no mide parámetros activos por token) |
| Longitud de contexto | 1.048.576 tokens como límite superior del GGUF; perfil recomendado de arranque: 8.192 tokens |
| Tipos de cuantizacion | GGUF con precisión mixta, incluidos expertos routed en Q2_K; cuantización con pérdida |
| Idiomas soportados | Metadatos Hub: en, ru, de, es, fr, zh, ja, ko. Model card: en, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ejecución con build personalizado de llama.cpp) |

## Arquitectura y entrenamiento
El backbone procede de Qwen4-35B-A3B: Gated DeltaNet, Qwen Sparse Attention, four-stream hyper-connections, n-gram embeddings y MTP, según la configuración del modelo base. Sobre esa base, la derivación expande los 256 slots routed a 384 en cada uno de los 40 bloques principales y en el bloque MTP: las 128 matrices adicionales de experto por proyección provienen de pesos del padre seleccionados y requantizados, y el router reordena las filas originales y asigna a cada fila nueva una copia escalada de un offset compartido dentro de su bloque. No se describe un entrenamiento independiente de los slots añadidos; la evidencia pública no establece su especialización autónoma ni una mejora frente a un baseline de 256 slots.

El build aplica adaptadores a capas compartidas y publica pesos en GGUF con precisión mixta (Q2_K en expertos routed). En tiempo de ejecución, un parche propio de llama.cpp implementa routing pairwise y skipping programado opcional del trabajo feed-forward routed (controlado por `THREAD_STRIDE`, con 0 equivalente a ejecución completa y 2 para skipping programado). La cuantización es lossy y no se documentan volúmenes de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO.

## Capacidades
- Generación de texto conversacional en formato de chat con plantilla propia; soporta los modificadores `enable_thinking=false` y `reasoning_effort=none` para desactivar el modo de razonamiento.
- Modo de razonamiento configurable mediante plantilla y presets de presupuesto (algunos presets dependen del cliente y del servidor; una etiqueta como "Ultra" no selecciona un modo independiente).
- Routing pairwise y skipping programado de trabajo routed feed-forward como palanca de eficiencia en inferencia.
- Predicción multi-token (MTP) heredada del backbone.
- Capacidad multilingüe declarada en metadatos (en, ru, de, es, fr, zh, ja, ko), aunque la model card solo declara explícitamente en y ru.
- Soporte de funcionamiento mediante endpoint compatible con OpenAI en `http://127.0.0.1:11435/v1` con alias `thread-1`.
- No se declaran capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso
- Generación de texto conversacional local: el modelo se sirve con `llama-server` y plantilla de chat propia, apto para aplicaciones de asistente en inglés y ruso con selección de contexto por `THREAD_CTX`.
- Evaluación de ahorro de cómputo en MoE: comparar `THREAD_STRIDE=0` (ejecución completa) frente a `THREAD_STRIDE=2` manteniendo fijas caché, contexto y prompts permite medir el impacto del skipping programado en respuestas y latencia.
- Investigación sobre expansión de slots de expertos: sirve para estudiar el efecto de pasar de 256 a 384 slots routed con requantización de pesos parentales y reordenación del router.
- Procesado de documentos largos con ventana de 1.048.576 tokens declarada: útil para pruebas de recuperación en documentos extensos, aunque la precisión de retrieval y el encaje en GPU no están verificados.
- Despliegue en infraestructura con RAM de sistema y VRAM combinadas: el perfil de Linux x86-64 con CUDA 12 y caché de expertos configurable (`THREAD_CACHE_MIB`) encaja en servidores con GPU NVIDIA y memoria del sistema amplia.
- Reproducción verificada de artefactos: el flujo con descarga por revisión fijada, verificación de atestación GH y comprobación `sha256sum` permite auditar peso y lanzador antes de ejecutar, adecuado para entornos con requisitos de trazabilidad.
- Integración mediante API compatible con OpenAI: el endpoint `http://127.0.0.1:11435/v1` permite conectar el modelo a clientes existentes con el alias `thread-1`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card retira expresamente las cifras anteriores de HumanEval (provenían de una ejecución interna de NaM v2 sin hash de modelo registrado) y aclara que el dataset heredado de 28 tareas (`Aperfold/MoA-Reasoning-Bench`) es una evaluación distinta que no sustenta una puntuación de release, una tasa de recall de ventana completa ni garantías de throughput. También señala que una ablación justa requiere prompts, precisión, muestreo, runtime, presupuestos de tokens y veredictos por tarea idénticos para Qwen4 y para ambos recuentos de expertos.

## Requisitos de hardware
- VRAM estimada: no disponible de forma concreta; el perfil de ejecución declara uso conjunto de RAM de sistema y VRAM, con caché de expertos ajustable mediante `THREAD_CACHE_MIB`.
- Tamaño del repositorio: 98,1 GB; la descarga son cuatro ficheros de la release fijada (pesos GGUF, `llama-server`, `run-thread.sh`, `RUNTIME.sha256`).
- GPU recomendadas: no disponibles; el autor solo indica runtime Linux x86-64 con driver NVIDIA compatible y bibliotecas CUDA 12.
- Cabeza en GPU de consumo: no disponible; la model card afirma explícitamente que el encaje en una GPU concreta permanece sin verificar.
- Opciones de despliegue: build personalizado de llama.cpp incluido en la release (`llama-server` + `run-thread.sh`); los lectores GGUF genéricos pueden no implementar el routing pairwise ni el skipping. Compatible con endpoints en formato OpenAI; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se ofrece ninguna garantía de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XaLLbi-NaM-73B-GGUF | 72.896.219.008 almacenados, MoE con 384 slots routed | 1.048.576 (límite del GGUF) | Sin benchmarks de release; HumanEval heredado retirado | Apache 2.0 | 2.051 descargas, 1 like en el Hub |
| Qwen/Qwen4-35B-A3B (base) | No disponible en la información; MoE con 256 slots routed | No disponible | No disponible | No disponible | Modelo base referenciado |
| Aperfold/Thread-1-73B-GGUF | Mismo build, revisión fijada 83ba8477 | 1.048.576 | Sin benchmarks de release | Apache 2.0 | Release con atestación GH |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; no se documentan análisis de sesgo.
- Riesgo de alucinación: propio de un modelo de texto sin evaluación publicada de fiabilidad; no hay métricas de verdad factual.
- Contexto: el límite de 1.048.576 tokens es un ajuste del GGUF; la precisión de recuperación a esa longitud y la velocidad no están verificadas. El perfil recomendado arranca en 8.192 tokens.
- Idiomas: los metadatos listan ocho idiomas, pero la model card solo declara en y ru; no hay evaluación del resto.
- Calidad: no existe evidencia pública de especialización de los 128 slots nuevos ni de mejora sobre un baseline de 256 slots; la cuantización Q2_K en expertos routed es con pérdida.
- Runtime: los lectores GGUF genéricos pueden no soportar el routing pairwise ni el skipping; hacerlo puede alterar los resultados. El skipping (`THREAD_STRIDE=2`) cambia el trabajo realizado y puede afectar a las respuestas.
- Reproducibilidad: la atestación GH identifica el workflow que aprobó la lista de checksums, pero no el historial de construcción del ejecutable ni certifica que sea seguro; recomienda revisar script y código fuente antes de ejecutarlo.
- Licencia: los pesos son Apache 2.0; el runtime llama.cpp se distribuye bajo aviso MIT aparte (`LICENSE-llama.cpp`).
- Documentación: la model card reconoce que descripciones anteriores sobrestimaron la autoría de Aperfold y retira afirmaciones de rendimiento no ligadas al fichero de release; el archivo de evaluación heredado no puede establecer resultados para este GGUF.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xall-AI/XaLLbi-NaM-73B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Configuración del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/config.json
- Release alternativa (Aperfold/Thread-1-73B-GGUF): https://huggingface.co/Aperfold/Thread-1-73B-GGUF
- Arena: https://huggingface.co/spaces/Aperfold/Thread-1-Arena
- Dataset heredado de evaluación: https://huggingface.co/datasets/Aperfold/MoA-Reasoning-Bench
- Workflow de firma del manifiesto: https://github.com/mibuchik/tavi-api/actions/runs/52723242534
- Atestación del runtime: https://github.com/mibuchik/tavi-api/tree/8ebeb60b136724cb143d7d61eed9386e45679787/runtime
- Aviso de atribución referido en la model card: ./NOTICE.md
- Checksums del release: ./SHA256SUMS.txt y ./RUNTIME.sha256
- Registros de evaluación archivados: ./evaluations/nam-v2-2026-12-15/README.md
