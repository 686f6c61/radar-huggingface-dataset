# speakleash/Bielik-11B-v3.1-Instruct

## Resumen

Bielik-11B-v3.1-Instruct es un modelo de lenguaje de tipo transformer decoder-only desarrollado por SpeakLeash, una comunidad polaca de IA abierta. Se trata del ajuste fino por instrucciones del modelo base Bielik-11B-v3-Base-20250730, publicado el 30 de julio de 2025, y constituye una de las propuestas mas relevantes del ecosistema open source para el idioma polaco y el bloque de lenguas eslavas. Con 11.168.796.672 parametros, el modelo se posiciona en la franja de los 11B, un tamano que equilibra calidad y coste de inferencia en hardware de gama alta de consumo.

La relevancia del modelo radica en su cobertura multilingue declarada: la model card lista 53 idiomas, incluyendo polaco, ingles, espanol, aleman, frances, italiano, portugues, ruso, ucraniano, checo, asi como arabe, chino, japones, coreano, hindi y vietnamita, entre otros. Esta amplitud lo convierte en una opcion atractiva para aplicaciones europeas que necesitan un rendimiento solido en lenguas minoritarias dentro del ecosistema de modelos abiertos, donde la mayoria de alternativas estan dominadas por el ingles.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones de atribucion mas alla de las habituales, y esta disponible en formato safetensors para transformers. El acceso es restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo. Su pipeline es text-generation y es compatible con text-generation-inference y endpoints, lo que facilita su despliegue en infraestructura estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, segun tags) |
| Parametros totales | 11.168.796.672 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | 53 idiomas: pl, en, es, de, fr, it, pt, nl, ru, uk, cs, sk, sl, hr, sr, bs, bg, mk, ca, gl, eu, cy, ga, gd, fo, is, da, no, sv, fi, et, lt, lv, hu, ro, el, tr, ar, he, fa, hi, id, vi, ja, ko, zh, ka, kk, az, hy, be, la, lb, mt, cnr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de la familia Llama, tal como indican los tags del repositorio. Con 11.168.796.672 parametros, se trata de un modelo denso (no Mixture of Experts) entrenado desde el modelo base Bielik-11B-v3-Base-20250730, que a su vez fue desarrollado por SpeakLeash. La model card no detalla en la informacion proporcionada el numero exacto de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto nativa, por lo que estos datos deben consultarse en la documentacion oficial del modelo base.

El ajuste fino por instrucciones (Instruct) se realizo sobre el modelo base, aunque la informacion disponible no especifica la composicion exacta del dataset de instrucciones, el numero de tokens de entrenamiento, ni si se emplearon tecnicas de RLHF, DPO o preferencia humana. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El modelo esta etiquetado como conversational y text-generation, lo que confirma su orientacion a dialogos multi-turno y generacion de texto general.

## Capacidades

- Generacion de texto y conversacion multi-turno en 53 idiomas, con enfasis en polaco e ingles.
- Razonamiento y respuesta a instrucciones complejas en formato conversacional.
- Capacidades multilingues amplias, cubriendo lenguas eslavas (pl, cs, sk, sl, hr, sr, bs, bg, mk, ru, uk), germanicas (de, nl, da, no, sv, is, fo), romanicas (es, fr, it, pt, ro, ca, gl) y otras familias (ar, he, fa, hi, id, vi, ja, ko, zh, ka, kk, az, hy, be, la, lb, mt, cnr).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo exclusivamente de texto).
- Modo thinking explicito: no confirmado en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en polaco: el modelo puede gestionar conversaciones multi-turno con contexto conversacional en polaco, un idioma con escasa representacion en modelos abiertos, lo que lo hace adecuado para empresas del mercado polaco que necesitan un asistente propio sin depender de APIs cerradas.
- Generacion de contenido editorial multilingue: redaccion y traduccion de articulos, resumenes y textos de marketing en las 53 lenguas soportadas, con especial utilidad para medios y agencias que operan en Europa central y del este.
- Procesamiento de documentos legales y administrativos en lenguas eslavas: clasificacion, extraccion y resumen de contratos y expedientes en polaco, checo, eslovaco o ucraniano, aprovechando la cobertura del modelo en estas lenguas.
- Asistentes de codigo y documentacion tecnica: generacion de explicaciones y comentarios de codigo en ingles y polaco, integrable en entornos de desarrollo que requieren soporte en idiomas distintos del ingles.
- Chatbots educativos y tutoria: despliegue de tutores conversacionales en escuelas y universidades polacas, con la ventaja de una licencia Apache 2.0 que permite uso comercial y modificacion sin restricciones.
- Analisis de sentimiento y moderacion de contenido multilingue: clasificacion de opiniones y deteccion de contenido inapropiado en foros y redes sociales en multiples idiomas europeos, gracias a la cobertura linguistica del modelo.
- Investigacion en PLN (procesamiento de lenguaje natural): uso como modelo base para experimentos academicos en lenguas de bajos recursos, con la posibilidad de ajuste fino adicional al ser open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 22,3 GB solo para los pesos, mas overhead de activaciones y cache KV, por lo que se recomienda un minimo de 24-28 GB de VRAM.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 11-12 GB, lo que permite su ejecucion en GPUs de gama alta de consumo.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 6-7 GB, aunque esta cuantizacion no esta confirmada como disponible oficialmente.
- GPUs recomendadas: A100 (40/80 GB), H100, L40S, RTX 6000 Ada para precision completa; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090 (24 GB) para 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 con cuantizacion de 8 bits o inferior; en RTX 4080/4070 Ti Super (16 GB) solo con cuantizacion de 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (si se generan cuantizaciones GGUF), Ollama (previa conversion), endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-11B-v3.1-Instruct | 11,17B | No disponible | Apache 2.0 | 53 | Hugging Face (gated) |
| Llama 3.1 8B Instruct | 8,03B | 128K | Llama 3.1 Community | ~8 principales | Hugging Face (gated) |
| Mistral 7B Instruct | 7,24B | 32K | Apache 2.0 | Principalmente en, fr | Hugging Face |
| Qwen2.5 14B Instruct | 14,7B | 128K | Apache 2.0 | ~29 | Hugging Face |

Bielik-11B-v3.1-Instruct se diferencia de estas alternativas por su cobertura de 53 idiomas, muy superior a la de Llama 3.1 8B o Mistral 7B, y por su enfasis explicito en lenguas eslavas y de Europa central y del este. Frente a Qwen2.5 14B, ofrece menos parametros pero una cobertura linguistica mas amplia en lenguas europeas minoritarias. La licencia Apache 2.0 es mas permisiva que la de Llama 3.1, lo que facilita su adopcion comercial.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; como todo modelo entrenado con datos web, puede reproducir sesgos de genero, etnicos o culturales.
- Riesgo de alucinacion: presente en modelos de esta escala; no se han publicado evaluaciones especificas de fidelidad factual.
- Limitaciones de contexto: la longitud de contexto no esta confirmada en la informacion disponible, lo que impide garantizar ventanas largas para documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero el acceso esta restringido (gated) en Hugging Face, por lo que es necesario aceptar las condiciones de la plataforma.
- Caveat de produccion: al ser un modelo de 11B, requiere hardware con al menos 24 GB de VRAM para inferencia en precision completa; en entornos con recursos limitados sera necesario cuantizar, lo que puede degradar la calidad.
- Idiomas: aunque se declaran 53 idiomas, el rendimiento puede variar significativamente entre ellos; el polaco y el ingles son los mejor representados.
- No se confirma soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/speakleash/Bielik-11B-v3.1-Instruct
- Modelo base: https://huggingface.co/speakleash/Bielik-11B-v3-Base-20250730
- Paper referenciado (arxiv:2612.10041): https://arxiv.org/abs/2612.10041
- Organizacion SpeakLeash en Hugging Face: https://huggingface.co/speakleash
- Repositorio de la familia Bielik: https://huggingface.co/speakleash/Bielik-11B-v3.1-Instruct
