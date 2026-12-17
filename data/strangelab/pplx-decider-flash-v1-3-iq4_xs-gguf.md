# strangelab/pplx-decider-flash-v1.3-IQ4_XS-GGUF

## Resumen

pplx-decider-flash-v1.3-IQ4_XS-GGUF es una cuantizacion en formato GGUF (IQ4_XS) del modelo base `perplexity-ai/pplx-decider-flash-v1.3`, publicada por el usuario strangelab. No es un modelo generativo al uso, sino un modelo de decision orientado a clasificacion de intenciones y enrutamiento (routing), disenado para elegir entre opciones predefinidas en lugar de producir texto libre. Su proposito es actuar como capa de decision rapida dentro de pipelines de agentes, sistemas de atencion al cliente o clasificadores de capturas de pantalla.

Con 4.841.450.496 parametros en los pesos completos y un repositorio de 2,9 GB, la cuantizacion IQ4_XS reduce el fichero a 2.906.068.096 bytes (aproximadamente 2,9 GB), lo que permite ejecutarlo en equipos de consumo con llama.cpp. La model card documenta evaluaciones sobre Banking77, SST5 y CLINC150, comparando variantes IQ4_XS, Q4_K_M, Q8_0 y un modelo auxiliar mas pequeno llamado Kev.

Su relevancia actual radica en la combinacion de licencia Apache 2.0, soporte en llama.cpp y un enfoque de "decider" que devuelve una eleccion entre categorias con una puntuacion de confianza, lo que facilita el enrutamiento en cascada (por ejemplo, usar un modelo pequeno primero y escalar al grande solo cuando la confianza es baja).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de Perplexity AI; la model card no detalla la arquitectura interna) |
| Parametros totales | 4.841.450.496 (pesos completos del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (este repositorio); el autor evalua tambien Q4_K_M y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Verdict 0.17.0 para Q8) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `perplexity-ai/pplx-decider-flash-v1.3`. Los metadatos del Hub indican que se trata de un modelo de 4.841.450.496 parametros y que la tarea declarada es `text-classification`, con etiquetas que mencionan `decision-model`, `intent-classification`, `routing`, `multimodal` y `screenshot-classification`. Esto sugiere un modelo disenado para emitir decisiones o etiquetas sobre entradas (texto o capturas), no para generar respuestas abiertas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La cuantizacion IQ4_XS se ha generado con llama.cpp y el autor reporta que las decisiones de IQ4_XS coinciden en 320 de 320 casos con las de Q4_K_M y con las de Verdict Decider Q8_0 sobre Banking77, lo que indica que la cuantizacion agresiva no altera las elecciones en ese conjunto.

## Capacidades

- Clasificacion de intenciones y enrutamiento: el modelo elige entre un conjunto de opciones o categorias predefinidas, devolviendo una decision con puntuacion de confianza (Brier loss reportada).
- Clasificacion de texto: evaluado en tareas de sentimiento (SST5) y de intenciones bancarias (Banking77) y de dominio general (CLINC150).
- Clasificacion de capturas de pantalla: las etiquetas del repositorio incluyen `screenshot-classification` y `multimodal`, aunque la model card no detalla el formato de entrada multimodal.
- Modo conversacional: la etiqueta `conversational` y `endpoints_compatible` aparecen en los metadatos del Hub.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el modelo esta orientado a decisiones puntuales, no a cadenas de razonamiento.
- Capacidades multilingues: solo ingles declarado.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Enrutamiento de consultas en atencion al cliente: el modelo puede clasificar una consulta entrante en una de ocho categorias (como en la evaluacion sobre Banking77) para dirigirla al flujo o agente adecuado. Su Brier loss de 0,119 y su acierto de 298/320 en esa tarea lo hacen adecuado como primera capa de un sistema de triaje.
- Cascada de modelos con modelo pequeno: el autor evalua un esquema en el que un modelo auxiliar (Kev) responde primero y, si la confianza es inferior a 0,80, se escala a IQ4_XS. En Banking77 el resultado combinado mantiene 271/320 aciertos reduciendo el tiempo total de 164,3 s a 121,32 s, lo que lo hace util para optimizar coste y latencia.
- Clasificacion de sentimiento en resenas: sobre SST5 obtiene un error absoluto medio de 0,568 en 100 resenas y 77/80 aciertos en resenas no neutras, por lo que puede usarse para moderacion o analisis de opiniones.
- Clasificacion de intenciones en asistentes de voz o chatbots: sobre CLINC150 obtiene 237/240 aciertos directos con IQ4_XS, con un 95 percentil de 491,33 ms, adecuado para respuestas en tiempo casi real en local.
- Analisis de capturas de pantalla para automatizacion de UI: la etiqueta `screenshot-classification` sugiere su uso para decidir que accion o categoria corresponde a una captura, por ejemplo en pruebas automatizadas o agentes de escritorio.
- Filtrado previo en pipelines de datos: al ser un clasificador de bajo coste (2,9 GB en IQ4_XS) puede ejecutarse en local para etiquetar grandes volumenes de texto antes de pasar a modelos generativos mas caros.
- Despliegue en entornos sin GPU: al ser GGUF y ejecutable con llama.cpp, puede correr en CPU en portatiles o servidores modestos, util para prototipos o entornos de desarrollo.

## Benchmarks y rendimiento

Los datos siguientes proceden del `model-index` de la model card y estan declarados por el autor (no verificados).

### Banking77 (ocho intenciones de tarjeta, 320 peticiones, M4, llama.cpp b13171 o Verdict 0.17.0 para Q8)

| Variante | Tamano (bytes) | Aciertos / 320 | Brier loss | Mediana (ms) |
|---|---|---|---|---|
| Decider IQ4_XS | 2.906.068.096 | 298 | 0,11922 | 522,16 |
| Decider Q4_K_M | 3.816.314.208 | 298 | 0,11876 | 547,09 |
| Verdict Decider Q8_0 | 5.157.833.856 | 298 | 0,11914 | 504,33 |
| Kev Q4_K_M | 529.597.984 | 284 | 0,18138 | 93,08 |

Acuerdo de IQ4_XS con Decider Q4_K_M: 320/320. Acuerdo de IQ4_XS con Verdict Decider Q8_0: 320/320.

### SST5 (filas 41 a 60 por etiqueta, M4)

| Variante | Error absoluto medio (100 resenas) | Aciertos / 80 no neutras |
|---|---|---|
| Decider IQ4_XS | 0,56835 | 77 |
| Decider Q4_K_M | 0,568 | 77 |
| Verdict Decider Q8_0 | 0,56897 | 77 |
| Kev Q4_K_M | 0,68691 | 71 |

### Banking77, tickets de transferencia (ocho categorias de test, llama.cpp b13171 en M4)

| Metrica | Valor |
|---|---|
| Acuerdo entre IQ4_XS escalonado y directo | 320/320 |
| Peticiones omitidas por IQ4_XS | 147/320 |
| Aciertos directos IQ4_XS | 271/320 |
| Tiempo total IQ4_XS (320 peticiones) | 164,3 s |
| Percentil 95 IQ4_XS | 585,77 ms |
| Aciertos Kev y luego IQ4_XS con umbral 0,80 | 271/320 |
| Tiempo total del esquema enrutado | 121,32 s |
| Percentil 95 del esquema enrutado | 669,24 ms |
| Aciertos solo Kev | 256/320 |
| Tiempo total solo Kev | 31,46 s |
| Percentil 95 solo Kev | 121,63 ms |
| Aciertos fxoz Q4_K_M | 272/320 |

### CLINC150, peticiones de tarea y calendario (ocho categorias de test, llama.cpp b13171 en M4)

| Metrica | Valor |
|---|---|
| Acuerdo entre IQ4_XS escalonado y directo | 240/240 |
| Peticiones omitidas por IQ4_XS | 24/240 |
| Aciertos directos IQ4_XS | 237/240 |
| Tiempo total IQ4_XS (240 peticiones) | 110,32 s |
| Percentil 95 IQ4_XS | 491,33 ms |
| Aciertos Kev y luego IQ4_XS con umbral 0,80 | 237/240 |
| Tiempo total del esquema enrutado | 118,65 s |
| Percentil 95 del esquema enrutado | 576,4 ms |
| Aciertos solo Kev | 181/240 |
| Tiempo total solo Kev | 19,94 s |

El percentil 95 de Kev solo en CLINC150 no aparece completo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,9 GB para el fichero IQ4_XS, mas el overhead de llama.cpp (contexto y buffers), por lo que cabe en GPUs con 4 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090) puede ejecutarlo; en entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en consumer GPU: si, en tarjetas con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (referencia del autor, build b13171), Verdict 0.17.0 para la variante Q8_0, y cualquier runtime compatible con GGUF (Ollama, LM Studio, etc., aunque no se citan explicitamente en la model card).
- Latencia y throughput estimados: en un Apple M4, la mediana por peticion es de 522,16 ms en IQ4_XS y 547,09 ms en Q4_K_M; el percentil 95 en IQ4_XS es de 585,77 ms en Banking77 y 491,33 ms en CLINC150. No se reportan cifras de throughput (tokens/s) porque el modelo no es generativo.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada. La model card incluye comparaciones internas entre cuantizaciones del mismo modelo (IQ4_XS, Q4_K_M, Q8_0) y con un modelo auxiliar llamado Kev, pero no con modelos de terceros.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pplx-decider-flash-v1.3-IQ4_XS-GGUF | 4.841.450.496 (base) | No disponible | Apache 2.0 | Hugging Face (GGUF) |
| Decider Q4_K_M (misma familia) | 4.841.450.496 (base) | No disponible | Apache 2.0 | Referenciado en la model card |
| Verdict Decider Q8_0 (misma familia) | 4.841.450.496 (base) | No disponible | Apache 2.0 | Referenciado en la model card |
| Kev Q4_K_M (modelo auxiliar) | No disponible | No disponible | No disponible | Referenciado en la model card |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado solo en ingles, su comportamiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: al ser un modelo de decision y no generativo, el riesgo se traslada a elecciones erroneas o a puntuaciones de confianza mal calibradas; la Brier loss reportada (0,119 en Banking77) indica una calibracion razonable en ese conjunto, pero no hay datos en otros dominios.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no esta disponible, lo que impide saber si admite entradas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base `perplexity-ai/pplx-decider-flash-v1.3` por si impone condiciones adicionales.
- Caveats para produccion: los benchmarks estan declarados por el autor y marcados como no verificados; las evaluaciones se hicieron en un Apple M4 con llama.cpp b13171, por lo que la latencia en otras plataformas puede variar. El modelo no es generativo, por lo que no debe usarse para tareas de redaccion o dialogo abierto. La cuantizacion IQ4_XS es agresiva; aunque el autor reporta acuerdo total con Q4_K_M y Q8_0 en Banking77, no hay garantia de que se mantenga en otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/pplx-decider-flash-v1.3-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Dataset SST5: https://huggingface.co/datasets/SetFit/sst5
- Dataset CLINC150: https://huggingface.co/datasets/clinc/clinc_oos
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Verdict (runtime citado para Q8_0): no disponible
- Paper, blog o demo adicionales: no disponible
