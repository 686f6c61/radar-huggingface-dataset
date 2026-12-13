# Xylolabs/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la versión cuantizada en formato GGUF del modelo Nanbeige4.3-3B, desarrollado originalmente por Nanbeige y convertido por Xylolabs para su uso con llama.cpp. Se trata de un modelo de lenguaje de tipo transformer con 4.169.800.704 parámetros totales (etiquetado comercialmente como 3B), pensado para generación de texto conversacional y despliegue en entornos con recursos limitados.

La relevancia de esta ficha radica en que Xylolabs no se limita a una conversión estándar: aplica cuantización con OBS/GPTQ e imatrix, y publica métricas de divergencia KL frente a BF16 en WikiText-2, chat y texto reservado, además de un conjunto de comprobaciones de coherencia (loop checks). Esto permite elegir el nivel de cuantización con datos objetivos de degradación en lugar de estimaciones.

El modelo base emplea una arquitectura con 22 capas transformer que procesan cada token dos veces (dos rondas de cómputo por token), un detalle poco habitual que llama.cpp replica en la inferencia. La licencia Apache 2.0 facilita su uso comercial, y el rango de cuantizaciones disponibles (de Q8_0 a IQ3_M) cubre desde escenarios de máxima fidelidad hasta entornos con menos de 2,1 GB de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 22 capas; cada token atraviesa las 22 capas dos veces (dos rondas de computo por token) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de 22 capas con un diseño singular: cada token pasa por las 22 capas dos veces, de modo que el coste computacional por token es aproximadamente el doble del de un transformer convencional de 22 capas. Los pesos, tokenizer y ficheros de configuración del repositorio base son idénticos byte a byte entre la revisión usada para calibración (e46ac262) y la revisión indicada como fuente (3c941ac5). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La contribución de Xylolabs se centra en la cuantización: conversión a GGUF y cuantización con llama.cpp combinando OBS, GPTQ, escalado de equivalencia de canales e imatrix. Los tensores de normalización se mantienen en F32 en todas las variantes, el LM head en Q6_K en las cuantizaciones de 6 bits o menos, y las capas de atención y MLP usan tipos mixtos según el nivel (por ejemplo, Q4_K/Q5_K/Q6_K en Q4_K_M). La build de llama.cpp empleada como referencia es `1579b025`.

## Capacidades

- Generación de texto conversacional y continuaciones de texto libre.
- Razonamiento y respuesta a instrucciones en formato chat (el repositorio incluye una prueba de chat KL y un conjunto de 7 preguntas de chat).
- Capacidades multilingües: no documentadas en la información disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de visión o audio: no disponibles.
- Modo thinking: no documentado.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en una máquina de sobremesa usando la variante Q4_K_M (2,57 GB) con llama-server, sin depender de servicios en la nube.
- Prototipado rápido de aplicaciones de chat: la variante IQ3_M (2,08 GB) permite iterar en portátiles con poca memoria, aceptando una mayor divergencia (KL media de 0,272) a cambio de un footprint mínimo.
- Generación de texto en pipelines por lotes: con Q8_0 (4,43 GB) y una divergencia KL media de 0,0066 frente a BF16, es adecuado para tareas donde la fidelidad al modelo original importa más que el coste de memoria.
- Despliegue en dispositivos de borde o contenedores con límite estricto de RAM: las variantes por debajo de 4,5 bits por peso están marcadas explícitamente para uso con memoria limitada.
- Evaluación comparativa de cuantizaciones: el repositorio publica KL por dataset y tasa de acierto en preguntas, lo que permite usar el modelo como banco de pruebas para estudiar el impacto de la cuantización en un transformer de 22 capas con doble pasada.
- Integración en herramientas de escritorio compatibles con GGUF: al ser un fichero GGUF estándar ejecutable con llama.cpp, puede incorporarse en clientes de escritorio, plugins de editores o utilidades CLI que ya soporten el formato.

## Benchmarks y rendimiento

Datos de divergencia KL frente a BF16 medidos en NVIDIA H200 con llama.cpp (`-ngl 99`), según la model card del repositorio:

| Cuantizacion | Bytes | KL WikiText-2 | KL Chat | KL texto reservado | KL media | Aciertos |
|---|---:|---:|---:|---:|---:|---|
| Q8_0 | 4.434.786.880 | 0,008232 | 0,003208 | 0,008309 | 0,006583 | 26/33 + 6/7 |
| Q6_K | 3.424.529.600 | 0,022754 | 0,010169 | 0,029544 | 0,020822 | 23/33 + 6/7 |
| Q5_K_M | 2.986.579.136 | 0,043774 | 0,021923 | 0,051387 | 0,039028 | 27/33 + 5/7 |
| Q4_K_M | 2.574.390.464 | 0,086346 | 0,054876 | 0,126961 | 0,089394 | 25/33 + 6/7 |
| IQ4_NL | 2.490.193.088 | 0,095328 | 0,063469 | 0,126649 | 0,095149 | 26/33 + 5/7 |
| IQ4_XS | 2.378.003.648 | 0,099032 | 0,070198 | 0,161883 | 0,110371 | 27/33 + 5/7 |
| Q3_K_M | 2.165.046.464 | 0,192053 | 0,149633 | 0,276922 | 0,206203 | 22/33 + 5/7 |
| IQ3_M | 2.081.819.840 | 0,247320 | 0,185166 | 0,384907 | 0,272464 | 24/33 + 5/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para los pesos: de 2,08 GB (IQ3_M) a 4,43 GB (Q8_0); hay que sumar el espacio de la caché KV (la model card indica caché KV en Q8_0 para todas las variantes) y el overhead del runtime.
- GPU recomendadas: cualquier GPU con suficiente memoria para los pesos más la caché KV; la medición de referencia se hizo en NVIDIA H200, pero el tamaño permite GPUs mucho más modestas.
- Cabe en GPU de consumo: sí; Q4_K_M (2,57 GB) e IQ3_M (2,08 GB) dejan margen en tarjetas de 6-8 GB, y Q8_0 (4,43 GB) en tarjetas de 8 GB o más.
- Opciones de despliegue: llama.cpp (llama-server, build de referencia `1579b025`), y cualquier frontend compatible con GGUF que use llama.cpp por debajo.
- Latencia y throughput: no disponibles; el doble pase por las 22 capas duplica el coste de cómputo por token respecto a un transformer de 22 capas convencional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF (este) | 4.169.800.704 | no disponible | Apache 2.0 | GGUF | 8 niveles de cuantizacion con metricas KL publicadas; doble pase por capa |
| Nanbeige/Nanbeige4.3-3B (base) | 4.169.800.704 | no disponible | Apache 2.0 | safetensors | Modelo original en BF16; referencia de fidelidad |
| Alternativas de ~3-4B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de información suficiente para comparar rendimiento con modelos de la misma categoría.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_M e IQ3_M) están marcadas por el autor como aptas solo para entornos con memoria limitada; su divergencia KL media (0,206 y 0,272) es un orden de magnitud superior a la de Q8_0.
- La tasa de acierto en el conjunto de preguntas no es monótona con el tamaño: Q5_K_M obtiene 27/33 frente a 26/33 de Q8_0, lo que sugiere ruido de evaluación y desaconseja elegir cuantización solo por esa métrica.
- No hay información publicada sobre sesgos, idiomas soportados ni comportamiento en dominios especializados; el riesgo de alucinación no está caracterizado.
- La longitud de contexto no está documentada, lo que impide planificar cargas de contexto largo con garantías.
- El doble pase por las 22 capas duplica el coste de inferencia por token; conviene medir latencia real antes de comprometerse a un despliegue con requisitos de throughput.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse los ficheros LICENSE y NOTICE del repositorio por si añaden condiciones.
- Requiere una build de llama.cpp compatible (referencia `1579b025`); versiones más antiguas podrían no soportar correctamente la arquitectura de doble pase.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revisión fuente del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Organización Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark (referenciado en la model card): BENCHMARKS.md dentro del repositorio GGUF
