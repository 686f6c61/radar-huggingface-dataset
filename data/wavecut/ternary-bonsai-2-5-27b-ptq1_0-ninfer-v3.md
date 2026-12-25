# WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-v3

## Resumen

Ternary Bonsai 2.5 27B PTQ1_0 NInfer v3 es un artefacto de cuantizacion ternaria ultrabaja (1,75 bits por peso) del modelo multimodal Ternary Bonsai 2.5 27B de PrismML, empaquetado en el formato propietario `.ninfer` para el motor de inferencia NInfer-all, un fork mantenido por WaveCut del motor NInfer. El modelo original procede de un checkpoint tipo Qwen3.8 de 27B de parametros con torre de vision, convertido a pesos ternarios mediante cuantizacion post-entrenamiento (PTQ1_0), con rotaciones de Hadamard aplicadas a las proyecciones para preservar la calidad.

La relevancia de este artefacto es practica: comprime un modelo multimodal de 27B en un unico fichero de 6,17 GiB (6.625.487.872 bytes) que cabe holgadamente en GPUs de consumo como la RTX 3090, 4090 o 5090, y tambien en RTX PRO 6000. El motor NInfer-all anade soporte para el formato `gguf_ptq1_0` y para la Use auxiliar `hadamard_signs`, ademas de un cabezal MTP (multi-token prediction) y un cabezal de propuesta para decodificacion especulativa.

Conviene tener claro que no es un modelo autonimo: es una reempaquetacion del release GGUF de PrismML pensada exclusivamente para NInfer-all. Las builds estandar de NInfer rechazan el fichero. El repositorio acumula unas 24.984 descargas y 3 likes, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 64 capas con capas GDN (Gated Delta Network) y torre de vision Qwen3.8-27B; cabezal MTP de una capa |
| Parametros totales | 27B (denominacion del modelo base; no se desglosa el recuento exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona "las ventanas mas largas" sin cifra) |
| Tipos de cuantizacion | Ternaria PTQ1_0 (1,75 bits/peso, bloques de 128 valores ternarios en 28 bytes); cabezal MTP en Q4_0; torre de vision en Q4/Q5/Q6/Q8; controles GDN en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (6,17 GiB), conversion desde GGUF PTQ1_0 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 64 capas derivado de la familia Qwen3.8-27B, con capas GDN (Gated Delta Network) que aportan componentes de tipo state-space recurrentes junto con la atencion clasica. El artefacto conserva los controles GDN (`A_log`, `dt_bias`, normas, convolucion) en BF16 y FP32, restaurados segun las convenciones del exportador de llama.cpp. Las proyecciones de texto, el cabezal de salida y la tabla de tokens se almacenan en formato `gguf_ptq1_0`: bloques de 128 valores ternarios codificados en 28 bytes (cinco digitos en base 3 por byte y una escala binary16), rotados con Hadamard tal como los guarda PrismML, con el vector de signos de cada anchura de entrada restaurado por el motor.

Incluye un cabezal MTP tomado del bloque 64 del GGUF `-mtp` original (matrices en Q4_0, afinado por PrismML a partir del cabezal de Bonsai 2) y un cabezal de propuesta que reutiliza las filas del cabezal de salida para los 131.072 tokens mas frecuentes del ranking de NInfer, lo que permite decodificacion especulativa sin drafter externo. La torre de vision es la del `mmproj` original (Qwen3.8-27B) en formatos de grupo Q4/Q5/Q6/Q8. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO. Bonsai 2.5 no tiene adaptador DFlash2 (a diferencia de Bonsai 2 27B).

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline `image-text-to-text`, con entrada de imagen y texto.
- Comprension de imagenes mediante la torre de vision Qwen3.8-27B incluida en el artefacto.
- Decodificacion especulativa mediante cabezal MTP y cabezal de propuesta (131.072 tokens), sin drafter externo.
- Conversaciones multi-turno con plantilla de chat `qwen3_8.jinja`.
- Capacidades de codigo y matematicas: no documentadas explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Inferencia multimodal en GPU de consumo: al ocupar 6,17 GiB en disco, el modelo puede cargarse en una RTX 3090, 4090 o 5090 y atender tareas de imagen-texto sin depender de un servidor externo. Es adecuado para prototipado local y entornos con presupuesto de VRAM limitado.
- Servicio de chat de baja latencia en un solo flujo: segun la model card, PTQ1_0 decodifica una peticion mas rapido que PQ2_0 sin drafter en todas las tarjetas medidas, por lo que encaja en asistentes interactivos de un solo usuario frente a cargas por lotes.
- Despliegue en estaciones de trabajo con RTX PRO 6000: la incapacidad de cargar modelos de 27B en BF16 en 96 GB obliga a cuantizar; esta version ternaria libera VRAM para ventanas de contexto largas y para la torre de vision.
- Decodificacion especulativa integrada: el cabezal MTP y el de propuesta permiten acelerar la generacion sin necesidad de un modelo draft adicional, util en pipelines de resumen o transcripcion en lote.
- Evaluacion de tecnicas de cuantizacion ternaria: investigadores que comparan PTQ1_0 frente a PQ2_0 o frente a Bonsai 2 27B pueden reproducir las cifras de perplejidad (6,667 frente a 6,665 y 5,631) con el mismo motor.
- Prototipado de asistentes con entrada de imagen: al incluir la torre `mmproj` Q4/Q5/Q6/Q8, permite construir demos de descripcion de imagenes o extraccion de informacion visual sin infraestructura dedicada.
- Reproduccion de entornos de desarrollo: el Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta) facilita fijar una imagen concreta para pruebas reproducibles.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de precision (MMLU, HumanEval, GSM8K, etc.). Los unicos datos numericos son de perplejidad y velocidad de decodificacion:

| Metrica | Ternary Bonsai 2.5 27B PTQ1_0 | Ternary Bonsai 2.5 27B PQ2_0 | Bonsai 2 27B |
|---|---|---|---|
| Perplejidad | 6,667 | 6,665 | 5,631 |
| Tamano en disco | 6,17 GiB | no disponible | 8,87 GiB |
| tok/s (short chat, RTX 3090) | no disponible en la info | no disponible en la info | 201,4 |
| tok/s (short chat, RTX 4090) | no disponible en la info | no disponible en la info | 244,8 |
| tok/s (short chat, RTX 5090) | no disponible en la info | no disponible en la info | 368,2 |
| tok/s (short chat, RTX PRO 6000) | no disponible en la info | no disponible en la info | 361,7 |

Las cifras de throughput de Bonsai 2 27B corresponden a septiembre de 2026 y no directamente a este artefacto. La model card afirma que PTQ1_0 es mas rapido que PQ2_0 en un solo request sin drafter y deja mas margen para ventanas largas; PQ2_0 seria mas rapido con MTP, con varias peticiones simultaneas y en prompts.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,17 GiB de pesos mas las activaciones, la cache KV y la torre de vision; la cifra exacta de pico no esta disponible.
- GPUs objetivo segun los tags y la model card: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000. Cabe en GPUs de consumo con 24 GB o mas.
- Compatibilidad con Pascal y Volta: solo mediante la imagen Docker con CUDA 12.9; el resto usa CUDA 13.4.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` del fork `iamwavecut/ninfer-all`), con binarios desde GitHub Releases o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`.
- llama.cpp, Ollama, vLLM y TGI no estan soportados para este formato `.ninfer`; la build estandar de NInfer rechaza el fichero por las claves `gguf_ptq1_0` y `hadamard_signs`.
- Latencia y throughput especificos de este artefacto: no disponibles salvo la comparacion relativa con PQ2_0 sin drafter.
- Requiere la configuracion y el tokenizer del checkpoint Qwen3.8-27B para la convertibilidad desde el arbol del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B PTQ1_0 NInfer v3 (este) | 27B, 1,75 bits/peso | no disponible | 6,667 | Apache 2.0 | NInfer-all solo; 6,17 GiB |
| Ternary Bonsai 2.5 27B PQ2_0 NInfer-all | 27B, ternario | no disponible | 6,665 | Apache 2.0 (heredada) | NInfer-all; mas rapido con MTP y batching |
| Bonsai 2 27B NInfer-all | 27B, ternario | no disponible | 5,631 | Apache 2.0 (heredada) | NInfer-all; 8,87 GiB; incluye adaptador DFlash2 |
| PrismML Ternary Bonsai 2.5 27B GGUF (base) | 27B, ternario PTQ1_0 | no disponible | no disponible | Apache 2.0 | GGUF; ejecutable en llama.cpp y motores compatibles |

Frente a PQ2_0, este artefacto gana en latencia de un solo request sin drafter y en margen para ventanas largas, pero pierde en throughput con MTP y en concurrencia. Frente a Bonsai 2 27B, tiene algo mas de perplejidad (6,667 frente a 5,631) y renuncia al adaptador DFlash2, a cambio de un fichero mas pequeno. Frente al GGUF original de PrismML, el `.ninfer` exige un motor concreto, pero integra cabezal MTP y torre de vision ya empaquetados.

## Limitaciones y advertencias

- Dependencia total de NInfer-all: el formato `.ninfer`, la clave `gguf_ptq1_0` y la Use `hadamard_signs` no existen en las builds estandar de NInfer ni en otros motores. Usar el fichero fuera de ese ecosistema no es posible.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto hereda las condiciones del modelo base; se debe revisar el `NOTICE` incluido en el repositorio.
- Perplejidad superior a Bonsai 2 27B: 6,667 frente a 5,631 supone una perdida medible de calidad de modelado del lenguaje a cambio de un 30 % menos de tamano.
- Sin adaptador DFlash2: se pierde la aceleracion por drafter especifico que si ofrece Bonsai 2.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de seguridad, sesgos o tasas de alucinacion; los modelos cuantizados agresivamente tienden a amplificarlos.
- Idiomas no declarados: no se puede garantizar el rendimiento en castellano u otras lenguas no documentadas.
- Longitud de contexto no publicada: no se puede planificar el uso de ventanas largas sin medir empiricamente el consumo de cache.
- Proyecto dependiente de financiacion individual: la model card indica que el mantenimiento de las GPU se sufraga con fondos propios y que se buscan patrocinadores; existe riesgo de abandono del fork.
- Repositorio de bajo engagement: 24.984 descargas y 3 likes; la comunidad de usuarios es reducida en el momento de escribir esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-v3
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Variante PQ2_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-all
- Bonsai 2 27B NInfer-all: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de referencia `312a964da6`: https://github.com/iamwavecut/ninfer-all/commit/312a964da666fbc9b4ea9c5fbdcb488116c4fe3e
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
