# RagingGirlAI/hexadragon-qwen4-35b-a3b-chiseled

## Resumen

HexaDragon Qwen4-35B-A3B Chiseled es un paquete derivado y cuantizado del modelo WarCollarIndustries/Qwen4-35B-A3B-Chiseled, publicado por RagingGirlAI bajo la serie HexaDragon. No es un modelo entrenado desde cero, sino una build orientada a hardware concreto: inferencia local en plataformas Snapdragon ARM64 con 32 GB de RAM. Emplea una arquitectura `qwen4exp` de tipo mixture-of-experts (MoE) con 40 capas principales y 256 expertos enrutados, de los cuales se activan 8 por token, lo que da lugar a la denominacion "A3B" (aproximadamente 3B de parametros activos sobre un total de 35B).

El paquete anade una receta de cuantizacion explicita (Q4_K para los expertos enrutados, Q8_0 para el resto de matrices elegibles, IQ4_NL para la tabla n-gram externa), sidecars externos para MTP (multi-token prediction) y n-gram, y un proyector de vision separado en Q8_0. Incluye manifiestos de tensores reproducibles y mediciones de rendimiento especificas del hardware objetivo (Lenovo IdeaCentre Mini 01Q8X10 con Snapdragon X1-26-100).

Su relevancia radica en que demuestra una via practica para ejecutar un MoE multimodal de 35B en un mini-PC ARM64 de 32 GB, con throughput de generacion de 33-38 tok/s y prefill de 595-764 tok/s segun contexto. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer MoE, 40 capas principales, 256 expertos enrutados, 8 activos por token) |
| Parametros totales | 35B (denominacion del modelo; cifra exacta no disponible) |
| Parametros activos | ~3B (denominacion "A3B"; cifra exacta no disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada (mediciones hasta 16k; 32k y 64k pendientes) |
| Tipos de cuantizacion | Q4_K (expertos enrutados), Q8_0 (matrices elegibles y proyector de vision), IQ4_NL (n-gram externo), Q4_K o Q8_0 (MTP), BF16/F32/F16 preservados en tensores no aptos |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (GGML), con sidecars externos para n-gram y MTP, y proyector de vision separado |
| Pipeline | image-text-to-text (multimodal vision-lenguaje) |
| Modelo base | WarCollarIndustries/Qwen4-35B-A3B-Chiseled |

## Arquitectura y entrenamiento

La arquitectura es `qwen4exp`, un transformer de tipo mixture-of-experts con 40 capas principales y 256 expertos enrutados, de los que se activan 8 por token. Los 120 tensores de expertos enrutados se cuantizan integramente en Q4_K, mientras que el resto de matrices elegibles pasan a Q8_0. El paquete preserva las excepciones conservadoras de precision de GGML: 20 matrices indexadoras pequenas en BF16 (unos 26 MB en total), dos matrices indexadoras BF16 por cada sidecar MTP (unos 2,6 MB), tensores de router en F32, convoluciones pequenas, un tensor `ple_conv1d` en F16 y tensores de vision y embeddings posicionales incompatibles con la representacion objetivo. Ningun tensor cuantizado a menor bit se ha reescalado a mayor precision para producir el paquete.

El componente n-gram (`per_layer_token_embd.weight`) se externaliza en un sidecar IQ4_NL pensado para leerse bajo demanda desde SSD. El bloque NextN/MTP se externaliza tambien en sidecars separados (Q4_K o Q8_0). La vision se sirve mediante un proyector `mmproj` independiente en Q8_0. `output.weight` y `token_embd.weight` permanecen en el modelo principal. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF, DPO u otras tecnicas de alineamiento; esos datos corresponden al modelo base y no se duplican en esta model card.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Capacidades multimodales de vision-lenguaje (pipeline image-text-to-text) mediante el proyector Q8_0 incluido en el paquete.
- Multi-token prediction (MTP) mediante bloque NextN externo, con dos variantes de precision (Q4_K y Q8_0).
- Decodificacion asistida por n-gram externo IQ4_NL, cargado bajo demanda desde SSD.
- Inferencia local en ARM64 (Snapdragon) con soporte de NPU Hexagon v73, GPU Adreno X1-45 y CPU Oryon.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes o modo de razonamiento con etiquetas think.

## Casos de uso

- Asistente local multimodal en mini-PC ARM64: el paquete esta calibrado para 32 GB de RAM en Snapdragon, con vision incluida y throughput de 33-38 tok/s, lo que permite conversaciones interactivas con imagenes en escritorio sin depender de la nube.
- Analisis de documentos e imagenes en entornos sin conexion: el pipeline image-text-to-text y el contexto medido hasta 16k tokens (con 32k y 64k pendientes) permiten procesar capturas, diagramas o paginas escaneadas localmente.
- Generacion de codigo asistida en estaciones de trabajo ARM64: con prefill de 595-764 tok/s y generacion de 33-38 tok/s, es viable en editores y terminales para autocompletado y explicacion de fragmentos.
- Prototipado de agentes con MTP: el bloque NextN externo acelera la generacion especulativa, util para tareas de varios pasos donde la latencia por token es critica.
- Investigacion sobre cuantizacion MoE: los manifiestos de tensores reproducibles y la separacion de sidecars permiten estudiar el impacto de Q4_K en expertos frente a Q8_0 en el resto de matrices.
- Despliegue en portatiles Snapdragon X Elite o X Plus con 32 GB: el paquete apunta a Surface Pro 11, Surface Laptop 7 y ThinkPad T14s Gen 6, aunque estos equipos no estan validados oficialmente.
- Evaluacion comparativa de runtimes en ARM64: las mediciones de prefill y generacion por contexto sirven como referencia para validar backends compatibles con sidecars externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite al modelo base para evaluaciones de calidad FP16/BF16, razonamiento, precision, comportamiento de rechazo, factualidad y KLD/top-1 de cuantizacion.

Si se publican mediciones de runtime en el hardware objetivo (Lenovo IdeaCentre Mini 01Q8X10, Snapdragon X1-26-100, 32 GB RAM, Omarchy Linux ARM64, build release, Q4_K-MTP y proyector Q8_0 cargados, prompts `perlfunc.pod`, 128 tokens de salida):

| Contexto | Tokens de prompt reales | Prefill mediana (tok/s) | Generacion mediana (tok/s) | Ejecuciones |
|---:|---:|---:|---:|---:|
| 1k | 1.024 | 756,5 | 37,7 | 16 cada una |
| 4k | 3.648 | 764,0 | pendiente | 2 |
| 8k | 8.300 | 677,5 | 33,0 | 2 cada una |
| 16k | 16.000 | 595,0 | 34,2 | 3 cada una |
| 32k | pendiente | pendiente | pendiente | pendiente |
| 64k | pendiente | pendiente | pendiente | pendiente |

Las muestras en 4k, 8k y 16k son pequenas y deben interpretarse con cautela. No se aplica seleccion best-of.

## Requisitos de hardware

- VRAM/RAM estimada: el perfil objetivo declara 32 GB de RAM en Snapdragon ARM64; el uso residente real depende del runtime, la cache de paginas, la longitud de contexto, la variante MTP cargada y los buffers del acelerador. Cifra exacta de VRAM no disponible.
- GPU recomendadas: no se documentan GPU dedicadas; el perfil validado es Snapdragon X1-26-100 con GPU Adreno X1-45, NPU Hexagon v73 y 8 nucleos Oryon.
- Sistemas potencialmente compatibles (no validados): Surface Pro 11, Surface Laptop 7, ThinkPad T14s Gen 6 con Snapdragon X Elite o X Plus y 32 GB o mas de RAM.
- Almacenamiento: SSD obligatorio para el sidecar n-gram externo IQ4_NL.
- Opciones de despliegue: runtime ARM64 que soporte explicitamente el layout de sidecars externos (n-gram y MTP). No se afirma compatibilidad con un loader estandar de `llama.cpp` sin modificar. vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: prefill de 595-764 tok/s y generacion de 33-38 tok/s en el perfil validado, segun contexto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el unico modelo directamente relacionado es su base:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| HexaDragon Qwen4-35B-A3B Chiseled (este paquete) | 35B totales / ~3B activos | No disponible (medido hasta 16k) | Apache 2.0 | GGUF con sidecars externos | Hugging Face, 0 descargas, 0 likes |
| WarCollarIndustries/Qwen4-35B-A3B-Chiseled (base) | 35B totales / ~3B activos | No disponible | Apache 2.0 (segun este paquete) | No disponible | Hugging Face |

No se han identificado en la informacion disponible alternativas de la misma categoria (MoE multimodal de ~35B orientado a ARM64) con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un derivado cuantizado del modelo base, hereda los del modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad en esta model card; se remite al modelo base.
- Cobertura idiomatica limitada a ingles y chino; no se declara soporte de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar el archivo LICENSE y las condiciones del modelo base.
- Compatibilidad de runtime: requiere un loader que soporte sidecars externos; no se garantiza funcionamiento con `llama.cpp` estandar sin modificar.
- Carga de sidecars: debe cargarse el modelo principal junto con el n-gram externo y exactamente un sidecar MTP (nunca los dos). El Q4_K-MTP es el punto de partida recomendado para 32 GB; el Q8_0-MTP solo si el presupuesto de memoria lo permite.
- Vision: el proyector Q8_0 es obligatorio para uso multimodal; la vision no se elimina para ahorrar memoria.
- Mediciones con muestras pequenas en 4k, 8k y 16k; 32k y 64k pendientes. Los sistemas Snapdragon alternativos no estan validados y pueden variar por generacion de NPU, firmware, kernels y backend.
- El paquete es la variante "standard", no la variante "All Possible".
- Modelo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/RagingGirlAI/hexadragon-qwen4-35b-a3b-chiseled
- Modelo base: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
