# root4k/Mistral-5-Nano-95B-A7B-Unbound-Sushi

## Resumen

Mistral-5-Nano-95B-A7B-Unbound-Sushi es una cuantizacion empaquetada del modelo Mixture-of-Experts Mistral-5-Nano-95B-A7B-Unbound, publicada por el usuario root4k y preparada para ejecutarse con el runtime enetx/sushi sobre Apple Silicon (Metal). Corresponde a un transformer MoE de aproximadamente 95 000 millones de parametros totales y unos 7000 millones de parametros activos, con soporte multimodal de imagen y texto, decodificacion especulativa mediante Multi-Token Prediction (MTP) de profundidad 3 y ventana de contexto nativa de 1 048 576 tokens (1M).

La relevancia de esta ficha radica en el formato no convencional de cuantizacion: mantiene los expertos en MXFP4 nativo, el tronco (trunk) en FAST6-G1, y embeddings, salida y vision en FAST8, ocupando 49,01 GiB en disco. La intencion declarada es permitir inferencia de un MoE de 95B activando solo 7B en hardware de consumo Apple Silicon con memoria unificada, incluyendo vision y MTP. El modelo se publica bajo la licencia mistral-5-ecosystem-open-weight-license con tipo `other` en Hugging Face, y no tiene descargas ni likes registrados en el momento de la consulta, lo que indica que es una publicacion muy reciente (creada el 1 de enero de 2027).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer), multimodal image-text-to-text, con Multi-Token Prediction de profundidad 3 |
| Parametros totales | 95B (segun el nombre del modelo; no disponible el desglose exacto) |
| Parametros activos | 7B (segun el sufijo A7B del nombre) |
| Longitud de contexto | 1 048 576 tokens (1M, configurado en el ejemplo del README) |
| Tipos de cuantizacion | MXFP4 (expertos), FAST6-G1 (tronco), FAST8 (embeddings, salida y vision) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | Formato propietario del runtime enetx/sushi (packed). Repo de 52,7 GB; 49,01 GiB en disco segun la model card |

## Arquitectura y entrenamiento

Se trata de un modelo base heredado de nokeepai/Mistral-5-Nano-95B-A7B-Unbound, empaquetado por root4k en el formato Sushi para Apple Silicon. La arquitectura es un transformer Mixture-of-Experts segun las etiquetas de la model card, con 95B parametros totales y 7B activos. El pipeline declarado es `image-text-to-text`, es decir, admite entrada de imagen y texto.

La informacion disponible sobre datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no aparece en la model card ni en los metadatos proporcionados, y por tanto debe considerarse no disponible. La innovacion tecnica destacable de esta publicacion concreta no es el entrenamiento, sino el esquema de cuantizacion y empaquetado: mantiene los expertos en MXFP4 nativo, aplica FAST6-G1 al tronco denso y FAST8 a embeddings, capa de salida y vision, y anade prediccion multi-token de profundidad 3 (depth-3 MTP) para decodificacion especulativa. El runtime enetx/sushi requiere Zig 0.17.1 y Metal. El ejemplo del README estima 103,89 GiB de memoria con ocho slots de 1M tokens, vision habilitada y MTP sobre un M4 Max de 128 GiB.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Mistral 5 Nano 95B A7B.
- Modalidad imagen-texto (`image-text-to-text`), con modulo de vision empaquetado en FAST8.
- Decodificacion especulativa mediante MTP de profundidad 3, orientada a reducir latencia en Apple Silicon.
- Contexto muy largo: hasta 1 048 576 tokens configurado en el ejemplo de servidor, con cache de prefijo en disco opcional (32 GB en el ejemplo).
- Servidor compatible con la API OpenAI (`/v1`) a traves de llama-swap.
- Inferencia cuantizada en MXFP4/FAST6/FAST8 sobre Metal en Apple Silicon.
- No disponible: el soporte de tool calling/funcion calling, capacidades de agente, idiomas soportados y otras habilidades especificas no se documentan en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el modelo permite configurar una ventana de 1M tokens, adecuada para resumir libros tecnicos, expedientes o repositorios completos en una sola llamada sin troceado manual.
- Atencion multimodal en escritorio local: al declarar `image-text-to-text` con vision empaquetada, se puede procesar capturas de pantalla o PDF escaneados en un Mac con Apple Silicon y alimentar un asistente de escritorio.
- Asistentes de codigo de latencia reducida: el MTP de profundidad 3 permite decodificacion especulativa, lo que puede acelerar la generacion de codigo en una estacion de trabajo Mac.
- Servidor local compatible con OpenAI: mediante llama-swap el modelo expone `http://127.0.0.1:1234/v1`, lo que permite sustituir llamadas a la API de un proveedor externo en entornos de desarrollo sin cambiar el cliente.
- Estudio de cuantizacion MoE en Apple Silicon: artistas del formato como MXFP4/FAST6/FAST8 sirven como caso de estudio para medir la perdida de precision y el throughput en Metal comparado con cuantizaciones GGUF.
- Despliegue en entornos con memoria unificada alta: con ~104 GiB estimados para ocho slots de 1M, se puede configurar un M4 Max de 128 GiB como servidor privado para un equipo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta cifras de MMLU, HumanEval, GSM8K ni de tareas multimodales, ni tampoco el impacto de la cuantizacion Sushi frente al modelo original nokeepai/Mistral-5-Nano-95B-A7B-Unbound.

## Requisitos de hardware

- Memoria unificada: la model card indica 103,89 GiB estimados con ocho slots de 1M tokens, vision y MTP sobre un M4 Max de 128 GiB. Los pesos en disco ocupan 49,01 GiB y el repo mide 52,7 GB.
- GPU compatibles: la publicacion es especifica para Apple Silicon con Metal (M4 Max segun la model card). No se documentan compilaciones para CUDA ni ROCm.
- Cabe en consumer GPU: no en el sentido habitual; el requisito de memoria (~104 GiB con la configuracion citada) supera un Mac de 64 GiB y todas las GPU de consumo habituales (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: runtime enetx/sushi (requiere Zig 0.17.1 y Metal) y llama-swap como proxy compatible con OpenAI.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Nota operativa: el README sugiere reducir `--max-concurrent` antes que otros parametros si el presupuesto de Metal es inferior al estimado.

## Comparativa con modelos similares

No se proporcionan datos comparativos suficientes en la informacion disponible. Las unicas referencias cercanas son el modelo base nokeepai/Mistral-5-Nano-95B-A7B-Unbound (mismo 95B/A7B, sin cuantizacion Sushi) y presumiblemente el Mistral 5 Nano 95B A7B de Mistral original (según la licencia mistral-5-ecosystem-open-weight-license y la mencion "2026 - Mistral" del README), pero no se dispone de cifras de contexto, licencia o rendimiento de esas variantes en la informacion recibida.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el comportamiento subyacente depende del modelo base Mistral 5 Nano Unbound.
- Riesgo de alucinacion: no se reportan metricas de alucinacion; como en cualquier modelo de lenguaje, existe riesgo y no se ofrecen mitigaciones documentadas.
- Idiomas soportados: no disponible; no se especifica el alcance multilingue del modelo.
- Licencia: mistral-5-ecosystem-open-weight-license (`other`), con enlaces a `LICENSE.md` y `NOTICE` en el repo. Debe revisarse el texto completo antes de uso comercial; no se proporcionan aqui los terminos.
- Hardware: esta publicacion esta empaquetada especificamente para Apple Silicon y Metal; no es portable a GPU CUDA o ROCm.
- Formato propietario: el formato Sushi no es interoperable con llama.cpp, vLLM o TGI.
- Tamano: 49,01 GiB en disco hace imposible su despliegue en Mac con menos de 64 GiB de memoria unificada en configuraciones tipicas.
- Repositorio muy reciente: creado el 1 de enero de 2027 con cero descargas y cero likes; la estabilidad del empaquetado y de su documentacion no esta validada por la comunidad.
- La quickstart depende de versiones muy concretas (Zig 0.17.1, Xcode con Metal) y de rutas como `/Volumes/samsung`, lo que anade friccion de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/root4k/Mistral-5-Nano-95B-A7B-Unbound-Sushi
- Modelo base: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound
- Pagina del modelo base en nokeep: https://nokeep.ai/labs/models/mistral-5-nano-unbound/
- Runtime enetx/sushi: https://codeberg.org/enetx/sushi
- Licencia (LICENSE.md): https://huggingface.co/root4k/Mistral-5-Nano-95B-A7B-Unbound-Sushi/blob/main/LICENSE.md
- Notice (NOTICE): https://huggingface.co/root4k/Mistral-5-Nano-95B-A7B-Unbound-Sushi/blob/main/NOTICE
- Tap de llama-swap: `brew tap mostlygeek/llama-swap` (no se proporciona URL directa)
