# zha-chicken/yanwai-v9-tiny

## Resumen

Yanwai v9 Tiny (言外 v9 Tiny) es un modelo de clasificación de texto en chino desarrollado por zha-chicken, diseñado para detección de pragmática, sarcasmo, hostilidad implícita y hostilidad superficial en conversaciones. Se presenta como un modelo de extremo a extremo —sin reglas regex de hostilidad— orientado a protección en tiempo real de mensajería instantánea y seguridad de comunidades infantiles y juveniles, como relojes inteligentes para niños.

Con 14,3 millones de parámetros y una arquitectura de 6 capas con dimensión oculta 256, el modelo deriva de `hfl/minirbt-h256` mediante destilación de doble profesor (pesos 0,45/0,55). Su relevancia actual reside en su enfoque de despliegue totalmente local: una versión ONNX cuantizada a INT8 por canal de 15,06 MB que funciona en CPU de un solo hilo con latencias de 1,13 a 5,40 ms, permitiendo inferencia sin subir datos a la nube.

El modelo predice de forma conjunta cuatro dimensiones pragmáticas desacopladas: emoción subyacente en 7 clases, sarcasmo/ironía, hostilidad implícita y hostilidad superficial, en contextos independientes, sociales, de diálogo, de ironía de Weibo y de eventos narrativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 6 capas, dimensión oculta 256 (base: `hfl/minirbt-h256`), con cabecera de clasificación múltiple y codificador fonético dual-stream |
| Parametros totales | 14.298.108 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 por canal (QUInt8) en ONNX; pesos FP32 en safetensors |
| Idiomas soportados | Chino (zh) |
| Licencia | CC BY-NC 4.0 (pesos); código y SDK Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `hfl/minirbt-h256`, un transformer compacto de 6 capas y dimensión oculta 256, y se entrena mediante destilación de doble profesor con pesos 0,45/0,55. Incorpora una cabecera de clasificación múltiple que predice cuatro dimensiones pragmáticas desacopladas: emoción subyacente en 7 clases (`neutral`, `joy`, `sadness`, `anger`, `fear`, `disgust`, `surprise`), sarcasmo/ironía, hostilidad implícita y hostilidad superficial.

Una innovación técnica destacable es el codificador fonético dual-stream de mandarín con invariancia `f↔h` del mandarín meridional, que permite detectar insultos enmascarados por homófonos y abreviaturas en pinyin o ASCII (`cnm`, `nmsl`, `sb`). El modelo incluye además una cabecera "reply-pure" para desacoplar la hostilidad superficial del contexto de respuesta. Los buffers de búsqueda fonética del mandarín están embebidos de forma nativa en `model.safetensors`, sin dependencias externas como `pypinyin` en inferencia. El autor declara cero reglas regex de hostilidad y cero fuga del conjunto de test (`feature_version=10`), con auditoría de solapamiento verificada mediante `scripts/audit_v6_leakage.py --synth-v9`. No se detalla el número de tokens de entrenamiento ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación de emoción subyacente en 7 clases, distinguiendo la actitud real del hablante frente a la superficie sarcástica.
- Detección de sarcasmo e ironía dependiente del contexto en respuestas, hilos sociales, ironía de internet china y eventos narrativos.
- Detección de hostilidad implícita: manipulación encubierta, victim blaming con falso giro empático, cumplidos con segunda intención, agresión pasiva, gaslighting/DARVO, chantaje moral y exclusión escolar.
- Detección de hostilidad superficial: insultos directos, amenazas, blasfemias en ASCII o pinyin (`cnm`, `nmsl`, `sb`) y abuso ofuscado con homófonos o emojis.
- Clasificación multi-dominio: `standalone`, `social`, `dialogue`, `weibo-irony` y `event`.
- Inferencia 100 % local y offline, sin subida de datos.
- Despliegue en navegador mediante WASM y en dispositivos de borde.
- No se documenta soporte de tool calling, agentes, visión ni audio.

## Casos de uso

- Seguridad en relojes inteligentes infantiles: el modelo se ejecuta en el propio dispositivo con un ONNX INT8 de 15,06 MB y latencias de 1,13 a 5,40 ms en CPU de un solo hilo, permitiendo filtrar mensajes hostiles en tiempo real sin enviar los chats de los niños a la nube.
- Moderación de chats de comunidades juveniles: clasifica hostilidad implícita y superficial en mensajes de foros o apps de mensajería para escalar casos antes de que deriven en acoso.
- Detección de ciberacoso en tiempo real en mensajería instantánea: el modo `dialogue` analiza la respuesta junto con el mensaje previo para detectar exclusión escolar encubierta como la del ejemplo de la model card.
- Análisis de sarcasmo e ironía en redes sociales chinas: el dominio `weibo-irony` permite detectar ironía en publicaciones de internet china sin depender de reglas léxicas.
- Detección de insultos ofuscados en UGC: el codificador fonético dual-stream detecta abusos escritos con homófonos, pinyin o abreviaturas ASCII, útiles en plataformas donde los usuarios evaden filtros léxicos.
- Análisis de narrativas y eventos: el dominio `event` permite detectar victim blaming con falso giro empático en textos narrativos, aplicable a moderación de reseñas o foros.
- Filtrado en el navegador mediante WASM: la demo local de Hugging Face Spaces demuestra inferencia 100 % en el navegador, útil para extensiones o clientes web que no pueden enviar contenido a servidores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Suite H (22 pares) | 22/22 victorias, ROC AUC 1.000, 0/22 falsos positivos |
| Sonda ciega (31 preguntas) | 31/31 (100 %), incluye 15/15 de blasfemias cortas y 10/10 benignas cortas |
| IM 8 escenarios | 8/8 (0 FP) |
| SCCD social | 0.8172 |
| ToxiCloakCN base | 0.8945 |
| ToxiCloakCN homo_full | 0.8201 |
| COLD test Balanced F1 | +3,87 pt respecto a v8-tiny |
| Paridad INT8 vs FP32 | 100 % de coincidencia en decisiones |

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en ONNX INT8 (15,06 MB de pesos) y aproximadamente 57 MB en FP32 (14,3 M de parámetros).
- GPU recomendadas: no requiere GPU; diseñado para CPU de borde. Utilizable en cualquier GPU consumer (RTX 4090, RTX 3060, etc.), aunque no es su escenario objetivo.
- Compatible con GPU consumer: sí, en todas; también en CPU de reloj inteligente y en navegador vía WASM.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, ONNX Runtime, WASM en navegador; vLLM no está justificado por el tamaño, y llama.cpp/Ollama/TGI no están documentados como soportados.
- Latencia y throughput: en ONNX INT8, p50 de 1,13 a 5,40 ms en CPU de 1 hilo y de 1,17 a 4,35 ms en CPU de 4 hilos (según la model card, 2,83 ms en 4 hilos para frases cortas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Distintivo | Licencia |
|---|---|---|---|---|
| yanwai-v9-tiny | 14,3 M | No disponible | ONNX INT8 de 15,06 MB, WASM, 100 % local | CC BY-NC 4.0 |
| yanwai-v9-lite | 118,4 M | No disponible | Destilación MacBERT de 12 capas, ONNX de 123,6 MB, SCCD social 0.8718 | CC BY-NC 4.0 |
| yanwai-v11+ | No disponible | No disponible | Familia comercial limpia (Apache-2.0/MIT) | Apache-2.0/MIT |
| yanwai-santa | 14 B (destilado) | No disponible | Destilado zero-NC de 14 B | Apache-2.0/MIT |

La familia Yanwai v9 Tiny destaca por su tamaño reducido y despliegue en el dispositivo frente a v9-lite (118,4 M), que obtiene un rendimiento superior en SCCD social (0.8718 frente a 0.8172). Para uso comercial sin restricciones CC BY-NC, el autor recomienda migrar a yanwai-v11+, yanwai-santa, yanwai-nextgen o yanwai-v16.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0 en los pesos: no permite uso comercial. El código y los SDK son Apache-2.0, pero los pesos de las versiones v1 a v10 no son aptos para producción comercial por términos de datos de origen (ToxiCN, CMMA, Comment1000).
- Solo soporta chino; no hay multilingüismo documentado.
- La longitud máxima de contexto no está especificada, lo que limita su uso en conversaciones de ventana larga.
- Riesgo de alucinación en clasificación: las probabilidades son salidas de una cabecera de 7 clases y 3 señales binarias; no hay calibración documentada fuera de los benchmarks listados.
- Los benchmarks reportados son del autor; no se han verificado de forma independiente.
- Sesgos potenciales en datos de internet chino y jerga juvenil; el rendimiento en otras variantes dialectales no está documentado salvo la invariancia `f↔h` del mandarín meridional.
- Requiere `trust_remote_code=True` por usar código personalizado.
- Los resultados de la sonda ciega y de Suite H corresponden a conjuntos del autor, con posible sobreajuste a los dominios cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-v9-tiny
- Demo WASM en Hugging Face Spaces: https://huggingface.co/spaces/zha-chicken/yanwai
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Colección yanwai-v11+: https://huggingface.co/collections/zha-chicken/yanwai-v11-chinese-pragmatics-and-hostility-family-6b1cd39be518af92e6453b80
- Colección yanwai-santa: https://huggingface.co/collections/zha-chicken/yanwai-santa-14b-distilled-zero-nc-pragmatics-family-6b30961306fc856a2c44a4b8
- Release yanwai-nextgen: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-nextgen
- Release yanwai-v16: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v16
- Modelo base: https://huggingface.co/hfl/minirbt-h256
- Modelo hermano yanwai-v9-lite: https://huggingface.co/zha-chicken/yanwai-v9-lite
