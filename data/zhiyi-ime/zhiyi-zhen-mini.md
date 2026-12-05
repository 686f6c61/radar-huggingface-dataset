# zhiyi-ime/zhiyi-zhen-mini

## Resumen

Zhiyi Mini-E15M (zhen-mini-1203) es un modelo compacto de elección de palabras y composición de frases para métodos de entrada (IME) de chino e inglés, desarrollado por el proyecto Zhiyi IME. Está pensado para teclados de telefonía móvil: ocupa unos 12 MB, corre en CPU y resuelve tres tareas concretas: puntuar candidatos de palabra, componer frases completas a partir de sílabas tecleadas y predecir las siguientes palabras tras confirmar una.

La arquitectura es un encoder ModernBERT de 4 capas con anchura 256 que se ejecuta dos veces con los mismos pesos (encoder en bucle), leyendo 32 tokens de contexto sobre un vocabulario de 32.000 tokens. Los pesos están cuantizados a 4 bits y se complementa con una tabla de memoria n-grama hasheada compartida (250.007 filas × 64, almacenada como product quantization de 4 MB) que solo se consulta, sin coste de cómputo apreciable.

La novedad de la versión 1203 frente a 1201 es que el decodificador conserva su carácter de modelo de lenguaje (gracias a una "repetición de modelo de lenguaje" durante el entrenamiento conjunto) y se usa para reordenar las 8 frases del beam de composición. Esto mejora la primera frase correcta del 42,6% al 47,8% en texto web neutro y del 36,9% al 38,6% en chat, a cambio de duplicar aproximadamente el cómputo de composición. Es un modelo de vista previa: el IME Zhiyi todavía no lo integra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (4 capas, anchura 256) ejecutado dos veces con pesos compartidos (bucle) + decodificador de 2 capas + tabla n-grama hasheada |
| Parametros totales | 12.578.433 (12,9 MB en safetensors); ~15 M efectivos en la red que se ejecuta, ~31 M contando la tabla n-grama |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | 4 bits (matrices como bloques ggml Q4_0), 8 bits (variante `onnx/w4-dec8` con tabla de tokens del decodificador en 8 bits), tabla n-grama en PQ16 |
| Idiomas soportados | Chino (simplificado y tradicional), inglés, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de los pesos preentrenados de jhu-clsp/mmBERT-small. El encoder son 4 capas ModernBERT de anchura 256 que se aplican en dos pasadas con los mismos pesos (looped encoder), con una normalización específica del bucle (`loop_norm.0.weight`). Sobre él se monta una cabeza de elección de palabras y un decodificador de 2 capas que comparte el vocabulario de 32.000 tokens. La composición de frases no usa una cabeza separada: el decodificador dispone de un segundo vector de inicio y, al arrancar con él, lee las sílabas codificadas y escribe la frase token a token, restringiendo en cada paso los caracteres que permite la sílaba tecleada, de modo que la salida siempre es coherente con la entrada.

El entrenamiento consta de una etapa de modelo de lenguaje y una etapa conjunta. En 1203, cada paso de la etapa conjunta entrena también el decodificador sobre el texto de preentrenamiento (language-model replay), lo que recupera capacidad de modelo de lenguaje que 1201 había perdido: usado en solitario para elegir entre candidatos, el decodificador de 1203 acierta el 67,0% frente al 58% de 1201 (los pesos preentrenados puros dan 69,2%). Esa recuperación habilita el reordenado de las frases de composición mediante `log p(composición) + w · log P(modelo de lenguaje)`, con w = 1,0 para simplificado y 0,5 para tradicional.

## Capacidades

- Elección de palabras: una puntuación por candidato en chino simplificado e inglés, y en chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie y Quick.
- Composición de frases completas a partir de sílabas tecleadas: pinyin completo o iniciales, pinyin tradicional, Zhuyin con tonos y Jyutping (por ejemplo, `qu gong yuan san bu` produce `去公园散步`).
- Reordenado de las frases compuestas actuando como modelo de lenguaje (nuevo en 1203).
- Predicción de siguientes palabras tras confirmar un término, en chino simplificado o inglés según el modo, incluyendo caracteres sueltos cuando se solicitan.
- Completado de palabras chinas cuyos primeros caracteres ya están tecleados.
- Relleno de huecos en mitad del texto: con el cursor dentro, lee también el texto posterior.
- Soporte multilingüe limitado a chino, inglés y cantonés.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Teclados móviles con motor de predicción local: el modelo ocupa unos 12 MB y corre en CPU, por lo que puede integrarse en aplicaciones Android o iOS sin depender de la nube ni enviar pulsaciones a servidores externos.
- Elección de candidatos en IME de chino simplificado: puntúa cada candidato con una precisión del 93,32% en el conjunto neutro v2, adecuada para ordenar la lista de sugerencias que ve el usuario.
- Entrada de chino tradicional con múltiples métodos: cubre pinyin tradicional, Zhuyin, Jyutping, Cangjie y Quick con una sola red, lo que simplifica el mantenimiento de teclados para Taiwán, Hong Kong y comunidades cantohablantes.
- Composición de frases con pinyin por iniciales: convierte secuencias como `w m ming tian jian` en `我们明天见`, útil para usuarios que teclean rápido y omiten vocales.
- Predicción de siguiente palabra en aplicaciones de mensajería: tras confirmar un término propone las palabras siguientes, con lecturas del contexto de 32 tokens que cubren la frase en curso.
- Relleno de huecos en edición de texto: con el cursor en medio de una frase, completa la palabra o el carácter que falta leyendo también el texto posterior, útil en correctores y editores embebidos.
- Investigación en modelos de lenguaje ultracompactos: sirve como banco de pruebas para técnicas de encoder en bucle, cuantización a 4 bits y memoria n-grama hasheada en entornos con recursos muy limitados.

## Benchmarks y rendimiento

Datos publicados en la model card (PyTorch, tabla como PQ16, beam 8):

| Tarea | Metrica | 1203 | 1201 |
|---|---|---|---|
| Eleccion de palabras, neutro v2 | precision | 93,32% | 92,98% |
| Eleccion de palabras, neutro v3 | precision | 93,39% | 93,31% |
| Eleccion de palabras, neutro v4 | precision | 92,33% | 92,30% |
| Eleccion de palabras, neutro v5 | precision | 70,84% | 70,98% |
| Composicion, texto web neutro | primera frase correcta | 42,6% | 1201 no reportado |
| Composicion + reordenado, texto web neutro | primera frase correcta | 47,8% | — |
| Composicion, chat neutro (LCCC) | primera frase correcta | 36,9% | — |
| Composicion + reordenado, chat neutro | primera frase correcta | 38,6% | — |
| Composicion, pinyin simplificado largo | primera frase correcta | 50,3% | 50,9% |
| Composicion + reordenado, pinyin simplificado largo | primera frase correcta | 53,0% | — |
| Composicion, pinyin tradicional | primera frase correcta | 40,2% | 40,3% |
| Composicion + reordenado, pinyin tradicional | primera frase correcta | 43,3% | — |
| Composicion, Zhuyin | primera frase correcta | 69,5% | 68,5% |
| Composicion + reordenado, Zhuyin | primera frase correcta | 70,5% | — |
| Composicion, Jyutping | primera frase correcta | 37,3% | 35,9% |
| Composicion + reordenado, Jyutping | primera frase correcta | 39,4% | — |
| Decodificador solo como modelo de lenguaje | eleccion entre candidatos | 67,0% | ~58% |
| Siguientes palabras, chino | top-1 / top-2 | 10,6% / 20,9% | 11,2% / 21,6% |
| Siguientes palabras, ingles | top-1 / top-2 | 19,4% / 36,5% | 19,9% / 37,1% |
| Siguientes palabras, chino en mitad de texto | top-1 / top-2 | 12,1% / 24,7% | 13,5% / 26,0% |
| Composicion con caracteres raros | acierto | 12,9% / 13,3% | 17,1% / 19,2% |

En cuantización a 4 bits la composición pierde entre 3 y 5 puntos de frases completas; la elección de palabras y las siguientes palabras pierden mucho menos.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo completo ocupa unos 12 MB en disco y puede residir en memoria RAM de cualquier dispositivo.
- GPU recomendadas: no aplica; está diseñado para CPU. Puede ejecutarse en cualquier GPU moderna sin aprovecharla.
- Cabe en cualquier GPU de consumo, pero también en teléfonos de gama baja, Raspberry Pi y navegadores mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (formato principal), PyTorch con safetensors, y ejecución en CPU con 4 hilos.
- Latencia y throughput publicados: 22,6 ms por fila de texto web neutro con `compose_lm` (composición más reordenado) frente a 13,2 ms solo con composición, con 4 hilos de CPU. El coste por fila es de 1.670 millones de multiply-adds (0,90 mil millones para escribir las frases y 0,77 mil millones para reordenarlas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Mini-E15M (zhen-mini-1203) | ~15 M efectivos (31 M con tabla) | 32 tokens | Eleccion de palabras y composicion para IME | Apache 2.0 | Hugging Face, ONNX y safetensors |
| zhen-mini-1201 | ~15 M efectivos | 32 tokens | Igual, sin reordenado por modelo de lenguaje | Apache 2.0 | Historial del mismo repositorio |
| jhu-clsp/mmBERT-small | No disponible | No disponible | Modelo base multilingue | No disponible | Hugging Face |

No se dispone de datos publicados de otros modelos de IME comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vista previa: el IME Zhiyi todavía no lo integra, por lo que su comportamiento en producción no está validado.
- Contexto muy corto: solo 32 tokens, insuficiente para documentos largos o conversaciones con mucho historial.
- La predicción de siguientes palabras es modesta (10,6% top-1 en chino y 19,4% en inglés) y empeora ligeramente respecto a 1201.
- El acierto con caracteres raros en composición cae al 12,9-13,3%, frente al 17,1-19,2% de 1201.
- La cuantización a 4 bits reduce la precisión de composición entre 3 y 5 puntos; para producción conviene evaluar la variante `onnx/w4-dec8`.
- El reordenado duplica el cómputo de composición, lo que puede ser relevante en dispositivos muy limitados.
- Cobertura lingüística restringida a chino, inglés y cantonés; no soporta otras lenguas.
- Riesgo de sesgos y alucinaciones inherente a los modelos de lenguaje, aunque el alcance limitado a tareas de IME reduce la superficie de exposición.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini
- Repositorio del IME Zhiyi: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release del predecesor 1116: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-zhen-mini-next-preview-1116
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
