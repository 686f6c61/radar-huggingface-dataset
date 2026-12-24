# Xylolabs/gemma-4-12B-it-Mobilint-ARIES

## Resumen

Xylolabs/gemma-4-12B-it-Mobilint-ARIES es una distribucion cuantizada y empaquetada del modelo multimodal google/gemma-4-12B-it, pensada especificamente para ejecutarse en las NPU Mobilint ARIES (MLA100). El paquete lo publica Xylolabs Inc. (Jiyong Youn) como proyecto comunitario independiente, sin afiliacion con Mobilint, y ofrece los pesos en el formato propietario `.mxqpack` que consume el runtime `aries-open-runtime` (v0.1.5 o superior) junto con el driver `aries-open-driver` 1.15.0.

El modelo base es un modelo multimodal de 12B parametros con capacidad image-text-to-text, que aqui se distribuye en varias variantes de cuantizacion (W6A16 con Hadamard+GPTQ, W8A16, W4A16 mixta y W8A8) mas un sidecar multimodal unificado de vision y audio. El repositorio ocupa 47,7 GB e incluye los distintos bundles, no un unico juego de pesos.

Su relevancia es de nicho pero concreta: permite desplegar Gemma 4 12B instruct sobre aceleradores NPU de bajo consumo (entorno de referencia con ~25 W en decodificacion) con tasas de 4,4 a 6,2 tokens/s en un Ryzen 5 9600X, lo que habilita inferencia local multimodal sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de google/gemma-4-12B-it (decodificadores de texto Global8 + sidecar multimodal de vision y audio) |
| Parametros totales | 12B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W6A16 (Hadamard+GPTQ), W8A16, W4A16 mixed W8, W8A8; sidecar multimodal W8A16 |
| Idiomas soportados | en, ko, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (empaquetado propietario para NPU Mobilint ARIES / MLA100) |

Datos adicionales por bundle:

| Fichero | Precision | Tamano | DRAM NPU |
|---|---|---|---|
| `gemma4_12b_it_w6a16o16_had_gptq_global8.mxqpack` | W6A16 Had+GPTQ (G8) | 10,10 GB | 8,42 GiB |
| `gemma4_12b_w8a16o16_global8.mxqpack` | W8A16 (G8) | 13,07 GB | 11,18 GiB |
| `w4a16/gemma4_12b_w4a16o16_mixedw8_global8.mxqpack` | W4A16 mixta (G8) | 11,42 GB | 9,65 GiB |
| `w8a8/gemma4_12b_w8a8_4core.mxqpack` | W8A8 (4 nucleos) | 13,01 GB | 11,15 GiB |
| `gemma4_12b_it_vision_global8_m64.mxqpack` | Multimodal unificado W8A16 (G8) | 53,2 MB | sidecar |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del checkpoint google/gemma-4-12B-it (revision `43c9d014b2`), no un entrenamiento propio. Los decodificadores de texto se han compilado con `aries-open-compiler` (fuentes del 2026-12-21 para W6 y multimodal, en v0.1.1; fuentes del 2026-12-18 para W8 y W4, en v0.1.0) y se ejecutan mediante `aries-open-runtime` v0.1.5 o superior y `aries-open-driver` 1.15.0.

La cuantizacion combina tecnicas de rotacion Hadamard y GPTQ en la variante W6A16, con precision mixta W8 en la variante W4A16, y un sidecar multimodal unificado de 53,2 MB que cubre vision y audio (64 tokens visuales y 96 tokens de audio en las pruebas; identificacion exacta 0-ULP en IDs y top-5). Los bundles "Global8" emplean 8 nucleos con prefill por lotes (M=64 en W6, M=128 en W8/W4). El modelo base procede del entrenamiento de Google; esta distribucion no documenta datos de entrenamiento, tokens vistos ni fases de RLHF/DPO adicionales.

## Capacidades

- Generacion de texto y conversacion (pipeline `image-text-to-text`).
- Comprension de imagenes: el sidecar de vision procesa hasta 64 tokens visuales por imagen.
- Comprension de audio: el sidecar unificado incluye entrada de audio (hasta 96 tokens en las pruebas).
- Capacidad multilingue limitada documentada a ingles, coreano y etiqueta generica "multilingual".
- Modo chat con prompt de sistema y decodificacion greedy en los benchmarks publicados.
- Razonamiento, codigo, matematicas y tool calling: capacidades heredadas del modelo base google/gemma-4-12B-it, aunque esta conversion no las verifica ni documenta.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta conversion.

## Casos de uso

- Asistente multimodal local en un PC de escritorio: ejecutar un VLM de 12B sobre la NPU MLA100 con un Ryzen 5 9600X y 64 GB de DDR5, sin GPU dedicada, para tareas de descripcion de imagenes y chat multimedia.
- Analisis de imagenes en entornos con restricciones de consumo: los benchmarks dan ~25 W y 4-6 J por token en decodificacion, adecuado para despliegue en dispositivos con presupuesto termico y energetico bajo.
- Transcripcion y comprension de audio junto con texto: el sidecar multimodal cubre audio con hasta 96 tokens, lo que permite resumir clips cortos o responder preguntas sobre grabaciones.
- Prototipado de aplicaciones VLM en investigacion: las variantes W6, W8 y W4 permiten medir el compromiso entre calidad (KL frente a FP32 y MMLU) y huella de DRAM (8,42 a 11,18 GiB) para elegir la configuracion.
- Evaluacion de NPU para edge computing: los benchmarks publicados (throughput, TTFT, potencia, energia por token) sirven para decidir si la plataforma MLA100 cumple requisitos de producto.
- Flujos de chat en ingles y coreano: el modelo declara soporte de en y ko, con calidad medida por KL de chat y por un test de 8 preguntas/respuestas (8/8 en W6A16).

## Benchmarks y rendimiento

Datos publicados por el autor (decodificacion greedy, MLA100 PCIe 4.0 x8, fw 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS):

| Bundle | Calidad | Rendimiento | Potencia | Energia |
|---|---|---|---|---|
| W6A16 Had+GPTQ (G8) | Wiki KL 0,1071 (90,2%), Chat KL 0,1092 (88,3%), QA 8/8 | 6,14 tok/s, TTFT@128 1,92 s | 24,8 W | 4,03 J/tok |
| W8A16 (G8) | Wiki KL 0,0662, Chat KL 0,0319, MMLU 71,10% (BF16: 70,90%) | 4,89 tok/s, TTFT@512 4,74 s | 25,1 W | 5,13 J/tok |
| W4A16 mixta (G8) | Wiki KL 0,2272, Chat KL 0,1889, MMLU 68,40% | 5,63 tok/s, TTFT@512 4,69 s | 25,2 W | 4,48 J/tok |
| W8A8 (4 nucleos) | Wiki KL 0,5007, top-1 79,64% | 4,44 tok/s | no disponible | no disponible |
| Sidecar multimodal W8A16 (G8) | IDs/top-5 exactos 0-ULP (64 vis / 96 aud tok) | 6,19 tok/s emparejado | audio: 24,9 W | no disponible |

## Requisitos de hardware

- Plataforma obligatoria: NPU Mobilint ARIES (MLA100); los `.mxqpack` no son ejecutables en GPU ni CPU convencionales.
- DRAM de la NPU: 8,42 GiB (W6A16), 9,65 GiB (W4A16), 11,18 GiB (W8A16), 11,15 GiB (W8A8).
- Entorno de referencia: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, PCIe 4.0 x8, firmware 1.2.8.
- Software: `aries-open-runtime` v0.1.5 o posterior, `aries-open-driver` 1.15.0, `aries-open-compiler` v0.1.0/v0.1.1 para recompilar.
- Inferencia: `aries-rt pack-llm` con `--vision-pack`, `--image`, `--max-soft-tokens`, `--chat`.
- Throughput y latencia: 4,44-6,19 tok/s segun variante; TTFT de 1,92 s (@128 tokens) a 4,74 s (@512 tokens).
- Consumo: ~25 W en decodificacion, 4,03-5,13 J/tok.
- No cabe en GPU de consumo: el formato y runtime son especificos de la NPU MLA100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-Mobilint-ARIES | 12B | no disponible | MMLU 71,10% (W8A16), 4,89-6,19 tok/s en MLA100 | Apache 2.0 | NPU MLA100 unicamente |
| google/gemma-4-12B-it | 12B | no disponible | BF16 MMLU 70,90% (dato del autor) | no disponible en esta ficha | GPU/CPU, pesos originales |
| Cuantizaciones GGUF de Gemma 4 12B | 12B | no disponible | no disponible | depende del emisor | GPU/CPU via llama.cpp |

## Limitaciones y advertencias

- Portabilidad nula: el formato `.mxqpack` solo se ejecuta en NPU Mobilint ARIES (MLA100) con el stack de software indicado.
- Degradacion de calidad medible: la variante W8A8 tiene KL de Wiki 0,5007 y top-1 79,64%, muy inferior a W8A16/W6A16; W4A16 pierde ~2,7 puntos de MMLU frente a W8A16.
- La variante W6A16 no publica MMLU, solo KL y un test de QA de 8 preguntas, insuficiente para evaluar razonamiento.
- Contexto maximo no documentado en la informacion disponible.
- Idiomas: solo en y ko estan explicitamente listados; el resto queda bajo la etiqueta generica "multilingual" sin verificacion.
- Riesgo de alucinacion inherente al modelo base; no hay evaluaciones de seguridad ni de sesgo en la model card.
- Las capacidades de tool calling y agentes del modelo base no estan verificadas en esta conversion.
- Proyecto comunitario: Xylolabs Inc. no esta afiliado ni respaldado por Mobilint; los nombres Mobilint y ARIES son marcas de Mobilint, Inc.
- Licencia Apache 2.0 declarada por el emisor del paquete; conviene revisar la licencia del modelo base google/gemma-4-12B-it antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
- Benchmarks del repositorio: BENCHMARKS.md y accuracy-by-size.csv en el mismo repositorio
- Manifest: MANIFEST en el mismo repositorio
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
