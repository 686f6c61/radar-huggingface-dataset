# nxtlvltech/Tencent-Hy4.1-Flash-B-Line

## Resumen
Tencent-Hy4.1-Flash-B-Line es un hub de distribucion y cuantizacion derivado de tencent/Hy4.1-flash-INT4, mantenido por el autor nxtlvltech. No es un modelo propio, sino un repositorio empaquetado como co-diseno de pila completa (motor, cuantizaciones y drafters) optimizado especificamente para la B-Line v1.5.7 sobre hardware Intel Arc (Battlemage y Panther Lake). El pipeline declarado es image-text-to-text, con arquitectura MoE y capacidades multimodales (vision), lo que lo convierte en un modelo conversacional de imagen-texto con mezcla de expertos.

El problema que resuelve es practico: permitir ejecutar un modelo MoE multimodal cuantizado en tarjetas consumer y profesionales de Intel Arc con un equilibrio verificado entre tamano, precision y velocidad. Los paquetes incluidos van desde un «INT4-Main» casi sin perdida (80,53 GiB, KL = 0,00000) hasta un pack IQ2-XXS de 45,97 GiB pensado para 1-2 tarjetas Arc y configuraciones de 12, 16, 48, 64 y 96 GB. Se acompanan de un drafter afinado (DBlaze V3, 1,19 GiB) y paquetes de vision (SigLIP2-So400m) y Engram.

Es relevante ahora porque el ecosistema Intel Arc no dispone habitualmente de pilas tan integradas para modelos MoE multimodales de este tamano: el autor publica cifras medidas de prefill, decodificacion y compresion de calidad (KL, Brier, NIAH) que sirven como referencia para validar despliegues en produccion. La informacion disponible no detalla el numero total de parametros ni el emisor original de nivel de arquitectura de Hy4.1-flash; esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal con vision; componentes Engram de 4 capas y decoder SigLIP2-So400m |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens nativos (4,63 GiB de KV; NIAH PASS a 1M) |
| Tipos de cuantizacion | INT4 (oficial sin perdida), IQ3-S, IQ2-S, IQ2-XXS; ademas FP8-E4M3 (Engram), NF4-G32 (Engram), Q8 (vision SigLIP2) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-1.0 (license: other) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es tencent/Hy4.1-flash-INT4, referenciado como modelo origen sobre el que se aplica cuantizacion. La arquitectura declarada en tags es MoE con capacidades multimodales (vision) y un componente Engram de 4 capas en formato HY41ENG1 (FP8-E4M3 o NF4-G32). El repositorio no ofrece informacion sobre datos de entrenamiento, número de tokens, composicion del dataset ni procesos de RLHF o DPO; esos datos no estan disponibles.

Las innovaciones documentadas son de despliegue y cuantizacion, no de entrenamiento: cuantizaciones con imatrix en 5 dominios y RCO que mantienen alta precision en atencion, tronco denso, router y Engram; packs que empaquetan 12,4 GB menos que IQ2_CH con mayor precision (38/44 = 86,4 % frente a 35/44 = 79,5 %); y un drafter afinado DBlaze-FT-Hy4.1-Flash V3 que reduce un 40,7 % el error de Brier y un 41,8 % las propuestas desperdiciadas frente al DFly2.1 stock. El motor B-Line v1.5.7 implementa prefill de expertos en frio con streaming PCIe, cache dinamico de expertos en VRAM con W-TinyLFU, decodificacion Wave-2 IQ XMX y una implementacion de decodificacion especulativa de 0,45 GiB de VRAM.

## Capacidades
- Generacion de texto conversacional multi-turno con contexto nativo de hasta 1M tokens.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante vision SigLIP2-So400m AnyRes, con encode en 6,8-14,6 ms en GPU o modo CPU sin VRAM.
- Razonamiento y utilidades de largo contexto: prueba NIAH PASS a 1M con 4,63 GiB de KV.
- Decodificacion especulativa acelerada con DBlaze V3 (mejora sobre 7/7 posiciones greedy y 6/7 en chat).
- Soporte de cuantizacion agresiva (INT4, IQ3-S, IQ2-S, IQ2-XXS) con packs separados de Engram (FP8 y NF4-G32) para ajustar memoria.
- Compatibilidad con todo el lineup Intel Arc Battlemage y Panther Lake: Arc Pro B70/B65/B60/B50, Arc B580 y la iGPU Arc B390 de 64 GB.
- No se documentan en la informacion disponible funcionalidades de tool calling, function calling, agentes multi-paso, audio ni modo thinking explicito.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1M tokens de contexto, lo que permite mantener historiales extensos o bases de conocimiento inyectadas sin truncar; las cuantizaciones IQ2-XXS de 45,97 GiB encajan en 2 tarjetas Arc o configuraciones de 48-64 GB.
- Analisis de imagenes en escritorio con GPU Intel: con el paquete Vision-Hy41 (0,87 GiB, lossless BF16) sobre Arc B580 de 12 GB o B50 de 16 GB, el modelo puede describir imagenes, extraer texto de capturas o responder preguntas sobre documentos fotografiados sin GPU dedicada de NVIDIA.
- Asistentes de codigo y documentos tecnicos de gran longitud: con el pack INT4-Main (80,53 GiB, KL = 0,00000), el modelo sirve para revisar repositorios o especificaciones extensas explotando la ventana de 1M y el prefill de 2.495-2.859 tok/s entre 4K y 120K tokens en 4x Arc Pro B70.
- Investigacion en multimodalidad sobre hardware accesible: el co-diseno de cuantizaciones (imatrix de 5 dominios, RCO) y drafters permite reproducir experimentos de vision-lenguaje con cifras de calidad y velocidad medidas, utiles para comparar aproximaciones de cuantizacion.
- Despliegue de inferencia de bajo presupuesto en servidor EPYC + 1 tarjeta Arc Pro B70: el pack IQ2-XXS alcanza 1.236-1.278 PP y 73,7 tok/s de media no vista (T=1.0) con un maximo de 117,5 tok/s, suficiente para cargas internas de chat o generacion asistida con una sola tarjeta.
- Procesamiento por lotes de alto rendimiento en 4x Arc Pro B70: con INT4-Main se mide C=8 a 331,2 tok/s, util para pipelines de resumen, clasificacion o generacion masiva con concurrencia moderada.
- Portatiles Panther Lake con 64 GB: el paquete Engram-NF4-G32 (33,19 GiB, cos 0,9962) junto con el drafter DBlaze V3 permite ejecutar el modelo en iGPU Arc B390 con 0 GiB de VRAM dedicada para vision y Engram.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---:|---|
| KL (INT4-Main) | 0,00000 | "Official Lossless", 100,00 % top-1 |
| KL (3xB70 IQ3S-Flagship) | 0,01240 | Reduccion KL de -40,5 % frente a RCO |
| KL (2xB70 IQ2S-Mix) | 0,04781 | Reduccion KL de -24,0 % |
| KL (2xB60 IQ2XXS-Mix) | 0,11192 | 45,97 GiB |
| Calidad pack IQ2-XXS | 38/44 (86,4 %) | frente a 35/44 (79,5 %) del IQ2_CH, 12,4 GB menores |
| Prefill (PP), 1x B70 IQ2XXS | 1.236-1.278 tok/s | 4K-128K; 1.240 PP a 128K; 710 PP a 1M |
| Decodificacion 1x B70, IQ2XXS, plain | 40,6 tok/s | T=1.0, sin drafter |
| Decodificacion 1x B70, IQ2XXS + DBlaze V3 | 73,7 tok/s media / 117,5 pico | T=1.0, no vista |
| Decodificacion 2x B70, IQ2XXS + DBlaze V3 | 130,0 media / 190,6 pico | T=1.0 |
| Decodificacion 4x B70, IQ2XXS + DBlaze V3 | 161,6 media / 228,9 pico | T=1.0 |
| Decodificacion INT4-Main, 4x B70 | 102,0 tok/s plain; 139,0 (237,0 pico) con DBlaze V3 | C=8: 331,2 tok/s |
| Prefill INT4-Main | 2.495-2.859 tok/s | 4K-120K, 5/5 NIAH |
| NIAH 1M | PASS | 4,63 GiB KV |
| Encode de vision | 6,8-14,6 ms GPU | cos 0,9996-0,9999 |
| DBlaze V3 frente a DFly2.1 | -40,7 % Brier, -41,8 % propuestas desperdiciadas | 7/7 greedy, 6/7 chat |

## Requisitos de hardware

| Hardware | Pack | Prestaciones destacadas |
|---|---|---|
| 1x Arc Pro B70 (32 GB) | 2xB60-48GB-IQ2XXS-Mix | 40,6 tok/s plain; 73,7 media / 117,5 pico con DBlaze V3 |
| 1x Arc Pro B70 + CPU escritorio 16T | 2xB60-48GB-IQ2XXS-Mix | 55,5 media / 92,8 pico con DBlaze V3; 1.256 PP |
| 2x Arc Pro B60 / 48 GB | 2xB60-48GB-IQ2XXS-Mix | VRAM puro |
| 2x Arc Pro B70 | 2xB70-64GB-IQ2S-Mix | 57,56 GiB, 256/256 expertos en VRAM |
| 3x Arc Pro B70 (96 GB) o 4x Arc Pro B60 | 3xB70-96GB-IQ3S-Flagship | 71,14 GiB, 73,4-75,5 tok/s plain, 114,4-139,7 con drafter |
| 4x Arc Pro B70 | INT4-Main | 80,53 GiB, 102,0 tok/s plain; 331,2 tok/s a C=8 |
| Arc B580 (12 GB) / B50 (16 GB) | 2xB60-48GB-IQ2XXS-Mix | auto-fit via streaming y cache en VRAM |
| Panther Lake Arc B390 (64 GB) | IQ2XXS-Mix + Engram-NF4-G32 | ejecucion en iGPU |

- VRAM estimada: el pack mas pequeno ocupa 45,97 GiB en disco; los paquetes de soporte (DBlaze 1,19 GiB, Vision 0,87 GiB, Engram-NF4-G32 33,19 GiB, Engram-FP8 61,47 GiB) pueden residir en RAM del sistema. El motor usa un minimo de 0,45 GiB de VRAM para el drafter y de 0 a 0,000 GiB para vision o Engram en modo CPU/streaming.
- GPU recomendadas: Arc Pro B70 (32 GB) como pilar, Arc Pro B60 (24 GB), B65, B50 (16 GB) y B580 (12 GB); el autor documenta soporte explicito para 1x a 4x tarjetas.
- Cabe en GPU consumer Intel: Arc B580 (12 GB) y B50 (16 GB) se validan con auto-fit en VRAM; no hay datos sobre tarjetas NVIDIA o AMD en la informacion proporcionada.
- Opciones de despliegue: la pila propietaria B-Line v1.5.7 (repositorio en GitHub) sobre Intel Arc; no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: los valores tabulados en la seccion de benchmarks son las mediciones publicadas; la latencia por token no se reporta de forma directa.

## Comparativa con modelos similares

| Aspecto | Tencent-Hy4.1-Flash-B-Line | Tencent-Hy4.1-flash-INT4 (base) | Otros modelos comparables |
|---|---|---|---|
| Tipo | Co-diseno cuantizado y motor B-Line | Modelo base oficial en INT4 | no disponible |
| Parametros | no disponible | no disponible | no disponible |
| Contexto | 1M nativo | no disponible | no disponible |
| Licencia | tencent-hy-1.0 | no disponible | no disponible |
| Disponibilidad | Hugging Face, Intel Arc | Hugging Face | no disponible |
| Rendimiento | cifras KL, NIAH, tok/s medidas | sin perdida (referencia) | no disponible |

No se dispone de modelos comparables identificados en la informacion proporcionada; la comparativa se limita al modelo base.

## Limitaciones y advertencias
- Las cifras de calidad y velocidad publicadas corresponden al motor B-Line v1.5.7 y al hardware Intel Arc descrito; no son extrapolables a otros backends o GPUs sin revalidacion.
- La licencia tencent-hy-1.0 puede imponer condiciones de uso comercial; debe revisarse el archivo LICENSE antes de desplegar en produccion.
- El modelo es un derivado cuantizado; las cuantizaciones agresivas (IQ2-S, IQ2-XXS) implican degradacion medible (KL 0,04781 y 0,11192) y perdida de calidad frente a INT4.
- Riesgo de alucinacion: no se documentan evaluaciones especificas de veracidad o tasa de alucinacion en la informacion proporcionada.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Sesgos conocidos: no documentados en la model card.
- El co-diseno depende de software propietario (B-Line) y de un drafter afinado; la ausencia del paquete Engram-FP8 o de Engram-NF4-G32 puede impedir alcanzar la calidad completa segun el propio autor.
- El contexto de 1M requiere 4,63 GiB de KV adicionales, lo que puede agotar VRAM en tarjetas de 12-16 GB.
- El repositorio ocupa 508,6 GB, por lo que el almacenamiento y la anchura de banda de descarga son restrictivos.

## Enlaces
- Hugging Face: https://huggingface.co/nxtlvltech/Tencent-Hy4.1-Flash-B-Line
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Motor B-Line v1.5.7: https://github.com/nxtlvlyt/b-line/releases/tag/v1.5.7
- Drafter DBlaze-FT-Hy4.1-Flash: https://huggingface.co/nxtlvltech/DBlaze-FT-Hy4.1-Flash
