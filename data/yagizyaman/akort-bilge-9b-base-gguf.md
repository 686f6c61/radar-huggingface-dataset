# yagizyaman/Akort-Bilge-9B-base-GGUF

## Resumen

Akort-Bilge-9B-base-GGUF es un repositorio de cuantizaciones GGUF del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM y cuantizado por el usuario yagizyaman mediante la herramienta Akort. Se trata de un modelo de generación de texto de 9.031.693.312 parámetros (aproximadamente 9B) orientado principalmente al idioma turco, con soporte secundario de inglés. El repositorio contiene 14 archivos GGUF con distintos niveles de cuantización, desde Q8_0 (9,60 GB) hasta IQ2_S (3,09 GB), todos ellos medidos frente al original en BF16 con métricas de divergencia KL y perplejidad.

La relevancia de este repositorio radica en que ofrece una alternativa lista para usar con llama.cpp y ecosistemas compatibles (Ollama, LM Studio, etc.) de un modelo base turco de tamaño medio, con datos objetivos de calidad por cuantización. Es importante señalar que se trata de un modelo base, no de un modelo de chat o instrucciones, por lo que requiere ajuste fino o prompting específico para tareas conversacionales. La licencia es la TÜBİTAK Bilge Community License Agreement (bilge-community-1.0), con restricciones de uso aceptable que deben revisarse antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalles no especificados en la información proporcionada) |
| Parametros totales | 9.031.693.312 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona un ejemplo de caché para 8.192 tokens, pero no confirma la longitud máxima oficial) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q4_0, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_XS, Q2_K, IQ2_M, IQ2_S (14 archivos) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License Agreement) |
| Formato de pesos | GGUF (convertido desde safetensors BF16) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo original BILGEM-AI/Bilge-9B-base en la documentación proporcionada. Los metadatos indican que es un modelo de generación de texto con 9.031.693.312 parámetros, lo que sugiere una arquitectura transformer densa de aproximadamente 9B parámetros, aunque no se confirma explícitamente el tipo de atención, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

El proceso de cuantización sí está documentado: los 14 archivos GGUF se generaron con la herramienta Akort, que convierte los pesos originales en safetensors BF16 a GGUF y aplica cuantización con matrices de importancia (imatrix) mediante llama.cpp. Cada archivo fue evaluado frente al modelo BF16 de referencia sobre el mismo texto turco reservado (held-out), midiendo divergencia KL media, porcentaje de coincidencia en el token top y perplejidad. No se realizó entrenamiento ni fusión de pesos; los archivos son versiones modificadas de los pesos originales.

## Capacidades

- Generación de texto en turco e inglés, con foco principal en turco según la documentación del modelo base.
- Modelo base (no ajustado para instrucciones ni chat): está diseñado para completar texto y servir como punto de partida para ajuste fino, no para seguir instrucciones directamente.
- Capacidad de razonamiento y generación de código: no disponible en la información proporcionada; al ser un modelo base de 9B, sus capacidades dependen del ajuste posterior.
- Soporte de tool calling / function calling: no disponible (no es una capacidad documentada para este modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a turco e inglés según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con llama.cpp (versión b13263 o superior según la model card), lo que permite su uso en ecosistemas como Ollama, LM Studio y servidores compatibles con la API de OpenAI (endpoints_compatible).

## Casos de uso

- Ajuste fino para tareas en turco: al ser un modelo base de 9B con buen rendimiento en turco, puede servir como punto de partida para fine-tuning supervisado en dominios como atención al cliente, resumen de documentos o clasificación de texto en turco, aprovechando que el modelo original fue entrenado con foco en ese idioma.
- Generación de texto en aplicaciones de bajo recursos: las cuantizaciones Q4_K_M (5,53 GB) e IQ3_M (4,25 GB) permiten ejecutar el modelo en GPUs de consumo de 8 GB o 6 GB respectivamente, con calidad medida frente al BF16 (KLD de 0,0191 y 0,0539), lo que lo hace adecuado para prototipos locales sin infraestructura en la nube.
- Investigación sobre cuantización: el repositorio incluye métricas detalladas (KLD, mismo token top, perplejidad) para 14 niveles de cuantización, lo que lo convierte en un caso de estudio útil para investigar el compromiso entre tamaño y calidad en modelos de 9B, especialmente en idiomas de recursos medios como el turco.
- Despliegue en servidores con llama.cpp: gracias a la compatibilidad con llama.cpp (b13263+) y la etiqueta endpoints_compatible, puede integrarse en servicios de inferencia locales o privados que expongan una API compatible con OpenAI, útil para organizaciones que necesitan procesar texto en turco sin enviar datos a servicios externos.
- Evaluación comparativa de cuantizaciones en producción: los datos de calidad por archivo permiten a los equipos elegir la cuantización óptima según la memoria disponible (por ejemplo, Q8_0 para 12 GB o más, Q6_K para 10 GB, Q4_K_M para 8 GB) con expectativas cuantificadas de degradación.
- Generación de texto en entornos CPU: las cuantizaciones Q4_0 (5,25 GB) están optimizadas para ARM y algunas CPUs mediante repacking en línea, lo que facilita la ejecución en servidores sin GPU para tareas de generación de texto por lotes en turco.
- Base para modelos de chat: aunque el modelo no está ajustado para instrucciones, puede utilizarse como base para entrenar un modelo de chat o asistente en turco mediante SFT y DPO, aprovechando su tamaño manejable (9B) y su licencia comunitaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sin embargo, el repositorio sí proporciona métricas de calidad de cuantización frente al modelo BF16 de referencia, evaluadas sobre texto turco reservado:

| Archivo | Tamano | Mean KLD (menor es mejor) | Mismo token top | Perplejidad | Notas |
|---|---:|---:|---:|---:|---|
| Q8_0 | 9,60 GB | 0,0019 | 96,5 % | 19,84 | Casi sin pérdida |
| Q6_K | 7,42 GB | 0,0130 | 91,8 % | 20,02 | Calidad muy alta |
| Q5_K_M | 6,44 GB | 0,0141 | 91,5 % | 20,03 | Calidad alta |
| Q4_K_M | 5,53 GB | 0,0191 | 90,8 % | 20,04 | Calidad buena; opción por defecto |
| Q4_K_S | 5,27 GB | 0,0203 | 90,6 % | 20,12 | Ligeramente menor que Q4_K_M |
| Q4_0 | 5,25 GB | 0,0284 | 88,7 % | 20,30 | Rápido en ARM y algunas CPUs |
| IQ4_XS | 5,00 GB | 0,0217 | 89,7 % | 20,14 | Similar a Q4_K_S, más pequeño |
| Q3_K_L | 4,86 GB | 0,0338 | 88,1 % | 20,39 | Calidad menor; para memoria limitada |
| Q3_K_M | 4,51 GB | 0,0370 | 87,7 % | 20,43 | Calidad menor; para memoria limitada |
| IQ3_M | 4,25 GB | 0,0539 | 86,4 % | 20,69 | Calidad baja, usable |
| IQ3_XS | 3,95 GB | 0,0659 | 85,7 % | 20,94 | Calidad baja |
| Q2_K | 3,57 GB | 0,1070 | 80,5 % | 21,93 | Calidad muy baja; último recurso |
| IQ2_M | 3,31 GB | 0,1756 | 74,4 % | 23,32 | Calidad muy baja; sorprendentemente usable |
| IQ2_S | 3,09 GB | 0,2334 | 71,4 % | 24,78 | Calidad muy baja |

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización. Q8_0 requiere 9,60 GB de pesos más aproximadamente 0,15 MB por token de caché de contexto (unos 1,2 GB para 8.192 tokens con caché F16 por defecto). Q4_K_M requiere 5,53 GB de pesos más la caché de contexto. IQ3_M requiere 4,25 GB.
- GPU recomendadas: para Q8_0, GPU con 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, A10, L4). Para Q6_K, 10 GB (RTX 3080 10 GB, RTX 4070). Para Q4_K_M, 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070). Para IQ3_M, 6 GB (RTX 2060 6 GB, GTX 1660 Ti).
- Cabe en GPU de consumo: sí, en GPUs de 6 a 12 GB según la cuantización elegida. La model card recomienda dejar 1-2 GB libres para el contexto.
- Opciones de despliegue: llama.cpp (versión b13263 o superior, según la model card), y por compatibilidad con GGUF, también Ollama, LM Studio, y servidores compatibles con la API de OpenAI (etiqueta endpoints_compatible).
- Latencia y throughput estimados: no disponible en la información proporcionada. La model card no incluye mediciones de velocidad de generación ni de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de información suficiente sobre modelos comparables en la documentación proporcionada. A continuación se presenta una comparativa basada únicamente en datos conocidos de los modelos mencionados en la información disponible (el modelo base Bilge-9B-base y sus cuantizaciones), sin datos de rendimiento de terceros:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---:|---|---|---|---|
| Akort-Bilge-9B-base-GGUF (este repositorio) | 9,03B | no disponible | bilge-community-1.0 | GGUF (14 cuantizaciones) | Hugging Face, llama.cpp, Ollama |
| BILGEM-AI/Bilge-9B-base (original) | 9,03B | no disponible | bilge-community-1.0 | safetensors BF16 | Hugging Face |
| Otros modelos de 9B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada modelos alternativos de la misma categoría (9B, foco en turco) con datos comparables de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat ni ajustado para instrucciones: no se debe esperar que siga instrucciones complejas o mantenga conversaciones multi-turno sin un ajuste fino previo.
- Sesgos conocidos: no disponible en la información proporcionada; al ser un modelo entrenado con foco en turco, es probable que tenga sesgos culturales y lingüísticos asociados a los datos de entrenamiento, pero no se documentan.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; no se han publicado evaluaciones específicas de fidelidad factual para este modelo.
- Limitaciones de contexto o idioma: el contexto máximo oficial no está documentado (la model card solo menciona un ejemplo de 8.192 tokens para el cálculo de caché). Los idiomas soportados son turco e inglés; no hay evidencia de buen rendimiento en otros idiomas.
- Restricciones de licencia para uso comercial: la licencia bilge-community-1.0 (TÜBİTAK Bilge Community License Agreement) incluye reglas de uso aceptable (§8) y términos de uso específicos (https://bilge.gov.tr/terms-of-use/#bilge-9b-base) que deben revisarse antes de cualquier uso comercial o distribución. Si se integra en un producto para terceros, es obligatorio informar a los usuarios de esas restricciones.
- Advertencia sobre la cuantización: los archivos GGUF son versiones modificadas de los pesos originales; no están respaldados, probados ni certificados por TÜBİTAK o TÜBİTAK BİLGEM. "Tübitak Bilge" es una marca registrada de TÜBİTAK BİLGEM.
- Calidad en cuantizaciones bajas: por debajo de 4 bits (IQ3, Q2, IQ2), la calidad cae significativamente (KLD de 0,0539 a 0,2334 y coincidencia del token top de 86,4 % a 71,4 %). En GPU NVIDIA o AMD, los archivos IQ suelen ser mejores que los Q*_K para su tamaño, pero en CPU son más lentos.
- Requisito de versión de llama.cpp: se necesita llama.cpp b13263 o superior para usar estos archivos correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yagizyaman/Akort-Bilge-9B-base-GGUF
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia del modelo: https://bilge.gov.tr/license
- Términos de uso de Bilge-9B-base: https://bilge.gov.tr/terms-of-use/#bilge-9b-base
- Herramienta Akort: https://github.com/Yaman-yagiz/akort
- Pull request de llama.cpp relacionado: https://github.com/ggml-org/llama.cpp/pull/34408
- Perfil del autor en Hugging Face: https://huggingface.co/yagizyaman
