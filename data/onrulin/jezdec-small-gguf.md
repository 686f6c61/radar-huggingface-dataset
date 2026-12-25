# Onrulin/Jezdec-Small-GGUF

## Resumen

Jezdec Small GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Jezdec Small (90M parametros), desarrollado por Onrulin y publicado bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto conversacional orientado a checo (cs) e ingles (en), pensado para ejecutarse en hardware muy limitado gracias a su reducido tamano. El modelo base, Onrulin/Jezdec-small, se distribuye como safetensors en FP32 (359,6 MB); esta variante ofrece ficheros GGUF desde Q4_0 (61,6 MB) hasta Q8_0 (96,3 MB), compatibles con llama.cpp y el resto del ecosistema GGUF.

La relevancia de esta ficha radica en que aporta datos empiricos de compromiso calidad/tamano medidos en llama.cpp: perplexity sobre 34 kB de texto checo fuera de entrenamiento con contexto de 512 tokens, y evaluacion de comprension lectora sobre 300 preguntas de SQAD. El autor recomienda Q8_0 como cuantizacion por defecto y advierte de que Q5_0 y Q4_0 presentan ya un claro deterioro (perdida de 3,6 y 5 puntos porcentuales en SQAD respectivamente).

Al tratarse de un modelo de 90M parametros, su uso principal es la generacion de texto ligera, la experimentacion educativa y el despliegue en dispositivos con poca memoria, no tareas de razonamiento complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se especifica mas detalle) |
| Parametros totales | 89.884.800 (aprox. 90M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (contexto de evaluacion en la medicion de perplexity; no se documenta ventana maxima oficial) |
| Tipos de cuantizacion | F32 (GGUF), F16, Q8_0, Q5_0, Q4_0 (no hay Q4_K_M porque la anchura de capas no es divisible por 256) |
| Idiomas soportados | Checo (cs), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta repo); safetensors FP32 en el modelo base |
| Pipeline | text-generation |
| Tamanos de fichero | F16: 180,6 MB; Q8_0: 96,3 MB; Q5_0: 70,3 MB; Q4_0: 61,6 MB; FP32 original: 359,6 MB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismo de atencion). Solo se indica que se trata de un modelo transformer de generacion de texto de 90M parametros, con una peculiaridad estructural: la anchura de sus capas no es divisible por 256, lo que impide aplicar la cuantizacion K (por ejemplo, Q4_K_M) y obliga a usar esquemas de cuantizacion simples (Q8_0, Q5_0, Q4_0). El autor senala que el modelo "Medium" (no disponible en esta ficha) si tendra anchuras divisibles correctamente.

No se documentan en la informacion proporcionada datos de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa. La model card solo detalla la evaluacion de las cuantizaciones y recomienda parametros de generacion: temperatura 0.7, top-k 40, top-p 0.95 y repetition penalty 1.1.

## Capacidades

- Generacion de texto conversacional en checo e ingles.
- Respuesta a preguntas extractivas sobre texto (comprension lectora, evaluada con SQAD: 41,3 % en Q8_0).
- Generacion de texto ligera en entornos de bajos recursos (inferencia en CPU o GPU consumer).
- Soporte de endpoint compatible con el ecosistema de la HF Inference API (tag `endpoints_compatible`).
- No hay evidencia de soporte de tool calling, function calling, agentes, vision, audio ni modos de razonamiento avanzados.

## Casos de uso

- Generacion de texto en dispositivos embebidos: con 61,6 MB en Q4_0 o 96,3 MB en Q8_0, el modelo cabe en moviles, Raspberry Pi o microcontroladores con memoria limitada y puede servir para autocompletado, chat local o generacion de respuestas cortas sin conexion.
- Comprension lectora sencilla en checo: el modelo obtiene 41,3 % en el conjunto SQAD (300 preguntas sobre texto, greedy, max 32 tokens), por lo que puede usarse como extractor de respuestas sobre parrafos cortos en aplicaciones de Q&A de dominio acotado.
- Prototipado de chatbots conversacionales: su pipeline de text-generation y su licencia Apache 2.0 permiten integrarlo en pruebas internas de agentes conversacionales simples con ventanas de contexto cortas (512 tokens), antes de escalar a modelos mayores.
- Educacion e investigacion en cuantizacion: el documento del autor incluye una tabla comparativa de perplexity y SQAD por cuantizacion, lo que lo convierte en un caso practico para estudiar el compromiso calidad/tamano en modelos pequenos.
- Generacion de texto en pipelines de datos etiquetados: para tareas de aumentacion o generacion masiva de descripciones cortas en checo e ingles con bajo coste computacional.
- Como baseline para evaluar modelos de 90M-150M: dado que publica cifras de perplexity (34,77 en FP32) y SQAD, sirve como referencia reproducible en llama.cpp.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en llama.cpp):

| Cuantizacion | Tamano | Perplexity (menor mejor) | SQAD (comprension lectora) |
|---|---|---|---|
| FP32 original | 359,6 MB | 34,77 ± 1,86 | 41,0 % |
| F16 | 180,6 MB | 34,77 ± 1,86 | 40,7 % |
| Q8_0 (recomendada) | 96,3 MB | 34,73 ± 1,86 | 41,3 % |
| Q5_0 | 70,3 MB | 34,85 ± 1,86 | 37,7 % |
| Q4_0 | 61,6 MB | 36,45 ± 1,95 | 36,0 % |

Notas de la medicion: perplexity sobre 34 kB de texto checo fuera de entrenamiento con contexto de 512 tokens; SQAD con 300 preguntas, decodificacion greedy, maximo 32 tokens. La incertidumbre de la medida de SQAD es de aprox. ±5,6 puntos, por lo que el autor indica que Q8_0 no es significativamente mejor que el original; Q5_0 y Q4_0 muestran ya un deterioro apreciable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial, pero por el tamano de los ficheros (61,6 MB – 180,6 MB) cabe en cualquier GPU, iGPU o CPU con memoria principal de unos cientos de MB.
- GPU recomendadas: no disponible; con este tamano, cualquier GPU consumer (incluso GTX 1050 o superiores) funciona sin problemas.
- Cabe folgadamente en GPU consumer (RTX 3060, RTX 4090, iGPUs integradas) y en dispositivos tipo Raspberry Pi.
- Opciones de despliegue: llama.cpp (medido por el autor), y por extension formatos GGUF compatiibles con Ollama, llama-cpp-python y otros empaquetados del ecosistema.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Onrulin/Jezdec-Small-GGUF | 89.884.800 | 512 (evaluado) | cs, en | Apache 2.0 | Coleccion GGUF. Referencia SQAD 41,3 %. |
| Onrulin/Jezdec-small (base) | 89.884.800 | 512 (evaluado) | cs, en | Apache 2.0 | Safetensors FP32, 359,6 MB. Referencia SQAD 41,0 %. |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de una comparativa publicada con otros modelos del mismo tamano. |

No se dispone de comparaciones con terceros (por ejemplo, otros modelos checos de 90M-150M) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al ser un modelo de 90M, caben sesgos derivados del corpus de entrenamiento (no detallado).
- Riesgo de alucinacion: alto esperable por tamano; el propio autor advierte de que Jezdec "tiene tendencia a veces a quedar en bucle o responder mal aunque conozca la respuesta", y recomienda regenerar varias veces.
- Limitacion de contexto: la medicion de perplexity se hizo a 512 tokens; no se documenta la ventana maxima oficial, por lo que cualquier uso con contexto mas largo deberia validarse antes.
- Limitacion de idioma: solo checo e ingles; no hay evaluacion en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; sin embargo, el propio autor recomienda validar la cuantizacion (Q5_0 y Q4_0 pierden calidad).
- Caveat de cuantizacion: al no ser divisible la anchura de capas por 256, no existen variantes K (Q4_K_M, Q5_K_M); solo Q4_0/Q5_0/Q8_0/F16. El autor recomienda Q8_0 salvo hardware extremadamente limitado (en su idioma original, "brambor"= patata, coloquial para equipo lento).
- Nulo trafico y popularidad: 0 descargas y 0 likes en el momento de la ficha; sin comunidad ni mantenimiento observable.

## Enlaces

- Hugging Face (esta repo): https://huggingface.co/Onrulin/Jezdec-Small-GGUF
- Modelo base: https://huggingface.co/Onrulin/Jezdec-small
- Perfil del autor: https://huggingface.co/Onrulin
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
