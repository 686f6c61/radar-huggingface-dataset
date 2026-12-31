# trymirai/Muse-Glimmer-1.5-30B-XS

## Resumen

Muse-Glimmer-1.5-30B-XS es una cuantizacion extra-pequena del modelo base meta-models/Muse-Glimmer-1.5-30B, preparada por trymirai (Mirai Labs) con su metodo Mirai Extra-Small 2.0. El checkpoint esta disenado para inferencia local eficiente en Apple silicon y reduce los pesos del modelo de lenguaje a 6,51 GB (8,50 GB en total incluyendo el codificador de vision Glimmer 1.5 Vision-L), frente a los ~30B parametros del modelo original.

La cuantizacion combina cuantizacion con trellis codificado (tail-biting trellis-coded quantization de estilo QTIP), rotaciones Hadamard aleatorias sobre bloques de 128x128 para reducir valores atipicos, embeddings y output head con enteros de 4 bits para los tokens mas frecuentes (y 2 bits en el resto), y destilacion con conciencia de cuantizacion tras el entrenamiento. Segun la model card, el checkpoint alcanza 0,1664 KL y 88,0 % de acuerdo top-1 frente al BF16 en la evaluacion romakl de 20 conversaciones.

Es relevante porque demuestra que un modelo de 30B con capacidad de vision puede ejecutarse en portatiles Apple con memoria unificada modesta, manteniendo una fidelidad razonable al original. Incluye ademas un asistente de decodificacion especulativa (DFlash2) en 2 bits en el directorio `speculator/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer-1.5-30B; cuantizado) |
| Parametros totales | 4.197.520.336 (metadatos del Hub; modelo cuantizado; original ~30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit (trellis QTIP-style), 4-bit (embeddings y output head para tokens frecuentes), 8-bit RTN (codificador de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) seguida de destilacion con conciencia de cuantizacion (QAD) del modelo base meta-models/Muse-Glimmer-1.5-30B de Meta. El metodo Mirai Extra-Small 2.0 emplea una cuantizacion con trellis codificado "tail-biting" (estilo QTIP), en la que los estados inicial y final coinciden para no gastar bits en el estado inicial, y asigna los bits de cada grupo de capas segun el KL medido. Adicionalmente aplica rotaciones Hadamard aleatorias sobre bloques de 128x128 para reducir valores atipicos de los pesos.

La asignacion de precision es desigual por componente: en el embedding y en el output head los tokens mas frecuentes usan enteros de 4 bits, mientras que los embeddings restantes emplean una red lattice D4 de 2 bits y las filas restantes del output head usan enteros de 2 bits. El checkpoint incluye el codificador de vision Glimmer 1.5 Vision-L en 8-bit RTN con proyeccion de patches en BF16. Los detalles de arquitectura, datos de entrenamiento y composicion del dataset del modelo base no estan disponibles en esta ficha y remiten a la model card original de Meta.

## Capacidades

- Generacion de texto en modelo cuantizado de ~30B con fidelidad aproximada al BF16 original (0,1664 KL y 88,0 % de acuerdo top-1 en la evaluacion romakl).
- Capacidad de vision: integra el codificador Glimmer 1.5 Vision-L y acepta entradas de imagen si el runtime soporta Glimmer 1.5 vision.
- Decodificacion especulativa: incluye un asistente DFlash2 en 2 bits en `speculator/` (licencia Apache 2.0) para acelerar la generacion.
- Ejecucion local en Apple silicon mediante la CLI `mirai` (cask de Homebrew) y la libreria `uzu`.
- Soporte de tool calling, agentes, modo de razonamiento u otras capacidades especificas del modelo base: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en portatiles Apple: ejecutar el modelo con `mirai --model trymirai/Muse-Glimmer-1.5-30B-XS` aprovechando los 6,51 GB de pesos del modelo de lenguaje y los 8,50 GB totales, adecuado para equipos con memoria unificada moderada.
- Asistencia de texto offline sin conexion: usar la CLI en un Mac con macOS 27 o posterior para tareas de redaccion, resumen y generacion donde no se quiera enviar datos a servicios externos.
- Prototipado de pipelines con vision: aprovechar el codificador Glimmer 1.5 Vision-L incluido en el checkpoint para tareas de preguntas y respuestas sobre imagenes en un runtime compatible.
- Evaluacion de cuantizaciones: usar el checkpoint y la metrica romakl/0,1664 KL como referencia para medir el impacto de la cuantizacion 2-bit frente al BF16 en aplicaciones propias.
- Decodificacion especulativa en produccion local: incorporar el asistente DFlash2 en 2 bits del directorio `speculator/` para mejorar latencia en el servidor de inferencia.
- Integracion en aplicaciones basadas en `uzu`: desarrollar sobre la libreria uzu (ver repositorio trymirai/uzu) para incorporar el modelo en aplicaciones macOS nativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publica la evaluacion KL de cuantizacion romakl:

| Metrica | Resultado |
|---|---|
| KL frente a BF16 Muse-Glimmer-1.5-30B | 0,1664 |
| Acuerdo top-1 frente a BF16 | 88,0 % |
| Conversaciones evaluadas | 20 |

## Requisitos de hardware

- VRAM/memoria: aproximadamente 6,51 GB para los pesos del modelo de lenguaje y 8,50 GB para el checkpoint completo con el codificador de vision, segun la model card.
- Plataforma objetivo: Apple silicon (Mac con macOS 27 o posterior) mediante el cask de Mirai.
- GPU recomendadas: Apple silicon con memoria unificada suficiente para alojar el checkpoint (no se especifican modelos concretos en la informacion disponible). Compatibilidad con GPU NVIDIA o AMD no disponible.
- Despliegue: CLI oficial `mirai` y libreria `uzu` (desarrollo en github.com/trymirai/uzu). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible (el asistente especulativo DFlash2 puede contribuir a reducir latencia, pero no se aportan cifras).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria, ni datos suficientes para contrastar parametros, contexto, rendimiento, licencia y disponibilidad frente a alternativas.

## Limitaciones y advertencias

- El modelo es una cuantizacion de 2 bits (con tokens frecuentes en 4 bits); la perdida de calidad frente al BF16 se documenta como 0,1664 KL y 88,0 % de acuerdo top-1, por lo que puede haber degradacion en tareas sensibles.
- La evaluacion KL cubre solo el modelo de lenguaje en 20 conversaciones (romakl); no hay evaluaciones sobre la parte de vision ni sobre benchmarks estandar.
- Las entradas de imagen requieren un runtime compatible con Glimmer 1.5 vision; la CLI no garantiza ese soporte sin comprobacion previa.
- Los requisitos de idioma, sesgo, alucinacion y contexto del modelo base no estan documentados en esta ficha; se remite a la model card original de Meta.
- La licencia es Apache 2.0 (con enlace a la licencia del modelo base); no se especifican restricciones adicionales para uso comercial en la informacion disponible.
- La ficha del repo indica 226 descargas y 0 likes; el modelo es reciente (creado el 23 de diciembre de 2026) y con muy poca adopcion publica.
- El directorio `speculator/` aporta un asistente de decodificacion especulativa en 2 bits licenciado como Apache 2.0, derivado del asistente DFlash2 de Meta; su calidad no esta cuantificada en esta informacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/trymirai/Muse-Glimmer-1.5-30B-XS
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Model card del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/README.md
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Asistente DFlash2 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Licencia del asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/blob/f8417c127ef82fd30337acd210ea2a89c9f9f65c/LICENSE
- Repositorio Uzu: https://github.com/trymirai/uzu
- Blog de cuantizacion de Mirai Labs: https://trymirai.com/blog/quantization
