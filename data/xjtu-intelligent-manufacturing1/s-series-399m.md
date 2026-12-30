# XJTU-Intelligent-Manufacturing1/S-Series-399M

## Resumen

S-Series-399M es un modelo de generacion de texto derivado de SmolLM2-360M-Instruct, desarrollado por el grupo de investigacion XJTU Intelligent Manufacturing. Su proposito es la extraccion de respuestas cortas (reading comprehension y question answering) en pasajes en ingles y chino, con un enfoque en despliegue sobre CPU. Parte de la arquitectura Llama de SmolLM2, a la que se ensancha el decodificador para pasar de 361,82 millones a 399,18 millones de parametros.

El modelo combina post-entrenamiento de parametros completos en tareas de lectura bilingue con edicion dirigida de pesos (weight editing): se identifican patrones en las activaciones internas asociados al estilo de respuesta y se ajustan canales concretos de las capas feed-forward, ademas del embedding del token de fin de secuencia. La ventana de contexto es de 8.192 tokens y la licencia es Apache 2.0.

Es relevante porque demuestra que un modelo de menos de 400 millones de parametros puede mejorar de forma sustancial las metricas de extraccion de respuestas respecto a su modelo base (hasta +36,91 puntos de F1 en CMRC 2018) con un presupuesto de post-entrenamiento estimado inferior a 5.000 millones de tokens, manteniendo la ejecucion en CPU y sin adaptadores adicionales en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (32 bloques, hidden state de 960 dimensiones, atencion con query heads agrupadas: 20 query heads y 5 key-value heads) |
| Parametros totales | 399.176.640 (399,18 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | GGUF (formato incluido en el repo); niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

S-Series-399M parte de HuggingFaceTB/SmolLM2-360M-Instruct, un modelo decoder-only de tipo Llama con 32 bloques y estado oculto de 960 dimensiones. Sobre esa base se ensancha el decodificador: el numero de query heads pasa de 15 a 20 manteniendo 5 key-value heads (atencion con query heads agrupadas), y cada capa feed-forward pasa de 2.560 a 2.752 canales. Estos cambios elevan el recuento de parametros de 361,82 M a 399,18 M.

El entrenamiento consta de dos fases. Primero, post-entrenamiento de parametros completos para lectura bilingue, con una estimacion del propio equipo de menos de 5.000 millones de tokens adicionales (el modelo base se preentreno con 4 billones de tokens segun sus desarrolladores). Despues, edicion dirigida de pesos: fijando el tema y variando el estilo de respuesta solicitado, se comparan las activaciones internas del modelo para identificar patrones por estilo y se ajustan canales seleccionados de las capas feed-forward; tambien se actualiza el embedding del token de fin de secuencia para guiar la parada de generacion. Los cambios quedan almacenados directamente en los pesos, de modo que la inferencia usa el decodificador estandar sin adaptadores ni reglas manuales de respuesta.

## Capacidades

- Generacion de texto en ingles y chino.
- Comprension lectora (reading comprehension) y extraccion de respuestas cortas a partir de pasajes.
- Question answering en contexto: fechas, horas, cantidades, ubicaciones y nombres, con mayor fiabilidad en fechas, horas y cantidades que en nombres.
- Edicion de pesos (weight editing) integrada en el modelo final, sin necesidad de adaptadores externos.
- Conversacion mediante plantilla de chat propia del modelo.
- Compatible con text-generation-inference y endpoints.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think explicito.

## Casos de uso

- Extraccion de respuestas en documentos en chino: el modelo procesa pasajes en chino y devuelve respuestas cortas, con una mejora documentada de +36,91 puntos de F1 en CMRC 2018 frente a SmolLM2, lo que lo hace adecuado para pipelines de extraccion de datos de formularios o noticias en ese idioma.
- Extraccion de informacion en textos en ingles: en XQuAD ingles el modelo obtiene 46,33 de F1 (frente a 29,31 de SmolLM2), por lo que sirve para tareas de lectura y extraccion de respuestas sobre pasajes cortos.
- Despliegue en entornos con CPU como servidor de preguntas y respuestas: con 399 M de parametros y pesos en GGUF, puede integrarse en sistemas locales o embebidos que no dispongan de GPU, tal y como propone el autor.
- Extraccion de fechas y cantidades en documentos estructurados: en la prueba propia de pasajes cortos con respuesta, las fechas y horas alcanzaron coincidencia exacta del 100 % en ambos idiomas y las cantidades en ingles tambien, lo que lo hace util para extraer campos de fecha e importe en facturas o registros (con verificacion posterior).
- Clasificacion y enrutado de consultas bilingues en un chatbot: al soportar conversacion con plantilla de chat y ambos idiomas, puede usarse como primer nivel de un sistema para responder preguntas simples sobre un texto aportado.
- Prototipado de investigacion en edicion de pesos: el modelo documenta el proceso completo de ajuste de canales feed-forward y embedding de fin de secuencia, por lo que sirve como referencia reproducible para estudiar tecnicas de weight editing en modelos pequenos.
- Aplicaciones multilingues ligeras en ingles y chino: traduccion no documentada; las aplicaciones deben limitarse a preguntas y respuestas sobre contexto en esos dos idiomas.

## Benchmarks y rendimiento

Resultados de lectura comparados con el modelo base SmolLM2-360M-Instruct, con decodificacion greedy y misma plantilla por modelo (BF16):

| Muestra de lectura | F1 SmolLM2 | F1 S-Series | Cambio (puntos F1) |
|---|---:|---:|---:|
| CMRC 2018 (chino) | 19,74 | 56,66 | +36,91 |
| XQuAD (chino) | 24,70 | 41,76 | +17,06 |
| XQuAD (ingles) | 29,31 | 46,33 | +17,03 |
| SQuAD 2.0 (ingles) | 22,61 | 30,21 | +7,60 |
| Prueba interna (chino e ingles) | 41,97 | 80,97 | +39,00 |

Desglose de SQuAD 2.0:

| Subconjunto | SmolLM2 | S-Series |
|---|---:|---:|
| Respuesta presente, F1 de extraccion | 26,47 | 60,42 |
| Respuesta ausente, abstención correcta | 18,75 % | 0,00 % |

Prueba propia con pasajes cortos con respuesta: 77,57 de F1 en chino y 84,38 en ingles; coincidencia exacta del 100 % en fechas y horas en ambos idiomas y en cantidades en ingles; 50 % de coincidencia exacta en nombres en ambos idiomas. En CMRC 2018 el porcentaje mostrado en la model card es del 43,75 % (metrica exact match, segun la seccion de la model card). No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,8 GB solo para los pesos, mas el coste de la ventana de 8.192 tokens.
- En cuantizacion de 8 bits: aproximadamente 0,4 GB de pesos; en 4 bits, alrededor de 0,2-0,25 GB (niveles concretos de GGUF no disponibles).
- Cabe con Holgura en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 y RTX 4090; el autor indica que el modelo esta pensado para ejecutarse en CPU.
- GPU de centro de datos (A100, H100) compatibles pero sobredimensionadas para un modelo de 399 M.
- Opciones de despliegue: transformers, llama.cpp y Ollama mediante pesos GGUF, text-generation-inference (etiqueta text-generation-inference) y endpoints compatibles; vLLM no se menciona en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 lectura relevante | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| S-Series-399M | 399,18 M | 8.192 | CMRC 2018: 56,66; XQuAD zh: 41,76 | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| SmolLM2-360M-Instruct | 361,82 M | 8.192 (segun modelo base) | CMRC 2018: 19,74; XQuAD zh: 24,70 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5 B (aproximado) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |
| Otros modelos de extraccion bilingue de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa fiable es con el modelo base: S-Series-399M mejora todas las metricas publicas de lectura, pero empeora la abstención correcta (0 % frente a 18,75 %). Los dos modelos tienen la misma licencia Apache 2.0 y formatos de pesos equivalentes.

## Limitaciones y advertencias

- Abstención nula: en preguntas de SQuAD 2.0 sin respuesta en el pasaje, el modelo acierto el 0,00 % de las abstenciones correctas (frente a 18,75 % de SmolLM2); puede inventar una respuesta aunque no este en el pasaje.
- No esta evaluado sobre la ventana completa de 8.192 tokens: las pruebas de extraccion usan pasajes cortos.
- Nombres con solo el 50 % de coincidencia exacta: riesgo alto de error en entidades nombradas.
- Solo soporta ingles y chino; no se documenta cobertura de otros idiomas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La mejora de F1 en SQuAD 2.0 (de 22,61 a 30,21) se debe al subconjunto con respuesta; el subconjunto sin respuesta empeora.
- Licencia Apache 2.0, sin restricciones comerciales documentadas; conservar la nota de atribucion del modelo base y del autor.
- En produccion con informacion potencialmente ausente, verificar que el texto extraido aparece realmente en el pasaje.
- El repositorio es reciente (creado el 2026-12-27) con 919 descargas y 5 likes; ecosistema de validacion independiente limitado.

## Enlaces

- Hugging Face: https://huggingface.co/XJTU-Intelligent-Manufacturing1/S-Series-399M
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Configuracion del modelo: config.json (en el repositorio)
- Recuento de parametros: evaluation/capacity.csv (en el repositorio)
- Escala de entrenamiento: evaluation/training-scale.csv (en el repositorio)
- Ganancia emparejada: evaluation/adaptation-effects.csv (en el repositorio)
- Diferencias por pregunta: evaluation/adaptation-items.csv (en el repositorio)
- Puntuaciones de la version: evaluation/reading-scores.csv (en el repositorio)
- Protocolo de evaluacion: evaluation/METHODS.md (en el repositorio)
- Puntuaciones por categoria: evaluation/extraction-by-category.csv (en el repositorio)
- Figuras: assets/S-Series-399M.png, assets/S-Series-Framework.png, assets/Parameter-allocation.png, assets/Adaptation-gains.png, assets/Extraction-by-category.png (en el repositorio)
