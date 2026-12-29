# zhiyi-ime/zhiyi-ml-pumpkin-E92M

## Resumen

Zhiyi pumpkin-E92M (ml-pumpkin-1225) es un modelo especializado en métodos de entrada (IME) desarrollado por Zhiyi IME, orientado a la selección de palabras candidatas, la composición de texto y la predicción de palabras siguientes en seis idiomas: chino simplificado, chino tradicional (con soporte de pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), inglés, japonés, coreano y vietnamita. No es un modelo conversacional generico, sino un motor discriminativo y de secuencia construido sobre el encoder multilingüe jhu-clsp/mmBERT-small.

El modelo combina un encoder de 16 capas ModernBERT de anchura 384 con un vocabulario reducido a 100.000 tokens, una tabla de memoria de n-gramas compartida y con hash (2.000.003 filas de 64 valores, almacenada con cuantización de producto en 32 MB) y un decoder de 8 capas que realiza la composición de frases mediante beam search de anchura 8 seguido de re-ranking con el mismo decoder usado como modelo de lenguaje. Todo se empaqueta en un único archivo ONNX, lo que facilita su despliegue en entornos de escritorio y móviles de baja latencia.

La relevancia del modelo radica en que sustituye a ml-pumpkin-1222 manteniendo exactamente las mismas entradas y salidas, por lo que es un reemplazo directo sin cambios en el código llamador, con mejoras sustanciales en candidatos largos (especialmente en chino tradicional y en inglés) y en el conjunto neutro v5. El modelo tiene aproximadamente 92 M de parámetros efectivos (unos 124 M de pesos completos en los metadatos del Hub, y unos 220 M en total contando la tabla de n-gramas) y una ventana de contexto de 256 tokens.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT de 16 capas (anchura 384) derivado de jhu-clsp/mmBERT-small + tabla de memoria de n-gramas compartida con hash (2.000.003 filas × 64, cuantización de producto, 32 MB) + decoder de 8 capas (4 capas con self-attention y 4 capas ligeras con cosine cross-attention y feed-forward) |
| Parametros totales | 124.022.665 (metadatos del Hub); ~220 M en total contando la tabla de n-gramas; ~92 M de parámetros efectivos |
| Parametros activos | no disponible (no es un modelo MoE en el sentido clásico; el etiquetado "E92M" sigue la convención de parámetros efectivos de Gemma 3n) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | Matrices en F16 en safetensors; tabla de n-gramas almacenada como códigos PQ16; el paquete publicado en ONNX (no se detallan otros formatos de cuantización como GGUF o INT8) |
| Idiomas soportados | chino simplificado (zh), chino tradicional / cantonés (yue), inglés (en), japonés (ja), coreano (ko), vietnamita (vi) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (librería principal), safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre el encoder multilingüe jhu-clsp/mmBERT-small, recortado a 100.000 tokens del tokenizador y configurado con 16 capas de anchura 384. Sobre el encoder se añade una tabla de memoria de n-gramas compartida de 2.000.003 filas por 64 valores, almacenada mediante cuantización de producto (PQ16) en aproximadamente 32 MB, que se consulta mediante hash y solo requiere el acceso a unas pocas filas por posición, sin apenas coste de cómputo. El decoder tiene 8 capas: las 4 primeras usan self-attention clásica y las 4 restantes son capas ligeras que reemplazan la self-attention por cosine cross-attention más un bloque feed-forward.

La composición de texto se realiza generando 8 frases candidatas con beam search (beam 8) a partir del decoder, y el propio decoder, leído como modelo de lenguaje, re-rankea esas 8 frases. La tarjeta del modelo indica explícitamente que los datos de entrenamiento no se detallan en la documentación disponible: no se indica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. Sí se menciona que algunos conjuntos de evaluación de desarrollo contienen coincidencias literales con el texto de entrenamiento en aproximadamente un 20% (chino tradicional), 19% (inglés) y 40% (chino simplificado) de las filas, lo que advierte contra interpretar esas cifras como precisión sobre texto no visto.

La innovación técnica más destacable es el uso de cosine cross-attention en las cuatro capas ligeras del decoder en lugar de self-attention, así como la reutilización del decoder como modelo de lenguaje para re-rankear sus propias composiciones. La arquitectura se describe como equivalente a la de Flash 1225, pero con el doble de profundidad de encoder, el doble de contexto y cuatro capas ligeras de decoder con cosine cross-attention (frente a dos en Flash 1225). No se menciona decodificación especulativa ni attention lineal.

## Capacidades

- **Selección de palabras (word choice)**: asigna una puntuación a cada candidato propuesto para chino simplificado (pinyin completo, con o sin tonos mecanografiados), inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japonés, coreano y vietnamita.
- **Composición de texto**: a partir de una entrada larga, el decoder escribe una frase token a token, un carácter por sílaba mecanografiada (en japonés, un carácter por kana), tanto en chino simplificado como en chino tradicional y japonés. Genera 8 frases con beam search y el mismo decoder, usado como modelo de lenguaje, las re-rankea.
- **Predicción de palabras siguientes**: en los seis idiomas, tras confirmar una palabra, para completar una palabra a mitad de texto (leyendo también el texto posterior al cursor), para caracteres individuales cuando se solicitan y para signos de puntuación (`，`, `。`, `！`, `.`, `,` y el resto de marcas de cada idioma), que pueden ser la siguiente unidad como una unidad completa por sí sola.
- **Candidatos largos**: en word choice el modelo selecciona el span completo con mayor frecuencia en chino tradicional y en inglés, y ligeramente menos en chino simplificado.
- **Clasificación de texto**: la pipeline del Hub es `text-classification`, coherente con el uso discriminativo para puntuar candidatos.
- **Soporte multilingüe**: seis idiomas (zh, zh tradicional/yue, en, ja, ko, vi), con esquemas de entrada específicos por idioma.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- **Motor de IME de escritorio para chino simplificado**: integrar el modelo como componente de selección de candidatos en un IME de escritorio. La puntuación de candidatos por fila y la ventana de 256 tokens permiten reordenar la lista de candidatos sin introducir latencia perceptible en la escritura.
- **IME multilingüe para chino tradicional y cantonés**: el soporte de pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi lo hace adecuado para usuarios de Hong Kong, Taiwán y Macao que alternan esquemas de entrada; la mejora en candidatos largos de chino traditional (76,0% → 89,2%) justifica el cambio desde la versión 1222.
- **Predicción de palabras y siguiente unidad en aplicaciones móviles**: la capacidad de predecir la siguiente palabra, el siguiente carácter o el siguiente signo de puntuación permite implementar barras de sugerencias en teclados móviles para los seis idiomas, con reemplazo directo de ml-pumpkin-1222 como drop-in.
- **Composición asistida en japonés (kana)**: el decoder escribe la frase conversión de kana a kanji carácter a carácter y re-rankea con el mismo decoder, lo que sirve para implementar un IME japonés embebido en dispositivos con recursos limitados.
- **Asistencia en la escritura en vietnamita y coreano**: las capacidades de predicción de palabras siguientes y selección de candidatos en vietnamita y coreano permiten añadir soporte para estos idiomas a un IME existente sin un componente distinto por idioma.
- **Corrección y puntuación automática en editores de texto**: la predicción de signos de puntuación como siguiente unidad (39,4% de acierto del primero en chino simplificado) permite ofrecer inserción de signos de puntuación en editores o formularios de texto largo.
- **Reemplazo en pipelines existentes de Zhiyi IME**: al mantener entradas y salidas idénticas a la versión 1222, puede sustituirse en producción como parte de una actualización sin cambios de integración.

## Benchmarks y rendimiento

Los datos disponibles provienen de la tarjeta del autor y corresponden a conjuntos de desarrollo propios (no benchmarks independientes). La tarjeta advierte que en aproximadamente el 20% (chino tradicional), 19% (inglés) y 40% (chino simplificado) de las filas hay coincidencia literal con el texto de entrenamiento, por lo que deben leerse como comparación antes/después entre modelos propios.

Candidatos largos (span completo seleccionado, PyTorch fp32, tabla PQ16):

| Candidatos largos, span completo | pumpkin 1222 | Flash 1225 | pumpkin 1225 |
|---|---|---|---|
| Chino simplificado (4.534) | 80,2% | 78,4% | 79,5% |
| Chino tradicional (1.861) | 76,0% | 88,3% | 89,2% |
| Inglés (2.853) | 72,4% | 74,7% | 78,4% |

Comparativa con la versión anterior (PyTorch, tabla PQ16):

| Tarea (PyTorch, tabla PQ16) | ml-pumpkin-1222 | ml-pumpkin-1225 |
|---|---|---|
| Word choice neutro v2 / v3 / v4 / v5 | 94,82 / 94,50 / 92,08 / 76,86% | 94,86 / 94,53 / 91,87 / 78,10% |
| Candidatos largos, span completo: simplificado / tradicional / inglés | 80,2 / 76,0 / 72,4% | 79,5 / 89,2 / 78,4% |
| Composición re-rankeada, neutro web / chat | 57,8 / 46,3% | 57,4 / 45,7% |
| Composición re-rankeada, tradicional pinyin / Zhuyin / Jyutping | 56,1 / 79,3 / 52,0% | 55,9 / 79,7 / 51,1% |
| Composición re-rankeada, kana japonés | 77,6% | 77,0% |
| Siguiente palabra, chino, primera / entre las 5 | 15,7 / 28,0% | 15,6 / 28,0% |
| Siguiente unidad, caracteres individuales incluidos | 20,4 / 36,9% | 20,5 / 36,7% |
| Siguiente palabra, inglés | 24,5 / 44,1% | 23,8 / 43,4% |
| Siguiente palabra, japonés | 15,9 / 29,3% | 15,9 / 28,6% |
| Puntuación, simplificado: la marca primero / entre las 5 | 38,5 / 70,4% | 39,4 / 70,3% |

En los conjuntos completos de word choice, 4 de 23 métricas suben y 16 bajan, ninguna en más de 0,9 puntos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo está orientado a tareas de IME y no a razonamiento general.

## Requisitos de hardware

- **VRAM estimada para inferencia**: los pesos completos ocupan 220 MB en safetensors (matrices F16 + tabla PQ16) y el modelo se publica como un único archivo ONNX; con ese tamaño caben holgadamente en GPUs de gama baja y en CPU. La tarjeta no detalla el tamaño exacto del archivo ONNX ni los requisitos de memoria activa durante la inferencia.
- **GPU recomendadas**: no se especifican en la información disponible. Por tamaño (~220 MB de pesos), el modelo puede ejecutarse en GPUs consumer como RTX 3060, RTX 4060 o superiores, y en GPUs de centro de datos (A100, H100) sin problema, aunque desaprovecharía su capacidad.
- **Consumer GPU**: sí cabe en cualquier GPU consumer moderna con más de 1 GB de VRAM libre, y previsiblemente en CPU.
- **Opciones de despliegue**: el formato principal es ONNX, lo que permite usar ONNX Runtime, ejecución en navegador mediante onnxruntime-web y despliegue en móviles; también hay safetensors para PyTorch. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, y por tamaño y orientación a IME no son el destino natural.
- **Latencia y throughput**: la tarjeta indica que "el cómputo por fila y la velocidad son los de 1222 (el mismo grafo)", pero no publica cifras concretas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-ml-pumpkin-E92M (1225) | ~92 M efectivos, ~220 M totales | 256 tokens | IME multilingüe (word choice, composición, next word) | apache-2.0 | Hugging Face, ONNX y safetensors |
| ml-pumpkin-1222 | misma arquitectura base (versión anterior) | no disponible (se asume 256 según la tarjeta) | IME multilingüe | apache-2.0 | Hugging Face (histórico en este repositorio) |
| zhiyi-ml-flash-E73M (Flash 1225) | ~73 M efectivos (según el nombre) | no disponible | IME multilingüe (versión más ligera) | apache-2.0 | Hugging Face |
| jhu-clsp/mmBERT-small | encoder multilingüe base | no disponible | encoder de propósito general (base del modelo) | no disponible en la información | Hugging Face |

No se dispone de datos de comparación con modelos de IME de otros fabricantes (por ejemplo, modelos de selección de candidatos de Google, Microsoft o Apple) en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos y contaminación de evaluación**: la tarjeta del autor advierte que sus conjuntos de desarrollo contienen coincidencia literal con el texto de entrenamiento en el 20% (chino tradicional), 19% (inglés) y 40% (chino simplificado) de las filas con al menos cuatro caracteres de texto previo; las métricas publicadas no deben interpretarse como precisión sobre texto no visto.
- **Riesgo de alucinación en composición**: en composición de frases, la tasa de acierto de frase completa re-rankeada es del 57,4% en web neutro y del 45,7% en chat, y la predicción de siguiente palabra acierta la primera opción en torno al 15,6% en chino y al 23,8% en inglés; son valores moderados que deben tenerse en cuenta en aplicaciones donde el usuario no revisa la sugerencia.
- **Regresiones frente a la versión anterior**: la composición de frases y la predicción de palabras siguientes son ligeramente inferiores a las de 1222 (hasta 0,9 puntos en composición de frase completa); en chino simplificado, la selección de span completo baja de 80,2% a 79,5%. En los conjuntos completos de word choice, 16 de 23 métricas bajan.
- **Contexto limitado**: la ventana de 256 tokens restringe el contexto disponible para la desambiguación de candidatos y la predicción de palabras siguientes en textos largos o conversaciones multi-turno.
- **Idiomas**: el soporte se limita a zh, zh tradicional/yue, en, ja, ko y vi; no hay cobertura de otros idiomas.
- **Licencia**: apache-2.0 permite uso comercial y modificación con atribución y aviso de cambios; no hay cláusulas adicionales conocidas más allá de las estándar de Apache 2.0. Conviene verificar los términos del sistema Zhiyi IME completo, del que este modelo es un componente, por si el proyecto global tuviera una licencia distinta.
- **Dependencias del ecosistema**: la tarjeta indica que las candidatos provienen del motor de Zhiyi IME; el modelo está diseñado para integrarse con ese motor y puede no funcionar de forma óptima fuera de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-E92M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Versión ligera relacionada: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Lista de todos los modelos de Zhiyi: https://huggingface.co/zhiyi-ime
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
