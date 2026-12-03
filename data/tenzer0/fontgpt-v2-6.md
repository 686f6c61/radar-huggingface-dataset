# tenzer0/fontgpt-v2.6

## Resumen

FontGPT v2.6 es un modelo transformer decoder-only de 164,3 millones de parámetros especializado en la generación de glifos tipográficos. Lo desarrolla el autor independiente tenzer0 y resuelve un problema muy concreto: dado un conjunto reducido de glifos de referencia extraídos de una fuente TTF u OTF, el modelo dibuja los glifos restantes manteniendo el estilo de la tipografía original. No es un modelo de lenguaje general, sino un generador de trazos vectoriales entrenado específicamente sobre contornos de fuentes.

La innovación principal respecto a la versión anterior (v2.5) es el retorno a un tokenizador de tipo pen-walk: el modelo "camina" sobre una rejilla de 1/128 em, levantando y bajando el bolígrafo, y cierra cada contorno que dibuja. Incorpora una tabla de merge nueva, un token de salto para desplazamientos con el bolígrafo levantado y un embedding rotatorio sobre la posición del bolígrafo. La arquitectura consta de 18 capas y se entrenó con aproximadamente 10.300 millones de tokens repartidos en 22 bancos de datos.

El repositorio incluye cuatro conjuntos de pesos: los pesos finales en bruto, un checkpoint tras aprendizaje por refuerzo con recompensa de forma renderizada, un "soup" (promedio de fine-tunes) y un checkpoint RL sobre ese soup. Es relevante para quienes trabajan en generación automática de tipografías, aumentación de fuentes y pipelines de diseño tipográfico, donde el modelo ofrece una alternativa entrenada específicamente frente a enfoques genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con pen-walk tokenizer, 18 capas, residual mixer Violetto, embedding rotatorio sobre la posición del bolígrafo |
| Parametros totales | 164,3 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje natural; opera sobre glifos y caracteres Unicode) |
| Licencia | other (licencia personalizada, ver limitaciones) |
| Formato de pesos | .pt (PyTorch); salidas en PNG, SVG y TTF opcional |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 18 capas y 164,3 millones de parámetros que genera secuencias de movimientos de bolígrafo sobre una rejilla de 1/128 em. Cada glifo se representa como una secuencia de trazos poligonales (no curvas Bézier): el modelo levanta y baja el bolígrafo, se desplaza con un token de salto específico para movimientos en alto y cierra cada contorno. La decodificación puede ser determinista (toma el token más probable y termina el glifo en su marcador de avance de un punto) o estocástica con temperatura y semilla. El entrenamiento utilizó aproximadamente 10.300 millones de tokens distribuidos en 22 bancos de datos, la misma escala que v2.5. Se eliminaron 410.068 glifos basura (logotipos de fundición repetidos y sellos de texto, sobre todo dígitos y puntuación) para corregir el fallo de v2.5 en esas categorías.

El checkpoint RL (`fontgpt_v2.6_rl_ckpt1.pt`) se obtuvo tras 20 lotes de entrenamiento con una recompensa basada en la forma renderizada, fusionando tres ejecuciones independientes y mezclando un 45% desde v2.6. El "soup" (`fontgpt_v2.6_soupx.pt`) es el promedio uniforme de v2.6 y la media de tres fine-tunes cortos sobre bancos de fuentes diseñadas. Los pesos finales en bruto corresponden al paso 72.100; el EMA y la mezcla tardía de la ejecución dieron lecturas dentro del ruido respecto a esos pesos.

## Capacidades

- Generación de glifos tipográficos a partir de un conjunto reducido de glifos de referencia de una fuente TTF u OTF.
- Dibujo de contornos poligonales cerrados sobre una rejilla de 1/128 em, con control de levantamiento y descenso del bolígrafo.
- Transferencia de estilo: a partir de referencias variadas (por defecto "Hoag") infiere el estilo de la fuente y dibuja caracteres no vistos.
- Generación de dígitos, puntuación y símbolos con rendimiento sustancialmente mejorado respecto a v2.5.
- Exportación a SVG por glifo, hoja de espécimen PNG y fuente TTF completa opcional.
- Tres modos de decodificación: `stop` (por defecto), `greedy` y `wmed` (dirección más probable con longitud mediana), además de muestreo con temperatura.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades multilingües en el sentido de modelos de lenguaje.

## Casos de uso

- Completado de fuentes incompletas: dada una fuente con solo unos pocos glifos dibujados, el modelo genera el resto del alfabeto manteniendo el estilo, útil para tipógrafos que trabajan con sets parciales.
- Aumentación de familias tipográficas: a partir de una fuente existente se pueden generar variantes de glifos para pesos o estilos adicionales, reduciendo el trabajo manual de dibujo.
- Prototipado rápido de tipografías: el CLI permite pasar de una referencia TTF a una fuente TTF completa (`--ttf`) en una sola ejecución, acelerando la exploración de estilos.
- Generación de glifos para scripts o símbolos poco cubiertos: el modelo maneja dígitos, puntuación y símbolos, lo que permite completar fuentes con cobertura limitada en esas categorías.
- Investigación en generación de formas vectoriales: el enfoque pen-walk con rejilla de 1/128 em y el token de salto son un banco de pruebas para modelos autoregresivos sobre geometría discreta.
- Evaluación de técnicas de RL sobre generación de formas: el checkpoint RL con recompensa de forma renderizada sirve como referencia para estudiar cómo el RL mejora estilos inusuales y reduce la copia de glifos de referencia.
- Integración en pipelines de diseño automatizado: la salida SVG por glifo y la fuente TTF permiten insertar el modelo en flujos de generación de assets tipográficos.

## Benchmarks y rendimiento

Los datos de la model card corresponden a métricas internas del autor (puntuaciones de dibujo sobre conjuntos de fuentes retenidas), no a benchmarks estándar de NLP.

| Prueba | v2.6 | v2.5 | v2 | SoupX | RL ckpt1 |
|---|---|---|---|---|---|
| FE64 (64 fuentes retenidas, decode por defecto) | 0,5494 | 0,4216 | 0,5275 | 0,5593 | 0,5657 |
| Dígitos | 0,5449 | 0,0302 | no disponible | no disponible | no disponible |
| Puntuación y símbolos | 0,4098 | 0,2281 | no disponible | no disponible | no disponible |
| Made-8 (8 fuentes de estilos inusuales) | 0,4738 | 0,3711 | no disponible | 0,4906 | 0,5151 |
| Panel | 0,3787 | no disponible | no disponible | 0,3875 | no disponible |
| Glifos que no terminan (FE64) | 2,6% | no disponible | no disponible | no disponible | no disponible |

El checkpoint RL mejora los tres conjuntos de prueba (Made-8 0,5151 frente a 0,4738 de v2.6; FE64 0,5657 frente a 0,5494) y, según el autor, copia los glifos de referencia la mitad de veces. El soup mejora Made-8 (0,4906), FE64 (0,5593) y panel (0,3875) respecto a v2.6, a costa de entre 1,0 y 2,3 nats por glifo más en modo teacher-forced.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 164,3 millones de parámetros en punto flotante de 32 bits el modelo ocupa del orden de 0,66 GB en pesos, más overhead de activaciones y del decodificador.
- El CLI fue probado con Python 3.12 y PyTorch 2.15 en CPU; soporta `--device cpu|cuda|auto`.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer con suficiente VRAM para los pesos y el lote debería poder ejecutarlo, aunque no se publican cifras de latencia ni throughput.
- Cabe en GPU consumer: sí, por tamaño de parámetros, aunque no se especifican modelos concretos ni requisitos mínimos.
- Opciones de despliegue: CLI propio (`generate.py`) con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FontGPT v2.6 | 164,3 M | Pen-walk autoregresivo sobre rejilla 1/128 em | no disponible | other | Hugging Face (tenzer0/fontgpt-v2.6) |
| FontGPT v2.5 | no disponible | Tokens Bézier | no disponible | other | Hugging Face (tenzer0/fontgpt-v2.5) |
| FontGPT v1 | no disponible | Pen-walk | no disponible | other | no disponible en la información |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo no es un modelo de lenguaje: no procesa texto, no responde preguntas y no tiene capacidades de razonamiento, código ni matemáticas.
- Los contornos generados son polígonos sobre una rejilla de 1/128 em, no curvas Bézier, lo que puede limitar la calidad en glifos que requieren curvas suaves.
- El 2,6% de los dibujos en FE64 no terminan correctamente; el decodificador por defecto conserva el glifo hasta su último contorno cerrado, pero puede producir formas incompletas.
- El checkpoint RL copia glifos de referencia aproximadamente la mitad de veces que v2.6, lo que puede ser indeseable si se busca originalidad estilística.
- La licencia es "other" (personalizada); no se detallan en la información disponible las restricciones para uso comercial, por lo que debe consultarse el archivo de licencia del repositorio antes de usarlo en producción.
- No se publican datos sobre sesgos, idiomas soportados ni comportamiento en dominios fuera de la tipografía.
- El modelo se distribuye únicamente en formato PyTorch (.pt); no hay versiones cuantizadas ni compatibles con runtimes de inferencia estándar.
- El repositorio tiene 237 descargas y 0 likes, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenzer0/fontgpt-v2.6
- Versión anterior (v2.5): https://huggingface.co/tenzer0/fontgpt-v2.5
