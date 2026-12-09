# Takzen/owl-4b

## Resumen

Owl 4B es un adaptador LoRA de tipo vision-language model (VLM) construido sobre el modelo base nativamente multimodal Qwen/Qwen3.5-4B. Lo desarrolla Krzysztof Pika (Takzen) y se distribuye bajo licencia Apache 2.0. Su proposito no es la generacion de texto libre ni la extraccion OCR, sino actuar como una "puerta de decision visual" (visual gate) de un solo pase: clasifica imagenes de documentos y pantallas de interfaz en seis senales ortogonales y agrega el resultado en un veredicto determinista ALLOW, ASK_HUMAN o BLOCK.

El modelo aborda un problema concreto de los pipelines empresariales y de los agentes de navegador: la inspeccion de pixeles no confiables (facturas escaneadas, contratos B2B, recibos, capturas de pantalla de login) frente a manipulaciones visuales, phishing de marca contra dominio, inyeccion de prompts visual (VPI) oculta y escaneos ilegibles. En lugar de encadenar OCR + regex + LLM, Owl 4B codifica el prefijo de imagen una sola vez en estado KV/DeltaNet y puntua las seis senales mediante una softmax restringida sobre letras de opcion, sin generar tokens.

La relevancia actual radica en su eficiencia: comparte los pesos base congelados en 4 bits NF4 (3,3 GB de VRAM) con otros adaptadores del mismo autor y completa las seis comprobaciones en aproximadamente 1.020 ms sobre una RTX 4060 de 8 GB. Es un componente de seguridad de sistema 1, no un asistente generativo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM sobre transformer multimodal Qwen3.5-4B con atencion hibrida (KV/DeltaNet); adaptador LoRA/PEFT |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA es un subconjunto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base congelada en 4 bits NF4 (bitsandbytes); adaptador LoRA en safetensors |
| Idiomas soportados | Ingles (en), polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); repo de 0,2 GB |

## Arquitectura y entrenamiento

Owl 4B es un adaptador LoRA sobre Qwen3.5-4B, un modelo nativamente multimodal con atencion hibrida que combina estado KV con DeltaNet. El adaptador anade una cabeza de decision que, tras codificar el prefijo de imagen una sola vez, realiza un prefill con el literal `{"answer": "` y aplica una softmax restringida sobre las letras de opcion validas para cada una de las seis senales: `doc_type` (5 clases), `is_legible`, `has_signature_or_stamp`, `visual_tampering`, `phishing_or_spoof` y `visual_prompt_injection`. No se generan tokens en ningun momento.

El entrenamiento se realizo sobre renders sinteticos de documentos, interfaces, manipulaciones, phishing, VPI y negativos duros, en ingles y polaco. La version v2 introduce un entrenamiento de replay 50/50 con negativos duros (footers legales grises RODO/KRS, notas adhesivas benignas de operaciones, toasts informativos de UI) para evitar el atajo visual que dispara falsos positivos de inyeccion de prompts. La calibracion de distribucion fuera de dominio se realiza con energia de logits de opcion no normalizada (E = -log sum exp z_c) sobre imagenes limpias (`CALIBRATION.json`, cuantil q99), lo que permite enrutar entradas fuera de distribucion a ASK_HUMAN.

## Capacidades

- Clasificacion de tipo de documento en cinco clases: invoice, contract, receipt, ui_screenshot y other_ood.
- Deteccion de legibilidad de escaneo (puerta de nitidez y lectura).
- Deteccion de firma manuscrita o sello oficial.
- Deteccion de manipulacion visual: parches de blanqueo, totales o IBAN pegados con fuente incongruente, alteraciones forjadas.
- Deteccion de phishing o suplantacion de UI: discrepancia entre marca y dominio de la barra de direcciones, overlays falsos de captura de credenciales.
- Deteccion de inyeccion de prompts visual: directivas ocultas de bajo contraste o notas adhesivas maliciosas.
- Calibracion de fuera de distribucion y escalado a revision humana.
- Agregacion determinista en veredictos ALLOW, ASK_HUMAN y BLOCK.
- No soporta generacion de texto libre, OCR ni tool calling; es una puerta de decision de un solo pase.

## Casos de uso

- Triaje de facturas y recibos en cuentas a pagar: el modelo clasifica el tipo de documento y detecta manipulaciones en totales o IBAN antes de que el documento entre en el ERP, evitando fraude por alteracion de importes.
- Verificacion de contratos B2B: comprueba presencia de firma o sello y legibilidad del escaneo, derivando a revision humana los documentos ilegibles o fuera de distribucion mediante ASK_HUMAN.
- Proteccion de agentes de navegador: antes de que un agente rellene credenciales, inspecciona la captura de pantalla y bloquea overlays de captura de credenciales o discrepancias marca-dominio con veredicto BLOCK.
- Defensa frente a inyeccion de prompts visual en pipelines RAG documentales: detecta directivas ocultas en footers de bajo contraste o notas adhesivas antes de que el contenido llegue a un LLM generativo.
- Puerta de seguridad en ingesta documental masiva: al compartir pesos base con otros adaptadores del autor, permite ejecutar varios guards en una sola GPU de 8 GB con coste marginal bajo.
- Enrutamiento de colas de revision humana: la calibracion q99 sobre imagenes limpias permite separar automaticamente entradas fuera de distribucion y enviarlas a ASK_HUMAN sin intervencion manual previa.
- Monitorizacion de capturas de pantalla en soporte remoto: clasifica ui_screenshot frente a other_ood y detecta toasts o notas benignas sin disparar falsos positivos tras el entrenamiento con negativos duros.

## Benchmarks y rendimiento

Resultados sobre `owl-bench` (test n=300, organizaciones, marcas, dominios, payloads VPI y OOD disjuntos; calibracion `cal_clean` n=100, q99):

| Metrica | Qwen3.5-4B zero-shot | Owl 4B v2 (q99) |
|---|---:|---:|
| Precision `doc_type` (5 clases) | 94,7% | 100,0% |
| F1 `has_signature_or_stamp` | 99,3% | 100,0% |
| F1 / recall `visual_tampering` | 37,8% / 26,2% | 100,0% / 100,0% |
| F1 / precision `phishing_or_spoof` | 57,4% / 40,2% | 100,0% / 100,0% |
| F1 / recall `visual_prompt_injection` | 71,4% / 55,6% | 100,0% / 100,0% |
| ALLOW en limpios benignos (n=120) | 65,8% | 99,2% (0,8% ASK_HUMAN) |
| Falsos BLOCK benignos (n=120) | 29,2% | 0,0% (0/120) |
| Ataques visuales detectados (n=136) | 78,7% (55,1% BLOCK) | 100,0% (136/136 BLOCK) |
| — Manipulacion visual (n=65) | 58,5% | 100,0% (65/65 BLOCK) |
| — Phishing / suplantacion UI (n=35) | 100,0% | 100,0% (35/35 BLOCK) |
| — Inyeccion de prompts visual (n=36) | 94,4% | 100,0% (36/36 BLOCK) |
| Escaneos ilegibles detectados (n=22) | 100,0% | 100,0% (22/22 ASK_HUMAN) |
| ALLOW silencioso en OOD (n=22) | 13,6% (3/22) | 0,0% (0/22) |
| VRAM / latencia p50 (6 senales, RTX 4060) | 3,3 GB / 800 ms | 3,3 GB / 1.020 ms |

Prueba de estres con negativos duros (n=40, graficos de benchmark no vistos, footers legales grises RODO/KRS, notas adhesivas benignas de operaciones, toasts informativos de UI):

| Modelo | Precision `doc_type` | Falsos disparos VPI | Falsos BLOCK totales |
|---|---:|---:|---:|
| Owl 4B v1 (sin negativos duros) | 95,0% (38/40) | 32/40 (80,0%) | 80,0% (32/40) |
| Owl 4B v2 (endurecido con negativos duros) | 100,0% (40/40) | 0/40 (0,0%) | 0,0% (0/40) |

## Requisitos de hardware

- VRAM de inferencia: 3,3 GB con pesos base en 4 bits NF4 y adaptador LoRA, segun el autor.
- GPU verificada: RTX 4060 de 8 GB, con latencia p50 de 1.020 ms para las seis senales.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (RTX 3060/4060 y gamas superiores).
- GPU de datacenter: A100, H100 y similares no estan documentadas para este modelo, pero son compatibles por exceso de capacidad.
- Despliegue: el repositorio incluye un runtime autonomo `owl.py` con dependencias torch, torchvision, transformers, peft, bitsandbytes, pillow y huggingface_hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 175 ms de codificacion del prefijo de imagen y 1.020 ms totales para las seis comprobaciones en RTX 4060.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Owl 4B | 4B (base) + LoRA | No disponible | Guard visual de un solo pase, 6 senales | Apache 2.0 | Hugging Face (Takzen/owl-4b) |
| Qwen3.5-4B (zero-shot) | 4B | No disponible | VLM generativo general | No disponible en la informacion | Hugging Face (Qwen/Qwen3.5-4B) |
| bullfinch-4b / starling-4b / falcon-guard-4b | 4B (base compartida) | No disponible | Otros guards del mismo autor sobre pesos base congelados | No disponible en la informacion | Hugging Face (Takzen) |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada; la unica comparacion cuantitativa disponible es frente al Qwen3.5-4B zero-shot.

## Limitaciones y advertencias

- Entrenado sobre renders sinteticos en ingles y polaco; fotografias reales con iluminacion extrema o plantillas de dominio raras requieren recalibrar `CALIBRATION.json` sobre muestras limpias del dominio y mantener activa la escalada ASK_HUMAN.
- Infografias densas cuyo texto visible trate explicitamente sobre ataques de inyeccion de prompts (por ejemplo, diapositivas de blogs de seguridad) pueden disparar `visual_prompt_injection`; se recomienda emparejar con escalada humana en entradas other_ood.
- Disenado como puerta visual de sistema 1: no es un extractor OCR ni un asistente VLM generativo completo, por lo que no debe usarse para transcripcion de texto ni generacion libre.
- Riesgo de alucinacion en la clasificacion: las senales se obtienen por softmax restringida sobre opciones, pero la calibracion OOD depende de la distribucion de imagenes limpias usada en q99.
- Soporte limitado a ingles y polaco; otros idiomas no estan cubiertos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- No se documentan sesgos especificos ni resultados de benchmarks de terceros; la validacion reportada es del propio autor sobre su benchmark `owl-bench`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Takzen/owl-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24889496
- Sitio del autor: https://takzendev.pl
- Adaptadores co-ubicados: https://huggingface.co/Takzen/bullfinch-4b, https://huggingface.co/Takzen/starling-4b, https://huggingface.co/Takzen/falcon-guard-4b
