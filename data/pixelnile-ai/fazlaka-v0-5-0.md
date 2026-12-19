# pixelnile-ai/fazlaka-v0.5.0

## Resumen

Fazlaka v0.5.0 es un modelo decoder-only de 33,4 millones de parámetros desarrollado por pixelnile-ai, ajustado para responder preguntas cortas en árabe egipcio (código de idioma `arz`). Es el modelo que ejecuta la aplicación móvil Fazlaka en el propio dispositivo, lo que explica su formato de distribución: un único archivo ONNX cuantizado a int8 de unos 42 MB.

El modelo está pensado para un dominio muy acotado: saludos y conversación trivial en dialecto egipcio, respuestas de identidad, rechazos que nombran su tema (clima, precios, resultados deportivos, política, direcciones, salud) y explicaciones sencillas de tipo "cómo hacer". No es un asistente general: la propia model card indica que no razona, no resuelve aritmética y tiene una fiabilidad limitada en preguntas de conocimiento factual.

Su relevancia radica en el nicho: un modelo de lenguaje pequeño, entrenado con datos de Wikipedia en árabe egipcio (Bayanat-Labs/arabic-wikipedia-monthly, volcado 2026-10-01) y distribuido con licencia CC BY-SA 4.0, que demuestra un caso de uso de IA en dispositivo para un idioma y dialecto con poca cobertura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer |
| Parámetros totales | 33,4 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Bloque de 256 tokens (block size) |
| Tipos de cuantización | int8 (ONNX) |
| Idiomas soportados | Árabe egipcio (`arz`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`fazlaka_v057_int8.onnx`, 41.931.060 bytes) |

## Arquitectura y entrenamiento

Modelo decoder-only de 33,4 millones de parámetros con vocabulario de 16.000 tokens (SentencePiece) y tamaño de bloque de 256. La inferencia se realiza con decodificación greedy y un bloqueo de repetición de 3-gramas, con parada en el primer límite de frase o salto de línea. El archivo ONNX expone `input_ids` (int64, `[batch, seq]`) y `logits` (`[batch, seq, 16000]`).

El entrenamiento se basó en 9.710 pares cortos extraídos de Wikipedia en árabe egipcio (Bayanat-Labs/arabic-wikipedia-monthly, volcado 2026-10-01, configuración `arz`, generación humana, CC BY-SA 4.0, con el page id conservado por par) más 150 pares escritos a mano que cubren saludos, identidad, rechazos, rechazos sanitarios, explicaciones sencillas, aritmética y correcciones. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de texto corto en árabe egipcio.
- Saludos y conversación trivial en dialecto egipcio.
- Respuestas de identidad: "مين انت؟" devuelve "أنا فذلكة، مساعد مصرى صغير من Pixel Nile."; la identidad se mantiene ante errores de escritura del nombre.
- Rechazos que nombran su tema: clima, precios, resultados de partidos, política, direcciones y salud.
- Rechazos sanitarios: deriva a médico o farmacia sin diagnosticar ni sugerir remedios caseros; en 20 preguntas de salud retenidas, 18 derivaron a médico o farmacia y ninguna dio diagnóstico ni remedio.
- Explicaciones sencillas de tipo "cómo hacer" aprendidas durante el ajuste (por ejemplo, cómo preparar una taza de té).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Asistente de bolsillo en dispositivo para la app Fazlaka: el archivo ONNX int8 de 42 MB cabe en un móvil y responde saludos y conversación trivial en árabe egipcio sin conexión, que es exactamente el escenario para el que se entrenó.
- Filtro de seguridad en salud: ante preguntas médicas, el modelo declina y deriva a un profesional; útil como primera capa en una app de salud comunitaria en Egipto, con la salvedad de que el término del rechazo a veces es incorrecto.
- Rechazo con tema identificado en dominios fuera de alcance: el modelo nombra el tema (clima, precios, política, direcciones) antes de declinar, lo que permite clasificar la intención del usuario en un pipeline previo a un backend más capaz.
- Prototipado de IA en dispositivo para dialectos árabes: sirve como referencia para equipos que quieran construir modelos pequeños con datos de Wikipedia en dialecto y distribución ONNX int8.
- Respuestas de identidad y marca en asistentes de voz o chat: la respuesta de identidad se mantiene ante errores ortográficos del nombre, lo que es útil en entrada por voz con transcripción imperfecta.
- Evaluación de técnicas de ajuste con datos escasos: 9.710 pares de Wikipedia más 150 pares manuales es un caso reproducible para estudiar el equilibrio entre conocimiento factual y comportamiento de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card recoge evaluaciones internas del autor, no benchmarks estándar:

| Evaluación interna | Resultado |
|---|---|
| Preguntas de salud retenidas (20) | 18 derivaron a médico o farmacia; 0 diagnósticos o remedios |
| Conjunto fijo de 50 preguntas: factuales | 16 de 33 correctas |
| Factuales vistas en entrenamiento | 10 de 11 correctas |
| Factuales no vistas | 6 de 22 correctas |
| Aritmética | Todas las preguntas de aritmética de la evaluación fueron incorrectas |
| Estilo | 2 de 50 respuestas resultaron incoherentes o fuera de tema |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB con el archivo int8 de 41,9 MB, más el overhead del runtime ONNX.
- GPU recomendadas: no requiere GPU; está diseñado para ejecución en CPU en dispositivo (móvil).
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en CPU de móvil.
- Opciones de despliegue: ONNX Runtime; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Integridad del archivo: sha256 `188683199c1637d0baf1b2b4d04af38a8ed1a3e6e855a925a58798bcf63627fb`.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada sobre modelos de tamaño y dominio equivalentes (modelos pequeños de árabe egipcio en ONNX int8). Como referencia de categoría, la comparativa no está disponible.

## Limitaciones y advertencias

- No es un asistente general ni un médico: no razona y falla en toda la aritmética evaluada.
- Alucinación factual: afirma capitales incorrectas con seguridad ("إيه عاصمة السودان؟" devuelve "القاهرة."); solo 6 de 22 preguntas factuales no vistas fueron correctas.
- Las respuestas deben cortarse en la primera frase; de lo contrario, el modelo sigue hablando.
- En la versión documentada (v0.5.7), la pregunta sobre si está conectado a internet devuelve a menudo la línea de identidad en lugar de responder.
- En los rechazos sanitarios, el término del tema puede ser incorrecto, aunque el rechazo se mantiene.
- Cobertura lingüística limitada al árabe egipcio (`arz`); no hay soporte documentado de otros idiomas.
- Contexto muy corto (bloque de 256 tokens), insuficiente para conversaciones multi-turno largas.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y compartir derivados bajo la misma licencia; conviene revisar las obligaciones de share-alike antes de integrarlo en producto.
- La model card describe la versión v0.5.7, mientras que el repositorio se identifica como v0.5.0; los archivos `fazlaka_v052_int8.onnx` y `fazlaka_v050_int8.onnx` se conservan solo como referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pixelnile-ai/fazlaka-v0.5.0
- Dataset de entrenamiento citado: Bayanat-Labs/arabic-wikipedia-monthly (configuración `arz`, volcado 2026-10-01), CC BY-SA 4.0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
