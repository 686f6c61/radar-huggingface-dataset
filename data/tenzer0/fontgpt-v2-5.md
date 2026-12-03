# tenzer0/fontgpt-v2.5

## Resumen

FontGPT v2.5 es un modelo generativo de tipografías desarrollado por el usuario independiente tenzer0. Se trata de un transformer decoder-only de 168,6 millones de parámetros que dibuja glifos de fuentes como contornos Bézier: a partir de unas pocas letras de referencia extraídas de un archivo TTF u OTF, genera el resto de caracteres en el mismo estilo. El modelo es el sucesor de fontgpt v2 y emplea los pesos EMA finales del entrenamiento denominado `v3`, en el paso 72.600.

El modelo aborda un problema muy concreto del diseño tipográfico y de la automatización de fuentes: completar conjuntos de glifos coherentes estilísticamente sin intervención manual. Frente a aproximaciones basadas en imágenes o en píxeles, FontGPT opera directamente sobre la representación vectorial (contornos Bézier), lo que permite exportar los resultados a SVG y a TTF. Su tokenizador estructurado `outline2` trabaja sobre una rejilla de 1/128 em y cubre el rango completo de coordenadas.

Es relevante ahora por su enfoque especializado y ligero: con menos de 200 millones de parámetros se ejecuta en CPU, y su pipeline de inferencia (lectura de referencias, decodificación con restricciones gramaticales y escritura de PNG, SVG y TTF) está empaquetado en un CLI reproducible. No obstante, esta versión presenta regresiones documentadas en dígitos y puntuación respecto a v2, que el autor reconoce y corrige en v2.6.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con skips U-Net, attention gates, embedding de etiqueta de carácter y una capa de cross-attention |
| Parámetros totales | 168,6 M (18 capas, anchura 768) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.560 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica como modelo de lenguaje; el tokenizador cubre ASCII `!` a `~` |
| Licencia | other |
| Formato de pesos | `.pt` (PyTorch), con `config.json` y código de inferencia en el repo |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 18 capas y anchura 768, con 12 cabezas de consulta y 3 cabezas clave/valor (atención agrupada), activación SwiGLU, conexiones residuales tipo U-Net, puertas de atención, un embedding de etiqueta de carácter y una única capa de cross-attention. La ventana de contexto es de 2.560 tokens y el vocabulario de 3.714 tokens. El tokenizador estructurado `outline2` emplea una rejilla de 1/128 em con rango completo de coordenadas y sin fusiones de tokens aprendidas; sus IDs son incompatibles con los de v2.

El entrenamiento se extendió 72.600 pasos con un presupuesto nominal de 142.400 tokens por paso, lo que equivale a unos 10,3 mil millones de tokens. Se usó decaimiento lineal de la tasa de aprendizaje en el 60 % final, NorMuon para los parámetros matriciales y AdamW para el resto, con un decaimiento EMA de 0,9995. El corpus comprende 361.334 fuentes en el manifiesto, distribuidas en 22 bancos de contornos, excluyendo copias cercanas de las fuentes de evaluación. La mayoría de las secuencias de entrenamiento colocan primero las letras de referencia. La decodificación incorpora un decoder con restricciones gramaticales por lotes y un modo de decodificación por mediana (por defecto) que toma la mediana de la distribución de coordenadas dentro del rol estructural elegido, usando la predicción superior para el resto de tokens.

## Capacidades

- Generación de glifos vectoriales como contornos Bézier a partir de referencias de una fuente TTF u OTF.
- Transferencia de estilo tipográfico: con referencias variadas (por defecto `Hoag`) infiere el estilo y dibuja los caracteres solicitados.
- Exportación a PNG (espécimen), SVG por glifo (`U+XXXX.svg`) y TTF opcional (`--ttf`).
- Decodificación configurable: mediana (por defecto), greedy, muestreo con temperatura y semilla para reproducibilidad.
- Decodificación con restricciones gramaticales que respeta la estructura del contorno.
- Ejecución en CPU, CUDA o selección automática de dispositivo, con soporte de procesamiento por lotes.
- Comparación opcional con los glifos originales de la fuente de entrada (`--compare`).
- Cobertura limitada al rango ASCII imprimible (`!` a `~`); sin acentos ni otros alfabetos.

## Casos de uso

- Completar conjuntos de glifos para fuentes en desarrollo: dado un TTF con unas pocas letras dibujadas, el modelo genera el resto en el mismo estilo y exporta SVG y TTF para revisión del diseñador.
- Prototipado rápido de tipografías: generar un espécimen PNG y comparar con los glifos originales permite iterar sobre el estilo antes de invertir tiempo en el dibujo manual.
- Automatización de pipelines de fuentes: el CLI y los scripts de `code/` permiten integrar la generación de glifos en flujos de compilación tipográfica, con salida determinista mediante `--seed`.
- Generación de variantes estilísticas: usar distintos conjuntos de referencias (`--refs`) para explorar cómo se interpreta el estilo y producir alternativas de un mismo alfabeto.
- Docencia y experimentación en tipografía computacional: el modelo es ligero (168,6 M de parámetros) y se ejecuta en CPU, lo que facilita su uso en entornos sin GPU para estudiar representaciones vectoriales de glifos.
- Investigación en generación de estructuras vectoriales: el tokenizador `outline2` y el decoder con restricciones gramaticales sirven como base para experimentos con representaciones estructuradas de contornos.
- Reconstrucción de fuentes incompletas: a partir de referencias disponibles en una fuente parcial, generar los caracteres ausentes para evaluar la coherencia del conjunto.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card, medidos como IoU de forma estricta (sin alineación de posición) sobre 5.758 glifos objetivo de 64 fuentes reservadas, con cuatro referencias:

| Strict mean shape IoU, cuatro referencias | v1.5 | v2 | v2.5 | v2.5 vs v2 |
|---|---:|---:|---:|---:|
| Greedy | 0,5003 | 0,5177 | 0,4107 | −0,1069 |
| Mediana (por defecto) | 0,5109 | 0,5275 | 0,4216 | −0,1059 |

El autor indica que, con cuatro referencias, v2.5 mejora en letras pero pierde terreno en dígitos y símbolos. Con hasta 12 glifos de referencia por objetivo se recupera buena parte de la diferencia global. En el conjunto completo de glifos (FE64), la mediana cae de 0,5275 en v2 a 0,4216 en v2.5; el 95 % de los dígitos y el 59 % de la puntuación bajo decodificación greedy no terminan y dibujan un contorno repetido tipo marca de agua. No se han publicado resultados de benchmarks en la información disponible más allá de estos.

## Requisitos de hardware

- Inferencia en CPU viable: el autor probó el CLI con Python 3.12 y PyTorch 2.15 en CPU.
- VRAM estimada: no disponible; con 168,6 M de parámetros en FP32 el peso ronda los 0,7 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte CUDA puede usarse mediante `--device cuda`, y el modelo también funciona sin GPU.
- Cabe en GPU consumer: sí, por tamaño (menos de 1 GB de pesos), aunque no hay cifras oficiales de VRAM.
- Opciones de despliegue: el repositorio incluye `generate.py` como CLI de inferencia y el código del modelo en `code/`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FontGPT v2.5 | 168,6 M | 2.560 tokens | Generación de glifos Bézier | other | Hugging Face |
| FontGPT v2 | No disponible | No disponible | Generación de glifos Bézier (tokenizador previo) | other | Hugging Face |
| FontGPT v2.6 | No disponible | No disponible | Corrige la regresión en dígitos y puntuación de v2.5 | other | Hugging Face |
| FontGPT v1.5 | No disponible | No disponible | Generación de glifos Bézier (versión previa) | other | Hugging Face |

No se dispone de datos de otros modelos comparables fuera de la familia FontGPT en la información proporcionada.

## Limitaciones y advertencias

- Los dígitos y la puntuación pueden convertirse en contornos repetidos tipo marca de agua; el autor recomienda usar v2 si se necesitan glifos no alfabéticos fiables, y señala que v2.6 corrige este problema.
- El tokenizador solo cubre ASCII `!` a `~`: no hay caracteres acentuados ni otros alfabetos, lo que limita su uso en tipografías para lenguas con diacríticos.
- Los glifos complejos pueden agotar el presupuesto de decodificación (900 tokens por glifo por defecto); los conjuntos de referencias largos deben dejar espacio en la ventana de 2.560 tokens. El CLI marca las salidas incompletas o limitadas por presupuesto.
- Las fuentes variables se leen en su instancia por defecto.
- Los glifos se generan individualmente; no hay generación conjunta del conjunto (la model card se interrumpe en este punto).
- Licencia "other": no se detallan las condiciones de uso comercial en la información disponible; debe consultarse el repositorio antes de usarlo en producción.
- Riesgo de resultados estilísticamente incoherentes con referencias poco variadas; el autor recomienda letras de referencia diversas.
- El modelo no es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenzer0/fontgpt-v2.5
- Versión anterior v2: https://huggingface.co/tenzer0/fontgpt-v2
- Versión posterior v2.6: https://huggingface.co/tenzer0/fontgpt-v2.6
