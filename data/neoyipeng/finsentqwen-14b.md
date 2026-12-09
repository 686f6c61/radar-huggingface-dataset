# neoyipeng/FinSentQwen-14B

## Resumen

FinSentQwen-14B es un adaptador LoRA con cabeza de clasificación de tres clases construido sobre Qwen/Qwen3-14B, desarrollado por el usuario neoyipeng. Su tarea es el análisis de sentimiento financiero a nivel de empresa: dado un pasaje de noticias en inglés y el nombre de una compañía, el modelo etiqueta cómo afecta ese pasaje a la empresa en cinco aspectos distintos (rendimiento financiero, tracción comercial, operaciones y capacidad, perspectivas y sentimiento global), cada uno como positivo, negativo o sin señal.

La relevancia del modelo reside en su enfoque de evaluación: el autor publica métricas macro-F1 sobre un conjunto de test sellado de 400 pasajes (2022-2024) con una clave de respuestas generada por GPT-6.1, además de una verificación independiente con etiquetas de Claude Opus. El adaptador se entrenó con QLoRA sobre 5.134 pasajes de noticias en inglés y 25.670 etiquetas, sin usar documentos de la SEC ni notas de prensa.

El repositorio incluye el adaptador, un script `predict.py` y un fichero `thresholds.json` con las clases y la configuración de entrada. El modelo base se carga en 4 bits NF4 y requiere aproximadamente 12 GB de VRAM en una GPU CUDA. Existe una variante menor, FinSentQwen-4B, con coste de ejecución aproximadamente un tercio inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-14B (transformer decoder-only) con adaptador LoRA y cabeza de clasificación lineal de 3 clases |
| Parametros totales | 14B en el modelo base; adaptador LoRA con r=16, alpha=32 (tamano del repo: 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | entrada limitada a 1.024 tokens (solo se recorta el pasaje, no la cabecera) |
| Tipos de cuantizacion | NF4 (4 bits) para el modelo base durante entrenamiento e inferencia; el adaptador se distribuye en safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`) y le añade un adaptador LoRA entrenado con QLoRA en precisión NF4, con rango 16, alpha 32, dropout 0,05 y aplicado a todas las proyecciones de atención y MLP. Sobre el modelo base se incorpora una cabeza de clasificación de tres clases que lee el último token de cada línea de aspecto. El formato de entrada es `Company: {company}\n\nPassage:\n{text}` seguido de `\n\nAspect: {aspect}\nSignal:` para cada uno de los cinco aspectos, de modo que los cinco etiquetados se obtienen en un único forward pass.

El entrenamiento usó 5.134 pasajes de noticias en inglés, cada uno con una empresa nombrada, y 25.670 etiquetas (cinco por pasaje) generadas por GPT-6.1 (`gpt-6.1-sol` vía Codex). Los datos y las etiquetas están publicados en el dataset neoyipeng/FinSentQwen-data. No se emplearon documentos de la SEC ni exhibiciones de notas de prensa. La receta incluye learning rate 1e-4, warmup lineal, 2 épocas, batch efectivo de 16 pasajes, fp16 y 2×T4. El ajuste completo llevó 4,3 horas en 2×T4. La regla de decisión es un voto mayoritario simple sobre el softmax, sin umbrales ajustados ni correcciones posteriores; `probs` es el softmax en crudo.

## Capacidades

- Clasificación de sentimiento financiero multiaspecto: cinco etiquetas por pasaje (rendimiento financiero, demanda y tracción comercial, operaciones y capacidad, perspectivas y expectativas, sentimiento global) en una sola pasada.
- Clasificación de tres clases por aspecto: positivo, negativo y sin señal.
- Procesamiento de noticias en inglés con una empresa nombrada como entidad de referencia.
- Salida de probabilidades calibradas por clase (softmax en crudo), con ECE por clase de 0,007 en aspectos y 0,048 en sentimiento global.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo de clasificación, no un generador conversacional.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Monitorización de noticias financieras en tiempo real: el modelo procesa titulares y pasajes de agencias (VOA, Global Voices, 360info) y etiqueta el impacto sobre empresas concretas, permitiendo alertas cuando aparece señal negativa en rendimiento financiero u operaciones.
- Análisis de carteras y screening de riesgo: integrado en un pipeline que alimenta pasajes de noticias por empresa, genera señales por aspecto que pueden agregarse para detectar deterioro de perspectivas antes de que se refleje en los precios.
- Enriquecimiento de datasets financieros: al producir cinco etiquetas por pasaje con probabilidades, sirve para anotar corpus de noticias a bajo coste (aproximadamente 0,08 USD por 1.000 pasajes en T4) y construir series temporales de sentimiento por compañía.
- Investigación académica en NLP financiero: el modelo y su dataset de entrenamiento están publicados con licencia Apache 2.0, lo que permite reproducir experimentos, comparar con etiquetados de LLM y estudiar calibración en clasificación multiaspecto.
- Filtrado de ruido en flujos de noticias: la clase "sin señal" tiene F1 de 0,97, por lo que el modelo es adecuado para descartar pasajes irrelevantes antes de enviarlos a analistas o a modelos generativos más costosos.
- Análisis de cobertura periodística: comparar el tono de distintos medios sobre una misma empresa por aspecto y por fuente, usando las métricas por segmento que el autor publica (VOA 0,862 en aspectos, editores de Common Pile 0,776).
- Generación de resúmenes de sentimiento por empresa: agregar las probabilidades de los cinco aspectos para producir un perfil estructurado de la cobertura mediática de una compañía en una ventana temporal.

## Benchmarks y rendimiento

Resultados sobre el test sellado de 400 pasajes (2022-2024), macro-F1, con clave de respuestas GPT-6.1:

| Tarea | FinSentQwen-14B | FinSentQwen-4B | Etiquetas Claude Opus |
|---|---:|---:|---:|
| Cuatro aspectos (1.600 celdas) | 0,837 | 0,816 | 0,851 |
| Sentimiento global (400) | 0,806 | 0,810 | 0,803 |

Contra las etiquetas de Opus:

| Tarea | FinSentQwen-14B | FinSentQwen-4B | Etiquetas GPT-6.1 | Techo Opus |
|---|---:|---:|---:|---:|
| Cuatro aspectos | 0,829 | 0,818 | 0,851 | 0,960 |
| Sentimiento global | 0,773 | 0,769 | 0,803 | 0,936 |

Desglose por fuente (clave GPT-6.1):

| Segmento | Aspectos | Global |
|---|---:|---:|
| VOA (251 pasajes) | 0,862 | 0,839 |
| Editores de Common Pile (132) | 0,776 | 0,746 |
| Refuerzo 2022 (17) | 0,897 | 0,800 |

F1 por clase en aspectos: positivo 0,76, negativo 0,78, sin señal 0,97. El 88% de las celdas de aspecto en la clave son "sin señal"; el modelo predice 178 celdas positivas o negativas frente a 185 en la clave. Calibración: ECE por clase de 0,007 en aspectos y 0,048 en sentimiento global. Coste de inferencia: aproximadamente 843 segundos de T4 por 1.000 pasajes (≈ 0,08 USD a 0,35 USD/hora de T4).

## Requisitos de hardware

- VRAM estimada: aproximadamente 12 GB para el modelo base en 4 bits NF4 más el adaptador, en una única GPU CUDA.
- GPU recomendadas: T4 (usada en entrenamiento e inferencia de referencia), así como cualquier GPU con al menos 12 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090).
- Opciones de despliegue: el repositorio proporciona `predict.py` con torch, transformers, peft, bitsandbytes y accelerate; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador de clasificación con cabeza propia no es directamente compatible con servidores de inferencia generativa estándar.
- Latencia y throughput: aproximadamente 843 segundos de T4 por 1.000 pasajes, es decir, unos 0,84 segundos por pasaje en T4; el coste estimado es de 0,08 USD por 1.000 pasajes.
- Entrenamiento: 4,3 horas en 2×T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 aspectos | Macro-F1 global | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| FinSentQwen-14B | 14B (LoRA) | 1.024 tokens | 0,837 | 0,806 | Apache 2.0 | Hugging Face |
| FinSentQwen-4B | 4B (LoRA) | 1.024 tokens | 0,816 | 0,810 | Apache 2.0 | Hugging Face |
| Etiquetado Claude Opus (referencia) | no disponible | no disponible | 0,851 | 0,803 | propietaria | API |
| Etiquetado GPT-6.1 (referencia) | no disponible | no disponible | 0,851 | 0,803 | propietaria | API |

La comparación con modelos de clasificación financiera especializados de otros autores no está disponible en la información proporcionada. Las alternativas más directas son la variante 4B del mismo autor y los etiquetados de LLM propietarios usados como referencia.

## Limitaciones y advertencias

- El modelo solo procesa inglés; no se ha evaluado su comportamiento en otros idiomas.
- La entrada está limitada a 1.024 tokens y solo se recorta el pasaje, lo que puede perder información en noticias largas.
- El modelo fue entrenado con etiquetas generadas por GPT-6.1 y evaluado contra la misma clave, por lo que las métricas reflejan en parte la capacidad de imitar a su profesor, no una verdad objetiva.
- El test se puntuó primero contra etiquetas de Opus con umbrales ajustados que no transfirieron; la regla de decisión y la clave se cambiaron después de conocer el primer resultado, por lo que el autor advierte que las puntuaciones son menos limpias que las de un test fresco. Hay un nuevo test sellado planeado.
- El 88% de las celdas de aspecto en la clave son "sin señal", lo que infla el macro-F1 y hace que las clases positivo y negativo (F1 0,76 y 0,78) sean menos fiables.
- El rendimiento cae en editores de Common Pile (0,776 en aspectos) frente a VOA (0,862), lo que sugiere sensibilidad al estilo y la fuente del texto.
- No se usaron documentos de la SEC ni notas de prensa en el entrenamiento, por lo que el dominio cubierto son noticias periodísticas, no divulgaciones corporativas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en pasajes ambiguos o con sentimiento mixto.
- El adaptador requiere el modelo base Qwen3-14B en una revisión concreta y no es un modelo autónomo; su despliegue exige cargar el base en 4 bits.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al de las noticias en inglés.
- Solo hay una semilla de entrenamiento por tamano, por lo que las diferencias entre 14B y 4B (0,021 en aspectos, con intervalo de confianza del 95% de −0,015 a +0,059) están dentro del ruido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neoyipeng/FinSentQwen-14B
- Variante 4B: https://huggingface.co/neoyipeng/FinSentQwen-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/neoyipeng/FinSentQwen-data
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
