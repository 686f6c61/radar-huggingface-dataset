# shibuya03/ja-pii-masker-130m

## Resumen

ja-pii-masker-130m es un modelo de clasificación de tokens especializado en la detección y el enmascaramiento de información personal identificable (PII) en textos en japonés, desarrollado por el usuario shibuya03. Está construido sobre sbintuitions/modernbert-ja-130m, un encoder ModernBERT de 132 millones de parámetros, y se distribuye con licencia MIT. Resuelve un problema concreto: identificar datos sensibles (nombres, direcciones, teléfonos, correos, números de tarjeta, MyNumber, cuentas bancarias, IP, pasaportes y permisos de conducir) antes de que el texto se envíe a un LLM externo, se registre en logs o se comparta con terceros.

Su principal atractivo es la eficiencia: al tratarse de un modelo de 132 millones de parámetros, funciona en CPU sin GPU, con una latencia de aproximadamente 36 ms por frase (Ryzen 7 7700X3D, 4 hilos) y unos 2 ms por frase en su variante ONNX int8. Detecta 12 tipos de PII y está entrenado para no enmascarar nombres de personajes famosos, empresas, topónimos sueltos ni números de pedido, lo que reduce los falsos positivos en entornos reales. Se publica junto a una implementación auxiliar (pii.py) que gestiona el recorte de tratamientos honoríficos y la pseudonimización reversible.

El modelo es relevante ahora porque buena parte de los flujos de trabajo con LLM implican enviar texto de usuarios a APIs de terceros, y las normativas de protección de datos exigen minimizar la exposición de PII. Un detector pequeño, rápido y ejecutable en local cubre esa necesidad sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, token classification) |
| Parámetros totales | 132.416.025 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX int8 (model_quantized.onnx); pesos safetensors en fp32/fp16 según repo |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model.onnx, model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/modernbert-ja-130m, un encoder ModernBERT adaptado al japonés, y se afina como clasificador de tokens con 12 etiquetas de PII más la clase exterior. ModernBERT incorpora mejoras sobre el transformer encoder clásico, como atención con rotación posicional (RoPE) y capas alternas de atención global y local, lo que permite contextos más largos con menor coste computacional, aunque la longitud exacta de contexto no se detalla en la información disponible.

El ajuste se realizó sobre el dataset sintético shibuya03/ja-pii-masking-synth, compuesto por plantillas con PII falsa. La evaluación, sin embargo, se hizo sobre dos conjuntos generados por Claude frase a frase sin plantillas: test (250 frases, usado durante el desarrollo) y blind (300 frases, generado en una sesión independiente y no usado para ajustar el modelo). Aproximadamente el 25 % de las frases de evaluación son señuelos sin PII (números de pedido, personajes famosos, topónimos, ejemplos de formulario). No se documenta en la información disponible si hubo RLHF, DPO ni el volumen exacto de tokens de entrenamiento.

## Capacidades

- Detección de 12 tipos de PII: PERSON, ADDRESS, POSTAL_CODE, PHONE, EMAIL, BIRTHDATE, MYNUMBER, CREDIT_CARD, BANK_ACCOUNT, IP_ADDRESS, PASSPORT y DRIVER_LICENSE.
- Clasificación de tokens con agregación de entidades (pipeline token-classification con aggregation_strategy="simple").
- Enmascaramiento directo mediante la clase Masker incluida en pii.py, que recorta tratamientos honoríficos y une fragmentos numéricos.
- Pseudonimización reversible: sustituye cada entidad por una etiqueta numerada estable ([PERSON_1], [PHONE_1]) y permite restaurar el texto original a partir de la tabla de correspondencias.
- Ejecución en navegador y Node.js mediante transformers.js y el modelo ONNX incluido, sin enviar datos fuera del dispositivo.
- Manejo de texto mixto japonés-inglés, incluidos nombres en romaji y direcciones en alfabeto latino.
- Entrenado para no marcar como PII nombres de famosos o históricos, nombres de empresas, topónimos aislados ni códigos de pedido o producto.
- No dispone de generación de texto, razonamiento, tool calling ni capacidades multimodales: es exclusivamente un detector de entidades.

## Casos de uso

- Saneado previo al envío a APIs de LLM: se enmascara el texto del usuario con Masker.mask o se pseudonimiza con Masker.pseudonymize antes de llamar a un modelo externo, y se restaura la respuesta con Masker.restore. La correspondencia estable entre etiquetas permite que el LLM mantenga la coherencia de referencias entre personas.
- Anonimización de logs y historiales de chat: se procesan los registros con el modelo antes de almacenarlos o exportarlos, de modo que los datos personales no queden en claro en sistemas de observabilidad o en volcados de depuración.
- Cumplimiento de protección de datos en la ingesta: filtro automático en pipelines de datos que detecta y sustituye PII antes de que el contenido llegue a almacenes analíticos o a conjuntos de entrenamiento.
- Compartición de datos de soporte con terceros: los tickets de atención al cliente se enmascaran antes de enviarlos a proveedores o equipos externos, conservando la estructura del texto para su análisis.
- Procesamiento en el navegador: con la variante ONNX int8 y transformers.js, el detector se ejecuta íntegramente en el cliente (unos 2 ms por frase), lo que permite ofrecer funciones de privacidad sin que el texto abandone el dispositivo.
- Enmascaramiento en tiempo real en aplicaciones de edición o formularios: la latencia de 36 ms por frase en CPU permite validar y ocultar PII mientras el usuario escribe o al enviar un formulario.
- Preprocesado en pipelines de CI/CD para pruebas: generar fixtures y datos de prueba anonimizados a partir de registros reales antes de usarlos en entornos de desarrollo.

## Benchmarks y rendimiento

Evaluación sobre frases generadas por Claude sin plantillas (test: 250 frases; blind: 300 frases, independiente y no usada para ajustar):

| Métrica | test | blind |
|---|---|---|
| F1 de coincidencia exacta | 0.937 | 0.904 |
| Precisión | 0.914 | 0.878 |
| Recall | 0.960 | 0.931 |
| Recall con solapamiento (proporción enmascarada) | 0.994 | 0.973 |

F1 por etiqueta en blind:

| Etiqueta | F1 | Muestras |
|---|---|---|
| PERSON | 0.88 | 213 |
| ADDRESS | 0.86 | 48 |
| POSTAL_CODE | 0.97 | 17 |
| PHONE | 0.96 | 57 |
| EMAIL | 0.99 | 36 |
| BIRTHDATE | 0.87 | 39 |
| MYNUMBER | 1.00 | 6 |
| CREDIT_CARD | 0.95 | 10 |
| BANK_ACCOUNT | 0.89 | 13 |
| IP_ADDRESS | 0.85 | 23 |
| PASSPORT | 0.96 | 12 |
| DRIVER_LICENSE | 1.00 | 7 |

Comparativa con otros modelos de PII para japonés, medida a nivel de carácter (solo etiquetas de PII), CPU con 6 hilos:

Conjunto A (blind, 300 frases generadas para este modelo; condición favorable al autor):

| Modelo | Parámetros | F1 carácter | Recall | ≥80 % de PII enmascarada | ms/frase |
|---|---|---|---|---|---|
| ja-pii-masker-30m | 37M | 0.966 | 0.974 | 0.956 | 6 |
| ja-pii-masker-130m | 132M | 0.964 | 0.973 | 0.950 | 29 |
| CheezOne/pii-detector-chinese-japanese-korean-english-small | 149M | 0.848 | 0.800 | 0.792 | 23 |
| OpenMed/OpenMed-PII-Japanese-BigMed-Large-560M-v1 | 560M | 0.795 | 0.727 | 0.669 | 73 |
| OpenMed/OpenMed-PII-Japanese-NomicMed-Large-395M-v1 | 395M | 0.779 | 0.713 | 0.543 | 101 |

Conjunto B (1.000 frases de la validación japonesa de ai4privacy/pii-masking-openpii-1.5m, no vistas por este modelo):

| Modelo | F1 carácter | Recall | ≥80 % enmascarada | ms/frase |
|---|---|---|---|---|
| ja-pii-masker-30m | 0.967 | 0.969 | 0.955 | 9 |
| ja-pii-masker-130m | 0.934 | 0.975 | 0.966 | 44 |
| CheezOne/pii-detector-…-small | 0.998 | 1.000 | 0.999 | 30 |
| OpenMed/…-BigMed-Large-560M-v1 | 0.833 | 0.726 | 0.709 | 136 |
| OpenMed/…-NomicMed-Large-395M-v1 | 0.751 | 0.612 | 0.487 | 222 |

El autor señala que el modelo CheezOne obtiene casi la puntuación máxima en B probablemente porque comparte el sistema de etiquetas y la distribución de datos de ai4privacy, mientras que en texto japonés natural (conjunto A) baja a 0.85.

## Requisitos de hardware

- Inferencia en CPU: viable y recomendada por el autor; unos 36 ms por frase con 4 hilos en Ryzen 7 7700X3D, y 29-44 ms por frase en las pruebas comparativas con 6 hilos.
- VRAM estimada: no disponible de forma explícita; por tamaño (132 M de parámetros) cabe holgadamente en cualquier GPU consumer, con un consumo de memoria del orden de cientos de MB en fp32.
- GPU recomendadas: no es necesario GPU; cualquier GPU consumer (RTX 3060 o superior) acelera la inferencia, pero el diseño está optimizado para CPU.
- Cabe en GPU consumer: sí, en cualquier modelo actual; también en navegador mediante ONNX int8 (unos 2 ms por frase).
- Opciones de despliegue: transformers (pipeline token-classification), onnxruntime, transformers.js (dtype "q8"), y la clase Masker incluida en el repositorio.
- Latencia y throughput: 36 ms/frase en CPU (4 hilos), 29 ms/frase (6 hilos) y 2 ms/frase en ONNX int8 según el autor; el throughput agregado no se especifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 carácter (A / B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ja-pii-masker-130m | 132M | no disponible | 0.964 / 0.934 | MIT | Hugging Face, ONNX, transformers.js |
| ja-pii-masker-30m | 37M | no disponible | 0.966 / 0.967 | no disponible en la información | Hugging Face |
| CheezOne/pii-detector-chinese-japanese-korean-english-small | 149M | no disponible | 0.848 / 0.998 | no disponible en la información | Hugging Face |
| OpenMed-PII-Japanese-BigMed-Large-560M-v1 | 560M | no disponible | 0.795 / 0.833 | no disponible en la información | Hugging Face |

El modelo de 30M del mismo autor obtiene resultados ligeramente superiores en los conjuntos de evaluación y es más rápido, por lo que la elección entre ambos debe basarse en pruebas propias. El modelo CheezOne rinde muy bien en datos de la distribución ai4privacy pero cae en texto japonés natural. Los modelos OpenMed, de mayor tamaño, obtienen peores resultados y son más lentos en las pruebas del autor.

## Limitaciones y advertencias

- Sesgos de evaluación: los conjuntos test y blind fueron generados por Claude y el conjunto A favorece al modelo del autor; los resultados en dominios reales pueden diferir.
- Riesgo de fuga: aunque el recall con solapamiento es alto (0.973 en blind), la coincidencia exacta es menor (F1 0.904), por lo que pueden quedar fragmentos de PII sin enmascarar o mal delimitados.
- Etiquetas con menor rendimiento: ADDRESS (F1 0.86), IP_ADDRESS (0.85), BIRTHDATE (0.87) y PERSON (0.88) son las más débiles; los nombres propios son también la categoría más frecuente.
- Ámbito lingüístico limitado: diseñado para japonés y texto mixto japonés-inglés; no se garantiza su comportamiento en otros idiomas.
- Falsos negativos en formatos atípicos: no se documenta cobertura de variantes poco comunes de números o direcciones fuera de los formatos vistos en el dataset sintético.
- Dependencia del dataset sintético: el entrenamiento con plantillas y PII falsa puede no representar la distribución de errores tipográficos, abreviaturas o jerga de textos reales.
- Licencia MIT: permite uso comercial, pero el modelo base sbintuitions/modernbert-ja-130m debe verificarse por separado en cuanto a sus condiciones.
- No es un sistema de cumplimiento normativo por sí solo: debe combinarse con revisión humana y controles adicionales en flujos sujetos a normativa de protección de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shibuya03/ja-pii-masker-130m
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Dataset de entrenamiento: https://huggingface.co/datasets/shibuya03/ja-pii-masking-synth
- Variante de 30M: https://huggingface.co/shibuya03/ja-pii-masker-30m
- Demo en el navegador: https://huggingface.co/spaces/shibuya03/ja-pii-masker
- Código en GitHub: https://github.com/shibu003/ja-pii-masker
- Archivos de la demo (incluye pii.js): https://huggingface.co/spaces/shibuya03/ja-pii-masker/tree/main
- Dataset de comparación ai4privacy: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
