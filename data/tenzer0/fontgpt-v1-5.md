# tenzer0/fontgpt-v1.5

## Resumen

FontGPT v1.5 es un modelo de lenguaje autoregresivo de 179,7 millones de parámetros, desarrollado por el usuario tenzer0, especializado en la generación de glifos tipográficos. A partir de un TTF u OTF y de una pequeña muestra de referencia (por defecto los caracteres H, o, a y g), el modelo dibuja el resto de glifos del alfabeto en el mismo estilo, produciendo contornos Bézier que se pueden exportar a SVG o directamente a una fuente TTF funcional.

Se trata de un transformer decoder-only de 16 capas y anchura 768, con atención multi-query (12 cabezas de consulta y 3 de clave/valor), MLP SwiGLU, conexiones U-Net, puertas de atención y tres tablas de embedding de valor. La innovación principal es su tokenizador nativo, denominado outline2, que representa cada glifo como contornos de segmentos lineales y cúbicos sobre una rejilla de 1/128 em, con nodos como pasos relativos y los manejadores de cada curva codificados como ángulo y bin de tensión. El vocabulario resultante es de 1.085 tokens y la longitud de bloque es de 2.560 tokens, suficiente para hasta 16 glifos de una misma fuente.

La relevancia del modelo radica en su aplicación vertical: la generación y completado de fuentes tipográficas es una tarea costosa y muy especializada, y este modelo demuestra que un transformer de tamaño moderado puede aproximarse a la calidad de copiar la fuente de entrenamiento más parecida en glifos no vistos. Es una versión de preentrenamiento rápida, según el propio autor, no un lanzamiento pulido, y sirve como base para versiones posteriores (v2) y como referencia para quien quiera experimentar con generación de geometría vectorial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención multi-query, SwiGLU, conexiones U-Net y puertas de atención |
| Parametros totales | 179,7 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.560 tokens (bloque), hasta 16 glifos por secuencia |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, formato .pt) |
| Idiomas soportados | no disponible (el modelo opera sobre glifos, no sobre texto) |
| Licencia | other (licencia personalizada, ver limitaciones) |
| Formato de pesos | PyTorch (.pt), sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 16 capas con anchura 768, 12 cabezas de consulta y 3 cabezas de clave/valor (atención multi-query), MLP SwiGLU, conexiones de salto tipo U-Net, puertas de atención y tres tablas de embedding de valor. El tokenizador outline2 codifica cada glifo como una secuencia de contornos compuestos por segmentos lineales y cúbicos sobre una rejilla de 1/128 em; los nodos se expresan como pasos relativos y los manejadores de cada curva como un ángulo más un bin de tensión. Cada glifo de la secuencia va condicionado por su carácter, lo que permite mostrar referencias y pedir glifos nuevos en la misma generación.

El entrenamiento utilizó 12 bancos de datos y aproximadamente 1.700 millones de tokens, con una tasa de aprendizaje constante hasta el paso 9.800 y decaimiento lineal a cero durante 2.250 pasos adicionales (el cooldown aportó la mayor parte de la ganancia final). Los pesos publicados corresponden al paso 12.050, sin EMA ni estado del optimizador. La pérdida final de test es de 1,694 nats por token sobre glifos retenidos de las fuentes de entrenamiento. No se documenta uso de RLHF ni DPO; existe una variante v1 RL separada, pero no forma parte de este lanzamiento.

## Capacidades

- Generación de glifos tipográficos como contornos Bézier a partir de una muestra de referencia de la misma fuente.
- Lectura directa de fuentes TTF y OTF y escritura de SVG (contornos Bézier, eje y hacia abajo, línea base en y = 0) y de una fuente TTF completa.
- Cierre garantizado de contornos: a diferencia de v1, todo contorno generado por outline2 se cierra por construcción.
- Decodificación determinista en dos modos: greedy (token más probable en cada posición) y median (token más probable salvo en coordenadas y tensiones, donde toma la mediana de la distribución).
- Muestreo con temperatura (por defecto 0,8) y semilla configurable para resultados reproducibles.
- Presupuesto de tokens por glifo configurable (por defecto 900) y decodificación por lotes de varios glifos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido habitual: es un modelo de dominio específico para geometría vectorial de fuentes.

## Casos de uso

- Completado de fuentes en producción: dado un TTF con un subconjunto de glifos dibujados, el modelo genera el resto del alfabeto en el mismo estilo y lo exporta como TTF listo para revisión, reduciendo el trabajo manual de un diseñador tipográfico.
- Prototipado rápido de tipografías: un diseñador dibuja cuatro glifos de referencia (H, o, a, g) y obtiene en segundos una propuesta completa del alfabeto para iterar sobre ella antes de refinar los trazos a mano.
- Exploración de estilos: con `--temperature` y `--seed` se pueden generar variantes estocásticas del mismo conjunto de glifos, útiles para explorar direcciones de diseño antes de fijar una.
- Generación de fuentes para sistemas de diseño internos: empresas con una tipografía corporativa parcial pueden completar caracteres ausentes (por ejemplo, acentos o símbolos) manteniendo la coherencia visual, dado que el modelo condiciona cada glifo a su carácter.
- Investigación en generación de geometría vectorial: el par tokenizador outline2 más modelo sirve como banco de pruebas reproducible (decodificación determinista y métricas de IoU de forma) para experimentos con representaciones de curvas.
- Docencia y demostraciones de tipografía computacional: el CLI genera una lámina de espécimen (`specimen.png`) con referencias, glifos dibujados y comparación con los originales, adecuada para explicar el proceso de diseño asistido.
- Automatización de pruebas de fuentes: el modelo puede usarse para generar glifos de relleno en pipelines de CI de fuentes, verificando que el formateo, la conversión a TTF y la validación de contornos funcionan sin intervención manual.

## Benchmarks y rendimiento

Evaluación sobre 64 fuentes retenidas (familias nunca vistas en entrenamiento), 5.758 glifos, referencias H, o, a, g, con IoU de forma sin alineación de posición:

| Configuración | IoU de forma |
|---|---|
| v1.5, `--decode greedy` | 0,500 |
| v1.5, `--decode median` (por defecto) | 0,511 |
| v1.5, consenso de 8 muestras a temperatura 0,6 | 0,510 |
| Línea base: copiar la fuente de entrenamiento con mejor coincidencia en H o a g | 0,504 |
| fontgpt v1 (referencia) | 0,5216 greedy |
| fontgpt v1 RL (referencia) | 0,5497 |

En los 5.564 glifos cubiertos por la línea base de copia, la decodificación greedy empata (0,505 frente a 0,504) y la mediana supera a la copia en 0,012. En el conjunto FE64, solo 95 de 5.758 dibujos fallan al terminar (v1: 290). La pérdida final de test es de 1,694 nats por token; el autor advierte que las pérdidas en nats no son comparables entre v1 (recorrido de pluma) y v1.5 (outline2), porque representan el mismo glifo con secuencias de tokens y rejillas distintas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 179,7 millones de parámetros; en punto flotante de 32 bits ocupa aproximadamente 0,7 GB de pesos, más overhead de activaciones y del decodificador con máscara gramatical. Cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; el autor indica que en GPU es "mucho más rápido" que en CPU, sin cifras concretas. Una RTX 3060, RTX 4090 o A100 son válidas.
- CPU: el autor reporta entre 15 y 25 segundos por glifo en 6 núcleos de CPU, más el tiempo de carga del modelo. La decodificación por lotes reduce el coste por glifo al aumentar la lista de `--glyphs`.
- Opciones de despliegue: el repositorio incluye un CLI propio (`generate.py`) con dependencias torch, numpy, numba, fonttools, skia-pathops, pillow y huggingface_hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos en GGUF ni safetensors, estos motores no son aplicables directamente.
- Latencia y throughput: no se publican cifras de throughput; la única referencia es la velocidad en CPU indicada arriba.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fontgpt v1.5 | 179,7 M | 2.560 tokens (16 glifos) | Generación de glifos Bézier | other | Hugging Face, pesos .pt |
| fontgpt v1 | no disponible en la información | no disponible | Generación de glifos (recorrido de pluma) | no disponible | Hugging Face |
| fontgpt v1 RL | no disponible en la información | no disponible | Generación de glifos con RL | no disponible | Hugging Face |
| fontgpt v2 | no disponible en la información | no disponible | Generación de glifos (mejora sobre v1.5) | no disponible | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- El propio autor califica el lanzamiento como un preentrenamiento rápido, no una versión pulida; los resultados deben tratarse como preliminares.
- Calidad limitada: en fuentes no vistas, el modelo dibuja aproximadamente igual que copiar la fuente de entrenamiento más parecida (IoU 0,511 frente a 0,504), y es peor que v1 en decodificación greedy (0,500 frente a 0,5216).
- Riesgo de alucinación geométrica: los contornos generados pueden no corresponder al carácter solicitado o presentar proporciones incorrectas; se recomienda revisión humana antes de usar la fuente en producción.
- Dependencia de las referencias: el modelo necesita glifos de referencia existentes y con contornos en la fuente de entrada; si faltan o son atípicos, la calidad cae.
- Ámbito restringido: no es un modelo de texto; no procesa lenguaje natural, no soporta tool calling ni agentes, y sus capacidades multilingües no están definidas (opera sobre glifos, no sobre idiomas).
- Licencia "other": no se detallan los términos en la información disponible; es imprescindible revisar el texto completo de la licencia antes de cualquier uso comercial.
- Pesos en formato .pt crudo, sin EMA ni estado del optimizador, lo que limita su uso con herramientas estándar de despliegue (vLLM, llama.cpp, Ollama, TGI).
- Los números de benchmark pueden variar hasta 0,003 al redecodificar con un tamaño de lote distinto, según el autor.
- No se documentan sesgos demográficos ni de otro tipo, al no tratar el modelo datos textuales ni personas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenzer0/fontgpt-v1.5
- fontgpt v1: https://huggingface.co/tenzer0/fontgpt-v1
- fontgpt v2: https://huggingface.co/tenzer0/fontgpt-v2
- Logo del modelo: https://huggingface.co/tenzer0/fontgpt-v1.5/resolve/main/assets/logo.png
- Gráfica FE64: https://huggingface.co/tenzer0/fontgpt-v1.5/resolve/main/assets/benchmark_fe64.png
- Gráfica Made-8: https://huggingface.co/tenzer0/fontgpt-v1.5/resolve/main/assets/benchmark_made8.png
- Gráfica del panel: https://huggingface.co/tenzer0/fontgpt-v1.5/resolve/main/assets/benchmark_panel.png
- Pérdida de entrenamiento: https://huggingface.co/tenzer0/fontgpt-v1.5/resolve/main/assets/training_loss.png
