# Psalms23Wave/alkebulan-katonyeze

## Resumen

Alkebulan-katonyeze (LugaFlow) es una serie de modelos de lenguaje en lugandés desarrollada por Mathew Sekanjako en Alkebulan Lab y Psalms23Wave LLC, orientada a lenguas bantúes y, en concreto, a la evaluación y el modelado del lugandés. El repositorio agrupa el registro de investigación de cuatro versiones experimentales (LugaFlow 0.1 a 0.4), desde un transformer de 1,7 millones de parámetros hasta un Qwen3 0.6B adaptado al lugandés con 447.597.568 parámetros.

El objetivo es investigar si un modelo puede completar frases y mantener conocimientos en lugandés, usando un tokenizador propio (ABLT, Alkebulan Bantu Language Tokenizer) que segmenta las palabras según líneas gramaticales, y un optimizador interno denominado Sekan. La relevancia reside en la escasez de recursos para lenguas africanas de baja representación y en la publicación abierta de resultados de evaluación (bits por carácter, concordancia de clases nominales).

El repositorio indicado no contiene pesos descargables (tamaño 0,0 GB) y actúa como página de registro de la serie; las versiones individuales se distribuyen en repositorios separados enlazados desde la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LugaFlow 0.1: 4 capas, 4 cabezas, anchura 128; LugaFlow 0.2: 4 capas, 4 cabezas, anchura 256; LugaFlow 0.3: adaptación de Qwen3 0.6B) |
| Parametros totales | Variable por versión: 1.695.232 (0.1), 4.977.152 (0.2), 447.597.568 (0.3); 0.4 no disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 64 piezas (LugaFlow 0.1); no disponible para el resto |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Lugandés (lg) |
| Licencia | No disponible en el repositorio; LugaFlow 0.3 deriva de Qwen3 0.6B (Apache 2.0) |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

LugaFlow 0.1 es un transformer de cuatro capas con anchura 128, cuatro cabezas de atención y ventana de 64 piezas, entrenado con el tokenizador ABLT 2.0 (6.981 piezas) y el optimizador Sekan en un portátil en unos 75 segundos. LugaFlow 0.2 amplía a 4.977.152 parámetros (cuatro capas, cuatro cabezas, anchura 256) y emplea ABLT 2.1, comparado frente a ABLT 2.0 y SentencePiece sobre 6.362 líneas con cinco semillas por configuración. LugaFlow 0.3 adapta Qwen3 0.6B al lugandés con ABLT 2.1 y Sekan, con 447.597.568 parámetros resultantes y unos 84 minutos de entrenamiento en un Apple M1 Pro. LugaFlow 0.4 es un prototipo de investigación centrado en responder en lugandés manteniendo el conocimiento adquirido en inglés.

El tokenizador ABLT segmenta las palabras según morfología gramatical: en *alisoma* ("él o ella leerá") marca el sujeto (*a*), el tiempo futuro (*li*) y el verbo (*soma*). Sekan es un optimizador propio cuyo método es interno. No se detallan el volumen total de tokens de entrenamiento, la composición del dataset ni la existencia de RLHF o DPO.

## Capacidades

- Generación y predicción de texto en lugandés (medida en bits por carácter sobre texto reservado).
- Concordancia de clases nominales: 98,8 % en 1.314 pares mínimos con LugaFlow 0.3.
- Tokenización morfológica específica para bantú mediante ABLT.
- Evaluación de modelos de lenguaje en lenguas africanas.
- Capacidad de respuesta en lugandés conservando conocimiento aprendido en inglés (experimento LugaFlow 0.4, en fase de prototipo).
- Soporte de tool calling, agentes, visión, audio, matemáticas avanzadas y razonamiento multi-paso: no disponible.

## Casos de uso

- Investigación sobre tokenización morfológica en lenguas bantúes: ABLT permite comparar el impacto de la segmentación gramatical frente a SentencePiece en bits por carácter, útil para diseñar tokenizadores de lenguas aglutinantes.
- Evaluación de concordancia de clases nominales: los 1.314 pares mínimos de LugaFlow 0.3 sirven como conjunto de referencia para medir el dominio de la gramática del lugandés en modelos adaptados.
- Experimentos de adaptación de modelos pequeños: LugaFlow 0.3 muestra un procedimiento reproducible (Qwen3 0.6B + ABLT 2.1 + Sekan) entrenable en un Apple M1 Pro en 84 minutos, aplicable a otras lenguas de bajos recursos.
- Generación de texto asistida de bajo coste: LugaFlow 0.1 (1,7 M de parámetros) permite probar completado de frases en lugandés en hardware muy limitado, como un portátil.
- Investigación sobre transferencia entre idiomas: LugaFlow 0.4 aborda el problema de conservar el conocimiento adquirido en inglés al responder en lugandés, relevante para modelos multilingües de bajos recursos.
- Publicación de resultados reproducibles: la serie documenta comparativas con cinco semillas y errores estándar, útil como plantilla metodológica para laboratorios con presupuesto reducido.

## Benchmarks y rendimiento

| Metrica | LugaFlow 0.1 | LugaFlow 0.2 (ABLT 2.1 + Sekan) | LugaFlow 0.3 |
|---|---|---|---|
| Bits por carácter en texto reservado | 1,5055 (una ejecución); 1,5030 ± 0,0006 (cinco ejecuciones) | 1,3704 ± 0,0004 | 1,6468 |
| Concordancia de clases nominales (1.314 pares mínimos) | No disponible | No disponible | 98,8 % |

Comparativas de LugaFlow 0.2 en bits por carácter: ABLT 2.1 frente a ABLT 2.0 con Sekan, mejora de 0,0039 (error estándar 0,0012); frente a AdamW, 0,0035 (0,0004). ABLT 2.1 frente a SentencePiece en texto de laboratorio: 0,0067 ± 0,0005 con Sekan y 0,0031 ± 0,0011 con AdamW. En 6.958 frases de noticias externas, SentencePiece obtiene puntuaciones inferiores (mejores) por 0,0071 ± 0,0036 y 0,0098 ± 0,0038 respectivamente, con intervalos de confianza al 95 % que incluyen cero en ambos casos.

LugaFlow 0.3 compara Qwen3 0.6B sin ajustar, LugaFlow 0.3 con Sekan, una línea base con AdamW y una comparación emparejada de Sekan; los valores numéricos completos no están disponibles en la información proporcionada. Las puntuaciones de las tres versiones no son directamente comparables porque proceden de pruebas distintas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- LugaFlow 0.1 (1,7 M de parámetros): entrenado y ejecutable en un portátil convencional (la model card indica un portátil sin GPU dedicada); VRAM estimada inferior a 1 GB, no cuantificada oficialmente.
- LugaFlow 0.2 (5,0 M de parámetros): VRAM estimada del orden de decenas de MB; no disponible.
- LugaFlow 0.3 (447,6 M de parámetros): entrenado en un Apple M1 Pro en 84 minutos; inferencia viable en GPU de consumo con al menos 4 GB de VRAM según cuantización, aunque no se especifica.
- LugaFlow 0.4: requisitos no disponibles.
- Opciones de despliegue soportadas (vLLM, llama.cpp, Ollama, TGI): no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultados en lugandés | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LugaFlow 0.1 | 1,70 M | 64 piezas | 1,5055 bits por carácter | No disponible | Repositorio separado en Hugging Face |
| LugaFlow 0.2 | 4,98 M | No disponible | 1,3704 ± 0,0004 bits por carácter | No disponible | Solo registro en model card |
| LugaFlow 0.3 | 447,60 M (base Qwen3 0.6B) | No disponible | 1,6468 bits por carácter; 98,8 % en clases nominales | Base Apache 2.0; licencia de adaptación no disponible | Repositorio separado en Hugging Face |
| Qwen3 0.6B sin ajustar | 0,6 B (base congelada para adaptación) | No disponible | Referencia de comparación en la model card | Apache 2.0 | Hugging Face (Qwen/Qwen3-0.6B) |

No se dispone de puntuaciones comparables de otros modelos entrenados específicamente en lugandés en la información proporcionada.

## Limitaciones y advertencias

- LugaFlow 0.4 es un prototipo de investigación: incluso un saludo puede devolver consejos no relacionados.
- En una prueba, LugaFlow 0.4 respondió 592 a "473 + 119" en inglés, pero el resultado desapareció al responder en lugandés.
- Las puntuaciones en bits por carácter no indican coherencia semántica de las respuestas; miden sorpresa en la predicción de texto.
- Las puntuaciones de las versiones 0.1, 0.2 y 0.3 no son comparables entre sí por usar pruebas distintas.
- Las diferencias frente a SentencePiece en noticias tienen intervalos de confianza al 95 % que incluyen cero con cinco ejecuciones emparejadas.
- Licencia del modelo no disponible en el repositorio: debe verificarse en cada repositorio de versión antes de uso comercial.
- El método del optimizador Sekan es interno, lo que limita la reproducción exacta del procedimiento.
- Soporte limitado al lugandés (lg); no se documentan capacidades multilingües.
- Riesgo de alucinación no cuantificado; no hay datos de sesgos conocidos en la información disponible.
- El repositorio indicado no contiene pesos; no es directamente desplegable.

## Enlaces

- Hugging Face (repositorio de la serie): https://huggingface.co/Psalms23Wave/alkebulan-katonyeze
- LugaFlow 0.1 (Katonyeze Emu): https://huggingface.co/Psalms23Wave/alkebulan-luganda-small-v0.1
- Tokenizador ABLT para lugandés: https://huggingface.co/Psalms23Wave/ablt-luganda
- Modelo base Qwen3 0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Resultados LugaFlow: https://www.alkebulanlab.com/research/lugaflow/
- Biblioteca de investigación de Alkebulan Lab: https://www.alkebulanlab.com/research/
- Estudio de LugaFlow 0.1: https://www.alkebulanlab.com/research/lugaflow-1/
- Estudio ABLT y LugaFlow: https://www.alkebulanlab.com/research/ablt-lugaflow/
- Estudio de Sekan frente a AdamW: https://www.alkebulanlab.com/research/sekan-against-adamw/
- Perfil de Alkebulan Lab en Hugging Face: https://huggingface.co/alkebulanlab
- Sitio de Alkebulan Lab: https://www.alkebulanlab.com/
- Sitio de Psalms23Wave LLC: https://www.psalms23wave.com/
- Autor, Mathew Sekanjako: https://www.sekanjakomathew.com
- Referencias bibliográficas citadas en las etiquetas: arxiv:1912.00582, arxiv:1909.01066, arxiv:2502.21228, arxiv:2411.00640, arxiv:2505.09388
