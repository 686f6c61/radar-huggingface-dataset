# WarlaxZ/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-3090

## Resumen

Qwen4-35B-A3B-UD-IQ4_XS-NInfer-3090 es una conversión del modelo Qwen4-35B-A3B de Qwen (Alibaba) al contenedor propietario `.ninfer`, realizada por el usuario WarlaxZ y orientada específicamente al motor de inferencia NInfer en su fork para RTX 3090 (ashalliants/ninfer-3090). Se trata de una cuantización derivada del GGUF dinámico `UD-IQ4_XS` de Unsloth, no de un checkpoint original en Safetensors ni de un GGUF estándar, por lo que requiere los ejecutables de ese fork (compilados después de v0.24.0) para poder cargarse.

El modelo base es un transformer de tipo Mixture-of-Experts con 40 capas, 256 expertos enrutados por capa y 8 activos por token, con un total de 35 mil millones de parámetros y aproximadamente 3 mil millones activos por paso (de ahí la nomenclatura A3B). La conversión mantiene los bloques GGML de los expertos enrutados (IQ4_XS para gate y up, Q4_K para down) y añade el drafter MTP (NextN) del propio modelo, junto con una tabla de n-gramas por capa ("engram") de 160 millones de filas IQ4_NL almacenada en un volumen separado de 11,7 GB.

Su relevancia práctica es que consigue que los 10.240 expertos enrutados quepan en la VRAM de una única RTX 3090 de 24 GB (10.239 frames con MTP, 9.974 junto al drafter DFlash2), evitando lecturas de expertos desde la RAM del host durante la decodificación. Con decodificación especulativa (MTP más DFlash2) reporta 269,3 tok/s en una RTX 3090, y 171,4 tok/s sin borradores. Es la variante de menor precisión y mayor velocidad frente a la build hermana UD-Q4_K_XL, que es más precisa pero solo residente al 73% en la misma GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (40 capas, 256 expertos enrutados, 8 activos) con bloque MTP/NextN para decodificación especulativa |
| Parametros totales | 35 mil millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3 mil millones por token (8 de 256 expertos) |
| Longitud de contexto | 32.768 tokens (según la caché KV INT8 configurada en la model card) |
| Tipos de cuantizacion | IQ4_XS (gate/up de expertos), Q4_K (down de expertos), Q8_0/Q6_K/Q5_K en proyecciones densas y expertos compartidos, Q5_K embedding, Q6_K cabeza de salida, IQ4_NL en tabla n-gram; media de 4,3 bits por peso en expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario del fork NInfer, derivado de GGUF); no es Safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer decoder-only con mezcla de expertos: 40 capas, cada una con 256 expertos enrutados de los que se activan 8 por token, más proyecciones densas y expertos compartidos. La conversión conserva los tensores de texto del GGUF `UD-IQ4_XS` de Unsloth byte a byte en sus bloques GGML, reorganizando los 256 expertos de cada capa en un banco `ggml_expert_record_v1` de un registro por experto (gate, up y down), de modo que cada experto se mueve entre RAM y GPU como un único rango de bytes. El motor calcula los productos escalares de las K-quant en aritmética entera exacta, tanto en GPU como en CPU.

La innovación principal del artefacto es la integración del drafter MTP (bloque NextN de la capa 40) con sus expertos en un banco adicional (Q5_K), lo que habilita decodificación especulativa nativa. Además se incluye una tabla de n-gramas por capa ("engram") de 160.003.584 filas IQ4_NL en un fichero separado de 11,7 GB que se lee en cada prompt y al que el artefacto está vinculado por id. Una excepción técnica: 302 tensores de texto y 15 del drafter se redondean a BF16 (error relativo máximo 2^-8) porque el modelo los lee en ese formato; el resto de valores no se redondea. No se incluye torre de visión (`mmproj`), por lo que el fichero es solo texto. No hay información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag `conversational` de la model card.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen4-35B-A3B (no detalladas en la información disponible).
- Generación de código: no confirmado explícitamente en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas no está relleno).
- Decodificación especulativa mediante drafter MTP y compatibilidad con el drafter externo DFlash2 de RadixArk.
- Sin capacidades de visión: la conversión se hizo sin torre multimodal.
- Solo texto; no se mencionan capacidades de audio.

## Casos de uso

- Despliegue de un MoE de 35B en una única RTX 3090: el caso de uso central del artefacto. Con 20,9 GB de pesos y los 10.239 frames de expertos residentes en 24 GB de VRAM, permite servir un modelo de 35B en hardware de consumo sin lectura de expertos desde RAM del host, algo inviable con cuantizaciones de mayor precisión.
- Generación de texto de alta velocidad en local: con 269,3 tok/s (MTP + DFlash2) o 171,4 tok/s sin borradores, es adecuado para asistentes interactivos, autocompletado y generación de borradores donde la latencia percibida importa más que la precisión máxima.
- Conversaciones multi-turno con contexto largo: la ventana de 32.768 tokens con caché KV INT8 permite mantener historiales extensos en aplicaciones de chat o análisis de documentos, aunque el contexto queda limitado a esa cifra.
- Prototipado e investigación en hardware de consumo: investigadores que necesiten evaluar el comportamiento de un MoE de 35B sin acceso a A100/H100 pueden usar este artefacto como aproximación de bajo coste, asumiendo la pérdida de precisión de IQ4_XS.
- Comparación de motores de inferencia: la model card incluye cifras por prompt y comparaciones con otros motores en RTX 3090, lo que lo convierte en un artefacto útil para benchmarks de rendimiento de engines (NInfer frente a alternativas).
- Experimentación con decodificación especulativa: al incluir el drafter MTP y soportar DFlash2, sirve para medir la ganancia de los borradores (de 171,4 a 269,3 tok/s) en un MoE real sobre una 3090.
- Servicio local de texto en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 del modelo base facilita su uso en productos comerciales, siempre que se cumplan las condiciones de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son de velocidad de decodificación en una RTX 3090 (media codiciosa de cinco prompts, 600 tokens, 315 W):

| Configuracion | Tokens por segundo |
|---|---|
| MTP + DFlash2 | 269,3 (276,6 sobre seis prompts) |
| Solo MTP | 248,6 |
| Sin borradores | 171,4 |

## Requisitos de hardware

- VRAM: 24 GB (RTX 3090) suficientes para el modelo completo; 20,9 GB de pesos, 3,21 GiB de pesos densos y caché KV INT8 de 32.768 tokens, con 10.239 frames de expertos residentes (9.974 con DFlash2, el 97,4% de los 10.240 expertos, 15,8 GiB).
- RAM: unos 4 GiB de caché de prefijo más 2 GiB de slots de expertos fijados en memoria (`--partial-ram-residency`); probado en una máquina de 32 GB con 25,7 GiB libres.
- Memoria bloqueada: es necesario elevar `ulimit -l` (por defecto 64 MB es insuficiente); usar `ulimit -l unlimited` o `LimitMEMLOCK=infinity` en servicios.
- Disco: 32,6 GB (modelo de 20,9 GB más volumen n-gram de 11,7 GB).
- GPU recomendadas: RTX 3090 (objetivo del fork). No hay datos para A100, H100 u otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB; no se confirma para GPUs con menos VRAM.
- Opciones de despliegue: exclusivamente el motor NInfer del fork ashalliants/ninfer-3090, compilado después de v0.24.0. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser GGUF ni Safetensors.
- Latencia y throughput: 269,3 tok/s con MTP + DFlash2, 248,6 con MTP solo y 171,4 sin borradores en RTX 3090 a 315 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-IQ4_XS-NInfer-3090 (este) | 35B totales, ~3B activos | 32.768 | `.ninfer` / NInfer fork 3090 | Apache 2.0 | Hugging Face, 474 descargas |
| Qwen4-35B-A3B-UD-Q4_K_XL-NInfer-3090 (build hermana) | 35B totales, ~3B activos | no disponible | `.ninfer` / NInfer fork 3090 | Apache 2.0 | Hugging Face; mayor precisión pero solo 73% residente en 24 GB |
| Qwen4-35B-A3B (base, Unsloth GGUF) | 35B totales, ~3B activos | no disponible | GGUF / llama.cpp y similares | Apache 2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) |
| Qwen4-35B-A3B (original Qwen) | 35B totales, ~3B activos | no disponible | Safetensors / Transformers | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |

La comparación de rendimiento con otros motores en RTX 3090 está referenciada en la documentación del fork, pero las cifras de terceros no fueron re-ejecutadas y no se reproducen aquí por no estar detalladas en la información proporcionada.

## Limitaciones y advertencias

- No es un checkpoint estándar: no funciona con Transformers, llama.cpp, Ollama, vLLM ni TGI; requiere los ejecutables del fork ashalliants/ninfer-3090 compilados después de v0.24.0.
- El artefacto está vinculado al id del volumen n-gram (11,7 GB) y el servidor rechaza cualquier otro; hay que descargar ambos ficheros y verificar con `sha256sum --check SHA256SUMS`.
- Pérdida de precisión por cuantización: expertos a 4,3 bits de media y 317 tensores redondeados a BF16 (error relativo hasta 2^-8); el efecto de ese redondeo sobre la salida no fue medido según la model card.
- Sin torre de visión: solo acepta texto, aunque el modelo base pudiera tener capacidades multimodales.
- Contexto limitado a 32.768 tokens en la configuración probada.
- Idiomas soportados no declarados; no hay garantía documentada de cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; son los heredados del modelo base Qwen4-35B-A3B.
- Requiere ajustar `ulimit -l` en Linux/WSL; con el valor por defecto el servidor se niega a arrancar.
- Actualización del drafter MTP el 2026-12-07: las descargas anteriores a esa fecha deben volver a bajar el fichero del modelo (20,9 GB); los ficheros antiguos quedan en la revisión `c4a9e5e06fd93c8802c24879b4460f4a8704fa71`.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de la cuantización de Unsloth.
- Ecosistema muy reducido: 0 likes y 474 descargas, mantenido por un único autor; soporte y actualizaciones limitados al repositorio del fork.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-3090
- Build hermana UD-Q4_K_XL: https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-UD-Q4_K_XL-NInfer-3090
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio del motor NInfer para RTX 3090: https://github.com/ashalliants/ninfer-3090
- Documentación de rendimiento y comparativa: https://github.com/ashalliants/ninfer-3090/blob/master/docs/performance.md#qwen4-35b-a3b-against-other-engines-reported-rtx-3090-figures-2026-12-06
