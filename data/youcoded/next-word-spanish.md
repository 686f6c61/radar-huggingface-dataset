# youcoded/next-word-spanish

## Resumen

next-word-spanish es un modelo compacto de predicción de la siguiente palabra en castellano, publicado por youcoded (Destin Moss) en 2026. No es un modelo generativo conversacional: se trata de un LSTM de una sola capa entrenado desde cero para asignar una probabilidad a cada una de las 23.999 palabras de su vocabulario dado el contexto de la frase en curso. Su propósito es alimentar la predicción de texto de un teclado de escritura por deslizamiento (swipe) en dispositivos locales, sin red y sin dependencias de bibliotecas de aprendizaje automático en tiempo de ejecución.

El modelo se distribuye como un único fichero binario de 4,7 MB (`es.nwp.bin`) con pesos cuantizados a int8, pensado para ser leído por un parser en C++ de unas 250 líneas integrado en el teclado. Su relevancia radica en el nicho: inferencia completamente offline en hardware modesto, formato binario plano documentado byte a byte y licencia de solo atribución, lo que lo hace apto para integrarse en aplicaciones de escritorio como el teclado de KDE Plasma.

La precisión declarada solo es válida en combinación con un paquete de n-gramas externo (`es.ngram` y `es.vocab.tsv`); el autor no ha puntuado el modelo por separado. Las cifras publicadas corresponden al sistema híbrido modelo + n-gramas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LSTM de una capa (word embeddings + LSTM + proyección de salida) |
| Parámetros totales | Aproximadamente 4,3 millones (pesos en int8) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Frase completa procesada desde el token de inicio de frase; sin límite numérico declarado |
| Tipos de cuantización | int8 con una escala float32 por fila (exportación propia) |
| Idiomas soportados | Español (es) |
| Licencia | ODC-By 1.0 y CC BY 2.0 FR (solo atribución) |
| Formato de pesos | Binario propietario `SWKBNWP1` (`es.nwp.bin`, little-endian, int8 + escalas float32) |

## Arquitectura y entrenamiento

El modelo es un LSTM de una capa con vectores de palabra de 128 dimensiones, 1.024 unidades ocultas y un vocabulario de 23.999 palabras (más tres tokens especiales: desconocido, inicio de frase y fin de frase). La salida es una distribución de probabilidad sobre el vocabulario, condicionada a la secuencia de palabras previa de la frase. No dispone de mecanismo de atención ni de estado persistente entre frases.

El entrenamiento se realizó desde cero con PyTorch (`scripts/lm/nwp/train.py`) sobre una NVIDIA RTX 4070 Super, en bfloat16, con AdamW y una sola pasada sobre los datos. Los datos combinan texto web de FineWeb-2 (`spa_Latn`, derivado de Common Crawl) y frases en español de Tatoeba cuyos identificadores no terminan en 0. El texto se pasó a minúsculas y se segmentó en frases de palabras alfabéticas; las páginas con apariencia de foro o de preguntas y respuestas se contaron dos veces. El vocabulario se restringió a las 23.999 palabras más frecuentes que también figuran en la lista de palabras del teclado, garantizando que toda sugerencia sea mostrable. Se eliminaron las frases de entrenamiento que compartían una secuencia de ocho palabras con alguna frase de test, y los identificadores de Tatoeba terminados en 0 nunca se usaron para entrenar. Los flags exactos de la ejecución publicada y la pérdida final no se registraron, por lo que una reproducción será aproximada. La exportación (`scripts/lm/nwp/export.py`) redondea los pesos a 8 bits con una escala por fila y guarda en la cabecera dos parámetros de mezcla con el paquete de n-gramas.

## Capacidades

- Predicción de la siguiente palabra en español: devuelve una probabilidad para cada una de las 23.999 palabras del vocabulario dada la frase en curso.
- Lectura de la frase completa desde el token de inicio de frase, no solo de las últimas palabras.
- Mezcla configurable con un paquete de n-gramas externo: para palabras conocidas por ambos, puntuación = 0,7 × modelo + 0,3 × n-grama (en log-probabilidades); para palabras solo del n-grama, su puntuación más un desplazamiento de 0,0.
- Inferencia offline sin bibliotecas de aprendizaje automático: el fichero binario se lee con un parser propio en C++ o con numpy en Python.
- Formato binario documentado con checksum FNV-1a de 8 bytes, apto para verificación de integridad.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No es un modelo de chat ni puede generar texto libre: solo puntúa palabras candidatas.

## Casos de uso

- Predicción de texto en teclados virtuales: integrado en el add-on Swipe Keyboard de KDE Plasma, sugiere hasta tres palabras siguientes mientras el usuario escribe, con latencia mínima y sin conexión de red.
- Autocompletado en campos de texto de aplicaciones de escritorio: al ser un binario de 4,7 MB y no requerir runtime de ML, puede embeberse en editores, clientes de correo o formularios para acelerar la escritura en español.
- Sistemas de accesibilidad: usuarios con movilidad reducida que escriben despacio se benefician de sugerencias de palabra completa en local, sin enviar texto a servidores externos.
- Aplicaciones de privacidad estricta: al no existir tráfico de red ni telemetría, es adecuado para entornos donde el contenido tecleado no puede salir del dispositivo (sanidad, legal, administración pública).
- Dispositivos con recursos limitados: su tamaño (4,7 MB) y su naturaleza int8 permiten ejecutarlo en Raspberry Pi, portátiles antiguos o terminales de bajo consumo donde un transformer no cabría.
- Investigación y docencia sobre modelos de lenguaje pequeños: el formato binario documentado y el script de exportación lo convierten en un ejemplo reproducible de entrenamiento, cuantización y despliegue de un LSTM de lenguaje.
- Prototipado de correctores ortográficos o de sugerencia de palabras en pipelines de procesamiento de texto en español, usando la distribución de salida como señal auxiliar.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), correspondientes al sistema híbrido modelo + paquete de n-gramas. La métrica es la palabra correcta en el top 3, a nivel de palabra e ignorando mayúsculas. El modelo por separado no fue evaluado.

| Tarea | Conjunto de evaluación | Métrica | Valor |
|---|---|---|---|
| Sugerencia de siguiente palabra (modelo + n-gramas) | Common Voice, frases cotidianas, primeras 300 (CC0) | Acierto en top 3 | 26,27 % |
| Sugerencia de siguiente palabra (modelo + n-gramas) | FineWeb-2, primeras 300 frases de test | Acierto en top 3 | 33,25 % |
| Sugerencia de siguiente palabra (modelo + n-gramas) | Tatoeba, décima parte reservada, primeras 300 frases | Acierto en top 3 | 31,32 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas generativas en la información disponible, y no tendrían sentido para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB (el fichero pesa 4,7 MB y los pesos se cargan en memoria; con numpy o C++ el consumo adicional es mínimo).
- GPU recomendadas: no requiere GPU; el entrenamiento se hizo en una RTX 4070 Super, pero la inferencia funciona en CPU.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU; también en CPU de un solo núcleo y en placas como Raspberry Pi.
- Opciones de despliegue: lectura directa del binario con el parser C++ del teclado (`engine/src/nwp_model.cpp`) o con numpy en Python; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no usa formatos estándar de pesos.
- Latencia y throughput: no declarados. Por el tamaño del modelo y la operación (una pasada LSTM sobre la frase), se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| next-word-spanish | ~4,3 M (int8) | Frase completa | Predicción de siguiente palabra en español | ODC-By 1.0 + CC BY 2.0 FR | Hugging Face, binario propio |
| KenLM / n-gramas en español | No aplica (tablas) | n-grama (2-3) | Predicción de siguiente palabra | Variable según el paquete | Amplia, herramientas estándar |
| Modelos transformer pequeños en español (p. ej. variantes de menos de 100 M) | Decenas de millones | Cientos a miles de tokens | Generación de texto | Variable | Hugging Face, safetensors/GGUF |

No se dispone de comparaciones directas de rendimiento con alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede escribir texto ni mantener conversaciones; solo puntúa palabras de su vocabulario.
- Vocabulario cerrado de 23.999 palabras: cualquier palabra fuera de esa lista solo puede sugerirse a través del paquete de n-gramas.
- Sin memoria entre frases: el estado se reinicia en cada frase.
- Las cifras de precisión corresponden al sistema híbrido con n-gramas; el rendimiento del modelo aislado no se ha publicado.
- Los resultados no están verificados por un tercero (`verified: false` en el model-index).
- Riesgo de sesgo: el corpus proviene de texto web de Common Crawl, con posible sobrerrepresentación de ciertos registros y duplicación de páginas de foro y preguntas y respuestas.
- Riesgo de alucinación léxica limitado por el vocabulario cerrado, pero las sugerencias pueden ser inapropiadas en contextos sensibles.
- Solo español: no soporta otros idiomas ni variantes regionales de forma explícita.
- Licencia de solo atribución (ODC-By 1.0 y CC BY 2.0 FR): el uso comercial es posible, pero exige cumplir las condiciones de atribución descritas en `NOTICE.md`.
- Los flags de entrenamiento y la pérdida final no se registraron, lo que dificulta la reproducibilidad exacta.
- El formato binario es propio y no estándar: requiere el parser del proyecto o uno propio; no hay soporte en ecosistemas como transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youcoded/next-word-spanish
- Aviso de licencia: https://huggingface.co/youcoded/next-word-spanish/blob/main/NOTICE.md
- Repositorio del teclado Swipe Keyboard: https://github.com/itsdestin/swipe-keyboard
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Tatoeba: https://tatoeba.org
