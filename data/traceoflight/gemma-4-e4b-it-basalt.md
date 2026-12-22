# TraceofLight/Gemma-4-E4B-it-Basalt

## Resumen

Gemma-4-E4B-it-Basalt es un empaquetado en formato FP8 del modelo multimodal google/gemma-4-E4B-it de Google DeepMind, distribuido por el usuario TraceofLight bajo el formato Basalt. No es un modelo nuevo ni un fine-tune: es una conversión de pesos a FP8 (E4M3) que integra en un unico fichero de 11,86 GiB las torres de vision y audio, el cabezal de salida y el drafter MTP (google/gemma-4-E4B-it-assistant) para decodificacion especulativa.

El pack esta pensado para el motor Basalt (fork con la rama `feature/gemma4-e4b_multimodal`), que permite servir el modelo con entrada any-to-any (texto, imagen, video y audio) y decodificacion especulativa activada. El autor reporta una fidelidad alta frente al modelo BF16 original (KLD medio de 0,0069 en texto y 97,5 % de coincidencia en el token top-1) y mejoras de velocidad frente a llama.cpp Q8_0 en una RTX 5080, con hasta 323,9 tok/s generando con 4 tokens de borrador.

Su relevancia es practica: facilita desplegar un modelo multimodal de la familia Gemma 4 en un unico artefacto con cuantizacion FP8 y decodificacion especulativa, aunque el soporte oficial de Basalt para Gemma 4 E4B aun no existe y requiere compilar una rama especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base google/gemma-4-E4B-it; el pack incluye torres de vision y audio y drafter MTP) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (E4M3) en atencion, MLP y cabezal de salida; PLE con tabla BF16 y proyecciones FP8; token embedding BF16; torres de vision y audio BF16; drafter MTP en FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (fichero unico `Gemma-4-E4B-it-F8.basalt`, 11,86 GiB) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E4B-it, de Google DeepMind, con pipeline any-to-any y capacidades multimodales de vision y audio. La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, numero de capas, dimensiones ni datos de entrenamiento, tokens vistos o tecnicas de alineacion como RLHF o DPO).

El pack Basalt aplica cuantizacion FP8 (E4M3) a atencion, MLP y cabezal de salida, mantiene el token embedding en BF16, usa tabla PLE en BF16 con proyecciones FP8 y conserva las torres de vision y audio en BF16. Incluye el drafter MTP google/gemma-4-E4B-it-assistant en FP8 para decodificacion especulativa dentro del mismo fichero. El autor no documenta el proceso de conversion ni los datos de calibracion empleados.

## Capacidades

- Generacion de texto con el modelo base Gemma 4 E4B-it.
- Entrada multimodal any-to-any: imagen, video y audio (activado con `--vision dynamic`).
- Decodificacion especulativa mediante el drafter MTP incluido en el pack.
- Procesamiento de audio en WAV nativo; otros formatos y video requieren FFmpeg.
- Capacidades de razonamiento, codigo y matematicas heredadas del modelo base (no detalladas en la informacion disponible).
- Soporte de tool calling, agentes y multilingueismo: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion y analisis de audio en local: el pack acepta audio WAV directamente y procesa clips de hasta 30 segundos por fragmento, lo que permite transcribir o resumir grabaciones en una GPU de consumo sin depender de APIs externas.
- Descripcion y analisis de imagenes en produccion: con `--vision dynamic` el modelo recibe imagenes y responde en texto; el tiempo hasta el primer token reportado en una RTX 5070 Ti es de 123 ms, adecuado para interfaces interactivas.
- Analisis de video: el pack procesa frames de video (el autor evaluo 32 frames) y mantiene 16/16 coincidencias con el modelo BF16, util para resumen o etiquetado de clips cortos.
- Servicio multimodal de baja latencia: la decodificacion especulativa con 2 o 4 tokens de borrador eleva la generacion a 294,7 y 323,9 tok/s en una RTX 5080, lo que permite atender peticiones interactivas con un solo modelo.
- Prototipado de pipelines any-to-any: al integrar texto, vision, audio y drafter en un unico fichero de 11,86 GiB, simplifica el despliegue en entornos de investigacion donde se quiere evaluar el modelo completo sin gestionar varios artefactos.
- Evaluacion comparativa de cuantizaciones: el pack sirve como referencia FP8 frente a BF16 y Q8_0 de llama.cpp para medir impacto en calidad (KLD 0,0069 en texto) y velocidad antes de decidir el formato de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta metricas de fidelidad frente al modelo BF16 original y de velocidad frente a llama.cpp Q8_0:

| Metrica | Valor |
|---|---|
| KLD medio en texto (4.088 posiciones) | 0,0069 |
| Coincidencia token top-1 en texto | 97,5 % |
| KLD medio en imagenes (5 imagenes, 120 posiciones) | 0,007–0,018 |
| Coincidencia token top-1 en imagenes | 94,2 % |
| Coincidencia en video (32 frames, 16 posiciones) | 16/16 |
| Coincidencia en audio (2 clips, 27 posiciones) | 26/27 |
| KLD medio en audio | 0,012 o menos |
| Referencia llama.cpp Q8_0 en el mismo texto | KLD 0,0018, 98,6 % |

Velocidad en texto, RTX 5080, una peticion, greedy:

| Metrica | Este pack | llama.cpp |
|---|---|---|
| Generacion sin drafting | 154,7 tok/s | 136,7 tok/s |
| Generacion con 2 tokens de borrador | 294,7 tok/s | 239,0 tok/s |
| Generacion con 4 tokens de borrador | 323,9 tok/s | 262,0 tok/s |
| Prompt de 2.000 tokens | 57 ms | 105 ms |
| Prompt de 6.000 tokens | 172 ms | 299 ms |

Tiempo hasta el primer token en RTX 5070 Ti (PCIe 4.0 x4):

| Entrada | Este pack | llama.cpp |
|---|---|---|
| Una imagen | 123 ms | 97 ms |
| 17 s de habla | 180 ms | 96 ms |

El propio autor advierte que la comparacion con llama.cpp no es a igual calidad porque los formatos de pesos difieren, y que las muestras de imagen, video y audio son pequenas.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 11,86 GiB; con overhead de ejecucion y cache KV, se necesita una GPU con al menos 16 GB de VRAM para inferencia comoda, y mas si se procesan entradas multimodales largas.
- GPU recomendadas: RTX 5080 y RTX 5070 Ti son las usadas por el autor en las mediciones; tarjetas con 16 GB o mas de VRAM (RTX 4080/4090, RTX 5080, A100, H100) son adecuadas.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores; no cabe en GPUs de 8 o 12 GB sin reducir precision o longitud de contexto.
- Opciones de despliegue: motor Basalt con la rama `feature/gemma4-e4b_multimodal` (compilacion propia segun la guia del repositorio); las versiones oficiales de Basalt aun no soportan Gemma 4 E4B. El modelo base puede servirse con llama.cpp u otros motores, pero el pack FP8 depende de Basalt.
- Latencia y throughput: 154,7 tok/s sin drafting y 323,9 tok/s con 4 tokens de borrador en RTX 5080; 57 ms para prompt de 2.000 tokens y 172 ms para 6.000 tokens; 123 ms hasta el primer token con una imagen en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-Basalt | No disponible | No disponible | Basalt FP8 (11,86 GiB) | Apache-2.0 | Hugging Face, requiere Basalt con rama especifica |
| google/gemma-4-E4B-it (BF16) | No disponible | No disponible | safetensors | Apache-2.0 | Hugging Face, modelo oficial |
| google/gemma-4-E4B-it-assistant | No disponible | No disponible | safetensors | Apache-2.0 | Hugging Face, drafter MTP oficial |
| Version Q8_0 en llama.cpp | No disponible | No disponible | GGUF | Apache-2.0 (modelo base) | llama.cpp |

Los datos de parametros y contexto de los modelos comparables no estan disponibles en la informacion proporcionada. La diferencia clave del pack Basalt es el formato FP8 con torres multimodales y drafter integrados en un unico fichero, frente al BF16 oficial o al Q8_0 de llama.cpp.

## Limitaciones y advertencias

- El audio de mas de 30 segundos se divide en fragmentos de 30 segundos, lo que puede perder contexto entre fragmentos.
- El audio silencioso puede describirse como habla; el autor recomienda aplicar VAD (voice activity detection) antes de enviar solo los segmentos con voz.
- Las mediciones de calidad en imagen, video y audio se basan en muestras muy pequenas (5 imagenes, 32 frames, 2 clips), por lo que no son concluyentes.
- La comparacion de velocidad con llama.cpp no es a igual calidad porque los formatos de pesos difieren.
- Las versiones oficiales de Basalt no ejecutan Gemma 4 E4B; hay que compilar la rama `feature/gemma4-e4b_multimodal`, lo que anade friccion de despliegue y mantenimiento.
- Video y audio en formatos distintos de WAV requieren FFmpeg instalado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni restricciones adicionales del modelo base en la documentacion proporcionada.
- La licencia Apache-2.0 del pack remite al enlace de licencia de Gemma 4 de Google; conviene revisar los terminos de uso del modelo base antes de un despliegue comercial.

## Enlaces

- Hugging Face: https://huggingface.co/TraceofLight/Gemma-4-E4B-it-Basalt
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Drafter MTP: https://huggingface.co/google/gemma-4-E4B-it-assistant
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Rama del fork: https://github.com/TraceofLight/basalt/tree/feature/gemma4-e4b_multimodal
- Guia de compilacion: https://github.com/TraceofLight/basalt/blob/feature/gemma4-e4b_multimodal/docs/building.md
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
