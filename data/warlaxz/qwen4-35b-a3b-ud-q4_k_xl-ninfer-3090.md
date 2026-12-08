# WarlaxZ/Qwen4-35B-A3B-UD-Q4_K_XL-NInfer-3090

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado por Qwen (Alibaba). Cuenta con 40 capas, 256 expertos enrutados de los cuales 8 están activos por token, y un bloque NextN (MTP) que actúa como drafter para decodificación especulativa. La ficha que nos ocupa no es el modelo original, sino una conversión del cuantizado dinámico `UD-Q4_K_XL` de Unsloth a un contenedor propietario `.ninfer`, realizada por el usuario WarlaxZ para el motor NInfer en su fork para RTX 3090 (`ashalliants/ninfer-3090`).

El artefacto resultante ocupa 25 GB para el modelo (unos 5,3 bits por peso enrutado de media) más un volumen n-gram de 11,7 GB que se lee en cada prompt. Está diseñado específicamente para ejecutarse en una única RTX 3090 de 24 GB, manteniendo la mayoría de expertos residentes en la GPU y el resto en RAM del sistema (32 GB). No es un checkpoint de Transformers ni un GGUF estándar: requiere los ejecutables del fork mencionado.

Su relevancia radica en que demuestra una ruta de despliegue de un MoE de 35B en hardware de consumo, con cifras de throughput reportadas de 223,6 tok/s con DFlash2 junto a MTP y 206,2 tok/s solo con MTP, en el cuantizado Q4_K_XL. Para el cuantizado más pequeño UD-IQ4_XS, publicado por separado, se reportan 269,3 tok/s con DFlash2 junto a MTP. Estas cifras son del autor y no han sido replicadas de forma independiente en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloque NextN (MTP) como drafter; 40 capas, 256 expertos enrutados, 8 activos |
| Parametros totales | 35 000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | 8 de 256 expertos por token (proporcion exacta de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q5_K, Q6_K, Q8_0 (texto); IQ4_NL convertido a Q8_0 en embeddings; drafter en Q5_K/BF16; media de ~5,3 bits por peso enrutado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` (no es safetensors ni GGUF); requiere el fork `ashalliants/ninfer-3090` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos: 40 capas, 256 expertos enrutados por capa de los que se activan 8 por token, más proyecciones densas y expertos compartidos. Incluye un bloque NextN (MTP, multi-token prediction) en la capa 40 que se usa como drafter para decodificación especulativa. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La conversión realizada por WarlaxZ preserva los bloques GGML byte a byte para los tensores de texto: los expertos enrutados usan Q4_K o Q5_K en gate y up, y Q5_K o Q6_K en down, elegidos por capa por Unsloth (16 capas Q4_K+Q5_K, 16 Q5_K+Q6_K, 8 Q4_K+Q6_K). Cada capa agrupa sus 256 expertos en un banco `ggml_expert_record_v1`, de modo que un experto se mueve entre RAM y GPU como un único rango de bytes. Las proyecciones densas y los expertos compartidos son Q8_0, y la cabeza de salida es Q6_K. La innovación técnica destacable es que las operaciones de punto de Q4_K y Q5_K se calculan con la misma aritmética entera en GPU y CPU, de forma que un experto servido desde CPU coincide bit a bit con uno servido desde GPU. Además, se incluye una tabla n-gram de engramas por capa (160 003 584 filas IQ4_NL) en un fichero separado de 11,7 GB que se lee en cada prompt y está vinculada al id del artefacto.

## Capacidades

- Generación de texto conversacional y de propósito general, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento multi-paso y decodificación especulativa mediante el drafter MTP incluido en el artefacto.
- Capacidades de código y matemáticas: no confirmadas explícitamente en la información disponible, aunque el modelo base es de propósito general.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles; los idiomas no están listados.
- Sin torre de visión: esta conversión se realizó sin el `mmproj` de Unsloth, por lo que solo acepta texto.
- Aceleración por tabla n-gram de engramas por capa, leída en cada prompt.

## Casos de uso

- Despliegue de un MoE de 35B en una única RTX 3090: el artefacto está dimensionado para caber en 24 GB de VRAM con la mayoría de expertos residentes, usando 32 GB de RAM del sistema para el resto. Adecuado para laboratorios o desarrolladores con hardware de consumo que quieran probar un modelo grande sin clúster.
- Inferencia conversacional de baja latencia en local: las cifras reportadas de 223,6 tok/s con DFlash2 junto a MTP permiten sesiones interactivas multi-turno en una sola GPU, siempre que se acepte el ecosistema NInfer.
- Evaluación comparativa de motores de inferencia: al ser una conversión orientada a medir throughput frente a llama.cpp, FreeToken, inference.rs y Strata, sirve para reproducir y contrastar cifras de rendimiento en RTX 3090.
- Investigación sobre decodificación especulativa: el bloque MTP y la opción DFlash2 permiten estudiar el impacto del drafting en la velocidad de generación sobre un MoE con expertos offloaded.
- Pruebas de cuantización dinámica Unsloth: al derivar de `UD-Q4_K_XL`, el artefacto permite validar el comportamiento de los esquemas Q4_K/Q5_K/Q6_K por capa en un entorno de ejecución concreto.
- Prototipado de pipelines de texto que requieran contexto largo y razonamiento: adecuado si el motor NInfer soporta la longitud de contexto del modelo base (no confirmada aquí), para tareas de resumen, extracción o generación asistida.
- Benchmarking de precisión numérica CPU/GPU: la garantía de coincidencia bit a bit entre expertos servidos en CPU y GPU permite validar pipelines de offloading en producción.

## Benchmarks y rendimiento

Los datos disponibles son cifras de throughput reportadas por el autor y por terceros, no resultados de benchmarks académicos (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la información disponible.

| Configuración | Throughput reportado (tok/s) | Fuente |
|---|---:|---|
| Q4_K_XL, DFlash2 junto a MTP | 223,6 | Autor (WarlaxZ) |
| Q4_K_XL, solo MTP | 206,2 | Autor (WarlaxZ) |
| UD-IQ4_XS, DFlash2 junto a MTP (tras v0.24.0) | 269,3 | Autor (WarlaxZ) |
| UD-IQ4_XS, MTP2 | 248,6 | Autor (WarlaxZ) |
| UD-IQ4_XS, sin drafts | 171,4 | Autor (WarlaxZ) |
| FreeToken (código) | 198 | Terceros |
| llama.cpp | 147,6–158,6 | Terceros |
| inference.rs sin drafts | 141 | Terceros |
| Strata DFlash2 | 259 (276,6 en seis prompts, 1,07x) | Terceros |
| inference.rs DFlash2 (código) | 265 (244,8, 0,92x) | Terceros |

Las cifras de terceros proceden de otras máquinas y prompts, no se han re-ejecutado aquí.

## Requisitos de hardware

- VRAM estimada: 25 GB para el fichero del modelo, más 11,7 GB del volumen n-gram (este último se lee en cada prompt; su residencia en VRAM no está especificada). El autor indica que cabe en una RTX 3090 de 24 GB con la mayoría de expertos residentes.
- RAM del sistema: 32 GB según el autor.
- GPU recomendadas: RTX 3090 (objetivo principal del fork); otras GPU con 24 GB o más no están validadas en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 3090 según el autor.
- Opciones de despliegue: exclusivamente el fork `ashalliants/ninfer-3090` (motor NInfer). No es compatible con vLLM, llama.cpp, Ollama ni TGI, al usar un contenedor propietario `.ninfer`.
- Latencia y throughput: 223,6 tok/s con DFlash2 junto a MTP y 206,2 tok/s solo con MTP en Q4_K_XL; 269,3 tok/s con DFlash2 junto a MTP en UD-IQ4_XS. Cifras del autor, no replicadas de forma independiente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Throughput en RTX 3090 | Licencia |
|---|---|---|---:|---:|---|
| Qwen4-35B-A3B UD-Q4_K_XL NInfer (este) | 35B (MoE, 8/256 activos) | no disponible | `.ninfer`, ~5,3 bits/peso | 223,6 tok/s (DFlash2+MTP) | Apache 2.0 |
| Qwen4-35B-A3B UD-IQ4_XS NInfer | 35B (MoE, 8/256 activos) | no disponible | `.ninfer`, IQ4_XS | 269,3 tok/s (DFlash2+MTP) | Apache 2.0 |
| Qwen4-35B-A3B GGUF (Unsloth) | 35B (MoE, 8/256 activos) | no disponible | GGUF | 147,6–158,6 tok/s (llama.cpp, terceros) | Apache 2.0 |
| Qwen4-35B-A3B (base, otros motores) | 35B (MoE, 8/256 activos) | no disponible | varios | 141–265 tok/s según motor | Apache 2.0 |

La comparativa se limita a variantes y motores del mismo modelo base, ya que no se dispone de datos de modelos alternativos de tamaño y categoría similares en la información proporcionada.

## Limitaciones y advertencias

- No es un checkpoint de Transformers, safetensors ni GGUF: requiere los ejecutables del fork `ashalliants/ninfer-3090` y no funciona con herramientas estándar del ecosistema.
- El volumen n-gram de 11,7 GB está vinculado al id del artefacto y el servidor rechaza cualquier otro; se lee en cada prompt, lo que añade latencia y consumo de memoria.
- Sin torre de visión: esta conversión solo acepta texto, aunque el modelo base pudiera tener capacidades multimodales.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado por la información disponible.
- Longitud de contexto no documentada en esta ficha.
- Las cifras de throughput son del autor y de terceros en condiciones no re-ejecutadas; pueden no reproducirse en otro hardware o con otros prompts.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en esta conversión.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del fork NInfer puede condicionar el soporte y el mantenimiento a largo plazo.
- El artefacto se actualizó el 2026-12-07 con el nuevo drafter MTP de Qwen; descargas anteriores deben renovarse para coincidir con el id actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-UD-Q4_K_XL-NInfer-3090
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante UD-IQ4_XS NInfer: https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-3090
- Repositorio del motor NInfer para RTX 3090: https://github.com/ashalliants/ninfer-3090
- Documentación de rendimiento comparado: https://github.com/ashalliants/ninfer-3090/blob/master/docs/performance.md#qwen4-35b-a3b-against-other-engines-reported-rtx-3090-figures-2026-12-06
