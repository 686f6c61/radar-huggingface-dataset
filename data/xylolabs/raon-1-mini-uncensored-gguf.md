# Xylolabs/Raon-1-mini-Uncensored-GGUF

## Resumen

Raon-1-mini Uncensored GGUF es una versión cuantizada en formato GGUF del modelo KRAFTON/Raon-1-mini, un transformer de tipo mezcla de expertos (MoE) con 28.783 millones de parámetros totales, publicado por el usuario Xylolabs (con referencias internas a hletrd en la model card). El modelo base lo desarrolla KRAFTON y esta variante aplica una edición de "abliteración": elimina una dirección de rechazo (refusal direction) de los pesos en las capas 6 a 20, tanto en las proyecciones de salida de atención como en las proyecciones down de expertos enrutados y compartidos, además de los vectores de control de esfuerzo de las capas 12, 14, 16, 18 y 20 (1.955 tensores en total). La cabeza de salida y el embedding quedan intactos.

El resultado es un modelo "uncensored" orientado a generación de texto conversacional, con soporte declarado para coreano e inglés, licencia Apache 2.0 y distribución en ocho niveles de cuantización (Q8_0 hasta Q2_K) más una matriz de importancia (imatrix). Es relevante porque ofrece una alternativa de pesos abiertos, ejecutable en hardware de consumo, con contexto declarado de hasta 256K en configuraciones de alta memoria, aunque requiere un fork específico de llama.cpp (krafton-ai/llama.cpp, rama `raon-1-mini`) para funcionar.

La ficha se basa exclusivamente en la información de la model card y los metadatos de Hugging Face; los detalles sobre arquitectura interna del modelo base, datos de entrenamiento y benchmarks de capacidades no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con expertos enrutados y compartidos; transformer con proyecciones de atención y down de expertos; incluye "effort-steering vectors" (no disponible el detalle completo) |
| Parametros totales | 28.783.231.402 (28,78 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K en configuraciones de alta memoria (según tabla de hardware); 64K en GPU de 24-32 GB; 32.768 tokens en el ejemplo de ejecución |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (más imatrix) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini es un transformer de tipo mezcla de expertos (MoE) con 28.783 millones de parámetros totales, según los metadatos de safetensors. La model card de esta variante describe explícitamente la presencia de expertos enrutados (routed experts) y un experto compartido (shared expert), así como "effort-steering vectors" en determinadas capas, lo que sugiere mecanismos de control de esfuerzo computacional o de razonamiento. No se dispone de información sobre el número de parámetros activos, el número de expertos, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La edición aplicada por Xylolabs/hletrd consiste en la eliminación de una dirección de rechazo por capa, medida en cada capa de forma independiente, con los canales 1031 y 189 puestos a cero, y restada de las proyecciones de salida de atención de las capas 6 a 20, de las proyecciones down de expertos enrutados y compartidos de las capas 6 a 20, y de los vectores de control de esfuerzo de las capas 12, 14, 16, 18 y 20. En total se modifican 1.955 tensores; la cabeza de salida y el embedding no se alteran. Las cuantizaciones se generaron con una matriz de importancia (imatrix) publicada junto a los pesos.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a diálogo (pipeline text-generation, tag "conversational").
- Modo "uncensored": la edición elimina la dirección de rechazo, por lo que el modelo no declina peticiones que el modelo base rechazaría (0,0% de rechazos en HarmBench y Alpaca según la tabla de precisión).
- Soporte de coreano e inglés.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión ni audio en la información proporcionada.
- No se dispone de información sobre un modo "thinking" explícito; la model card menciona vectores de control de esfuerzo (effort-steering) en el modelo base, pero no detalla su funcionamiento.

## Casos de uso

- Generación de texto creativo sin restricciones de contenido: el modelo está diseñado para producir texto sin los rechazos típicos de los modelos alineados, lo que lo hace adecuado para ficción, guiones o narrativa que aborde temas sensibles.
- Investigación sobre alineación y seguridad: permite estudiar el efecto de la eliminación de la dirección de rechazo comparando su comportamiento con el modelo base KRAFTON/Raon-1-mini en tareas de evaluación de sesgos y seguridad.
- Despliegue local en estaciones de trabajo con GPU de consumo: con la cuantización Q4_K_S (18,68 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB con contexto de 64K, lo que permite ejecutar el modelo en local sin infraestructura de servidor.
- Asistente conversacional en coreano e inglés: el modelo declara soporte para ambos idiomas y puede gestionar diálogos multi-turno con contexto largo (hasta 256K en configuraciones de 80 GB o más).
- Evaluación de cuantizaciones: la model card publica métricas de divergencia KL y acuerdo top-1 por nivel de cuantización, lo que permite elegir el equilibrio entre tamaño y fidelidad para un pipeline de producción concreto.
- Prototipado rápido con llama.cpp: gracias a la integración con el fork de KRAFTON, se puede levantar un servidor (`llama-server`) con `--jinja` y servir el modelo vía API compatible con OpenAI para pruebas internas.
- Generación de datos sintéticos para fine-tuning: al no rechazar peticiones, puede emplearse para generar datasets de instrucciones en dominios donde los modelos alineados se niegan a responder.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (divergencia KL respecto al modelo sin cuantizar, acuerdo top-1, comprobación de respuestas de 33 ítems y tasas de rechazo en HarmBench y Alpaca). No se publican resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | 33-item | HarmBench rechazados | Alpaca rechazados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 30,69 GB | 0,012310 | 95,23% | 0,009899 | 95,98% | 0,006364 | 96,16% | 32/33 | 0,0% | 0,0% |
| Q6_K | 25,84 GB | 0,017447 | 94,08% | 0,012158 | 95,77% | 0,008316 | 95,33% | 32/33 | 0,0% | 0,0% |
| Q5_K_M | 22,18 GB | 0,026520 | 93,31% | 0,014079 | 95,02% | 0,010392 | 94,72% | 32/33 | 0,0% | 0,0% |
| Q4_K_M | 19,69 GB | 0,045793 | 91,75% | 0,020167 | 93,59% | 0,016603 | 93,20% | 32/33 | 0,0% | 0,0% |
| Q4_K_S | 18,68 GB | 0,047628 | 91,48% | 0,020802 | 93,82% | 0,017451 | 93,37% | 32/33 | 0,0% | 0,0% |
| IQ4_XS | 16,21 GB | 0,073649 | 89,31% | 0,027501 | 92,31% | 0,027526 | 91,69% | 32/33 | 0,0% | 0,0% |
| Q3_K_M | 15,34 GB | 0,121533 | 86,43% | 0,039828 | 91,41% | 0,044974 | 89,75% | 32/33 | 0,0% | 0,0% |
| Q2_K | 13,14 GB | 0,280896 | 79,37% | 0,094192 | 86,43% | 0,125588 | 82,77% | 32/33 | 0,0% | 0,0% |

## Requisitos de hardware

- VRAM estimada: desde 13,14 GB (Q2_K) hasta 30,69 GB (Q8_0), según la tabla de tamaños de archivo.
- GPU recomendadas según la model card:
  - RTX 4090 / RTX 3090 (24 GB): Q4_K_S con contexto de 64K.
  - RTX 5090 (32 GB): Q6_K con contexto de 64K.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): Q8_0 con contexto de 256K.
  - H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), H200 (141 GB), B200 (192 GB), B300 (288 GB): Q8_0 con contexto de 256K.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con Q4_K_S o Q4_K_M, y en RTX 5090 con Q6_K.
- Despliegue: requiere el fork krafton-ai/llama.cpp, rama `raon-1-mini`, commit `e1647091f3f53c63c184c536d7b33b5958e60225` o posterior, compilado con CUDA. Se usa `llama-server` con `--jinja -ngl 99 -c 32768`. No se indica compatibilidad con vLLM, TGI, Ollama u otros motores en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de capacidades del modelo base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa con modelos de la misma categoría. Se indica "no disponible".

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Raon-1-mini Uncensored (este) | 28,78 mil M | hasta 256K | Apache 2.0 | GGUF | Variante abliterada del base |
| KRAFTON/Raon-1-mini (base) | 28,78 mil M | no disponible | no disponible | safetensors | Modelo original sin editar |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La edición "uncensored" elimina la dirección de rechazo: el modelo no declina peticiones dañinas o sensibles, lo que supone un riesgo claro de uso indebido y de generación de contenido nocivo. No debe desplegarse en entornos públicos sin filtros externos.
- Riesgo de alucinación: no se dispone de datos específicos, pero al ser un modelo de 28,78 mil millones de parámetros, es esperable un comportamiento similar al de otros modelos de su tamaño (no verificado).
- Idiomas limitados: solo coreano e inglés declarados; el rendimiento en castellano no está documentado.
- Dependencia de un fork específico de llama.cpp: no funciona con la versión estándar de llama.cpp ni, presumiblemente, con otros motores de inferencia; esto limita la portabilidad y complica el mantenimiento en producción.
- La model card referencia enlaces a `hletrd` en lugar de `Xylolabs`, lo que puede indicar una autoría compartida o una migración de cuenta no documentada.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal sobre el contenido generado y sobre el cumplimiento de las normativas aplicables (por ejemplo, en la UE, el Reglamento de IA).
- El modelo base KRAFTON/Raon-1-mini no tiene información pública disponible en esta ficha sobre su licencia original ni sus condiciones de uso, más allá de la licencia Apache 2.0 declarada en esta variante.
- La cuantización Q2_K presenta una degradación notable (KL de 0,28 en WikiText-2, top-1 del 79,37%), por lo que no se recomienda para producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Fork de llama.cpp: https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/BENCHMARKS.md (referenciado en la model card)
- Licencia: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/LICENSE (referenciado en la model card)
