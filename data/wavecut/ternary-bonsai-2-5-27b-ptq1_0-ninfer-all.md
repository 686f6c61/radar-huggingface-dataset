# WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-all

## Resumen

Ternary Bonsai 2.5 27B PTQ1_0-NInfer-all es un artefacto de cuantización ternaria extrema (1,75 bits por peso) del modelo PrismML Ternary Bonsai 2.5 27B, empaquetado en el formato propietario `.ninfer` para el motor de inferencia NInfer-all, un fork de NInfer mantenido por iamwavecut. El modelo base es un transformer multimodal derivado de la familia Qwen3.8-27B (con torre de visión Qwen3.8-27B), pero el artefacto se distribuye únicamente como fichero NInfer v3 de 6,17 GiB, listo para ejecutarse en GPUs de consumo como la RTX 3090, 4090, 5090 y RTX PRO 6000.

La relevancia de esta ficha radica en que comprime un modelo de 27B a un peso de ~6,17 GiB mediante bloques ternarios PTQ1_0 (128 valores ternarios en 28 bytes, con rotación Hadamard y una escala binary16), lo que permite inferencia local con ventanas de contexto muy largas en tarjetas consumer. A cambio, el artefacto no es portable: el formato `gguf_ptq1_0` y el uso auxiliar `hadamard_signs` solo existen en la rama `master` de `iamwavecut/ninfer-all`, y las compilaciones estándar de NInfer rechazan el fichero. El modelo se publica bajo licencia Apache 2.0 y soporta pipeline image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8-27B) con capas GDN y bloque MTP para decodificacion especulativa; cuantizacion ternaria Hadamard-rotada PTQ1_0 |
| Parametros totales | 27B (tamano nominal del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (la model card menciona "las ventanas mas largas", sin cifra explicita; el cabeza de propuesta usa los 131.072 tokens mas frecuentes del ranking de tokens de NInfer) |
| Tipos de cuantizacion | PTQ1_0 ternario (1,75 bits/peso) para proyecciones de texto, cabeza de salida y tabla de tokens; BF16/FP32 para controles GDN, normas, convolucion, `A_log` y `dt_bias`; Q4_0 para la cabeza MTP; Q4/Q5/Q6/Q8 para la torre de vision |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | `.ninfer` (NInfer v3, 6.625.487.872 bytes, 6,17 GiB); no es GGUF ni safetensors directamente |

## Arquitectura y entrenamiento

El modelo subyacente es PrismML Ternary Bonsai 2.5 27B, una derivacion de Qwen3.8-27B. Segun la model card del artefacto, conserva 64 capas de proyecciones de texto, cabeza de salida y tabla de tokens en formato `gguf_ptq1_0`: 128 valores ternarios empaquetados en 28 bytes (cinco digitos en base 3 por byte) mas una escala binary16, con rotacion Hadamard aplicada y vectores de signos por anchura de entrada (`hadamard_signs`). Los controles GDN (`A_log`, `dt_bias`, normas, convolucion) se almacenan en BF16/FP32, y la torre de vision es la `mmproj` de Qwen3.8-27B en cuantizaciones grupales Q4/Q5/Q6/Q8.

El artefacto incluye una cabeza MTP (multi-token prediction) tomada del bloque 64 del GGUF `-mtp` de PrismML, con matrices en bloques Q4_0, y una cabeza de propuesta derivada de las filas de la cabeza de salida para los 131.072 tokens mas frecuentes del ranking de NInfer, usada por MTP para redactar borradores salvo que se indique `--full-draft-head`. La plantilla de chat es `qwen3_8.jinja`. No se proporcionan detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO. Como dato de calidad, la model card cita perplejidad 6.667 para este artefacto PTQ1_0, frente a 6.665 de PQ2_0 y 5.631 de Ternary Bonsai 2 27B.

## Capacidades

- Generacion de texto y razonamiento sobre modelos de la familia Qwen3.8-27B.
- Comprension de imagen y texto (pipeline image-text-to-text), gracias a la torre de vision Qwen3.8-27B incluida en el artefacto.
- Decodificacion especulativa con cabeza MTP y cabeza de propuesta de 131.072 tokens, orientada a acelerar la generacion de un unico flujo.
- Procesamiento de contexto largo (la model card indica que PTQ1_0 "deja espacio para las ventanas mas largas"), aunque la cifra exacta no se publica.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y agentes multi-paso: no disponibles en la informacion proporcionada.
- Capacidades de vision, thinking mode o audio: solo vision confirmada; el resto no disponible.

## Casos de uso

- Inferencia local de un modelo de 27B en una unica GPU de consumo: con 6,17 GiB de pesos en ternario, el modelo cabe holgadamente en una RTX 3090 (24 GB), 4090 (24 GB), 5090 (32 GB) o RTX PRO 6000, dejando VRAM libre para KV cache y ventanas largas.
- Analisis de documentos e imagenes en local: al ser image-text-to-text, puede describir capturas, extraer informacion de graficos o analizar pantallas sin enviar datos a la nube.
- Generacion de texto en un unico flujo en tiempo real: PTQ1_0 es, segun la model card, la variante que decodifica mas rapido para una sola peticion sin drafter en todas las tarjetas medidas, adecuada para chat interactivo.
- Evaluacion de extremos de cuantizacion: util para investigadores que quieran medir la degradacion de un 27B a 1,75 bits/peso frente a variantes como PQ2_0 o Bonsai 2, y comparar perplejidad y velocidad en hardware consumer.
- Prototipado multimodal con ventana larga: la combinacion de torre de vision y contexto extenso permite resumir documentos escaneados o series de imagenes en un portatil con GPU de gama alta.
- Pipeline de investigacion reproducible: el artefacto se acompaña de `SHA256SUMS`, `NOTICE` y el informe de conversion, lo que facilita auditorias de integridad y reproducibilidad en proyectos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval ni GSM8K). Los unicos datos numericos son las velocidades de decodificacion de la variante hermana Ternary Bonsai 2 27B con drafter DFlash2: 201,4 tok/s en RTX 3090, 244,8 tok/s en RTX 4090, 368,2 tok/s en RTX 5090 y 361,7 tok/s en RTX PRO 6000 (septiembre de 2026). Para PTQ1_0 la model card indica que decodifica mas rapido que PQ2_0 en una sola peticion sin drafter en todas las tarjetas medida, pero sin cifras.

## Requisitos de hardware

- VRAM: el fichero `.ninfer` ocupa 6,17 GiB; se debe sumar KV cache, torre de vision cuantizada y overhead del runtime, por lo que 24 GB son suficientes para ventanas largas.
- GPUs objetivo declaradas: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB), RTX 5090 (32 GB) y tarjetas con 16-24 GB segun ventana de contexto.
- Despliegue: exclusivamente con NInfer-all (`github.com/iamwavecut/ninfer-all`), rama `master` o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (`cuda12.9` para Pascal y Volta). No compatible con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: la model card indica que PTQ1_0 decodifica mas rapido que PQ2_0 sin drafter en un solo flujo, pero no publica tok/s propios; el modelo base avecinado alcanza 201-368 tok/s segun tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B PTQ1_0-NInfer-all (este) | 27B | no disponible | perplejidad 6.667; decodificacion rapida sin drafter | apache-2.0 | solo NInfer-all, `.ninfer` 6,17 GiB |
| Ternary Bonsai 2.5 27B PQ2_0-NInfer-all | 27B | no disponible | perplejidad 6.665; mas rapido con MTP, varias peticiones y prompts | apache-2.0 | solo NInfer-all, mismo formato |
| Ternary Bonsai 2 27B-NInfer-all | 27B | no disponible | perplejidad 5.631; 201-368 tok/s con DFlash2 | no disponible | solo NInfer-all, `.ninfer` 8,87 GiB |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (base) | 27B | no disponible | no disponible | no disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- Portabilidad nula: compilaciones estandar de NInfer rechazan este fichero por el formato `gguf_ptq1_0` y el uso `hadamard_signs`; solo funciona en la rama `master` de `iamwavecut/ninfer-all` o en su imagen Docker.
- No es compatible con ecosistemas establecidos como llama.cpp, Ollama, vLLM o TGI, lo que limita su integracion en produccion.
- Perplejidad mas alta que la variante Bonsai 2 (6.667 frente a 5.631), con posible degradacion en tareas sensibles a la cuantizacion ternaria.
- Riesgo de alucinacion: no se publican tasas; la cuantizacion a 1,75 bits/peso suele aumentar el riesgo.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- No hay adaptador DFlash2 para Bonsai 2.5, lo que limita la aceleracion especulativa a la cabeza MTP y a la cabeza de propuesta de 131.072 tokens.
- Licencia Apache 2.0 heredada, pero el proyecto depende de una GPU altruista mantenida por un unico desarrollador con costes de cientos de dolares mensuales; riesgo de abandono del runtime.
- No se dispone de datos de sesgo, seguridad ni evaluaciones formales; no recomendable en produccion sin evaluacion propia.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-all
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Variante PQ2_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-all
- Variante Bonsai 2 27B: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (cuda12.9 para Pascal y Volta)
