# TristanWong/lwc-ncars

## Resumen

lwc-ncars es un conjunto de cabezas convolucionales de clasificación entrenadas sobre el conjunto de datos Prophesee N-Cars, un benchmark de visión por eventos con cámara de eventos. El repositorio forma parte del trabajo "Learning Without Clocks: Tie Invariance and the State Cost of Event Order" (arXiv:2610.37823), de Han Wang, Yiling Ma, Jingyuan Bao, Wanjia Huang, Juntao Wu, Saiao Zhou y Yuman Nie, publicado bajo el identificador de autor TristanWong.

El modelo no es un modelo de lenguaje ni un transformer generativo: es un clasificador binario (coche frente a fondo) que opera sobre mapas de características de eventos de forma `[batch, 32, 32, 32]` y devuelve logits de dos clases. Incluye seis checkpoints (tres semillas para la representación ADD y tres para la representación CFE dirigida), lo que permite reproducir los resultados del artículo mediante ensembles de tres semillas.

Su relevancia es de investigación: ilustra el enfoque "learning without clocks" (aprendizaje sin relojes) para procesar flujos de eventos sin marcas temporales explícitas, un problema abierto en visión por eventos. El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño es de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales (cabezas convolucionales) sobre representaciones de eventos ADD y CFE dirigida |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de `[batch, 32, 32, 32]`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repositorio; la tarea es de clasificación de imágenes, no de texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), con manifiesto `CHECKPOINT_MANIFEST.json` y verificación SHA-256 |

## Arquitectura y entrenamiento

El modelo consiste en cabezas convolucionales que reciben un mapa de características de 32 canales espaciales de 32x32 píxeles y producen dos logits de clase (coche o fondo). Las dos representaciones de entrada evaluadas son ADD (representación aditiva) y CFE dirigida (representación de eventos dirigida). El artículo propone "aprendizaje sin relojes" con invarianza de empate y un análisis del coste de estado del orden de los eventos, es decir, cómo procesar flujos de eventos de cámara sin depender de marcas temporales explícitas.

Se incluyen tres semillas por representación (seis checkpoints en total). No se detallan en la información disponible el número de tokens o eventos de entrenamiento, la composición del dataset ni si se empleó RLHF/DPO (no aplica a un clasificador de visión). El repositorio no incluye grabaciones crudas ni etiquetas individuales de evaluación; la reproducción de resultados requiere el conjunto de datos original y el protocolo de evaluación del proyecto.

## Capacidades

- Clasificación binaria de clips de cámara de eventos en dos clases: coche y fondo.
- Procesamiento de mapas de características de eventos de forma fija `[batch, 32, 32, 32]` en orden channels-first.
- Dos variantes de representación de entrada: ADD (aditiva) y CFE dirigida.
- Ensembles de tres semillas por variante para mejorar la precisión.
- Inferencia en CPU y GPU mediante PyTorch.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de vehículos en flujos de cámara de eventos: el modelo recibe mapas de características de 32x32x32 generados por un codificador de eventos y devuelve la probabilidad de coche frente a fondo, útil en pipelines de detección de tráfico con sensores de eventos.
- Investigación en visión por eventos sin relojes: sirve como línea base reproducible para comparar representaciones ADD frente a CFE dirigida en el benchmark N-Cars.
- Validación de representaciones de eventos: los seis checkpoints permiten medir la varianza entre semillas y el efecto de la representación de entrada en la precisión final.
- Sistemas de bajo consumo en robótica o automoción: al ser cabezas convolucionales pequeñas sobre entradas de 32x32x32, pueden integrarse en dispositivos con recursos limitados una vez convertidas a formatos de inferencia ligeros.
- Reproducción de resultados académicos: el manifiesto con checksums SHA-256 y el cargador del proyecto permiten verificar la integridad de los pesos y reproducir los ensembles reportados.
- Prototipado de clasificadores de eventos en entornos de investigación: la API de PyTorch y el ejemplo de inferencia sintética en CPU facilitan pruebas de integración antes de desplegar sobre datos reales.

## Benchmarks y rendimiento

| Modelo / variante | Precision | Aciertos / total |
|---|---|---|
| Ensemble dirigido CFE (3 semillas) | 94.42% | 8,127 de 8,607 clips |
| Ensemble aditivo ADD (3 semillas) | 93.89% | no disponible |

No se han publicado en la información disponible resultados adicionales de benchmarks (por ejemplo, por semilla individual o frente a otros modelos del estado del arte).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el ejemplo de la model card ejecuta una entrada sintética `[1, 32, 32, 32]` en CPU, lo que sugiere requisitos muy bajos para una sola cabeza.
- GPU recomendadas: no disponible; al tratarse de cabezas convolucionales pequeñas, cualquier GPU con PyTorch es suficiente, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo con soporte PyTorch, aunque no se aportan cifras de memoria.
- Opciones de despliegue: PyTorch (cargador `lwc.pretrained.loader`), con descarga vía `huggingface_hub`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de la misma categoría (clasificadores de eventos sobre N-Cars) con parámetros, contexto, rendimiento o licencia que permitan una comparativa rigurosa. Los resultados del propio artículo (94.42% para el ensemble dirigido y 93.89% para el aditivo) son los únicos datos de rendimiento disponibles, sin referencias externas.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue productivo.
- Sesgos conocidos: no disponibles; al entrenarse sobre N-Cars, el modelo está especializado en esa distribución de escenas y condiciones de captura.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: la entrada es fija (`[batch, 32, 32, 32]`) y no admite variaciones de resolución sin el codificador de eventos correspondiente; la etiqueta de idioma "en" no implica capacidades lingüísticas.
- Restricciones de licencia para uso comercial: no disponible.
- Caveats para producción: el repositorio no incluye grabaciones crudas ni etiquetas de evaluación; reproducir los resultados requiere el dataset original y el protocolo del proyecto. El ejemplo de la model card solo verifica la interfaz del modelo, no el rendimiento. El repositorio tiene 0 descargas y 0 likes, y su tamaño es de 0.0 GB, lo que sugiere que los pesos pueden no estar completamente alojados o que el repositorio es reciente.
- El modelo depende de un codificador de eventos externo para transformar las llegadas crudas en los 32 canales espaciales de entrada; un codificador mal emparejado degrada la precisión.

## Enlaces

- Hugging Face: https://huggingface.co/TristanWong/lwc-ncars
- Artículo: https://arxiv.org/abs/2610.37823
- Repositorio GitHub: https://github.com/TristanWH/learning-without-clocks
- Definiciones del modelo: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/lwc/pretrained/loader.py
- Preparación de datos: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/benchmarks/DATA_PREPARATION.md
- Ejemplos de entrada: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/scripts/smoke_pretrained.py
- Manifiesto de checkpoints: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/checkpoints/CHECKPOINT_MANIFEST.json
- Índice de checkpoints: `./INDEX.csv` (referenciado en la model card)
