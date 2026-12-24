# Xylolabs/gemma-4-E2B-it-Mobilint-ARIES

## Resumen

`Xylolabs/gemma-4-E2B-it-Mobilint-ARIES` es un paquete de cuantizacion en formato `.mxqpack` del modelo multimodal `google/gemma-4-E2B-it`, preparado por Xylolabs Inc. para ejecutarse sobre aceleradores NPU Mobilint ARIES (MLA100). No es un modelo entrenado desde cero: es una distribucion de pesos y sidecars compilados con `aries-open-compiler` v0.1.1 para el runtime `aries-open-runtime` v0.1.5 o superior y el driver `aries-open-driver` 1.15.0.

El objetivo es permitir inferencia image-text-to-text y audio-texto de bajo consumo (22,8 W medidos en el caso W6A16 Global8) sobre hardware NPU en lugar de GPU, con decodificadores de texto Global8 (8 nucleos) y variantes de 4 nucleos, mas sidecars independientes de vision y audio en W8A16. El repo ocupa 25,1 GB e incluye multiples variantes de precision (W6A16 con Hadamard+GPTQ, W8A16, W8A8 y W4A8 mixto).

El paquete es relevante porque demuestra un flujo completo de despliegue de un modelo Gemma 4 multimodal en NPU con metricas verificadas de fidelidad frente a FP32/BF16 (KL en Wiki/chat, MMLU y exactitud top-1), lo que permite evaluar el impacto real de cada nivel de cuantizacion antes de adoptarlo en produccion. La licencia declarada es Apache 2.0 y el proyecto es una iniciativa comunitaria independiente, sin afiliacion con Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base multimodal image-text-to-text de la familia Gemma 4; los packs cubren decodificadores de texto Global8/4-core y encoders de vision y audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W6A16 Hadamard+GPTQ (Global8), W8A16 (Global8 y 4-core), W8A8 (4-core), W4A8 mixto (4-core), W8A16 en sidecars de vision y audio |
| Idiomas soportados | en, ko, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | `.mxqpack` (bundles para NPU Mobilint ARIES MLA100); el modelo base usa el formato propio de `google/gemma-4-E2B-it` |

## Arquitectura y entrenamiento

La informacion disponible describe el paquete de cuantizacion, no el entrenamiento del modelo. El modelo base es `google/gemma-4-E2B-it` (revision `4adf15748d`), de la familia Gemma 4, con pipeline `image-text-to-text`. Los bundles contienen decodificadores de texto Global8 compilados en dos esquemas: `W6A16` con transformacion Hadamard combinada con GPTQ y `W8A16`, ademas de variantes de 4 nucleos en `W8A16`, `W8A8` y `W4A8` mixto. Los modulos de vision y audio se distribuyen como sidecars independientes en `W8A16`.

La compilacion se realizo con `aries-open-compiler` v0.1.1 para `aries-open-runtime` v0.1.5+ y `aries-open-driver` 1.15.0. Los Global8 emplean prefill por lotes con `M=64`. No se proporcionan datos sobre volumen de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF/DPO) ni innovaciones de arquitectura del modelo base.

## Capacidades

- Generacion de texto multimodal: el pipeline declarado es `image-text-to-text`, con sidecar de vision (`gemma4_e2b_it_vision_global8_m64.mxqpack`, 183 MB) y sidecar de audio (`gemma4_e2b_it_audio_global8_m64.mxqpack`, 312 MB).
- Procesamiento de imagenes: el sidecar de vision produce IDs/top-5 exactos con 0 ULP sobre 64 tokens de referencia y un tiempo de codificacion de 366,2 ms; image-to-first-token de 0,55 s con W8A16 Global8.
- Procesamiento de audio: sidecar de audio con 0 ULP exacto en IDs/top-5 sobre 96 tokens y 309,5 ms de codificacion.
- Multilingue: etiquetado para en, ko y `multilingual`.
- Inferencia sobre NPU: ejecucion en acelerador Mobilint ARIES (MLA100) con runtime dedicado, incluyendo modo chat y prefill por lotes.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso de agentes, modo de razonamiento extendido ni math/code especificos.

## Casos de uso

- Descripcion de imagenes en tiempo real sobre NPU: el sidecar de vision procesa una imagen en 366,2 ms y el primer token de texto llega en 0,55 s, lo que permite integrar el modelo en aplicaciones de asistencia visual con latencia interactiva.
- Asistente de voz con transcripcion y comprension: el sidecar de audio (309,5 ms de codificacion, exactitud 0 ULP en IDs/top-5) habilita pipelines de audio a texto a respuesta dentro del mismo dispositivo NPU.
- Clasificacion y analisis documental con imagenes: usando el bundle W8A16 Global8 (MMLU 57,7%), adecuado para tareas de comprension de capturas, formularios o graficos en entornos de borde.
- Despliegue de bajo consumo energetico: el bundle W6A16 Global8 consume 22,8 W y 0,95 J/token a 24,01 tok/s, apto para estaciones de trabajo compactas o dispositivos con restricciones termicas.
- Evaluacion comparativa de cuantizacion: el repositorio incluye metricas KL, top-1 y MMLU por variante, por lo que sirve como banco de pruebas para decidir el equilibrio entre tamano (4,55-5,15 GB), ocupacion de DRAM del NPU (1,62-2,17 GiB) y calidad.
- Integracion en entornos coreanos o multilingues: con soporte declarado de en, ko y multilenguaje, puede emplearse en atencion al cliente o asistentes internos en coreano.
- Prototipado de inferencia multimodal con prefill por lotes (`M=64`): util en escenarios de servidor moderado donde varias peticiones concurrentes comparten NPU.

## Benchmarks y rendimiento

| Bundle | Precision | Tamano | DRAM NPU | Calidad | Rendimiento MLA100 |
|---|---|---:|---:|---|---|
| `gemma4_e2b_it_w6a16o16_had_gptq_global8.mxqpack` | W6A16 Had+GPTQ (G8) | 4,60 GB | 1,66 GiB | Wiki KL 0,0313 (94,9%), Chat KL 0,0444 (93,8%), 8/8 QA | 24,01 tok/s, TTFT@128 421 ms, 22,8 W, 0,95 J/tok |
| `gemma4_e2b_w8a16o16_global8.mxqpack` | W8A16 (G8) | 5,15 GB | 2,17 GiB | Wiki KL 0,0066 (97,3%), Chat KL 0,0051 (97,7%), MMLU 57,7% | 21,25 tok/s, TTFT@512 869 ms |
| `w8a16-4core/gemma4_e2b_w8a16o16_4core.mxqpack` | W8A16 (4-core) | 5,14 GB | 2,17 GiB | Wiki KL 0,0154, top-1 95,36% | 16,88 tok/s |
| `w8a8/gemma4_e2b_w8a8_4core.mxqpack` | W8A8 (4-core) | 5,14 GB | 2,17 GiB | Wiki KL 0,0291, top-1 92,48% | 17,21 tok/s |
| `w4a8/gemma4_e2b_w4a8_4core.mxqpack` | W4A8 mixto (4-core) | 4,55 GB | 1,62 GiB | Wiki KL 0,2201, top-1 81,59% | 19,88 tok/s |
| `gemma4_e2b_it_vision_global8_m64.mxqpack` | Vision W8A16 (G8) | 183 MB | sidecar | 0 ULP exacto en IDs/top-5 (64 tok) | 366,2 ms encode, 24,03 tok/s emparejado; image-to-first-token 0,55 s |
| `gemma4_e2b_it_audio_global8_m64.mxqpack` | Audio W8A16 (G8) | 312 MB | sidecar | 0 ULP exacto en IDs/top-5 (96 tok) | 309,5 ms encode, 24,03 tok/s emparejado |

Notas de medida: los Global8 se evaluaron en 256 tokens de Wiki/chat frente a FP32, mas 1.000 preguntas de MMLU sobre W8 Global8 (referencia BF16: 57,1%). Las filas de 4 nucleos usan 2.048 tokens de WikiText-2 frente a BF16. Plataforma: MLA100 por PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificacion greedy. No hay datos de benchmarks adicionales como HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Acelerador obligatorio: NPU Mobilint ARIES MLA100. Los bundles `.mxqpack` estan compilados para este hardware y requieren `aries-open-runtime` v0.1.5 o posterior y `aries-open-driver` 1.15.0.
- Memoria del dispositivo: 1,62 GiB de DRAM del NPU para W4A8 4-core, 1,66 GiB para W6A16 Global8 y 2,17 GiB para las variantes W8A16/W8A8.
- Tamano de almacenamiento: 4,55-5,15 GB por bundle de texto, mas 183 MB (vision) y 312 MB (audio).
- Entorno de referencia: CPU Ryzen 5 9600X con 64 GB de DDR5, interfaz PCIe 4.0 x8, firmware 1.2.8 y Ubuntu 26.04.1 LTS.
- Consumo medido: 22,8 W y 0,95 J/token en el bundle W6A16 Global8.
- Latencia y throughput: 16,88-24,01 tok/s segun variante; TTFT@128 de 421 ms y TTFT@512 de 869 ms en Global8; codificacion de imagen en 366,2 ms y de audio en 309,5 ms.
- No apto para GPU de consumo: al estar en formato `.mxqpack` específico de NPU, no se puede ejecutar en A100, H100 ni RTX 4090 sin reconvertir al formato original del modelo base. No hay informacion sobre despliegue con vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E2B-it-Mobilint-ARIES` | no disponible | no disponible | MMLU 57,7% (W8A16 G8); 24,01 tok/s en W6A16 G8 | apache-2.0 | NPU Mobilint ARIES MLA100 |
| `google/gemma-4-E2B-it` (modelo base) | no disponible | no disponible | no disponible (BF16 MMLU 57,1% citado como referencia) | no disponible en la informacion proporcionada | GPU/CPU estandar |
| `gemma4_e2b_it_w6a16o16_had_gptq_global8` (variante del mismo repo) | no disponible | no disponible | Wiki KL 0,0313, 94,9% fidelidad; 24,01 tok/s | apache-2.0 | MLA100, 1,66 GiB DRAM |
| `gemma4_e2b_w8a8_4core` (variante del mismo repo) | no disponible | no disponible | Wiki KL 0,0291, top-1 92,48%; 17,21 tok/s | apache-2.0 | MLA100, 4 nucleos |

No se dispone en la informacion proporcionada de modelos alternativos cuantizados para NPU con los que comparar fuera de las variantes del propio repositorio.

## Limitaciones y advertencias

- Dependencia estricta de hardware propietario: los `.mxqpack` solo son compatibles con NPU Mobilint ARIES MLA100 y las versiones de runtime/driver indicadas. No se pueden redistribuir a otras plataformas sin recompilacion.
- Ausencia de datos sobre sesgos, alucinacion y comportamiento en idiomas distintos del ingles y coreano; el etiquetado declara `multilingual`, pero no se aportan evaluaciones por idioma.
- Las metricas de calidad se midieron con decodificacion greedy y conjuntos reducidos (256 tokens de Wiki/chat, 1.000 preguntas MMLU). No estan disponibles resultados para code, matematicas ni razonamiento complejo, por lo que no deben extrapolarse a esas tareas.
- El bundle W4A8 mixto reduce notablemente la fidelidad (Wiki KL 0,2201, top-1 81,59%) frente a W6A16 o W8A16; solo conviene usarlo si la prioridad es ahorrar DRAM y latencia.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas registradas ajenas. No hay garantia de soporte oficial.
- El modelo base `google/gemma-4-E2B-it` puede tener condiciones propias derivadas de su distribucion original; la ficha solo declara la licencia Apache 2.0 de este paquete. Conviene revisar el archivo NOTICE antes de un uso comercial.
- No se documentan capacidades de tool calling, uso de agentes ni modo de razonamiento extendido en esta informacion, por lo que no deben asumirse.
- La informacion sobre longitud de contexto del modelo base no se ha proporcionado; los tests se ejecutaron con contextos de 256 a 2.048 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Repository de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Modelo base (pagina principal): https://huggingface.co/google/gemma-4-E2B-it
- Archivo BENCHMARKS.md dentro del repo: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Mobilint-ARIES/blob/main/BENCHMARKS.md
- Grafica de KL por tamano: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Mobilint-ARIES/resolve/main/accuracy-mean-kl-dark.png
