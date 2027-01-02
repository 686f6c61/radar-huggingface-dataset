# XeWay/DeepSeek-V4.1-Flash-1214-AutoRound-Native-INT3

## Resumen

DeepSeek-V4.1-Flash-1214-AutoRound-Native-INT3 es un empaquetado de cuantizacion en formato nativo XeWay (`xeway-native-plain-v1`) del modelo multimodal `deepseek-ai/DeepSeek-V4.1-Flash-1214`, preparado por el usuario XeWay y orientado a GPUs Intel Arc (Alchemist Xe1 y Battlemage Xe2) bajo Linux. No es un GGUF: el pack se deriva directamente del checkpoint MXFP4-AutoRound publicado por Intel y redistribuye los pesos con una mezcla de precisiones INT3 y MXFP4, sin pasar por doble cuantizacion RTN INT4.

El modelo subyacente es un transformer disperso (MoE) de gran escala con 40 bloques troncales, 384 expertos enrutados por capa con top-6, un experto compartido por bloque, cuatro flujos residuales de hiperconexion, KV comprimida con indexador tipo lightning y una ventana de contexto de 1 millon de tokens mediante YaRN x16. Ademas incorpora tablas Engram PLE en las capas 1 y 14, una torre de vision `deepseek4v` de 32 capas y un drafter especulativo DSpark de 3 capas.

El interes practico reside en su estrategia de despliegue: el pack pesa 454,17 GB, pero el motor de XeWay mantiene en VRAM los pesos densos (9,77 GB) y la cache KV, mientras los expertos enrutados fluyen dinamicamente entre VRAM libre, RAM del sistema y SSD NVMe local. Esto convierte un MoE de esa escala en algo ejecutable sobre 1 a 8 GPUs Intel Arc de 12-32 GB, algo relevante para laboratorios y desarrolladores que quieren evaluar modelos frontera sin acceso a racks H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (`deepseek41`) con atencion comprimida KV, hiperconexiones y torre de vision ViT |
| Parametros totales | No disponible (el pack ocupa 454,17 GB con cuantizacion mixta INT3/MXFP4) |
| Parametros activos | No disponible (top-6 sobre 384 expertos enrutados + 1 experto compartido por bloque, 40 bloques) |
| Longitud de contexto | 1.000.000 de tokens (YaRN x16); 32.768 en la medicion publicada; 131.072 en el ejemplo de arranque |
| Tipos de cuantizacion | Mezcla INT3 AutoRound (MSE-clipped, grupos de 128, 99 roles) + MXFP4 lossless (21 roles); pesos densos en Q8_0, BF16/F32 exactos en normas/gates/indexers, BF16 en embeddings, MXFP8Rows en tablas Engram |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | XeWay Native (`xeway-native-plain-v1`): `tensors.bin`, `experts.bin`, `vision.bin`, `dspark/`; no GGUF |

Otras cifras del pack: pesos densos 9,77 GB; expertos enrutados 232,72 GB; tablas Engram 202,76 GB (768.022.850 filas); vision 970,6 MB; drafter DSpark 7,94 GB; SHA-256 del manifiesto `xeway_model.json`: `18968b4f8afb5982ab4aceb4595f1916588862180d38806bed961eb99bc99924`.

## Arquitectura y entrenamiento

La arquitectura declarada es `deepseek41`: 40 bloques troncales MoE con 384 expertos enrutados por capa, seleccion top-6, gating `sqrt-softplus`, factor de escala de enrutamiento 1,5 y `swiglu_limit=10,0`, mas un experto compartido por bloque. El residual usa cuatro hiperconexiones (Sinkhorn con 20 iteraciones). La atencion emplea KV comprimida con un indexador lightning, a 6.400 bytes por token de cache. Las capas 1 y 14 contienen tablas Engram PLE, que se transmiten en streaming desde SSD. El multimodal se resuelve con una torre ViT `deepseek4v` de 32 capas, parches de 14x14, aligner con unfold 3x3 y sesgos de enrutamiento VL por capa (`layers.L.ffn.gate.bias_vl`).

La cuantizacion sigue el Intel Quantization Playbook de XeWay. Los expertos se convierten desde el checkpoint MXFP4-AutoRound de Intel: 21 roles conservan MXFP4 sin perdida y 99 roles pasan a AutoRound3 con clipping MSE en grupos de 128, con una media de 3,425 bits por peso. Se protegen las capas MoE de frontera y los `down_proj` interiores de indexer, KV, Engram y DSpark. El drafter especulativo DSpark tiene 3 capas, tamano de bloque 5, rango Markov 256, cabeza de confianza y 3x128 expertos de borrador protegidos en MXFP4 `BlockX8`. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con etiquetas think segun la model card.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante la torre de vision incluida, con sesgos de enrutamiento VL por capa.
- Contexto largo de hasta 1 millon de tokens con YaRN x16 (6.400 bytes por token de KV), util para repositorios o documentos extensos.
- Decodificacion especulativa nativa con el drafter DSpark (`mtp.0..2`), con aceptacion medida del 78,3 % en la prueba publicada.
- Memoria retrospectiva mediante tablas Engram PLE en las capas 1 y 14, transmitidas en streaming.
- Capacidades multilingues: no disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos y codebases extensos: con 1 millon de tokens de contexto y KV comprimida a 6.400 bytes por token, permite cargar repositorios completos o contratos largos sin trocear y mantener coherencia entre referencias cruzadas.
- Atencion al cliente multimodal: la entrada `image-text-to-text` y los sesgos VL por capa permiten responder consultas sobre capturas, facturas o fotos de producto dentro de una misma conversacion.
- Asistencia de codigo con razonamiento extendido: las etiquetas think y el gating sesgado permiten separar razonamiento y respuesta, aunque el soporte de tool calling no esta documentado y deberia validarse antes de integrarlo en agentes.
- Laboratorios de investigacion con GPUs Intel Arc: el modo `spill_experts` permite evaluar un MoE de gran escala sobre 1-8 tarjetas Arc de 12-32 GB, con expertos en SSD NVMe y pesos densos fijados en VRAM.
- Despliegue en entornos sin acceso a GPU H100: la licencia MIT y el formato nativo eliminan friccion legal y permiten ajustar el tier de cuantizacion (MXFP4, INT3, INT2) segun la VRAM disponible.
- Procesos de generacion con requisitos de latencia moderada en batch: con 2,39 tok/s en decodificacion sobre 3x Arc Pro B70 y 151,4 s de carga, encaja mas en tareas offline (analisis, resumen masivo) que en servicios interactivos.
- Vision por computadora asistida por LLM: combinando la torre ViT `deepseek4v` con el tronco, puede describir o razonar sobre imagenes en pipelines de anotacion, inspeccion o accesibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye mediciones operativas de despliegue:

| Configuracion | GPUs | Contexto | Carga | Prefill | Decode |
|---|---|---:|---:|---:|---:|
| Mixed INT3 + DSpark (`xeway-2.0.0`, 91,7 GiB RAM) | 3x Intel Arc Pro B70 32 GB | 32.768 | 151,4 s | TTFT 7,627 s (17 tok) | 2,392 tok/s sin draft; 1,577 tok/s con DSpark (aceptacion 36/46 = 78,3 %) |

El autor senala que, cuando los expertos se derraman a NVMe, `--draft off` rinde ligeramente mejor que la decodificacion especulativa, porque verificar 6 filas carga mas expertos unicos desde SSD. DSpark reduce el volumen de lectura en disco por token alrededor de un 30 % y compensa en configuraciones con 4-8 tarjetas o 256+ GB de RAM.

## Requisitos de hardware

- VRAM para inferencia: los pesos densos ocupan unos 9,77 GB y la cache KV, 6.400 bytes por token; los expertos enrutados (232,72 GB en este tier) se reparten entre VRAM libre, RAM y SSD NVMe local.
- GPU soportadas: Intel Arc Alchemist (Xe1) y Battlemage (Xe2) en Linux; escalado por `--layer-split auto` sobre 1 a 8 tarjetas de 12-32 GB, manteniendo las capas objetivo de DSpark (37-39) en la ultima etapa.
- Medicion de referencia: 3x Intel Arc Pro B70 32 GB (Xe2) con 91,7 GiB de RAM.
- Almacenamiento: el pack requiere 454,17 GB en NVMe/SSD local; el autor advierte explicitamente de no usar CIFS, SMB ni NFS.
- Motor de despliegue: XeWay 2.0.0 (`xestrata-engine`, binario `strata`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y el formato no es GGUF.
- Latencia y throughput medidos: 151,4 s de carga, TTFT de 7,627 s a 32.768 tokens de contexto y 2,392 tok/s en decodificacion sobre 3x B70 con expertos en SSD.

## Comparativa con modelos similares

| Version | Formato | Tamano del pack | Expertos | Precision de expertos | Licencia |
|---|---|---:|---:|---|---|
| MXFP4 (`...-Native-MXFP4`) | XeWay Native | 510,22 GB | 288,78 GB | MXFP4 lossless, 40 capas, 120/120 roles | MIT |
| INT3 (`...-Native-INT3`, esta) | XeWay Native | 454,17 GB | 232,72 GB | Mixta INT3 (`3,425 bpw`, 21 MXFP4 + 99 AutoRound3) | MIT |
| INT2 (`...-Native-INT2`) | XeWay Native | 386,22 GB | 164,77 GB | Mixta INT2 (`2,425 bpw`, 21 AutoRound3 + 99 AutoRound2) | MIT |

No disponible la comparacion con modelos de otros fabricantes o formatos dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Solo ejecutable con XeWay 2.0.0 y hardware Intel Arc en Linux; no hay rutas documentadas para NVIDIA, AMD, vLLM, llama.cpp ni Ollama.
- El pack mide 454,17 GB: el rango de tolerancia es estrecho y exige NVMe/SSD local rapido; el uso sobre red (CIFS/SMB/NFS) esta desaconsejado.
- La cuantizacion INT3 (AutoRound3, grupos de 128) introduce perdida no nula; el autor no publica evaluaciones de calidad (MMLU, HumanEval, etc.) para este tier, por lo que el impacto en tareas sensibles a precision no es medible a partir de la informacion disponible.
- En configuraciones con poca VRAM/RAM los expertos se derraman a disco, y la decodificacion especulativa puede aumentar las lecturas unicas de SSD: en 3x B70, DSpark baja de 2,392 a 1,577 tok/s.
- Riesgo de alucinacion en contexto largo y vision: no se documentan evaluaciones de fidelidad ni tasas de error.
- La model card no especifica idiomas soportados ni comportamientos multilingues; el soporte fuera de ingles no puede asumirse.
- Tool calling, function calling y uso como agente no estan documentados; validarlos antes de integrarlos en produccion.
- La licencia del pack es MIT, pero la model card no detalla las condiciones del modelo base; conviene revisar la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- Las etiquetas think y el modo de razonamiento se mencionan en la model card sin documentar su comportamiento ni su coste de tokens.

## Enlaces

- [Modelo en Hugging Face: XeWay/DeepSeek-V4.1-Flash-1214-AutoRound-Native-INT3](https://huggingface.co/XeWay/DeepSeek-V4.1-Flash-1214-AutoRound-Native-INT3)
- [Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [Checkpoint de partida: intel-ai/DeepSeek-V4.1-Flash-1214-MXFP4-AutoRound](https://huggingface.co/intel-ai/DeepSeek-V4.1-Flash-1214-MXFP4-AutoRound)
- [Tier MXFP4: XeWay/DeepSeek-V4.1-Flash-1214-AutoRound-Native-MXFP4](https://huggingface.co/XeWay/DeepSeek-V4.1-Flash-1214-AutoRound-Native-MXFP4)
- [Tier INT2: XeWay/DeepSeek-V4.1-Flash-1214-AutoRound-Native-INT2](https://huggingface.co/XeWay/DeepSeek-V4.1-Flash-1214-AutoRound-Native-INT2)
- [Repositorio del motor XeWay](https://github.com/WelcomeToTheWeb/XeWay)
