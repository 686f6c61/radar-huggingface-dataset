# strangelab/pplx-decider-flash-v1.3-IQ4_XS-GGUF

## Resumen

`strangelab/pplx-decider-flash-v1.3-IQ4_XS-GGUF` es una cuantización en formato GGUF (IQ4_XS) del modelo base `perplexity-ai/pplx-decider-flash-v1.3`, publicada por el usuario strangelab. Se trata de un modelo orientado a la toma de decisiones y clasificación de intención ("decider"), pensado para tareas de enrutamiento y clasificación de texto y capturas de pantalla, no para generación abierta. El pipeline declarado en el Hub es `text-classification`.

El modelo cuenta con 4.841.450.496 parámetros según los metadatos del Hub y un repositorio de 2,9 GB. La cuantización IQ4_XS reduce el peso a aproximadamente 2,9 GB, lo que permite ejecutarlo en hardware de consumo con llama.cpp. Está etiquetado como multimodal, con soporte declarado para clasificación de capturas de pantalla además de texto.

Su relevancia práctica radica en el papel de "decider" dentro de arquitecturas de enrutamiento: el autor reporta evaluaciones sobre Banking77, SST5 y CLINC150 comparando distintas cuantizaciones (IQ4_XS, Q4_K_M, Q8_0) y un modelo auxiliar más pequeño ("Kev"), con tiempos de latencia medidos en hardware M4. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Perplexity AI; detalles de arquitectura no publicados en la información disponible) |
| Parametros totales | 4.841.450.496 (según metadatos del Hub) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (esta publicación); el autor reporta también Q4_K_M y Q8_0 en sus evaluaciones |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base `perplexity-ai/pplx-decider-flash-v1.3` en la documentación proporcionada. Se conoce únicamente que el pipeline declarado es `text-classification` y que el modelo se describe como "decider" o "decision-model", con etiquetas que mencionan clasificación de intención, enrutamiento, clasificación multimodal y clasificación de capturas de pantalla.

Esta publicación es una cuantización del modelo base, no un entrenamiento nuevo: el repositorio contiene pesos GGUF derivados del modelo original de Perplexity AI. No se han publicado datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación de texto en inglés, orientada a intención y toma de decisiones ("decider").
- Enrutamiento de peticiones entre categorías o modelos (routing), según las etiquetas del repositorio.
- Clasificación multimodal declarada, con mención explícita a capturas de pantalla (screenshot-classification).
- Soporte para function calling / tool calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo de razonamiento, visión, audio): visión/capturas de pantalla mencionada en etiquetas; no se detalla el mecanismo.

## Casos de uso

- Enrutamiento de consultas en sistemas de atención al cliente: el modelo puede clasificar la intención de una petición entrante y dirigirla al flujo o agente adecuado, aprovechando su especialización como "decider" y su rendimiento evaluado sobre Banking77 y CLINC150.
- Clasificación de tickets de soporte: según los datos del autor sobre "transfer tickets" de Banking77, el modelo obtiene 271 aciertos de 320 en clasificación directa, lo que lo hace adecuado para triaje automático de tickets.
- Análisis de sentimiento y puntuación de reseñas: en SST5, el autor reporta un error absoluto medio de 0,568 en IQ4_XS sobre 100 reseñas, útil para sistemas de moderación o priorización de opiniones.
- Enrutamiento en cascada con modelo auxiliar: el autor demuestra un esquema donde "Kev" (modelo pequeño) atiende primero y el Decider solo procesa los casos con confianza inferior a 0,80, reduciendo el tiempo total de 164,3 s a 121,32 s en 320 peticiones. Este patrón es directamente aplicable en producción para optimizar coste y latencia.
- Clasificación de capturas de pantalla en flujos de automatización: la etiqueta `screenshot-classification` sugiere su uso para categorizar imágenes de interfaz en pipelines de automatización o soporte visual, aunque no se detallan métricas específicas.
- Clasificación de intención en asistentes de voz o chat: sobre CLINC150, el modelo acierta 237 de 240 peticiones de tarea y calendario, adecuado para sistemas de intención en dominio cerrado.
- Ejecución local en portátiles o equipos de consumo: al ser GGUF IQ4_XS de 2,9 GB, puede desplegarse con llama.cpp en hardware modesto (el autor mide en Apple M4) para tareas de clasificación donde no se requiera un LLM generativo completo.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por el Hub). Hardware de referencia: M4; llama.cpp b13171 o Verdict 0.17.0 para Q8.

Banking77 (8 intenciones de tarjeta, 320 peticiones):

| Modelo / cuantización | Aciertos / 320 | Brier multiclase | Mediana (ms) | Tamaño (bytes) |
|---|---|---|---|---|
| Decider IQ4_XS | 298 | 0,11922 | 522,16 | 2.906.068.096 |
| Decider Q4_K_M | 298 | 0,11876 | 547,09 | 3.816.314.208 |
| Verdict Decider Q8_0 | 298 | 0,11914 | 504,33 | 5.157.833.856 |
| Kev Q4_K_M | 284 | 0,18138 | 93,08 | 529.597.984 |

Acuerdo entre cuantizaciones: IQ4_XS y Q4_K_M coinciden en 320/320 casos; IQ4_XS y Verdict Q8_0 coinciden en 320/320.

SST5 (filas 41-60 por etiqueta, 100 reseñas):

| Modelo / cuantización | Error absoluto medio | Aciertos binarios / 80 no neutrales |
|---|---|---|
| Decider IQ4_XS | 0,56835 | 77 |
| Decider Q4_K_M | 0,568 | 77 |
| Verdict Decider Q8_0 | 0,56897 | 77 |
| Kev Q4_K_M | 0,68691 | 71 |

Banking77 (transfer tickets, 8 categorías, M4, llama.cpp b13171):

| Esquema | Aciertos / 320 | Tiempo total (s) | P95 (ms) |
|---|---|---|---|
| IQ4_XS directo | 271 | 164,3 | 585,77 |
| Kev y luego IQ4_XS < 0,80 | 271 | 121,32 | 669,24 |
| Kev solo | 256 | 31,46 | 121,63 |
| fxoz Q4_K_M | 272 | no disponible | no disponible |

CLINC150 (tarea y calendario, 8 categorías, 240 peticiones):

| Esquema | Aciertos / 240 | Tiempo total (s) | P95 (ms) |
|---|---|---|---|
| IQ4_XS directo | 237 | 110,32 | 491,33 |
| Kev y luego IQ4_XS < 0,80 | 237 | 118,65 | 576,4 |
| Kev solo | 181 | 19,94 | no disponible |

En el caso de CLINC150 se reportan 24 peticiones saltadas de 240 por IQ4_XS, y en el de transfer tickets de Banking77, 147 saltadas de 320; el acuerdo entre decisión escalonada y directa es de 240/240 y 320/320 respectivamente.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2,9 GB para el archivo IQ4_XS (2.906.068.096 bytes); hay que añadir el espacio de contexto y los buffers de ejecución de llama.cpp.
- Caben en GPU de consumo: el autor ha medido la inferencia en Apple M4, lo que indica que el modelo es ejecutable en hardware de gama media; en GPUs NVIDIA, cualquier tarjeta con 4-6 GB o más de VRAM debería poder cargarlo con contexto moderado, aunque no se dispone de mediciones específicas.
- GPUs recomendadas: no se especifican en la información disponible; el tamaño reducido permite GPUs de gama media (por ejemplo, RTX 3060 o superior), pero son estimaciones no verificadas.
- Opciones de despliegue: llama.cpp (medido en b13171); Verdict 0.17.0 se menciona para Q8_0. Otros frameworks (vLLM, Ollama, TGI) no se han documentado en la información proporcionada.
- Latencia y throughput: mediana de 522,16 ms por petición en IQ4_XS sobre Banking77 en M4; P95 de 585,77 ms en clasificación directa. No se reportan tokens por segundo.

## Comparativa con modelos similares

Comparativa con las otras cuantizaciones del mismo modelo y el modelo auxiliar reportadas por el autor:

| Modelo | Cuantización | Tamaño | Aciertos Banking77 / 320 | Aciertos CLINC150 / 240 | Latencia mediana / P95 |
|---|---|---|---|---|---|
| Decider IQ4_XS (este) | IQ4_XS | 2,9 GB | 298 | 237 | 522,16 ms / 585,77 ms |
| Decider Q4_K_M | Q4_K_M | 3,8 GB | 298 | no disponible | 547,09 ms |
| Decider Verdict Q8_0 | Q8_0 | 5,2 GB | 298 | no disponible | 504,33 ms |
| Kev Q4_K_M | Q4_K_M | 0,53 GB | 284 | 181 | 93,08 ms |
| fxoz Q4_K_M | Q4_K_M | no disponible | 272 (transfer) | no disponible | no disponible |

No se dispone de comparativa con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Alucinación: al ser un modelo de clasificación/decisión, el riesgo se traduce en etiquetas erróneas; el autor reporta errores (por ejemplo, 298/320 en Banking77, 237/240 en CLINC150), por lo que no es 100 % fiable.
- Idioma: solo inglés declarado; el rendimiento en castellano no está evaluado ni documentado.
- Contexto: no se especifica la longitud máxima de contexto, lo que limita el diseño de pipelines que dependan de entradas largas.
- Licencia: Apache 2.0 permite uso comercial, pero es responsabilidad del integrador verificar la licencia del modelo base (`perplexity-ai/pplx-decider-flash-v1.3`) por si hubiera términos adicionales.
- Benchmarks no verificados: las métricas del model-index tienen el campo `verified: false`; provienen del autor y no han sido auditadas por la plataforma.
- Hardware de referencia: las latencias están medidas en Apple M4; en otras plataformas pueden variar significativamente.
- Multimodalidad: las etiquetas mencionan `screenshot-classification` y `multimodal`, pero no hay métricas ni documentación sobre cómo se procesan imágenes en la versión GGUF IQ4_XS.
- Uso en producción: al tratarse de una cuantización de 4 bits, el modelo no está pensado para generación de texto libre sino para clasificación; usarlo fuera de ese ámbito no está recomendado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/pplx-decider-flash-v1.3-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- llama.cpp: no se proporciona enlace específico en la información disponible (se menciona la build b13171).
- Verdict 0.17.0: no se proporciona enlace en la información disponible.
- Otros enlaces (papers, blogs, repos, demos): no disponible.
