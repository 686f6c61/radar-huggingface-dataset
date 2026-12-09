# RTorney/Tarkh-Agent-Mobile-GGUF

## Resumen

Tarkh Agent Mobile GGUF es una familia de checkpoints cuantizados en formato GGUF derivados de modelos base de la familia Qwen (Qwen3, Qwen3.5) y LFM2.5, publicada por el desarrollador independiente RTorney. El objetivo declarado es ofrecer modelos de agentes ligeros ejecutables en dispositivo (on-device) en telefonos moviles con entre 4 y 12 GB de RAM, con capacidades de tool calling, navegacion web automatizada, codigo, matematicas y generacion de presentaciones PowerPoint offline. La familia se distribuye como una coleccion de ficheros GGUF de entre 397 MB y 2,55 GB, cada uno correspondiente a una destilacion y cuantizacion distinta de un modelo profesor mayor.

El modelo mas pequeno de la familia parte de Qwen3-0.6B y el mayor de Qwen3-4B, con variantes intermedias sobre Qwen3.5-0.8B, Qwen3.5-2B, Qwen3.5-4B y LFM2.5-1.2B. El checkpoint de referencia de este repositorio declara 1.170.340.608 parametros totales, lo que corresponde a la variante de aproximadamente 1,2B. La familia emplea tecnicas de destilacion desde un profesor Qwen4-35B-A3B, QAT (quantization-aware training) con STE, model soup y una cuantizacion mixta propia denominada Tarkh-RCO.

La relevancia actual reside en la combinacion de un tamano muy reducido con soporte explicito para tool calling y uso de navegador, lo que permite desplegar agentes autonomos en telefonos sin conexion a la nube. La licencia Apache 2.0 facilita el uso comercial, si bien conviene verificar los terminos de los modelos base subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3 / Qwen3.5 / LFM2.5, segun checkpoint) |
| Parametros totales | 1.170.340.608 (checkpoint de referencia); la familia abarca desde ~0,6B hasta ~4B |
| Parametros activos | no disponible (no se declara arquitectura MoE en esta familia) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M, IQ3_XXS, IQ2_XXS, RCO-Match, RCO-Ultra (mixta propia) |
| Idiomas soportados | ingles, frances |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el recuento de parametros) |

## Arquitectura y entrenamiento

Cada checkpoint es una destilacion de un corpus de ejecucion verificado generado por un profesor Qwen4-35B-A3B. El proceso combina Quantization-Matched STE QAT (entrenamiento consciente de cuantizacion con estimador de gradiente recto), destilacion white-box Top-32 Logit-KL, model soup (promediado de pesos de varias ejecuciones) y cuantizacion mixta de precision propia denominada Tarkh-RCO. Los modelos base son transformers decoder-only de la familia Qwen3, Qwen3.5 y LFM2.5, sin innovaciones arquitectonicas propias declaradas mas alla del pipeline de destilacion y cuantizacion.

La evaluacion se realizo 1:1 contra los GGUF oficiales de Unsloth Dynamic 2.0 sobre el mismo arnes publico de cinco benchmarks: WikiText-2 PPL, BFCL-20 (tool calling), Live Chromium Browser-8, GSM8K-50 y HumanEval-30 con ejecucion real de Python (pass@1), agregados en una puntuacion compuesta TPAI sobre 100. Las mediciones de velocidad y huella de RAM se realizaron en un Samsung Galaxy S24 Ultra (Snapdragon 8 Gen 3, ARMv9 con i8mm, 6 hilos, motor libquanta_engine.so) sin llamadas a la nube.

## Capacidades

- Generacion de texto conversacional en ingles y frances.
- Tool calling y function calling, evaluado con BFCL-20.
- Uso de navegador web automatizado (browser-use), evaluado con Live Chromium Browser-8.
- Razonamiento matematico basico, evaluado con GSM8K-50.
- Generacion de codigo Python con verificacion de ejecucion (HumanEval-30 pass@1).
- Generacion de presentaciones PowerPoint (.pptx) offline en las variantes Tarkh-Slides.
- Ejecucion on-device en Android mediante la aplicacion Tarkh y en llama.cpp.
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- No se declara soporte de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Agentes moviles offline: el modelo puede ejecutarse en telefonos Android de gama media mediante la APK Tarkh o llama.cpp, gestionando tool calling y navegacion web sin conexion a la nube, lo que resulta adecuado por su huella de RAM de entre 0,73 y 2,78 GiB segun variante.
- Automatizacion de navegador en dispositivo: la variante Qwen3.5-2B Apex-Soup alcanza un 87,5% en el benchmark Browser-8, por lo que puede emplearse para rellenar formularios, extraer datos o navegar sitios de forma autonoma en el propio telefono.
- Asistente de codigo ligero: las variantes de 1,7B y 4B ofrecen pass@1 en HumanEval-30 y pueden integrarse en editores moviles o entornos de desarrollo en dispositivo para autocompletado y generacion de funciones Python.
- Generacion de presentaciones offline: Tarkh-Slides-0.8B y Tarkh-Slides-2B generan ficheros .pptx en unos 46,5 segundos en el S24 Ultra, utiles para crear diapositivas en entornos sin conectividad.
- Atencion al cliente en kioscos o dispositivos empotrados: el soporte de tool calling y conversacion multi-turno permite construir asistentes que consulten APIs locales o bases de datos sin enviar datos a la nube.
- Procesamiento de datos sensibles en dispositivo: al ejecutarse localmente, el modelo es apto para escenarios donde la normativa impide enviar informacion a servidores externos, como salud o administracion.
- Prototipado rapido de agentes: el reducido tamano de los checkpoints (desde 397 MB) permite iterar rapidamente en portatiles y telefonos durante el desarrollo de flujos agenticos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el arnes publico de cinco benchmarks (TPAI sobre 100) y mediciones en Samsung Galaxy S24 Ultra:

| Checkpoint | Tamano | TPAI | Comparativa declarada | Rendimiento en S24 Ultra |
|---|---|---|---|---|
| Qwen3-4B Apex-Soup RCO-Mobile | 2,30 GB | 95,5 | +13,4 vs Unsloth Q4_K_M | 8,7 t/s, 2,75 GiB |
| Qwen3.5-4B QAT-DistillV5 Soup80 | 2,55 GB | 94,8 | +7,7 vs Unsloth Q4_0, PPL 8,40 | 8,3 t/s, 2,78 GiB |
| Qwen3-4B Apex-QAT RCO-Match | 1,68 GB | 85,1 | +24,9 vs Unsloth UD-IQ3_XXS | no disponible |
| Qwen3-4B QAT RCO-Ultra | 1,47 GB | 76,4 | +62,7 vs Unsloth UD-IQ2_XXS, PPL 12,70 | no disponible |
| Qwen3-1.7B DistillV4 Soup70 | 1,05 GB | 77,0 | +16,9 vs Unsloth 1.7B Q4_K_M | 22,4 t/s, 1,47 GiB |
| Qwen3.5-2B Apex-Soup | 1,29 GB | 74,8 | +6,4 vs Unsloth 2B Q4_K_M | 87,5% Browser |
| LFM2.5-1.2B DistillV4 | 696 MB | 70,4 | +27,4 vs stock, +36,5 vs U 2B IQ3 | 37,4 t/s, 0,73 GiB |
| Qwen3.5-0.8B DistillV5 Soup75 | 501 MB | 59,0 | +38,5 vs Unsloth 0.8B Q4_0 | 4 GB phones |
| Qwen3-0.6B White-Box Logit-KL | 397 MB | 63,2 | +30,0 vs Unsloth 0.6B Q4_K_M | 62,0 t/s, 0,86 GiB |
| Tarkh-Slides-0.8B PPTX | 501 MB | 89,2 (Eval-20) | +81,7 vs stock 0.8B | 47,9 t/s, 46,5 s por deck |

No se han publicado resultados desglosados por benchmark individual (MMLU, HumanEval, GSM8K) en la informacion disponible; solo se ofrece la puntuacion compuesta TPAI y las comparativas relativas frente a Unsloth.

## Requisitos de hardware

- VRAM/RAM estimada: entre 0,73 y 2,78 GiB segun variante, segun mediciones del autor en el S24 Ultra.
- Dispositivos moviles: disenado para telefonos con 4 GB de RAM en adelante; la variante de 0,8B cabe en telefonos de 4 GB.
- GPU de escritorio: no se declaran requisitos especificos; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar las variantes pequenas. GPU recomendadas como A100 o H100 no se mencionan en la informacion disponible.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM para las variantes de hasta 2,55 GB.
- Opciones de despliegue: llama.cpp y la aplicacion Tarkh (Android, APK arm64-v8a). No se declara soporte explicito de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput medidos en S24 Ultra: desde 8,3 t/s (Qwen3.5-4B) hasta 62,0 t/s (Qwen3-0.6B) en generacion (tg128).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Tarkh Agent Mobile (esta ficha) | ~0,6B a ~4B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Qwen3-4B (stock) | 4B | no disponible | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Qwen3-0.6B (stock) | 0,6B | no disponible | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Unsloth Dynamic 2.0 (GGUF de Qwen3) | 0,6B a 4B | no disponible | Apache 2.0 | GGUF | Hugging Face |

La comparativa se limita a los modelos base y a los GGUF de Unsloth, que son los referentes declarados por el autor. No se dispone de datos de benchmarks independientes que permitan contrastar las cifras TPAI declaradas con evaluaciones de terceros.

## Limitaciones y advertencias

- Las cifras de benchmarks son declaradas por el autor y no han sido verificadas de forma independiente; deben tomarse con cautela.
- El soporte de idiomas se limita a ingles y frances; no se declara castellano.
- No se especifica la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.
- Los modelos son destilaciones de un profesor mayor, por lo que pueden heredar sesgos y errores del corpus de destilacion.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en matematicas y codigo fuera de los benchmarks evaluados.
- La licencia Apache 2.0 se aplica al checkpoint publicado, pero conviene verificar la licencia de los modelos base subyacentes (Qwen3, Qwen3.5, LFM2.5) antes de uso comercial.
- El rendimiento medido corresponde a un unico dispositivo (Samsung Galaxy S24 Ultra); en telefonos de gama inferior el throughput sera considerablemente menor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en produccion.
- El tag "qwen3.5" y las referencias a "Qwen4-35B-A3B" no corresponden a modelos publicos ampliamente conocidos en la informacion disponible, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/Tarkh-Agent-Mobile-GGUF
- GitHub del proyecto Tarkh: https://github.com/RubenTorney/tarkh
- Releases Android APK: https://github.com/RubenTorney/tarkh/releases
- Modelo hermano Qwen4-35B-A3B Tarkh Mobile: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF
- Modelo hermano MiniCPM5-15B Tarkh Mobile: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF
- Modelo hermano Inkling-2-Mini Tarkh Mobile: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile
