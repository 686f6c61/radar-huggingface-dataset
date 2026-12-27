# Xylolabs/gemma-4-E4B-it-Mobilint-ARIES

## Resumen

Gemma-4-E4B-it-Mobilint-ARIES es una distribucion cuantizada y empaquetada del modelo multimodal google/gemma-4-E4B-it, preparada por Xylolabs Inc. para ejecutarse en la NPU Mobilint ARIES (MLA100). No se trata de un entrenamiento nuevo, sino de un conjunto de bundles `.mxqpack` compilados con `aries-open-compiler` que contienen los decodificadores de texto, el codificador de vision y el codificador de audio del modelo base, listos para el runtime nativo `aries-open-runtime`.

El paquete resuelve el problema de desplegar un modelo multimodal de ~4B de parametros sobre hardware de inferencia especializado distinto de GPU, con cuantizacion controlada (W6A16 con Hadamard y GPTQ, W8A16, W8A8 y W4A8) y metricas de calidad (KL frente a FP32) publicadas por variante. El repositorio ocupa 39,5 GB e incluye packs para configuraciones de 4 y 8 nucleos.

Su relevancia es practica: ofrece una alternativa de inferencia en NPU con consumo medido (22,8-23,8 W) y eficiencia energetica detallada (1,60-2,40 J/tok), algo poco habitual en fichas de modelos cuantizados. La licencia declarada es Apache 2.0, si bien el modelo base subyacente es de Google y conviene revisar sus condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision + audio) del modelo base google/gemma-4-E4B-it; decodificadores Global8 con cuantizacion W6A16/W8A16 |
| Parametros totales | ~4B (según la nomenclatura E4B del modelo base; no se detalla en la ficha del autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W6A16 Hadamard+GPTQ, W8A16, W8A8, W4A8 mixta; vision y audio en W8A16 |
| Idiomas soportados | en, ko, multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | .mxqpack (bundles para Mobilint ARIES MLA100); repo de 39,5 GB |
| Libreria / runtime | mobilint; aries-open-runtime v0.1.5+, aries-open-driver 1.15.0 |
| Compilador | aries-open-compiler v0.1.1 (W4A8: v0.2.0) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E4B-it, un modelo multimodal capable de procesar texto, imagen y audio. Xylolabs no reentrena: cuantiza y empaqueta los componentes exportados del modelo base (commit `4ecc2ba63b`) para la NPU MLA100. Los decodificadores de texto se empaquetan en configuraciones Global8 (uso de los 8 nucleos de la NPU) y 4-core, mientras que los codificadores de vision (184 MB) y audio (313 MB) se distribuyen como sidecars en W8A16.

La innovacion tecnica esta en el pipeline de cuantizacion: para los packs de 6 bits se aplica transformada de Hadamard combinada con GPTQ sobre pesos, con activaciones en 16 bits (W6A16), lo que reduce el error de cuantizacion sin bajar de 16 bits en activaciones. El codificador de vision y el de audio reportan identificadores y top-5 exactos a 0-ULP frente a la referencia en pruebas de 64 y 96 tokens respectivamente. No se informa sobre datos de entrenamiento, composicion del dataset ni proceso de alineacion (RLHF/DPO), al tratarse de un derivado cuantizado del modelo de Google.

## Capacidades

- Generacion de texto multimodal en la modalidad image-text-to-text (descripcion de imagenes, preguntas sobre imagen).
- Procesamiento de audio mediante codificador sidecar W8A16.
- Razonamiento y generacion de texto conversacional (`--chat` en el quickstart).
- Soporte multilingue: ingles, coreano y otros idiomas declarados como multilingue.
- Inferencia en NPU con decodificacion greedy y prefill por lotes (M=64) en configuracion Global8.
- Paquetes ligeros por componente (texto, vision, audio) que permiten emparejar solo los modulos necesarios.
- No se documentan en la informacion disponible capacidades explicitas de tool calling, uso de agentes o modo de razonamiento extendido.

## Casos de uso

- Asistente de descripcion de imagenes en dispositivo: el sidecar de vision (184 MB, W8A16) codifica una imagen en 400,3 ms y la primera respuesta llega en 0,85-0,90 s con el pack W8A16 Global8, adecuado para aplicaciones interactivas en hardware sin GPU.
- Preguntas y respuestas sobre documentos con imagenes: el pipeline image-text-to-text permite extraer texto de capturas, diagramas o formularios y responder preguntas en inglés o coreano con la ventana del modelo base.
- Transcripcion y analisis de audio en local: el sidecar de audio (313 MB) procesa audio con codificacion exacta (0-ULP respecto a la referencia en 96 tokens) y encaja en flujos de accesibilidad o notas de voz.
- Despliegue en equipos con NPU ARIES en lugar de GPU: para estaciones de trabajo (Ryzen 5 9600X, Ubuntu 26.04.1) donde no hay GPU dedicada, los packs Global8 ejecutan el modelo a 11-13,5 tok/s con 23 W de consumo.
- Casos con restriccion energetica: con 1,60-1,75 J/tok en las variantes W4A8 y W6A16, apto para prototipos de borde o demostraciones de eficiencia energetica frente a GPU.
- Evaluacion comparativa de cuantizacion: los datos de KL (0,0052 a 0,0829) permiten seleccionar la precision (W8 a W4) segun el compromiso entre calidad y velocidad en la misma NPU.

## Benchmarks y rendimiento

Resultados publicados por el autor (MLA100, PCIe 4.0 x8, fw 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1, decodificacion greedy; Global8 con prefill por lotes M=64 sobre 256 tokens Wiki/chat frente a FP32; MMLU de 1.000 preguntas sobre W8 Global8):

| Variante | Precision | Tamano | DRAM NPU | Calidad | Rendimiento en MLA100 |
|---|---|---:|---:|---|---|
| w6a16o16_had_gptq_global8 | W6A16 Had+GPTQ (G8) | 7,16 GB | 3,35 GiB | Wiki KL 0,0203 (92,6%), Chat KL 0,0193 (94,1%), 8/8 QA | 13,45 tok/s, TTFT@128 788 ms, 23,6 W, 1,75 J/tok |
| w8a16o16_global8 | W8A16 (G8) | 8,28 GB | 4,39 GiB | Wiki KL 0,0052 (95,3%), Chat KL 0,0042 (98,4%), MMLU 70,2% | 11,34 tok/s, TTFT@512 2.116 ms |
| w8a16o16_4core | W8A16 (4-core) | 8,26 GB | 4,39 GiB | Wiki KL 0,0104, Chat KL 0,0189, top-1 96,88% | 9,53 tok/s, 22,87 W, 2,40 J/tok |
| w8a8_4core | W8A8 (4-core) | 8,26 GB | 4,38 GiB | Wiki KL 0,0224, top-1 93,51% | 9,71 tok/s |
| w4a8_4core | W4A8 mixta (4-core) | 7,00 GB | 3,21 GiB | Wiki KL 0,0829, top-1 88,13% | 14,88 tok/s, 23,8 W, 1,60 J/tok |
| vision_global8_m64 | Vision W8A16 (G8) | 184 MB | sidecar | IDs/top-5 exactos (0-ULP, 64 tok) | 400,3 ms codificacion, 13,68 tok/s emparejado; imagen a primer token 0,85-0,90 s |
| audio_global8_m64 | Audio W8A16 (G8) | 313 MB | sidecar | IDs/top-5 exactos (0-ULP, 96 tok) | 310,0 ms codificacion, 13,53 tok/s emparejado |

Referencia adicional: MMLU del pack W8 Global8 medido en BF16, 70,4%.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES (MLA100) en PCIe 4.0 x8, firmware 1.2.8.
- Memoria NPU: 3,21-4,39 GiB de DRAM segun variante (W4A8 3,21 GiB; W6A16 3,35 GiB; W8 4,38-4,39 GiB).
- No esta diseñado para GPU: los paquetes `.mxqpack` dependen de `aries-open-runtime` y `aries-open-driver`; no se documenta soporte en CUDA, ROCm, llama.cpp, Ollama, vLLM ni TGI.
- Sistema de referencia del autor: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.
- Consumo y eficiencia medidos: 22,87-23,8 W y 1,60-2,40 J/tok segun pack.
- Latencia: TTFT@128 de 788 ms en W6A16 Global8; TTFT@512 de 2.116 ms en W8 Global8; imagen a primer token de 0,85-0,90 s.
- Rendimiento: 9,53-14,88 tok/s en NPU; no se reportan cifras de throughput en lote ni en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-E4B-it-Mobilint-ARIES | ~4B (E4B) | no disponible | `.mxqpack` / NPU MLA100 | apache-2.0 (modelo base de Google) | Cuantizado, multimodal texto+vision+audio |
| google/gemma-4-E4B-it | ~4B (E4B) | no disponible | Pesos originales de Google | condiciones de Google | Modelo base sin cuantizar; no evaluado en NPU |
| Otras variantes cuantizadas de Gemma 4 E4B | ~4B | depende del runtime | GGUF, safetensors, etc. | dependiente del publicador | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks comunes con modelos comparables mas alla de la referencia MMLU BF16 del propio modelo (70,4%), por lo que la comparativa de rendimiento con alternativas queda como no disponible.

## Limitaciones y advertencias

- Restringido al hardware Mobilint ARIES (MLA100) y a su stack (`aries-open-runtime` v0.1.5+, `aries-open-driver` 1.15.0); no es portable a GPU ni compatible con herramientas estandar como vLLM o llama.cpp.
- La cuantizacion introduce degradacion medible: el pack W4A8 baja a top-1 88,13% y Wiki KL 0,0829, frente a 95,3% y KL 0,0052 en W8.
- Riesgo de alucinacion inherente al modelo base de ~4B; no se aportan datos nuevos de evaluacion de seguridad o sesgos en esta ficha.
- El autor no detalla la longitud de contexto ni la cobertura exacta de idiomas del modelo base.
- La licencia del empaquetado es Apache 2.0, pero el modelo original google/gemma-4-E4B-it puede estar sujeto a condiciones propias de Google que deben revisarse antes de uso comercial.
- Algunos tests de calidad se hacen con ventanas cortas (256 tokens Wiki/chat; 2.048 tokens para filas de 4 nucleos), por lo que no garantizan el comportamiento en contextos largos.
- Se advierte de que el proyecto es una iniciativa independiente de la comunidad: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc. Mobilint y ARIES son marcas de Mobilint.
- El changelog indica que el 2026-12-23 se reemplazo el fichero de 4 bits; conviene usar la ultima version y verificar integridad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it (referencia `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`)
- Repositorio de benchmark: https://github.com/XylolabsInc/npu-benchmarks
- Fichero de benchmarks indicado en la model card: `BENCHMARKS.md` (dentro del repositorio HF)
- Grafico de calidad: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Mobilint-ARIES/resolve/main/accuracy-mean-kl-dark.png
