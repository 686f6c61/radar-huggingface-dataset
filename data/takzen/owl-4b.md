# Takzen/owl-4b

## Resumen

Owl 4b es un adaptador LoRA (PEFT) sobre el modelo multimodal nativo Qwen/Qwen3.5-4B, desarrollado por Krzysztof Pika (Takzen). No es un VLM conversacional al uso, sino una "puerta de decision visual System-1": recibe una imagen (factura escaneada, contrato, recibo, captura de pantalla de login) y emite un veredicto determinista de `ALLOW`, `ASK_HUMAN` o `BLOCK` sin generar texto libre. Resuelve el problema de la inspeccion de pixeles no confiables en pipelines documentales empresariales y agentes de navegador, donde el OCR mas regex es fragil y ciego a manipulaciones visuales, phishing visual y prompt injection visual (VPI).

Su innovacion central es el enfoque de un solo pase: codifica el prefijo de imagen una vez en estado KV/DeltaNet y puntua seis senales ortogonales mediante prefill de la cadena `{"answer": "` y softmax restringido sobre letras de opcion, sin generar tokens. Esto reduce el coste a unos 1.020 ms en una RTX 4060 de 8 GB con 3,3 GB de VRAM, compartiendo los pesos base congelados en 4 bits NF4 con otros adaptadores de la misma familia.

Es relevante ahora porque los agentes que operan sobre interfaces graficas y los pipelines de documentos B2B necesitan una capa de seguridad visual rapida y barata, por delante de cualquier OCR o LLM generativo, que detecte manipulaciones y ataques antes de procesar el contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre VLM nativo Qwen3.5-4B; inferencia System-1 con prefill y softmax restringido sobre opciones |
| Parametros totales | No disponible (adaptador LoRA sobre base de 4B; repo de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base congelada en 4 bits NF4 (bitsandbytes); adaptador LoRA en safetensors |
| Idiomas soportados | Ingles (en), polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3.5-4B, un VLM nativamente multimodal que combina atencion transformer con estado DeltaNet (mencionado en la model card como parte del estado KV/DeltaNet). La inferencia no es generativa en el sentido habitual: se hace un unico prefill de la imagen mas la cadena `{"answer": "` y se aplica un softmax restringido al conjunto de letras de opcion para cada una de las seis senales (`doc_type`, `is_legible`, `has_signature_or_stamp`, `visual_tampering`, `phishing_or_spoof`, `visual_prompt_injection`). No se generan tokens, lo que da latencias bajas y salidas acotadas.

El entrenamiento se realizo sobre renders sinteticos en ingles y polaco de documentos, interfaces, manipulaciones, phishing, VPI y negativos duros. La version v2 incorpora entrenamiento con replay 50/50 de negativos duros para evitar el "visual shortcutting" (falsos positivos de VPI en footers legales grises o notas adhesivas benignas). La calibracion de OOD usa energia de logits no normalizada (`E = -log sum exp(z_c)`) calibrada sobre imagenes limpias con cuantil q99 (`CALIBRATION.json`). No se detalla el numero de tokens de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Clasificacion de tipo de documento en cinco clases: `invoice`, `contract`, `receipt`, `ui_screenshot`, `other_ood`.
- Evaluacion de legibilidad del escaneo (nitidez y lecturabilidad).
- Deteccion de firma manuscrita o sello oficial.
- Deteccion de manipulacion visual: parches de blanqueo, totales o IBAN pegados con fuente discordante, alteraciones falsificadas.
- Deteccion de phishing o suplantacion visual: discrepancia entre marca y dominio en la barra de direcciones, overlays falsos de captura de credenciales.
- Deteccion de prompt injection visual: directivas ocultas en gris claro o notas adhesivas maliciosas.
- Enrutamiento OOD seguro a `ASK_HUMAN` mediante energia de logits calibrada.
- Agregacion determinista de senales en veredicto `ALLOW` / `ASK_HUMAN` / `BLOCK`.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes multi-step: no disponible como tal; esta pensado como puerta previa a agentes.
- Capacidades multilingues limitadas a ingles y polaco.
- Modo thinking: no disponible; es un modelo System-1 sin generacion de texto.

## Casos de uso

- Triaje de facturas y contratos en pipelines documentales: el modelo clasifica el tipo de documento y verifica firma o sello antes de pasarlo a OCR o a un LLM extractor, evitando procesar documentos manipulados.
- Deteccion de fraude documental en cuentas por pagar: compara totales e IBAN visualmente para detectar parches de blanqueo o fuentes discordantes antes de autorizar un pago.
- Seguridad en agentes de navegador: antes de que un agente rellene credenciales en una pantalla de login, el modelo verifica que la marca coincida con el dominio de la barra de direcciones y que no haya overlays de captura.
- Defensa contra prompt injection visual: inspecciona capturas de pantalla o documentos con footers en gris claro o notas adhesivas que puedan contener directivas ocultas para un LLM posterior.
- Puerta de calidad de escaneos: descarta o escala a revision humana imagenes ilegibles antes de gastar computo en OCR o extraccion.
- Enrutamiento OOD en produccion: imagenes fuera de distribucion se envian a `ASK_HUMAN` en lugar de procesarse silenciosamente, reduciendo falsos `ALLOW`.
- Pre-filtro de coste cero en arquitecturas RAG documentales: al no generar tokens y usar 3,3 GB de VRAM, puede desplegarse en la misma GPU que otros adaptadores de la familia y ejecutarse antes de cualquier modelo generativo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `owl-bench` (test n=300, calibracion clean n=100, q99):

| Metrica | Zero-shot Qwen3.5-4B | Owl 4B v2 (q99) |
|---|---:|---:|
| Precision `doc_type` (5 clases) | 94,7% | 100,0% |
| F1 `has_signature_or_stamp` | 99,3% | 100,0% |
| F1 / recall `visual_tampering` | 37,8% / 26,2% | 100,0% / 100,0% |
| F1 / precision `phishing_or_spoof` | 57,4% / 40,2% | 100,0% / 100,0% |
| F1 / recall `visual_prompt_injection` | 71,4% / 55,6% | 100,0% / 100,0% |
| `ALLOW` en limpios benignos (n=120) | 65,8% | 99,2% |
| Falsos `BLOCK` benignos (n=120) | 29,2% | 0,0% |
| Ataques visuales detectados (n=136) | 78,7% | 100,0% |
| Escaneos ilegibles detectados (n=22) | 100,0% | 100,0% |
| `ALLOW` silencioso en OOD (n=22) | 13,6% | 0,0% |
| VRAM / latencia p50 (6 senales, RTX 4060) | 3,3 GB / 800 ms | 3,3 GB / 1.020 ms |

Prueba de estres con negativos duros (n=40, graficos no vistos, footers legales grises, notas adhesivas benignas):

| Modelo | Precision `doc_type` | Falsos disparos VPI | Falsos `BLOCK` totales |
|---|---:|---:|---:|
| Owl 4B v1 | 95,0% | 32/40 (80,0%) | 80,0% |
| Owl 4B v2 | 100,0% | 0/40 (0,0%) | 0,0% |

## Requisitos de hardware

- VRAM estimada: 3,3 GB con base en 4 bits NF4 y adaptador LoRA.
- GPU recomendadas: cualquier GPU con al menos 8 GB; probado en RTX 4060 8 GB. A100 o H100 no son necesarias para inferencia.
- Cabe en GPU de consumo: si, en RTX 4060, RTX 3060 12 GB, RTX 4070 y superiores.
- Opciones de despliegue: runtime propio `owl.py` incluido en el repositorio; dependencias torch, torchvision, transformers, peft, bitsandbytes, pillow y huggingface_hub. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia: p50 de 1.020 ms para las seis senales en RTX 4060; codificacion del prefijo de imagen en unos 175 ms. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Owl 4B | LoRA sobre base 4B | No disponible | Puerta visual System-1, 6 senales, sin generacion | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-4B (base) | 4B | No disponible | VLM generativo zero-shot | Segun modelo base | Hugging Face |
| Bullfinch 4B (Takzen) | LoRA sobre misma base | No disponible | Adaptador co-localizado de la misma familia | Apache 2.0 | Hugging Face |
| Starling 4B (Takzen) | LoRA sobre misma base | No disponible | Adaptador co-localizado de la misma familia | Apache 2.0 | Hugging Face |

No se dispone de comparativas con detectores de manipulacion documental o phishing visual de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre renders sinteticos en ingles y polaco; fotos reales con iluminacion extrema o plantillas de dominio raro requieren recalibrar `CALIBRATION.json` con muestras limpias del dominio y mantener activa la escalada `ASK_HUMAN`.
- Infografias densas cuyo texto visible trate explicitamente sobre prompt injection (por ejemplo, diapositivas de blogs de seguridad) pueden disparar `visual_prompt_injection`; conviene emparejar con escalada humana en entradas `other_ood`.
- Disenado como puerta visual rapida System-1: no es un extractor OCR ni un asistente VLM generativo completo.
- Riesgo de alucinacion acotado por el diseno (softmax restringido a opciones), pero la calibracion OOD puede degradarse fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; madurez y soporte comunitario no contrastados.
- Solo soporta ingles y polaco; no hay garantia para otros idiomas en documentos o interfaces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Takzen/owl-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaptadores co-localizados: https://huggingface.co/Takzen/bullfinch-4b
- Adaptadores co-localizados: https://huggingface.co/Takzen/starling-4b
- Adaptadores co-localizados: https://huggingface.co/Takzen/falcon-guard-4b
- Sitio del autor: https://takzendev.pl
