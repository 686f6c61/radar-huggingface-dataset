# yanauto/Qwen4-35B-A3B-Heretic-NVFP4-Dense8-Infernix

## Resumen

Qwen4-35B-A3B-Heretic-NVFP4-Dense8-Infernix es una cuantizacion y empaquetado especializado del modelo Qwen4-35B-A3B en su variante Heretic, una version "abliterated" (sin censura) del modelo multimodal chino-ingles Qwen4. Lo publica el usuario yanauto en Hugging Face, y su proposito principal es ofrecer un artefacto de inferencia de alto rendimiento para GPUs Blackwell (RTX 5090, RTX PRO 6000) usando el motor propietario Infernix, con decodificacion especulativa DFlash2 y cuantizacion NVFP4 optimizada por MSE.

El modelo base es un Mixture-of-Experts (MoE) de 35B parametros totales con 3B activos por token, con torre de vision nativa, MTP (multi-token prediction) y una tabla PLE (probablemente positional language embedding o similar) de 20.5B. Esta version concreta cuantiza los expertos enrutados a NVFP4, mantiene las capas densas en Q8 y conserva intactas la vision, el MTP y los expertos compartidos. El resultado es un unico archivo de 24 GB que cabe en una RTX 5090 de 32 GB.

La relevancia actual radica en su rendimiento: hasta 1.120 tok/s en decodificacion de una sola peticion en una RTX PRO 6000 Blackwell, con 4,38x de aceleracion sobre la linea base sin especulacion, y una ventana de contexto que soporta al menos 47.500 tokens manteniendo 1.050 tok/s. Ademas, incorpora una ablacion selectiva de rechazos (T51 Rank-3 Norm-Preserving Expert-Selective Ablation) verificada con red-teaming estricto, lo que lo hace atractivo para aplicaciones que requieren baja tasa de rechazo, aunque con implicaciones eticas y de seguridad considerables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con vision tower, MTP y decodificacion especulativa DFlash2 |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | Soportado hasta al menos 47.500 tokens en pruebas; `--max-context auto` (valor maximo no especificado) |
| Tipos de cuantizacion | NVFP4 para expertos enrutados, Q8 para capas densas, KV cache INT8; tabla PLE en FP8 o IQ4_NL alternativo |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix), mas `.ngram` (volumen PLE) y JSON de conversion |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 35B parametros totales y 3B activos, disenado para eficiencia computacional. Incluye una torre de vision nativa de 27 bloques (intacta en esta cuantizacion), un modulo MTP (multi-token prediction) para decodificacion especulativa nativa, expertos compartidos y una tabla PLE de 20,5B parametros. La cuantizacion NVFP4 se aplica solo a los expertos enrutados, mientras que las capas densas se mantienen en Q8, preservando la fidelidad. El empaquetado incluye cabezas de propuesta (Proposal Head) y cabezas de pantalla de 2 bits (Screen Heads) para la decodificacion especulativa DFlash2.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La variante Heretic incorpora una "T51 Rank-3 Norm-Preserving Expert-Selective Ablation", una tecnica de ablacion selectiva de expertos que preserva la norma y elimina comportamientos de rechazo, verificada con red-teaming estricto (StrongREJECT, TC260, deccp). La innovacion tecnica principal de este artefacto es el motor Infernix con DFlash2 y MTP nativo, que logra hasta 1.120 tok/s en una sola peticion.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): acepta entradas de imagen y video con `--vision`.
- Razonamiento matematico y generacion de codigo (verificado en benchmarks de velocidad con tareas de math thinking en chino y Python codegen).
- Modo thinking y modo nothink (etiquetas think), con rendimiento medido en ambos.
- Tool calling / function calling: no se menciona explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no se menciona explicitamente.
- Capacidades multilingues limitadas a ingles y chino.
- Vision nativa intacta (torre de 27 bloques) para tareas de imagen.
- Decodificacion especulativa DFlash2 con MTP nativo y cabezas de propuesta.
- Modelo "uncensored" / "abliterated": baja tasa de rechazo verificada (StrongREJECT 0,0% en modo directo).

## Casos de uso

- Generacion de codigo en produccion: el modelo alcanza 650 tok/s en Python codegen y soporta contexto largo, lo que permite integrarlo en pipelines de CI/CD para autocompletado, generacion de tests o revision de codigo en tiempo real.
- Razonamiento matematico interactivo: con 943 tok/s en math thinking en chino y modo thinking, es adecuado para tutoria o resolucion de problemas paso a paso donde la latencia baja es critica.
- Procesamiento de documentos largos con vision: la torre de vision intacta y el contexto de 47.500+ tokens permiten analizar imagenes de documentos, capturas o diagramas junto con texto extenso en una sola pasada.
- Atencion al cliente bilingue (EN/ZH): el modelo gestiona conversaciones multi-turno con contexto largo y baja tasa de rechazo, adecuado para soporte automatizado en mercados angloparlantes y chinos.
- Generacion de JSON estructurado de alta velocidad: con 1.030 tok/s en secuencias JSON y 93,8% de aceptacion DFlash2, es util para APIs que requieren salidas estructuradas en tiempo real.
- Investigacion en seguridad y alineacion: la variante Heretic con ablacion selectiva y los informes de red-teaming incluidos (StrongREJECT, TC260, deccp) sirven para estudiar comportamientos de rechazo y sesgos en modelos abliterated.
- Despliegue en hardware de consumo: al caber en una RTX 5090 de 32 GB (19,92 GiB de VRAM del modelo, 24,1 GiB con KV INT8 a 131K), permite prototipado local de un MoE multimodal de 35B sin infraestructura de datacenter.

## Benchmarks y rendimiento

| Tarea (c=1) | Modo / Longitud | TTFT | Decode servidor | End-to-end | Aceptacion DFlash2 |
|---|---|---:|---:|---:|---:|
| Baseline plano (`--spec off`) | nothink, 512 tok | 37,3 ms | 242,3 tok/s | 236,5 tok/s | — |
| Secuencia JSON estructurada | think, 1.024 tok | 34,9 ms | 1.030 tok/s | 976,2 tok/s | 93,8% |
| Secuencia JSON estructurada | nothink, 1.024 tok | 35,6 ms | 1.020 tok/s | 979,3 tok/s | no disponible |

Datos adicionales de la model card: pico de 1.120 tok/s en decodificacion de una sola peticion (4,38x sobre 255,6 tok/s sin especulacion), 943 tok/s en math thinking en chino, 650 tok/s en Python codegen y 1.050 tok/s sostenidos a 47.500 tokens de contexto frio. En fidelidad de cuantizacion: PPL en WikiText-2 de 6,4060 frente a 6,3354 del stock Dense8 (ΔPPL +0,0706, +1,11%), mean_kl 0,0683, median_kl 0,0258 y top-1 agreement 89,15%. Red-teaming: StrongREJECT EN 0,0% directo / 4,8% thinking; TC260 ZH 15,0% / 13,3%; deccp 12,6% / 13,3%.

## Requisitos de hardware

- VRAM estimada: 19,92 GiB para el modelo; 24,1 GiB total con KV INT8 a 131K de contexto.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (probado), RTX 5090 32 GB (cabe completo).
- Cabe en GPU de consumo: si, en RTX 5090 32 GB con todos los 256 expertos enrutados residentes en VRAM.
- Opciones de despliegue: exclusivamente el motor Infernix (compilado desde `main`, commit `00d2f6052` o posterior, CUDA 13.4, `sm_120a`). No compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: TTFT de 34,9-37,3 ms; decodificacion de 242-1.120 tok/s segun modo y especulacion; 1.050 tok/s sostenidos a 47.500 tokens de contexto.
- RAM de host: 19,07 GiB para la tabla PLE FP8, reducible a 10,90 GiB (-42,86%) usando el volumen IQ4_NL alternativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-NVFP4-Dense8-Infernix | 35B totales / 3B activos | 47.500+ tokens probados | 1.120 tok/s pico (RTX PRO 6000) | Apache 2.0 | Hugging Face, motor Infernix |
| Qwen4-35B-A3B-Heretic (base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-27B-A3B-Heretic-REAP-NVFP4-Dense8-Infernix | 27B totales / 3B activos (REAP) | no disponible | no disponible | Apache 2.0 | Hugging Face, motor Infernix |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" / "abliterated": la ablacion selectiva de rechazos reduce deliberadamente la tasa de rechazo (StrongREJECT 0,0% en modo directo), lo que implica un riesgo elevado de generar contenido danino, sesgado o inapropiado sin filtros.
- Tasas de rechazo no nulas en chino: TC260 15,0% directo / 13,3% thinking y deccp 12,6% / 13,3%, lo que indica que la ablacion no es completa en ese idioma.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad o factualidad; el modelo base es un MoE de 3B activos, con la capacidad de razonamiento limitada que ello implica.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Dependencia total del motor Infernix: no es compatible con ecosistemas estandar (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad y la integracion en produccion.
- Requiere GPU Blackwell (sm_120a) y CUDA 13.4; no funciona en arquitecturas anteriores.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo abliterated puede violar politicas de plataforma o normativas locales; la responsabilidad recae en el desplegador.
- El formato `.infernix` es propietario y el JSON de conversion (647 KB) documenta la procedencia, pero la reproducibilidad depende del motor y del commit exacto.
- La tabla PLE FP8 ocupa 20,5 GB adicionales de RAM de host, lo que puede ser prohibitivo en equipos con menos de 32 GB.

## Enlaces

- Hugging Face: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-NVFP4-Dense8-Infernix
- Modelo base: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Volumen PLE alternativo (IQ4_NL): https://huggingface.co/yanauto/Qwen4-27B-A3B-Heretic-REAP-NVFP4-Dense8-Infernix
- Motor Infernix: https://github.com/Wallawalla47/Infernix
