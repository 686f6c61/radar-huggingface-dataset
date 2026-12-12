# SENTYMENTINEL/AIONS-MiMi-35B-A3B-256k-GGUF

## Resumen

AIONS-MiMi-35B-A3B-256k-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario SENTYMENTINEL bajo licencia Apache-2.0. No se trata de un modelo entrenado desde cero, sino de una cuantizacion Q4_K_M (17 GB) del modelo base de Qwen, acompanada de un conjunto de artefactos de runtime: pesos borrador para decodificacion especulativa (MTP), configuracion de KV cache unificada para 256k tokens y un stack de voz full-duplex basado en un sidecar de audio independiente. El repositorio pesa 20,7 GB e incluye tanto los pesos principales como los componentes auxiliares.

El modelo base es un transformer con arquitectura Mixture of Experts (MoE) de 34.660.610.688 parametros totales y aproximadamente 3B parametros activos por token (de ahi la denominacion A3B). La propuesta del autor es empaquetar este MoE con contexto de 256k junto a un arnes nativo en Rust (AIONS + Terminator), un almacen de hechos externo llamado AIONS-Engram que opera en RAM sin consumir VRAM, y una capa de voz que combina el MoE con el modelo de audio LFM3-Omni-2B de Liquid AI para interaccion speech-to-speech con barge-in.

La relevancia practica reside en el enfoque de despliegue: el autor reporta ~30,8 tok/s en una unica GPU Tesla P40 de 24 GB con cuantizacion Q4_K_M y KV cache unificada de 262.144 tokens sin agotar la VRAM. Es, por tanto, una ficha orientada a desarrolladores que quieran ejecutar un MoE de 35B con contexto muy largo en hardware de gama profesional asequible, con soporte de voz en tiempo real y tool calling disciplinado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), modelo base Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 34.660.610.688 |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 262.144 tokens (256k, KV cache unificada multi-slot) |
| Tipos de cuantizacion | Q4_K_M (pesos principales y pesos borrador MTP); Q4_K_M en el sidecar de audio |
| Idiomas soportados | No disponible de forma explicita; el stack de voz menciona enrutamiento de prosodia polaco/ingles |
| Licencia | Apache-2.0 (pesos base); LFM Open License v1.0 para el sidecar LFM3-Omni-2B |
| Formato de pesos | GGUF (llama.cpp); pesos borrador MTP en GGUF Q4_K_M; proyector multimodal mmproj en GGUF |
| Tamano del repositorio | 20,7 GB |
| Descargas | 1.276 |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con capas de mezcla de expertos: 34,66B parametros totales con aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia frente a un denso de tamano equivalente. Sobre esta base, el autor aplica cuantizacion Q4_K_M con una matriz de importancia (imatrix), generando pesos de 17 GB. No se documenta en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion del empaquetado es de runtime, no de pesos. Se incluyen pesos borrador de Multi-Token Prediction (MTP) de 1,6 GB (AIONS-MiMi-35B-A3B-MTP-Draft.Q4_K_M.gguf) para decodificacion especulativa, y se configura llama.cpp con --kv-unified -c 262144 para compartir una unica KV cache entre multiples slots sin provocar OOM en tarjetas de 24 GB. El autor menciona un experimento con un LoRA fusionado permanentemente (EXP-NS-02) que obtuvo 5/25 en su ejecucion, frente a 26/32 con pesos base limpios mas el almacen externo AIONS-Engram (lookup en RAM de 19-52 microsegundos, 0 MiB de VRAM adicional); el propio autor advierte que los conjuntos de casos difieren y no es una comparacion equivalente. Tambien se describe una disciplina anti-fabricacion de herramientas (D51-B) orientada a verificar estrictamente las salidas de herramientas dentro del arnes aions-terminator.

## Capacidades

- Generacion de texto y razonamiento de contexto largo: ventana de 262.144 tokens con KV cache unificada, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Razonamiento profundo y tool calling nativo: el autor describe herramientas nativas en Rust dentro del arnes Terminator y disciplina de verificacion de salidas de herramientas (D51-B).
- Decodificacion especulativa: pesos borrador MTP empaquetados para acelerar la generacion.
- Almacen de hechos externo (AIONS-Engram): recuperacion en RAM con latencia de 19-52 microsegundos y sin consumo de VRAM, pensado para reducir fabricacion de datos.
- Voz full-duplex (stack Omni): speech-to-speech en streaming por WebSocket /v1/realtime con latencia de ~0,5 s, deteccion nativa de fin de turno, interrupcion barge-in via PipeWire y enrutamiento automatico de prosodia polaco/ingles.
- Sidecar de audio LFM3-Omni-2B: modelo de audio de 2B parametros (1,1 GB Q4_K_M + 279 MB proyector mmproj + 186 KB vector de direccionamiento de voz contrastivo), con fallback a CPU (~2,4 GiB de VRAM en GPU).
- Integracion con navegador: barra lateral Page Assist integrada en el arnes del autor.
- Compatibilidad con endpoints: etiqueta endpoints_compatible, lo que sugiere exposicion via API compatible con OpenAI (puerto 11434 en el ejemplo de arranque).

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens de ventana, el modelo puede mantener el hilo de conversaciones de horas o procesar manuales tecnicos completos sin truncar, usando la KV cache unificada para varios slots simultaneos.
- Agente con tool calling verificado: la disciplina D51-B y el arnes Terminator permiten construir agentes que validan cada salida de herramienta antes de incorporarla al razonamiento, reduciendo fabricaciones en pipelines automatizados.
- Atencion al cliente por voz en tiempo real: el stack Omni full-duplex con ~0,5 s de latencia WebSocket y barge-in permite conversaciones telefonicas naturales donde el usuario puede interrumpir, con el MoE gestionando el razonamiento de fondo y el sidecar de 2B la capa de audio.
- Asistente de voz bilingue polaco/ingles: el enrutamiento automatico de prosodia del stack Omni resulta adecuado para entornos de atencion bilingue o para productos dirigidos a ambos mercados.
- Generacion y revision de codigo en Rust: el arnes nativo en Rust y las herramientas integradas permiten usar el modelo como copiloto en proyectos Rust, con contexto suficiente para analizar modulos completos.
- Investigacion documental con memoria externa: combinando el contexto de 256k con AIONS-Engram como almacen de hechos persistente, se pueden construir sistemas de pregunta-respuesta sobre corpus extensos sin recargar la ventana en cada consulta.
- Despliegue en hardware de gama profesional: con ~30,8 tok/s en una Tesla P40 de 24 GB, encaja en laboratorios o pequenas empresas que no disponen de A100/H100 pero necesitan un MoE de 35B con contexto largo.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Throughput de inferencia | ~30,8 tok/s | Q4_K_M, KV cache unificada 262.144, Tesla P40 24 GB |
| EXP-NS-02 (LoRA fusionado) | 5/25 | Ejecucion del arnes del autor |
| Pesos base + AIONS-Engram | 26/32 | Ejecucion separada de 32 casos; no comparable con la anterior |
| Latencia de lookup Engram | 19-52 microsegundos | Recuperacion en RAM, 0 MiB de VRAM adicional |
| Latencia de voz | ~0,5 s | Streaming WebSocket /v1/realtime del stack Omni |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son mediciones del arnes del autor y no sustituyen a evaluaciones academicas.

## Requisitos de hardware

- VRAM estimada para inferencia: 17 GB de pesos Q4_K_M mas overhead de KV cache; con --kv-unified -c 262144 el autor confirma funcionamiento en 24 GB sin OOM.
- GPU recomendadas: Tesla P40 (24 GB) validada por el autor con ~30,8 tok/s; previsiblemente A100, H100, RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para los pesos principales.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, RTX 4090) con la configuracion Q4_K_M; en 16 GB no cabria el modelo completo mas KV cache de 256k.
- Stack de voz: ~2,4 GiB de VRAM adicionales para el sidecar LFM3-Omni-2B, con fallback a CPU.
- Opciones de despliegue: llama.cpp (servidor en 127.0.0.1:11434 segun el script run-llama-server-256k.sh), arnes propietario AIONS + Terminator (companion .deb/.rpm/.exe), y por compatibilidad de formato GGUF, teoricamente Ollama y otros frontends llama.cpp.
- Latencia y throughput: ~30,8 tok/s en Tesla P40 con decodificacion especulativa MTP; ~0,5 s de latencia en el canal de voz.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| AIONS-MiMi-35B-A3B-256k-GGUF | 34,66B | ~3B | 262.144 | Apache-2.0 | GGUF Q4_K_M | Cuantizacion + runtime + voz full-duplex |
| Qwen/Qwen3.6-35B-A3B (base) | 34,66B | ~3B | No disponible | Apache-2.0 | Safetensors | Modelo original sin cuantizar ni arnes |
| LFM3-Omni-2B (sidecar) | 2B | No aplica | No disponible | LFM Open License v1.0 | GGUF Q4_K_M | Modelo de audio incluido en el stack Omni |

No se dispone de datos de benchmarks comparativos con otros MoE de tamano similar (por ejemplo, variantes de Qwen3 o Mixtral) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es un entrenamiento propio: hereda sesgos, alucinaciones y limitaciones del Qwen3.6-35B-A3B subyacente, sobre el que no se documentan detalles de dataset ni de alineacion.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales en safetensors; no se han publicado evaluaciones de degradacion.
- El contexto de 256k con KV cache unificada requiere configuracion cuidadosa; en GPUs de menos de 24 GB puede provocar OOM.
- El stack de voz depende de LFM3-Omni-2B, sujeto a la LFM Open License v1.0, distinta de Apache-2.0; es necesario revisar sus terminos para uso comercial.
- El arnes AIONS + Terminator y el almacen Engram son componentes propietarios del autor; la portabilidad a otros entornos no esta garantizada.
- Los resultados de EXP-NS-02 y del arnes no son comparables entre si segun el propio autor; no deben citarse como benchmarks estandar.
- El enrutamiento de prosodia solo se documenta para polaco e ingles; el soporte multilingue general no esta detallado.
- El repositorio tiene 1.276 descargas y 1 like en el momento de la consulta, lo que indica adopcion limitada y poca validacion externa.
- La fecha de creacion (2026-12-09) y la referencia a Qwen3.6 deben tratarse con cautela: verificar la existencia y disponibilidad del modelo base antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/SENTYMENTINEL/AIONS-MiMi-35B-A3B-256k-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Sidecar de audio: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Descarga del companion AIONS: https://aions.lore-arc.org/#download
- GitHub release del arnes: https://github.com/Marcin-Szul/aions-terminator-office/releases
- Benchmarks y verificador: https://github.com/Marcin-Szul/aions-cortex-benchmarks
