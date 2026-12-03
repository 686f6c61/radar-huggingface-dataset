# tenzer0/fontgpt-v2

## Resumen

FontGPT v2 es un modelo autorregresivo decoder-only de 144,2 millones de parámetros desarrollado por el usuario tenzer0, especializado en generación de glifos tipográficos como contornos Bézier. El modelo recibe como entrada unos pocos glifos de referencia de una fuente TTF/OTF y genera los glifos restantes manteniendo el estilo de la fuente original. No es un modelo de lenguaje general: su dominio es exclusivamente la tipografía vectorial.

Es la sucesión de FontGPT v1.5, con el que comparte tokenizador (outline2), lo que permite comparar directamente las pérdidas entre ambas versiones. Respecto a v1.5 incorpora una etiqueta de carácter en cada posición, reduce las capas de cross-attention a una sola, elimina 5.654 fuentes de entrenamiento que casi copiaban fuentes de evaluación y duplica la longitud del entrenamiento hasta unos 3.400 millones de tokens. Cada secuencia contiene hasta 16 glifos de una misma fuente, cada uno condicionado por su carácter.

El modelo es relevante para flujos de trabajo de diseño tipográfico asistido, prototipado rápido de fuentes y generación de glifos faltantes en familias incompletas. Su licencia es "other" (no estándar), lo que exige revisar los términos antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con una capa de cross-attention |
| Parámetros totales | 144,2 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.560 tokens por secuencia (hasta 16 glifos) |
| Tipos de cuantización | no disponible (pesos en `fontgpt_v2.pt`, formato propio) |
| Idiomas soportados | no disponible (dominio tipográfico, no lingüístico) |
| Licencia | other |
| Formato de pesos | `.pt` (checkpoint propio con claves `model`, `model_config`, `data_config`, `merges`, `sources`, `step`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only autorregresivo que genera secuencias de tokens de contorno Bézier mediante el tokenizador outline2. Cada posición de la secuencia lleva asociada la etiqueta del carácter que se está dibujando, y una única capa de cross-attention lee el texto del carácter (en v1.5 había una capa de cross-attention en cada bloque). La decodificación aplica una máscara gramatical sobre el vocabulario de contornos, un presupuesto de tokens por glifo (900 por defecto) y, opcionalmente, selección de mediana para coordenadas y tensiones de curva.

El entrenamiento se realizó durante aproximadamente 3.400 millones de tokens (el doble que v1.5), con la mitad de las secuencias agrupando glifos que comparten partes. Se eliminaron 5.654 fuentes de entrenamiento que casi copiaban fuentes de evaluación para evitar contaminación. El checkpoint publicado corresponde al paso 24.200 (final del entrenamiento) e incluye configuración de modelo, configuración de datos y tabla de merges del tokenizador. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de glifos tipográficos como contornos Bézier a partir de unos pocos glifos de referencia de la misma fuente.
- Condicionamiento por carácter: cada glifo generado se asocia explícitamente a su letra.
- Transferencia de estilo entre fuentes: dado un TTF/OTF no visto, infiere el estilo a partir de las referencias y dibuja el resto.
- Salida en múltiples formatos: SVG por glifo, PNG de espécimen y TTF completo.
- Decodificación determinista (greedy o mediana) y muestreo con temperatura y semilla.
- Procesamiento por lotes de varios glifos simultáneamente.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de modelos de lenguaje.

## Casos de uso

- Prototipado rápido de fuentes: un diseñador aporta cuatro o cinco glifos de referencia y el modelo genera el resto del alfabeto en el mismo estilo, acelerando la exploración inicial antes del ajuste manual.
- Completado de familias tipográficas incompletas: para fuentes con glifos faltantes, el modelo dibuja los ausentes a partir de los existentes y exporta un TTF utilizable.
- Generación de variantes estilísticas: con distintas selecciones de referencias (`--refs`) se obtienen interpretaciones alternativas del mismo conjunto de caracteres para comparar direcciones de diseño.
- Creación de especímenes tipográficos: el CLI produce `specimen.png` con referencias, glifos generados y comparación con los originales, útil para presentaciones y revisión.
- Investigación en representación vectorial: el tokenizador outline2 y la máscara gramatical sirven como base para estudiar generación estructurada de geometría.
- Automatización en pipelines de diseño: la decodificación por lotes y la salida SVG permiten integrar la generación de glifos en herramientas de diseño o flujos de CI para fuentes.
- Evaluación comparativa de modelos tipográficos: al compartir tokenizador con v1.5, permite medir mejoras de arquitectura y datos con pérdidas directamente comparables.

## Benchmarks y rendimiento

Los resultados publicados comparan v2 con v1.5 sobre el mismo tokenizador y las mismas filas de evaluación, emparejando glifo a glifo. La métrica de forma es IoU estricto entre el dibujo y el glifo real, sin alineación de posición; un dibujo truncado por el presupuesto de tokens puntúa 0 (94 a 95 de 5.758 en ambos modelos).

| Métrica | v1.5 | v2 | Cambio |
|---|---|---|---|
| Pérdida de test (nats por token, glifos reservados de fuentes de entrenamiento) | 1,694 | 1,645 | -0,049 |
| unseen-6 (nats por glifo, 64 fuentes reservadas, 5.898 glifos) | 107,44 | 103,65 | -3,79 |
| pool (nats por glifo, 287 fuentes nunca entrenadas, 24.101 glifos) | 106,64 | 102,05 | -4,59 |
| Dibujos con `--decode greedy` (64 fuentes reservadas, 5.758 glifos) | 0,5003 | 0,5177 | +0,0174 |
| Dibujos con `--decode median` (por defecto, mismos glifos) | 0,5109 | 0,5275 | +0,0166 |

v2 mejora en todas las líneas: por fuente, unseen-6 mejora en 64 de 64 fuentes y la decodificación por mediana en 57 de 64. En las 22 fuentes reservadas sin copia cercana en entrenamiento, las ganancias se mantienen (unseen-6 -5,3 nats por glifo, dibujos con mediana +0,013). Frente a v1, v2 está a la par en FE64 greedy (0,5177 frente a 0,5216) y por debajo de v1 RL (0,5497). No se han publicado resultados de benchmarks en la información disponible más allá de estas gráficas y tablas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 144,2 M de parámetros, los pesos en precisión completa ocupan aproximadamente 0,6 GB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el autor indica que en GPU es "mucho más rápido" que en CPU, sin especificar modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, dado el tamaño del checkpoint (0,6 GB de repositorio).
- Despliegue: CLI propio `generate.py` con soporte `--device cpu|cuda|auto`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU de 4 núcleos, entre 15 y 35 segundos por glifo con 3 glifos decodificados juntos, más la carga del modelo; listas de glifos más largas abaratan el coste por glifo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (FE64 greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FontGPT v2 | 144,2 M | 2.560 tokens | 0,5177 | other | Hugging Face |
| FontGPT v1.5 | no disponible | no disponible | 0,5003 | other | Hugging Face |
| FontGPT v1 | no disponible | no disponible | 0,5216 | other | Hugging Face |
| FontGPT v1 RL | no disponible | no disponible | 0,5497 | other | Hugging Face |

Las alternativas de la misma categoría (generación de glifos tipográficos) no están documentadas en la información disponible más allá de las versiones previas del propio autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre fuentes tipográficas, el estilo generado puede favorecer las convenciones de las familias incluidas en el corpus.
- Riesgo de alucinación: en este dominio se traduce en glifos con geometría incorrecta o ilegible; el presupuesto de tokens puede truncar dibujos (94 a 95 de 5.758 glifos en la evaluación), que puntúan 0.
- Limitaciones de contexto: ventana de 2.560 tokens, que solo admite glifos cuyos prompts caben en ella (5.898 de 6.014 en unseen-6 y 24.101 de 24.990 en pool); secuencias de hasta 16 glifos.
- Limitaciones de idioma: el modelo no procesa lenguaje natural; los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: licencia "other" no estándar; es imprescindible revisar los términos del autor antes de uso comercial o redistribución.
- Caveats para producción: el checkpoint publicado no incluye estado del optimizador; el formato de pesos es propio (`.pt`) y requiere el código del repositorio; la decodificación es determinista por defecto, pero el muestreo con temperatura introduce variabilidad; el rendimiento en CPU es lento (15-35 s por glifo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenzer0/fontgpt-v2
- Versión previa FontGPT v1.5: https://huggingface.co/tenzer0/fontgpt-v1.5
- Logo del modelo: https://huggingface.co/tenzer0/fontgpt-v2/resolve/main/assets/logo.png
- Gráfica FE64: https://huggingface.co/tenzer0/fontgpt-v2/resolve/main/assets/benchmark_fe64.png
- Gráfica Made-8: https://huggingface.co/tenzer0/fontgpt-v2/resolve/main/assets/benchmark_made8.png
- Gráfica Panel: https://huggingface.co/tenzer0/fontgpt-v2/resolve/main/assets/benchmark_panel.png
