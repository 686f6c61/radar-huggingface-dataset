# zenlm/zen6-gguf

## Resumen

Zen 6 (27B) es un modelo de lenguaje multimodal y agentico de pesos abiertos publicado por Hanzo AI y Zen LM en colaboracion con Zoo Labs Foundation. Su rasgo diferencial es el uso de pesos ternarios de 1,58 bits (`{-d, 0, +d}`) en espacio de pesos, entrenados directamente mediante QAT con Straight-Through Estimator sobre una base hibrida que combina bloques de atencion lineal Gated-DeltaNet con atencion completa agrupada. El objetivo es ofrecer un modelo de 27.000 millones de parametros con huella de memoria y disco propia de un modelo de 3-4 bits, orientado a despliegue local y a entornos con GPU de gama media.

La version publicada en este repositorio (`zenlm/zen6-gguf`) es un paquete GGUF con los artefactos cuantizados en formatos ternarios propietarios (`PQ2_0`, `PTQ1_0`, `Q2_0`) junto con el proyector de vision (`mmproj`) y un borrador especulativo `DFlash2`. Incluye soporte nativo de tool calling y MCP, lo que lo posiciona para flujos agenticos (sistemas de ficheros, ejecucion de codigo, git, tests) tanto en local como en runners de CI.

Es relevante ahora porque combina tres tendencias simultaneas: cuantizacion agresiva a 1,58-2,25 bpw con rotacion Hadamard para eliminar valores atipicos, atencion hibrida lineal/full para reducir el coste de contexto largo y un protocolo de herramientas con recuperacion de errores y abstencion calibrada. Con licencia Apache 2.0 y runtimes propios (`hanzo-engine`, llama.cpp upstream b11556+, mlx-lm), apunta a casos de uso donde el coste por token en la nube es un cuello de botella. Nota importante: el modelo se encuentra en estado de pre-lanzamiento, pendiente de la certificacion completa `hanzo-gate` (12/12).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone hibrido: Gated-DeltaNet (atencion lineal) intercalado 3:1 con Grouped-Query Full Attention, MLPs SwiGLU, rotacion Hadamard en pesos lineales y embeddings, proyector de vision (`mmproj`) |
| Parametros totales | 27B (según la model card); metadatos del Hub: 1.924.404.480 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `PQ2_0` (2,125 bpw), `PTQ1_0` (1,750 bpw), `Q2_0` (2,250 bpw, grupo 64); `Q8_0` / `Q4_0` / MLX 4-bit mencionados como exportaciones de la alineacion BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / hanzo-engine); tambien mlx-lm para Apple Silicon |

Nota sobre el recuento de parametros: la model card declara 27B, mientras que los metadatos del Hub indican 1.924.404.480. La discrepancia no se aclara en la documentacion disponible.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida en la que cada cuatro bloques, tres son Gated-DeltaNet (atencion lineal con estado recurrente) y uno es Grouped-Query Full Attention. Los MLP son SwiGLU. Los pesos lineales y los embeddings se almacenan en una base ortonormal bloque de Sylvester-Walsh-Hadamard, con vectores de signo `±1` por canal embebidos en los metadatos KV de GGUF (`prism.hadamard.*`). El objetivo tecnico es eliminar los valores atipicos de activacion para que los pesos ternarios por grupo de 128 (`{-d, 0, +d}`) conserven la precision del modelo denso.

El post-entrenamiento se realiza directamente en el espacio de pesos ternario mediante Straight-Through Estimator con QAT (cuantizacion consciente del entrenamiento), optimizando con Muon + AdamW de forma hibrida. La alineacion principal se ejecuta sobre maestros BF16 y despues se exporta a `Q8_0`, `Q4_0` y MLX 4-bit, con recuperacion QAT a partir de un profesor BF16 para los formatos extremos `PTQ1_0` y `PQ2_0`. Para el build MLX ternario a 2 bits se usa un mapeo exacto (`bias=-d`, `scale=+d`, codigos `q` en `{0,1,2}`). La model card no detalla composicion del dataset ni numero de tokens de entrenamiento, ni confirma RLHF/DPO.

En velocidad de decodificacion destaca la combinacion de MTP, el borrador especulativo `DFlash2` (diffusion de bloques, sesion de ~2x en decodificacion segun el autor), la busqueda por automata de sufijos `SA_SPEC` y la propuesta protegida `GuardedDraft`, todo integrado en `hanzo-engine` para CUDA, Metal, ROCm, Vulkan y CPU.

## Capacidades

- Generacion de texto y conversacion multiturno (pipeline `image-text-to-text`).
- Entrada de imagen via proyector de vision `mmproj` (`Q8_0` 629 MB o BF16 931 MB).
- Razonamiento agentico con tool calling en varios pasos: ejecucion de `[tool_call]` (etiquetas angle), sintesis de `[tool_response]` (etiquetas angle), recuperacion de errores y abstencion calibrada.
- Integracion con Hanzo MCP: herramientas de `fs`, `exec`, `code`, `git`, `test`, `hanzo` y recursos de motor de juego.
- Respeta personas de desarrollador personalizadas (NPC de Godot, extractores JSON) sin sobrecarga de prompt de sistema.
- Identidad de proposito propia de `zen6` sin envoltorio de prompt de sistema.
- Compatibilidad con endpoint OpenAI `/v1/chat/completions`.
- Modo de decodificacion especulativa (`DFlash2`) y busqueda por automata de sufijos (`SA_SPEC`).
- Capacidad de ejecucion en CPU pura, incluido CI sin GPU.
- Idiomas concretos: no disponible.

## Casos de uso

- **CI/CD sin coste por token**: servir `zen6-nano-2b-PTQ1_0.gguf` (~429 MB) en runners de GitHub Actions con `-ngl 0` y ejecutar tests end-to-end de integracion de LLM y tool calling sin claves de API. Es viable porque el modelo cabe en CPU y habla el protocolo de herramientas esperado.
- **Agentes sobre repositorios**: usar las herramientas `fs`, `git` y `test` para leer `Cargo.toml`, ejecutar tests del workspace y sintetizar resultados, con recuperacion de errores y abstencion cuando la informacion es insuficiente.
- **Copiloto de codigo local**: integracion con `hanzo-engine` sobre CUDA o Metal en estaciones de desarrollo, aprovechando `PQ2_0` (7,21 GB) para decodificacion rapida y `DFlash2` para ~2x de velocidad.
- **Asistentes con vision en escritorio**: la combinacion de `mmproj` con un modelo de 7 GB permite interpretar capturas de pantalla y documentos escaneados junto con instrucciones de texto en un portatil de 16-24 GB de VRAM.
- **Integracion en motores de juego**: la model card menciona explicitamente "game-engine director tools" y NPCs de Godot, con personas personalizadas, util para dialogos dinamicos y direccion de escenas en ejecucion.
- **Procesamiento recursivo en Apple Silicon**: el build MLX a 2 bits con `mlx-lm` habilita ejecucion en Mac sin GPU dedicada, con huella reducida frente a alternativas de 4-8 bits.
- **Servidor local OpenAI-compatible**: `hanzo engine serve zenlm/zen6-gguf` expone `http://127.0.0.1:36900/v1`, lo que permite sustituir endpoints en la nube por un backend local con licencia Apache 2.0.
- **Extraccion estructurada de datos**: con instrucciones de formato JSON y herramienta `fs`, el modelo puede actuar como extractor configurable sin necesidad de wrapper de sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los informes `eval_receipts/*.json` y las sumas SHA256 se publicaran al completar la certificacion `hanzo-gate` (12/12), todavia pendiente en el estado de pre-lanzamiento.

## Requisitos de hardware

- **VRAM para inferencia (27B)**:
  - `PQ2_0` (2,125 bpw): 7,21 GB de pesos, mas KV cache y activaciones; estimacion practica de 9-10 GB en GPU con contexto corto.
  - `PTQ1_0` (1,750 bpw): 5,95 GB de pesos; estimacion practica de 8 GB.
  - `Q2_0` (2,250 bpw): 7,63 GB de pesos; estimacion practica de 9-10 GB.
  - Sumar `mmproj` (`Q8_0` 629 MB o BF16 931 MB) si se usa la rama multimodal, mas 2,06 GB si se usa el borrador `DFlash2` en paralelo.
- **GPU recomendadas**: no las especifica el autor. Por tamano de pesos, cabe en RTX 4090 (24 GB), RTX 3090 (24 GB), L4 (24 GB), A100 40/80 GB, H100 (80 GB) y equivalentes AMD con ROCm; tambien en GPU consumer de 12-16 GB con contexto reducido y sin `DFlash2`.
- **Consumer GPU**: la region de 8-10 GB de pesos deja margen en RTX 4070/4080/4090, RTX 3060 12 GB, Radeon RX 7900 XTX; `PTQ1_0` a 5,95 GB es la opcion mas holgada para 8 GB.
- **CPU**: `hanzo-engine` soporta ejecucion en CPU pura (`-ngl 0`); llama.cpp funciona con `Q2_0` en upstream b11556+.
- **Apple Silicon**: paquetes MLX 2-bit con `mlx-lm`.
- **Despliegue**: `hanzo-engine` (CUDA, Metal, ROCm, Vulkan, CPU), llama.cpp, servidor OpenAI-compatible de `hanzo up` y `hanzo engine serve`; no se menciona soporte documentado en vLLM ni TGI.
- **Latencia y throughput**: el autor afirma ~2x en decodificacion con `DFlash2` frente al modo sin especulacion; no publica cifras absolutas de tokens por segundo ni latencia por peticion.

## Comparativa con modelos similares

No hay benchmarks publicados de este modelo, por lo que la comparacion se limita a caracteristicas estructurales frente a alternativas de la misma categoria (modelos de ~27B orientados a despliegue local y agentico).

| Modelo | Parametros | Contexto | Cuantizacion extrema | Licencia | Estado |
|---|---|---|---|---|---|
| Zen 6 (27B) | 27B (segun model card) | no disponible | 1,58-bit / 2,25 bpw (ternario) | Apache 2.0 | Pre-lanzamiento, sin certificacion |
| Gemma 2 27B | 27B | 8k tokens nativo | 4-bit tipico | Gemma Terms | Liberado |
| Qwen2.5 32B | 32B | 128k tokens | 4-bit tipico | Apache 2.0 (variante base) | Liberado |
| Mistral Small 3 24B | 24B | 32k tokens | 4-bit tipico | Apache 2.0 | Liberado |

Las cifras de contexto, cuantizacion y estado de los modelos alternativos se listan con caracter orientativo; el aviso anterior es el autoritativo para Zen 6, cuyos datos faltantes se marcan como no disponibles. Ninguno de los modelos alternativos se distribuye en formato ternario nativo; Zen 6 es el unico de la lista con tool calling MCP y proyector de vision emparejados en el mismo repositorio GGUF.

## Limitaciones y advertencias

- **Estado de pre-lanzamiento**: la model card indica explicitamente "pending full 12/12 `hanzo-gate` certification"; los recuentos de evaluacion y las sumas SHA256 aun no se publican, por lo que no hay garantia documentada de calidad frente a un lanzamiento final.
- **Discrepancia en parametros**: la documentacion declara 27B pero los metadatos del Hub registran 1.924.404.480 parametros. Conviene verificar los pesos antes de planificar requisitos de hardware.
- **Contexto no declarado**: no se informa la longitud de contexto soportada, lo que impide dimensionar el KV cache y evalular su idoneidad en tareas de contexto largo.
- **Idiomas no declarados**: no hay lista de idiomas soportados; el soporte multilingue es incierto.
- **Riesgo de alucinacion**: no hay estudios publicados de tasas de alucinacion ni evaluaciones de seguridad; el modelo esta en pruebas.
- **Sesgos**: no disponible; no se documentan auditorias de sesgo.
- **Tool calling y agentes**: la ejecucion de herramientas `exec` y `git` introduce superficie de riesgo en produccion; se recomienda sandbox y politicas de permisos en el lado cliente.
- **Cuantizacion extrema**: con pesos ternarios de 1,58 bits la perdida de precision no esta cuantificada publicamente; `PTQ1_0` y `PQ2_0` conviene evaluarlos en tareas sensibles antes de usar en produccion.
- **Licencia**: Apache 2.0 permite uso comercial, redistribucion y modificacion, siempre que se preserve la atribucion en `LICENSE` y `NOTICE`.
- **Documentacion**: la model card no describe dataset de entrenamiento, tokens, ni proceso de RLHF/DPO, ni publica ejemplos cualitativos de salida multimodal.
- **Dependencias**: los formatos `PQ2_0` y `PTQ1_0` requieren runtimes que los soporten (`hanzo-engine` o llama.cpp upstream b11556+ para `Q2_0`); no hay garantia de compatibilidad con stubs genericos de GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zenlm/zen6-gguf
- Sitio del proyecto Zen LM: https://zenlm.org
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- `hanzo-engine` (runtime): https://github.com/hanzoai/engine
- Perfil de la CEO Antje Worring: https://www.linkedin.com/in/antje-worring/
- Perfil del CTO fundador Zach Kelling: https://www.linkedin.com/in/zeekay/
