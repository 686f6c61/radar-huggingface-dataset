# utilityfog/Qwen3-30B-A3B-Instruct-2507-RAGES-MoE-GGUF

## Resumen

RAGES-MoE-Q es un perfil de cuantizacion GGUF de precision mixta y consciente del rol de cada tensor, aplicado sobre el modelo denso-disperso Qwen3-30B-A3B-Instruct-2507 (30.532.122.624 parametros totales, arquitectura MoE con 128 expertos y top-8 activos). Lo desarrolla utilityfog (Wonjae Oh) y su objetivo es empaquetar el modelo original en un unico fichero de 11,63 GB (3,05 bits por peso) que quepa en sistemas Apple Silicon de 24 GB, tras un fallo de memoria Metal con una cuantizacion Q4_K_S convencional.

La innovacion no esta en el modelo base, que es el Qwen3 de Alibaba, sino en la asignacion de precision por rol funcional: se protegen las fronteras de alta influencia (embeddings, cabecera de salida, router MoE en F32, proyecciones down de expertos en q3_K) y se comprime agresivamente el interior de los bancos de expertos (gate y up en q2_K), que concentran el 90,30% de los bytes de tensores. No hay reentrenamiento ni kernels personalizados: se usan las facilidades estandar de llama.cpp.

Es relevante ahora porque demuestra una via practica para desplegar un MoE de 30B en hardware de consumo y portatil, manteniendo el router intacto en F32, algo que las cuantizaciones uniformes no hacen. El artefacto es un GGUF listo para llama.cpp, con licencia compuesta apache-2.0-and-rages-moe-split-terms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (Qwen3), 128 expertos, top-8 activos, 48 bloques |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible (top-8 sobre 128 expertos; el autor no publica el recuento exacto) |
| Longitud de contexto | 8.192 tokens en la validacion reportada (contexto nativo del modelo base no confirmado en esta ficha) |
| Tipos de cuantizacion | Perfil mixto: q6_K (token_embd, output), q4_K (attn_q, attn_k), q5_K (attn_v, attn_output), F32 (ffn_gate_inp, normas), q3_K (ffn_down_exps), q2_K (ffn_gate_exps, ffn_up_exps); 3,05 BPW medio |
| Idiomas soportados | en, ko (segun metadatos del repo) |
| Licencia | apache-2.0-and-rages-moe-split-terms (otra, con terminos propios) |
| Formato de pesos | GGUF (un unico fichero de 11.628.028.352 bytes, 10,83 GiB) |

Datos adicionales del artefacto: SHA-256 `77eb04c577a17c9299a0abce91d6ebc4e3e0f2c7eb9074d01f7a6c8b55df3c05`; fuente F16 de 61.095.801.280 bytes (56,90 GiB); reduccion del 80,97%; ratio de compresion 5,25x; 579 tensores; commit del cuantizador `llama.cpp@92366df30d4e`.

## Arquitectura y entrenamiento

El modelo base es Qwen3-30B-A3B-Instruct-2507, un transformer con capas de mezcla de expertos: cada bloque MoE calcula una puerta `W_r` (ffn_gate_inp) que produce logits, selecciona los top-k expertos (k=8 de 128) y combina sus salidas mediante softmax sobre el conjunto seleccionado. Cada experto aplica `E_i(h) = W_{d,i}[SiLU(W_{g,i} h) ⊙ (W_{u,i} h)]`, y el bloque suma la atencion y la contribucion ponderada de los expertos al estado residual. El autor documenta esta formulacion en la model card.

Sobre el entrenamiento del modelo base no se aporta informacion en los datos disponibles (numero de tokens, composicion del dataset, RLHF/DPO): no disponible. La contribucion tecnica de este repositorio es exclusivamente la cuantizacion RAGES-MoE (Routing-Aware GGUF Expert Squeeze), que asigna precision segun el papel funcional del tensor: F32 para el router y las normas RMS, q6_K para embeddings y cabecera, q5_K/q4_K para atencion, q3_K para la proyeccion down de expertos (retorno al estado compartido) y q2_K para los bancos gate/up de expertos. El autor reconoce explicitamente que la proteccion del router en F32 elimina el error de cuantizacion de sus pesos, pero no garantiza la identidad de ruta, ya que capas cuantizadas anteriores pueden perturbar el estado de entrada; la condicion suficiente de ruta estable es que la perturbacion en los logits sea menor que la mitad del margen top-k.

## Capacidades

- Generacion de texto conversacional en ingles y coreano, heredada del modelo base instruct.
- Razonamiento multi-paso y respuesta a instrucciones, segun el comportamiento del Qwen3-30B-A3B-Instruct-2507 subyacente.
- Capacidad de codigo y matematicas del modelo base (no verificada especificamente en este artefacto cuantizado).
- Soporte de tool calling y function calling heredado del formato instruct de Qwen3 (no validado en la model card de este repo).
- Uso como servidor compatible con la API de llama.cpp (`llama-server`), con endpoints compatibles declarados en los tags.
- Capacidades multilingues limitadas a en y ko segun los metadatos del repositorio.
- No se documentan modos de vision, audio ni thinking explicito en esta ficha; las etiquetas think del modelo base no se han validado tras la cuantizacion.

## Casos de uso

- Despliegue local en Apple Silicon de 24 GB: el artefacto se diseno para cargar en un M4 Mac mini con 24 GB y contexto de 8.192 tokens, permitiendo ejecutar un MoE de 30B en un equipo de sobremesa sin GPU dedicada.
- Asistente conversacional offline en portatiles: al ocupar 10,83 GiB, el modelo puede convivir con el sistema operativo y otras aplicaciones en equipos de 24 GB o mas, sirviendo como asistente sin conexion para tareas de redaccion y resumen.
- Servidor de inferencia ligero con llama-server: el binario expone una API HTTP compatible, lo que permite integrarlo en herramientas internas o prototipos sin infraestructura de GPU.
- Prototipado de agentes con tool calling: el formato instruct del modelo base permite definir funciones y encadenar llamadas; util para validar flujos de agentes en local antes de migrar a infraestructura mayor.
- Evaluacion de tecnicas de cuantizacion consciente del rol: investigadores pueden comparar este perfil mixto frente a cuantizaciones uniformes (Q4_K_S, Q3_K_M) sobre el mismo modelo base para medir el impacto del q2_K en los bancos de expertos.
- Generacion de codigo y texto tecnico en ingles en entornos con recursos limitados: adecuado para autocompletado o generacion de documentacion en pipelines de desarrollo que no pueden enviar datos a la nube.
- Experimentacion con modelos MoE en docencia: permite estudiar el comportamiento de un router top-8 sobre 128 expertos en hardware asequible, con el router en F32 para analizar la estabilidad de rutas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni otros) en la informacion disponible. El autor solo reporta evidencia de ejecucion: carga correcta en `llama-server` con contexto de 8.192 tokens en un M4 Mac mini de 24 GB, respuesta `{"status":"ok"}` en el endpoint de salud, una peticion determinista que devolvio el JSON esperado y una medicion de prueba de humo de 83,27 tokens/s de prompt y 49,10 tokens/s de generacion sobre un prompt de 27 tokens. El propio autor advierte que ese tiempo es una prueba de humo y no un benchmark.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero pesa 10,83 GiB; se necesita al menos ese espacio mas overhead de contexto y cache KV. Validado en un sistema Apple Silicon de 24 GB de memoria unificada.
- GPU recomendadas: no hay datos de validacion en GPU dedicada. Por tamano, una GPU de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) podria alojarlo con contexto reducido; 24 GB (RTX 4090, A10G) dan margen para contexto mayor.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con cuantizacion de contexto ajustada; en 12 GB no cabe el fichero completo.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), y por compatibilidad de formato GGUF, interfaces como Ollama o LM Studio que acepten GGUF estandar; vLLM y TGI no consumen GGUF de forma nativa sin conversion.
- Latencia y throughput: 83,27 tokens/s de prompt y 49,10 tokens/s de generacion en M4 Mac mini de 24 GB con contexto de 8.192 (prueba de humo, no benchmark).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAGES-MoE-Q (este repo) | 30,5B totales, MoE top-8/128 | 8.192 validado | GGUF mixto 3,05 BPW, 10,83 GiB | apache-2.0-and-rages-moe-split-terms | Hugging Face, 500 descargas |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (base) | 30,5B totales, MoE top-8/128 | no disponible en esta ficha | safetensors F16/BF16 | Apache 2.0 | Hugging Face oficial |
| Qwen3-30B-A3B cuantizacion uniforme Q4_K_S | 30,5B totales | depende del runtime | GGUF uniforme ~4,5 BPW | Apache 2.0 | Comunidad GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la comparacion se limita a parametros, tamano y licencia.

## Limitaciones y advertencias

- La cuantizacion q2_K en los bancos gate/up de expertos puede degradar la calidad de forma no medida: el autor no publica evaluaciones de perplexity ni benchmarks frente al modelo base.
- La proteccion del router en F32 no garantiza que la ruta top-8 sea identica a la del modelo original; capas cuantizadas anteriores pueden alterar los logits de enrutamiento.
- Idiomas declarados solo en y ko; el rendimiento en castellano no esta validado y podria ser deficiente.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Licencia compuesta no estandar (apache-2.0-and-rages-moe-split-terms) con terminos adicionales en LICENSE.md; es necesario revisarlos antes de uso comercial.
- El contexto validado es de 8.192 tokens; no se confirma que el contexto nativo del modelo base se conserve tras la cuantizacion.
- El repositorio tiene 0 likes y 500 descargas, sin validacion independiente de terceros.
- La evidencia de ejecucion es una prueba de humo; no hay mediciones de latencia sostenida ni de calidad en produccion.
- El formato GGUF limita el despliegue a llama.cpp y derivados; no es directamente compatible con vLLM o TGI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/utilityfog/Qwen3-30B-A3B-Instruct-2507-RAGES-MoE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Articulo complementario (Medium): https://medium.com/@wonjae_82162/rages-moe-not-every-bit-in-a-sparse-expert-model-deserves-equal-protection-e1ddfa84aaf5
- Licencia: https://huggingface.co/utilityfog/Qwen3-30B-A3B-Instruct-2507-RAGES-MoE-GGUF/blob/main/LICENSE.md
- Commit del cuantizador en llama.cpp: https://github.com/ggml-org/llama.cpp/commit/92366df30d4eaa4b85139b5fd694360237731b19
