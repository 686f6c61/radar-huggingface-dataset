# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-NVFP4-1M

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-NVFP4-1M es una release de servicio del modelo base de DavidAU Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, empaquetada por Solstice-AI. Se trata de una cuantizacion NVFP4 (4 bits con microscaling, formato nativo de NVIDIA Blackwell) del citado modelo, extendida a una ventana de contexto de 1.048.576 tokens mediante escalado YaRN sobre los 262K nativos. El checkpoint incorpora ademas un cabezal de prediccion multi-token (MTP) para decodificacion especulativa y un proyector multimodal `mmproj-BF16.gguf` para entrada imagen-texto.

El modelo resuelve el problema de desplegar un LLM de ~27B parametros con capacidades de razonamiento, codigo agente y contexto ultralargo en hardware Blackwell (B200, GB200, RTX 5090) con throughput elevado. La arquitectura declarada es un hibrido Qwen 3.8 con 75% de capas de atencion lineal GDN (Gated Delta Recurrent Network, complejidad O(1) en memoria) y 25% de atencion global GQA, fusionado mediante la tecnica GAIN de DavidAU y sometido a una ablacion de rechazos ("Project Heretic").

Es relevante ahora porque combina tres tendencias: cuantizacion microscaling de 4 bits para Tensor Cores Blackwell, extension de contexto a escala de millon de tokens via YaRN y decodificacion especulativa integrada. No obstante, las afirmaciones de rendimiento de la model card (barrido 9 de 9 frente a Claude Opus 4.6 Max) no cuentan con verificacion independiente en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen 3.8: 75% capas de atencion lineal GDN + 25% atencion global GQA; merge GAIN; ablacion Heretic |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 1.048.576 tokens (via YaRN); 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 (4 bits microscaling, Blackwell); 8 bits (compressed-tensors); GGUF |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4), GGUF, compressed-tensors 8-bit; proyector `mmproj-BF16.gguf` |
| Tamano del repo | 20,6 GB |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-09-08 |
| Ultima actualizacion | 2026-12-06 |

## Arquitectura y entrenamiento

La arquitectura combina capas de atencion lineal GDN con complejidad de memoria O(1) en el 75% de la red, lo que reduce el coste de atencion en secuencias largas, y capas de atencion global GQA en el 25% restante para mantener la capacidad de recuperacion de informacion a larga distancia. Sobre el modelo base, DavidAU aplica un merge de pesos denominado GAIN (Guided Activation Interleaved Normalization) que, segun la model card, fusiona pesos de razonamiento sin degradacion, y una ablacion de vectores de rechazo ("Project Heretic") que elimina los comportamientos de negativa corporativa.

Solstice-AI anade tres componentes: cuantizacion NVFP4 con factores de microscaling de dos niveles para Tensor Cores Blackwell, un cabezal MTP de doble flujo que genera dos tokens por pasada forward (speedup declarado de 1,72x a 2,20x) y extension de contexto a 1M tokens mediante escalado RoPE YaRN. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Las notas de construccion estan en el directorio `reproduce/` del repositorio.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento con cadena de pensamiento (etiquetas think) y modo de razonamiento extendido.
- Generacion y depuracion de codigo, con enfasis declarado en tareas de ingenieria de software agente (SWE-bench).
- Razonamiento cientifico y abstraccion de nivel frontera (ARC-C, ARC-E).
- Control de ordenador y autonomia en entornos de escritorio y moviles (OSWorld, AndroidWorld).
- Seguimiento de restricciones complejas en instrucciones (IFBench) y flujos multi-archivo de largo horizonte (CoWorkBench).
- Vision espacial y temporal 3D mediante `mmproj-BF16.gguf`: esquematicos, interfaces de codigo y fotogramas de video.
- Capacidades multilingues limitadas a ingles y chino.
- Sin filtros de rechazo (ablacion Heretic), lo que amplia el rango de respuestas pero elimina salvaguardas de alineamiento.
- Decodificacion especulativa nativa via cabezal MTP.

## Casos de uso

- Ingenieria de software agente en produccion: el modelo puede resolver issues de repositorios completos y ejecutar parches multi-archivo, aprovechando el contexto de 1M tokens para cargar arboles de codigo extensos y el soporte de tool calling para invocar compiladores y tests en pipelines de CI/CD.
- Refactorizacion de bases de codigo heredadas: con contexto de hasta 1M tokens puede mantener simultaneamente modulos, tests y documentacion, reduciendo la perdida de coherencia entre ficheros que sufren los modelos con ventanas menores.
- Automatizacion de control de escritorio y movil: los resultados declarados en OSWorld-Verified y AndroidWorld lo orientan a agentes que operan interfaces graficas, automatizan tareas administrativas o prueban aplicaciones end-to-end.
- Analisis de documentacion tecnica multimodal: gracias al proyector de vision puede interpretar esquematicos de arquitectura, capturas de interfaz y fotogramas de video junto con el texto asociado, util en soporte de ingenieria y auditoria de diseno.
- Asistencia a investigacion cientifica: las puntuaciones declaradas en ARC-C y ARC-E lo sitúan como candidato para tareas de abstraccion y resolucion de problemas de nivel avanzado, con razonamiento explicito en modo think.
- Despliegue de alto throughput en Blackwell: con NVFP4 y MTP es adecuado para servir cargas concurrentes en B200, GB200 o RTX 5090, donde el ahorro de memoria y el doble token por pasada forward reducen el coste por peticion.
- Entornos de seguridad ofensiva y sistemas: la ablacion Heretic permite analisis de malware, pruebas de penetracion y desarrollo de sistemas de bajo nivel sin las negativas que limitan a modelos alineados convencionalmente, siempre bajo supervision humana.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor; no se ha verificado su reproducibilidad de forma independiente. Evaluacion declarada bajo el arnes de Claude Code, contexto de 256K, temperature=1.0, top_p=0.95.

| Suite | Qwen3.8-27B TURBO (Solstice-AI x DavidAU) | Claude Opus 4.6 Max | Margen declarado |
|---|---|---|---|
| SWE-bench Pro | 61,7% | 53,4% | +8,3% |
| LiveCodeBench v6 | 90,3% | 88,8% | +1,5% |
| QwenSWEBench | 79,0% | 63,8% | +15,2% |
| OSWorld-Verified | 84,3% | 72,7% | +11,6% |
| AndroidWorld | 81,9% | 62,0% | +19,9% |
| IFBench | 79,5% | 62,5% | +17,0% |
| CoWorkBench | 70,7% | 68,2% | +2,5% |
| ARC-C (Challenge) | 735 (8 bits) / 719 (4 bits) | ~710-720 | nivel frontera |
| ARC-E (Easy) | 882 | ~870 | supera frontera cerrada |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 20,6 GB, por lo que en NVFP4 el modelo completo requiere aproximadamente 20-22 GB de VRAM; en 8 bits (compressed-tensors) se situa en torno a 27-30 GB; en GGUF Q4 la huella ronda 16-18 GB.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200, RTX 5090) para aprovechar NVFP4 y MTP de forma nativa; en generaciones anteriores el formato NVFP4 no se acelera por hardware y se degrada a emulacion o requiere convertir a otro formato.
- Cabe en GPU consumer: si en RTX 5090 (32 GB) en NVFP4; en RTX 4090 (24 GB) solo con cuantizaciones GGUF de 4 bits y contexto reducido, ya que la ventana de 1M tokens eleva drasticamente el consumo de KV cache.
- Opciones de despliegue: vLLM y SGLang (soportados de forma nativa para NVFP4), llama.cpp y Ollama para los ficheros GGUF, y compressed-tensors para el checkpoint de 8 bits.
- Latencia y throughput: el autor declara un speedup de 1,72x a 2,20x por el cabezal MTP; no se proporcionan cifras absolutas de tokens por segundo ni latencias medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TURBO-Fable-Cold-Fusion NEO-CODER NVFP4-1M | ~26,9B | 1M (YaRN) | Apache 2.0 | NVFP4, GGUF, 8-bit | Release de servicio Blackwell con MTP y vision |
| Modelo base DavidAU Qwen3.8-27B-TURBO-Fable-Cold-Fusion | ~26,9B | 262K nativo | Apache 2.0 | safetensors | Sin cuantizacion NVFP4 ni extension YaRN |
| Claude Opus 4.6 Max (referencia del autor) | no disponible | no disponible | propietaria | API | Comparado en la model card; no verificable de forma independiente |
| Qwen3 de Alibaba de tamano equivalente | no disponible | no disponible | Apache 2.0 | safetensors, GGUF | Familia base sobre la que se construye el merge |

No se dispone de datos verificados de terceros para establecer una comparativa cuantitativa fiable con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Las cifras de benchmarks proceden unicamente de la model card del autor y no han sido replicadas de forma independiente; el "barrido 9 de 9" frente a Claude Opus 4.6 Max debe tratarse como afirmacion promocional hasta su verificacion.
- La ablacion Heretic elimina los vectores de rechazo: el modelo puede generar contenido danino, ilegal o inseguro sin filtros, lo que exige supervision humana y politicas de uso estrictas en produccion.
- Riesgo de alucinacion inherente a los LLM, agravado en contextos de 1M tokens donde la recuperacion de informacion distante puede degradarse pese a la atencion lineal.
- Soporte idiomatico limitado a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La ventana de 1M tokens se obtiene por escalado YaRN, no por entrenamiento nativo, lo que puede reducir la calidad de atencion en el extremo superior del contexto.
- NVFP4 requiere hardware Blackwell para aceleracion nativa; en GPUs anteriores el rendimiento cae y la ventaja de cuantizacion se pierde.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el merge intermedio pueden arrastrar condiciones adicionales que conviene revisar antes de desplegar.
- El modelo es un merge no oficial de la familia Qwen; no cuenta con el respaldo de Alibaba y su mantenimiento depende de DavidAU y Solstice-AI.
- El contexto de 1M tokens implica un consumo de KV cache muy elevado que puede hacer inviable el despliegue en GPUs consumer incluso con pesos cuantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-NVFP4-1M
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Notas de construccion: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-NVFP4-1M/tree/main/reproduce
- Perfil del autor original: https://huggingface.co/DavidAU
- Perfil del empaquetador: https://huggingface.co/Solstice-AI
