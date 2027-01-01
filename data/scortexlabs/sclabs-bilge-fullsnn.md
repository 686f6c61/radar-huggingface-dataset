# ScortexLabs/SClabs-Bilge.FullSNN

## Resumen

SClabs-Bilge.FullSNN es una conversión completa a red neuronal de impulsos (SNN, *spiking neural network*) de Bilge-9B-base, un modelo de lenguaje de 9.000 millones de parámetros desarrollado por TÜBİTAK BİLGEM con foco en turco. El trabajo lo firma Baran Akyol bajo el sello ScortexLabs y consiste en sustituir todos los componentes clásicos del transformer por equivalentes de impulsos sin ningún tipo de reentrenamiento: los pesos originales se leen mediante impulsos y la atención se procesa como ondas (Q y K tratados como señales oscilantes).

El objetivo no es mejorar la precisión, sino medir cuánto conocimiento del modelo original sobrevive al pasar todo su cómputo a un paradigma neuromórfico en el que no se multiplican dos señales variables: solo hay sumas, desplazamientos por potencias de dos, comparaciones y lecturas de tablas fijas. Según la model card, el modelo conserva 383 de las 385 respuestas de su versión transformer de 8 bits (134 de 135 en turco) y reduce la energía aritmética calculada en capas un 60 %, con un repositorio de 9,7 GB frente a los 18,1 GB de la versión de referencia.

Es relevante ahora porque explora una vía de eficiencia energética orientada a chips neuromórficos y dispositivos sin conexión, y porque la conversión de la atención de un modelo existente a dominio de impulsos sin entrenamiento es, según sus autores, un enfoque no documentado previamente en otros trabajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SNN completa (fully spiking) derivada de un transformer; atención procesada como ondas, sin multiplicaciones entre señales variables |
| Parametros totales | 9.000 millones (heredados de Bilge-9B-base; recuento no verificado por el autor de la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado hasta 2.048 tokens) |
| Tipos de cuantizacion | 8 bits |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors, con código personalizado (`custom_code`) y librería transformers |

## Arquitectura y entrenamiento

El modelo parte de los pesos de BILGEM-AI/Bilge-9B-base y los ejecuta como una SNN completa. La conversión se hizo en dos fases documentadas: el día 1 (31 de diciembre de 2026) se publicó una versión híbrida en la que los pesos se leían por impulsos pero la puntuación de atención, el softmax, la normalización, la compuerta, la tabla de palabras y la capa de salida seguían siendo clásicos; el día 2 (1 de enero de 2027) esos componentes recibieron contrapartidas de impulsos, siendo el cambio principal la lectura de Q y K como ondas. En la versión final, el 100 % de los parámetros se leen por impulsos.

No hubo entrenamiento ni ajuste fino: es una transformación puramente de inferencia sobre pesos preexistentes. La model card indica que el coste aritmético en capas se reduce al 40 % del de la versión transformer de 8 bits, que el modelo conserva 383 de 385 respuestas (134 de 135 en turco) y que la pérdida de calidad medida como aumento de perplejidad es del 3,7 % (±0,8) a 256 tokens y del 3,5 % (±0,7) a 2.048 tokens. En la prueba con el paquete descargable, la modalidad "fast mode" (`unpack()`, con parada temprana desactivada) mantiene 383 de 385 respuestas y 135 de 135 en turco, con una pérdida de calidad del 2 % (dato truncado en la información disponible).

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que el proceso de conversión no implica entrenamiento.

## Capacidades

- Generación de texto en turco e inglés con pesos derivados de un modelo de 9.000 millones de parámetros.
- Razonamiento y conocimiento general preservados en gran medida respecto a la versión transformer de 8 bits (383/385 respuestas conservadas).
- Ejecución de todos los componentes mediante operaciones aditivas, desplazamientos de bits, comparaciones y tablas fijas, sin multiplicación de señales variables.
- Atención en dominio de impulsos mediante lectura de Q y K como ondas.
- Cuantización nativa a 8 bits con empaquetado (`unpack()`) para modo rápido de inferencia.
- Soporte de parada temprana configurable (activada por defecto, con impacto medido en la fidelidad de las respuestas).
- No se documentan en la información disponible capacidades de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en neuromórfica: el modelo sirve como banco de pruebas para medir cuánto conocimiento de un LLM sobrevive a una conversión completa a impulsos, comparando directamente contra la versión transformer de 8 bits con el mismo setup de evaluación.
- Evaluación de eficiencia energética en capas: permite reproducir el cálculo del 60 % de reducción de energía aritmética y validar metodologías de estimación antes de portar modelos a chips neuromórficos.
- Despliegue en dispositivos con restricción de memoria: con 9,7 GB de pesos en 8 bits frente a 18,1 GB de la referencia, encaja en escenarios donde el almacenamiento es el cuello de botella principal.
- Procesamiento de texto en turco en entornos con presupuesto energético ajustado: conserva 134 de 135 respuestas en turco según la model card, lo que lo hace candidato para tareas de generación en ese idioma cuando el consumo importa más que la precisión absoluta.
- Base para experimentos de cuantización e impulso: el código personalizado y los scripts del repositorio permiten estudiar variantes de empaquetado (`unpack()`) y parada temprana sobre los mismos pesos.
- Reproducción académica: los informes de los días 1 y 2, junto con `KANITLAR.md`, documentan todas las cifras, lo que facilita la réplica independiente de los resultados.

## Benchmarks y rendimiento

| Metrica | Transformer 8-bit (referencia) | Dia 1: hibrido | Dia 2: este modelo |
|---|---|---|---|
| Respuestas conservadas (385 preguntas) | 385 | 381 | 383 |
| De ellas, en turco (135) | 135 | 131 | 134 |
| Perdida de calidad a 256 tokens (aumento de perplejidad) | 0 | 3,8 % (±0,8) | 3,7 % (±0,8) |
| Perdida de calidad a 2.048 tokens | 0 | 3,1 % (±0,9) | 3,5 % (±0,7) |
| TurkishMMLU, 900 preguntas dificiles, sin / con instruccion | 448 / 442 | 439 / 437 | 448 / 423 |
| Energia aritmetica en capas (calculada) | 100 | 40 | 40 |
| Parametros leidos por impulsos | – | 87 % | 100 % |
| Tamano | – | 10,8 GB | 9,7 GB |

Pruebas del paquete descargable (mismas 385 preguntas y textos):

| Metrica | Por defecto | Parada temprana desactivada | Modo rapido (sin parada temprana, `unpack()`) |
|---|---|---|---|
| Respuestas conservadas (385) | 382 | 383 | 383 |
| De ellas, en turco (135) | 133 | 135 | 135 |
| Perdida de calidad a 256 tokens | 3,2 % (±0,8) | 3,1 % (±0,6) | 2 % (dato truncado en la fuente) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 9,7 GB en 8 bits; el modelo base tiene 9.000 millones de parámetros, pero el autor advierte explícitamente que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no determinada; no se documenta en la model card.
- Opciones de despliegue: librería transformers con código personalizado (`custom_code`) y pesos safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se reporta el coste energético calculado (60 % menor en capas), no medido en chip, y la existencia de un "modo rápido" con `unpack()`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SClabs-Bilge.FullSNN | 9.000 millones (no verificado) | no disponible | 383/385 respuestas conservadas vs. 8-bit; 448/900 en TurkishMMLU sin instruccion | bilge-community-1.0 | Hugging Face |
| Taksimdelisi-Bilge-9B-HybridSNN (dia 1) | 9.000 millones (no verificado) | no disponible | 381/385 respuestas; 87 % parametros por impulsos; 10,8 GB | no disponible | Hugging Face |
| Bilge-9B-base (modelo base) | 9.000 millones | no disponible | referencia de la comparacion | no disponible | Hugging Face (BILGEM-AI) |

## Limitaciones y advertencias

- La mejora energética es calculada, no medida en hardware neuromórfico real.
- En la versión con instrucción de TurkishMMLU (900 preguntas difíciles) el modelo obtiene 423 frente a 442 de la referencia 8-bit: 19 preguntas de desventaja.
- La pérdida de calidad en perplejidad ronda el 3,5-3,7 % según la longitud de secuencia.
- La parada temprana por defecto reduce ligeramente la fidelidad (382/385 frente a 383/385 con parada temprana desactivada); el modo rápido requiere `unpack()`.
- Requiere código personalizado (`custom_code`), por lo que no es un checkpoint estándar de transformers y la integración con servidores de inferencia habituales puede no estar soportada.
- La licencia bilge-community-1.0 (`other`) debe revisarse antes de cualquier uso comercial; la model card apunta a https://bilge.gov.tr/license sin detallar restricciones.
- El recuento de parámetros no está verificado por el autor de la ficha; no debe usarse para dimensionar hardware.
- Solo se documentan los idiomas turco e inglés.
- No se documentan sesgos conocidos, riesgo de alucinación específico ni evaluaciones de seguridad.
- No existe información sobre tool calling, uso en agentes o integración con APIs, lo que limita su uso en producción fuera de la experimentación.
- Según los propios autores, otros grupos ya han construido modelos de lenguaje completamente de impulsos; la novedad es la lectura de la atención como ondas sin entrenamiento, no el paradigma en sí.

## Enlaces

- Hugging Face: https://huggingface.co/ScortexLabs/SClabs-Bilge.FullSNN
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Modelo del dia 1 (hibrido): https://huggingface.co/ScortexLabs/Taksimdelisi-Bilge-9B-HybridSNN
- Repositorio GitHub: https://github.com/SyntheticCortex-Op-Sci-Test/Taksimdelisi-Bilge-9B-HybridSNN
- Paper dia 2 en PDF (ingles): https://github.com/SyntheticCortex-Op-Sci-Test/Taksimdelisi-Bilge-9B-HybridSNN/blob/main/reports/Bilge-9B-SNN_2-Day_Report_EN_Baran-Akyol.pdf
- Paper dia 2 en PDF (turco): https://github.com/SyntheticCortex-Op-Sci-Test/Taksimdelisi-Bilge-9B-HybridSNN/blob/main/reports/Bilge-9B-SNN_2-Gun_Rapor_TR_Baran-Akyol.pdf
- Paper dia 1 en PDF (ingles): https://github.com/SyntheticCortex-Op-Sci-Test/Taksimdelisi-Bilge-9B-HybridSNN/blob/main/reports/Bilge-9B-SNN_Report_EN_Baran-Akyol.pdf
- Paper dia 1 en PDF (turco): https://github.com/SyntheticCortex-Op-Sci-Test/Taksimdelisi-Bilge-9B-HybridSNN/blob/main/reports/Bilge-9B-SNN_Rapor_TR_Baran-Akyol.pdf
- Paper dia 2 como pagina web (ingles): https://github.com/SyntheticCortex-Op-Sci-Test/Taksimdelisi-Bilge-9B-HybridSNN/blob/main/reports/REPORT_DAY2_EN.md
- Paper dia 1 como pagina web (ingles): https://github.com/SyntheticCortex-Op-Sci-Test/Taksimdelisi-Bilge-9B-HybridSNN/blob/main/reports/REPORT_EN.md
- Paper dia 2 como pagina web (turco): https://github.com/SyntheticCortex-Op-Sci-Test/Taksimdelisi-Bilge-9B-HybridSNN/blob/main/reports/RAPOR_GUN2_TR.md
- Paper dia 1 como pagina web (turco): https://github.com/SyntheticCortex-Op-Sci-Test/Taksimdelisi-Bilge-9B-HybridSNN/blob/main/reports/RAPOR_TR.md
- Cuaderno de laboratorio abierto: https://syntheticcortex.dev/research/istanbul-kedisi/#day-1 y https://syntheticcortex.dev/research/istanbul-kedisi/#day-2
- Fuente de resultados: https://github.com/SyntheticCortex-Op-Sci-Test/Taksimdelisi-Bilge-9B-HybridSNN/blob/main/results/day2/KANITLAR.md
- Licencia Bilge: https://bilge.gov.tr/license
