# UlkuTuncerKucuktas/Bilge-9B-base-exl3

## Resumen

Bilge-9B-base-exl3 es una cuantización EXL3 del modelo Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigación tecnológica del estado turco). La cuantización la firma el usuario UlkuTuncerKucuktas y no constituye una release oficial de Bilge. El modelo original es un transformer de 9.000 millones de parámetros orientado a generación de texto, con foco explícito en turco e inglés, y esta versión EXL3 busca reducir el coste de memoria y disparar el throughput en inferencia sobre GPUs de datacenter.

La relevancia de esta ficha está en el formato: EXL3 (ExLlamaV3) permite servir el modelo con requisitos de VRAM sensiblemente menores que la versión original en transformers, manteniendo una calidad casi idéntica en las tareas evaluadas. El autor publica varias ramas de cuantización (6,0, 5,0, 4,0 y 3,0 bits por peso) con métricas de memoria y velocidad medidas en una H200, lo que facilita elegir el compromiso entre precisión y recursos.

Al tratarse de una cuantización derivada, hereda la licencia comunitaria Bilge (bilge-community-1.0) y las limitaciones del modelo base. No hay información publicada sobre la composición del dataset de entrenamiento ni sobre el proceso de alineación del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles del modelo base no disponibles) |
| Parametros totales | 9B (modelo base Bilge-9B-base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 6,0 bpw, 5,0 bpw, 4,0 bpw y 3,0 bpw |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | EXL3 (ramas de cuantización; el base en safetensors) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Bilge-9B-base más allá de su naturaleza de transformer de 9B parámetros. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO u otra alineación. Lo que sí se documenta es el proceso de cuantización: el autor genera ramas EXL3 con exllamav3 a cuatro niveles de bits por peso (6,0, 5,0, 4,0 y 3,0 bpw), reduciendo el tamaño en disco desde 18,06 GB del original hasta 4,57 GB en la variante de 3,0 bpw.

La innovación práctica de esta release es el formato EXL3 combinado con exllamav3, que según las mediciones del autor multiplica el throughput de generación (de 26 tokens/s en el original con transformers a entre 170 y 204 tokens/s según la rama) y reduce la VRAM necesaria de 19,15 GB a un rango de 5,69 a 8,67 GB. Las evaluaciones se realizaron sobre los ficheros de benchmark propios de BİLGEM, con 25 ejemplos resueltos para ARC, 5 para GSM8K, 10 para HellaSwag y ninguno para PIQA.

## Capacidades

- Generación de texto en turco e inglés, con especial atención al turco según el enfoque del modelo base.
- Razonamiento de sentido común y respuesta a preguntas (evaluado vía ARC-Challenge-TR, HellaSwag-TR y PIQA-TR).
- Razonamiento matemático básico y resolución de problemas aritméticos (evaluado vía GSM8K-TR).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline declarado es text-generation.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco con una latencia de generación de 170-204 tokens/s en EXL3, adecuada para respuestas interactivas en un chatbot de soporte.
- Generación de contenido editorial en turco: redacción de artículos, resúmenes y textos corporativos, aprovechando el enfoque del modelo base en este idioma y su throughput alto para procesar lotes de documentos.
- Asistente educativo de matemáticas: resolución de problemas aritméticos de nivel escolar (GSM8K-TR en torno al 57-61 %), útil como apoyo en plataformas de aprendizaje con supervisión humana.
- Clasificación y respuesta a preguntas de conocimiento general: uso en pipelines de QA sobre documentación interna, apoyándose en los resultados de ARC-Challenge-TR y HellaSwag-TR.
- Despliegue en GPUs de consumo: la rama de 3,0 bpw ocupa 5,69 GB de VRAM, lo que permite servir el modelo en tarjetas de 8-12 GB para prototipos y entornos de desarrollo.
- Servicio de inferencia de alto rendimiento: con exllamav3 sobre H200 se alcanzan 16.000-16.800 tokens/s de prompt y hasta 204 tokens/s de generación, apto para APIs con muchas peticiones concurrentes.
- Investigación en PLN para turco: evaluación comparativa de cuantizaciones EXL3 frente al modelo original en tareas de razonamiento, usando las métricas publicadas como referencia.

## Benchmarks y rendimiento

Resultados en porcentaje sobre los ficheros de benchmark de BİLGEM. La fila "original" corresponde a Bilge-9B-base con transformers; el resto, a las ramas EXL3 con exllamav3. Memoria y velocidad medidas en una H200 con 512 tokens de entrada y 128 de salida.

| Rama | Tamano (GB) | ARC-Challenge-TR | GSM8K-TR | HellaSwag-TR | PIQA-TR | VRAM (GB) | Prompt tok/s | Generacion tok/s |
|---|---|---|---|---|---|---|---|---|
| original (transformers) | 18,06 | 52,47 | 61,41 | 68,15 | 73,18 | 19,15 | 11.098 | 26 |
| 6,0 bpw | 7,52 | 53,41 | 60,35 | 68,53 | 73,12 | 8,67 | 14.262 | 170 |
| 5,0 bpw | 6,54 | 52,22 | 58,83 | 68,60 | 72,96 | 7,69 | 16.503 | 190 |
| 4,0 bpw | 5,55 | 52,05 | 59,59 | 68,08 | 72,85 | 6,62 | 16.799 | 185 |
| 3,0 bpw | 4,57 | 52,13 | 57,16 | 66,92 | 72,36 | 5,69 | 16.635 | 204 |

La degradación de calidad es mínima en ARC, HellaSwag y PIQA; la mayor pérdida se concentra en GSM8K, que baja de 61,41 a 57,16 en la rama de 3,0 bpw.

## Requisitos de hardware

- VRAM estimada: 19,15 GB para el original con transformers; 8,67 GB (6,0 bpw), 7,69 GB (5,0 bpw), 6,62 GB (4,0 bpw) y 5,69 GB (3,0 bpw) para las ramas EXL3.
- GPU recomendadas: H200 para las cifras publicadas; A100 y H100 son adecuadas para servir el modelo con holgura. Las ramas de 4,0 y 3,0 bpw caben en GPUs de consumo de 8-12 GB (por ejemplo, RTX 3060 12 GB o RTX 4070), y la de 3,0 bpw podría ajustarse en tarjetas de 8 GB con contexto corto.
- Cabe en GPU de consumo: sí, especialmente las ramas de 4,0 y 3,0 bpw.
- Opciones de despliegue: exllamav3 es el runtime nativo del formato EXL3. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI; el formato EXL3 no es portable directamente a esos motores.
- Latencia y throughput: 170-204 tokens/s de generación y 14.262-16.799 tokens/s de prompt en H200, según rama. El original con transformers se queda en 26 tokens/s de generación y 11.098 de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bilge-9B-base-exl3 (esta ficha) | 9B | no disponible | bilge-community-1.0 | EXL3 (varias ramas) | Cuantización EXL3; foco turco/inglés; alto throughput |
| Bilge-9B-base (original) | 9B | no disponible | bilge-community-1.0 | safetensors | Referencia de calidad; 26 tok/s en H200 con transformers |
| Alternativas de 9B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos en la información proporcionada |

No se han identificado en la información disponible modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Es una cuantización no oficial: el autor declara explícitamente que no es una release de Bilge, por lo que no cuenta con el respaldo de TÜBİTAK BİLGEM.
- La licencia bilge-community-1.0 es de tipo "other"; conviene revisar el texto completo (enlace LICENSE en el repo) antes de cualquier uso comercial, ya que las condiciones no se detallan en la información disponible.
- Pérdida de calidad en matemáticas: GSM8K-TR cae hasta 4,25 puntos en la rama de 3,0 bpw respecto al original.
- Idiomas limitados a turco e inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación inherente a un modelo base de 9B sin información publicada sobre alineación o mitigaciones.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad o robustez en la información proporcionada.
- Longitud de contexto no documentada; planificar el despliegue con un límite conservador hasta verificarla.
- Dependencia del runtime exllamav3: no hay soporte declarado para otros motores de inferencia, lo que limita la portabilidad.
- Repositorio sin descargas ni interacciones en el momento de la consulta, lo que reduce la validación comunitaria de la cuantización.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/UlkuTuncerKucuktas/Bilge-9B-base-exl3
- Modelo base Bilge-9B-base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Repositorio del proyecto Bilge: https://bilge.gov.tr/
