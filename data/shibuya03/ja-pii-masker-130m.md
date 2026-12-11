# shibuya03/ja-pii-masker-130m

## Resumen

ja-pii-masker-130m es un modelo de clasificación de tokens (token classification) especializado en la detección y enmascarado de información personal (PII) en textos en japonés, con capacidad de procesar también fragmentos mixtos japonés-inglés. Lo desarrolla el usuario shibuya03 y se construye sobre el modelo base sbintuitions/modernbert-ja-130m, una variante japonesa de la arquitectura ModernBERT con 132.416.025 parámetros totales. Resuelve un problema muy concreto: identificar doce categorías de datos personales (nombre, dirección, teléfono, correo, fecha de nacimiento, MyNumber, tarjeta de crédito, cuenta bancaria, IP, pasaporte y permiso de conducir) antes de enviar texto a un LLM externo, registrar logs o compartir conjuntos de datos.

Su relevancia práctica radica en el tamaño: al rondar los 130 millones de parámetros, puede ejecutarse en CPU sin GPU a unos 36 ms por frase (medido en un Ryzen 7 7700X3D con 4 hilos) y en versión ONNX int8 a unos 2 ms por frase, lo que lo hace viable para preprocesado en línea, navegador (transformers.js) o pipelines de anonimización de alto volumen. Incluye utilidades de posprocesado (`pii.py`, `pii.js`) que gestionan el recorte de tratamientos honoríficos y la unión de fragmentos numéricos, además de funciones de pseudonimización reversible para preservar la coherencia de entidades al pasar texto por un LLM y restaurarlas después.

La licencia es MIT, lo que permite uso comercial sin restricciones adicionales, y el modelo se distribuye en safetensors y ONNX (incluida una variante int8). Está publicado en diciembre de 2026 con 40 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) para clasificación de tokens |
| Parametros totales | 132.416.025 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX int8 (`onnx/model_quantized.onnx`); safetensors en precisión original |
| Idiomas soportados | japonés (ja) e inglés (en), incluido texto mixto |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (float e int8) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT adaptado a clasificación de tokens (etiquetado BIO por carácter/token) sobre la base sbintuitions/modernbert-ja-130m. ModernBERT sustituye la atención tradicional por atención con rotación posicional y alterna capas de atención global y local, lo que reduce coste computacional en secuencias largas; el modelo base está preentrenado específicamente en japonés. La cabeza de clasificación emite las doce etiquetas PII documentadas (PERSON, ADDRESS, POSTAL_CODE, PHONE, EMAIL, BIRTHDATE, MYNUMBER, CREDIT_CARD, BANK_ACCOUNT, IP_ADDRESS, PASSPORT, DRIVER_LICENSE).

El entrenamiento se realizó sobre el dataset sintético shibuya03/ja-pii-masking-synth, generado con plantillas y PII falsa. La model card indica que el ajuste se orientó deliberadamente a no enmascarar nombres de famosos, personajes históricos, nombres de empresas, topónimos aislados ni números de pedido o códigos de producto, tratando de reducir falsos positivos en esos casos. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (poco habituales en un modelo de etiquetado). La evaluación se hizo sobre dos conjuntos escritos manualmente: test (250 frases) y blind (300 frases de otro autor, no usadas en ajuste), con un 25 % de frases trampa sin PII.

## Capacidades

- Detección de doce tipos de PII en japonés: nombre, dirección, código postal, teléfono, correo electrónico, fecha de nacimiento, MyNumber, tarjeta de crédito, cuenta bancaria, dirección IP (v4/v6), pasaporte y permiso de conducir.
- Manejo de variantes de escritura: kanji, kana, romaji, nombres extranjeros, furigana, formatos con +81, paréntesis, ancho completo y notación leída en voz alta.
- Exclusión de tratamientos honoríficos (san, sama) del span de PERSON, con posprocesado específico en `pii.py`.
- Pseudonimización reversible: `pseudonymize` sustituye entidades por marcadores numerados consistentes (`[PERSON_1]`, `[PHONE_1]`) y `restore` revierte el texto tras pasar por un LLM.
- Enmascarado directo (`mask`) y extracción de entidades con offsets (`find`).
- Uso vía pipeline de transformers con `aggregation_strategy="simple"`.
- Ejecución en navegador y Node.js mediante transformers.js con ONNX int8 (dtype `q8`).
- Procesamiento de texto mixto japonés-inglés.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo discriminativo de etiquetado.

## Casos de uso

- Preprocesado antes de enviar texto a un LLM externo: se aplica `pseudonymize` al prompt, se envía la versión enmascarada a la API y se restaura la respuesta con `restore`, manteniendo la coherencia de entidades sin exponer datos personales.
- Anonimización de logs y historiales de chat: integrado como etapa previa al almacenamiento, detecta teléfonos, correos y nombres en registros de aplicaciones con latencia de decenas de milisegundos por frase en CPU.
- Cumplimiento normativo en atención al cliente: enmascarado de transcripciones y tickets antes de compartirlos con equipos internos o proveedores, con una tasa de ocultación (overlap recall) de 0,973 en el conjunto blind.
- Anonimización de conjuntos de datos para investigación: procesado por lotes de corpus japoneses antes de su publicación o cesión, usando la versión ONNX int8 para maximizar el rendimiento por núcleo.
- Ejecución en el navegador: con transformers.js y el modelo int8, el texto del usuario no sale del dispositivo, adecuado para formularios web, extensiones o herramientas internas de tratamiento de datos sensibles.
- Detección de PII en correos y documentos corporativos: extracción de entidades con offsets para clasificar o redactar automáticamente mensajes que contienen MyNumber, tarjetas o cuentas bancarias antes de su archivado.
- Enmascarado en tiempo real en pasarelas de texto: con 2 ms por frase en int8, puede colocarse delante de servicios de generación para filtrar entradas y salidas.

## Benchmarks y rendimiento

Evaluación propia del autor sobre frases escritas manualmente (no sintéticas):

| Metrica | test (250 frases) | blind (300 frases) |
|---|---|---|
| F1 exacto | 0,937 | 0,904 |
| Precisión | 0,914 | 0,878 |
| Recall | 0,960 | 0,931 |
| Overlap recall (proporción ocultada) | 0,994 | 0,973 |

F1 por etiqueta en blind: PERSON 0,88 (213 casos), ADDRESS 0,86 (48), POSTAL_CODE 0,97 (17), PHONE 0,96 (57), EMAIL 0,99 (36), BIRTHDATE 0,87 (39), MYNUMBER 1,00 (6), CREDIT_CARD 0,95 (10), BANK_ACCOUNT 0,89 (13), IP_ADDRESS 0,85 (23), PASSPORT 0,96 (12), DRIVER_LICENSE 1,00 (7).

Comparativa del autor con otros modelos japoneses de PII, métrica a nivel de carácter, CPU con 6 hilos:

| Modelo | Parámetros | F1 carácter (blind) | Recall (blind) | ms/frase (blind) | F1 carácter (OpenPII val) |
|---|---|---|---|---|---|
| ja-pii-masker-30m | 37M | 0,966 | 0,974 | 6 | 0,967 |
| ja-pii-masker-130m | 132M | 0,964 | 0,973 | 29 | 0,934 |
| CheezOne/pii-detector-...-small | 149M | 0,848 | 0,800 | 23 | 0,998 |
| OpenMed-PII-Japanese-BigMed-Large-560M-v1 | 560M | 0,795 | 0,727 | 73 | 0,833 |
| OpenMed-PII-Japanese-NomicMed-Large-395M-v1 | 395M | 0,779 | 0,713 | 101 | 0,751 |

El autor advierte que el conjunto blind es propio (condición favorable) y que el modelo CheezOne obtiene resultados casi perfectos en la validación de ai4privacy porque comparte sistema de etiquetas y probablemente datos de entrenamiento con esa fuente.

## Requisitos de hardware

- Inferencia en CPU viable: 36 ms por frase en Ryzen 7 7700X3D con 4 hilos (versión float), 29 ms/frase en la comparativa con 6 hilos, y aproximadamente 2 ms/frase con ONNX int8.
- VRAM estimada: inferior a 1 GB en float32 para los 132M parámetros; el repositorio completo ocupa 1,2 GB incluyendo safetensors y ONNX. Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1650 o iGPU con suficiente memoria compartida.
- GPU recomendadas: no requiere GPU; para lotes grandes, cualquier GPU moderna (RTX 3060 en adelante, A10, L4) acelera el throughput, aunque el cuello de botella suele ser el tokenizador y el posprocesado.
- Despliegue: transformers (pipeline token-classification), ONNX Runtime, transformers.js en navegador o Node.js, y servidores de inferencia compatibles con endpoints (el tag `endpoints_compatible` está presente).
- Throughput estimado: a 2 ms/frase en int8, del orden de 500 frases por segundo por núcleo en el mejor caso; en float y CPU de 4 hilos, unas 28 frases por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 carácter (blind) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ja-pii-masker-130m | 132M | no disponible | 0,964 | MIT | Hugging Face, ONNX incluido |
| ja-pii-masker-30m | 37M | no disponible | 0,966 | MIT (según repo del autor) | Hugging Face |
| CheezOne/pii-detector-chinese-japanese-korean-english-small | 149M | no disponible | 0,848 | no disponible | Hugging Face |
| OpenMed-PII-Japanese-BigMed-Large-560M-v1 | 560M | no disponible | 0,795 | no disponible | Hugging Face |

El modelo de 30M del mismo autor iguala o supera ligeramente al de 130M en las evaluaciones publicadas y es cuatro veces más rápido, por lo que la elección entre ambos depende de si se prioriza latencia o robustez en dominios no cubiertos por los conjuntos de prueba.

## Limitaciones y advertencias

- El conjunto de evaluación blind es propio del autor, lo que favorece al modelo; los resultados en dominios reales pueden ser inferiores.
- El entrenamiento se basa en datos sintéticos generados por plantillas; la generalización a jerga, dialectos, errores ortográficos o formatos atípicos no está documentada.
- IP_ADDRESS (0,85) y ADDRESS (0,86) son las etiquetas con menor F1 en blind; las direcciones largas y las IPv6 pueden requerir revisión manual.
- Riesgo de falsos negativos en PII poco frecuente o embebida en estructuras no vistas (tablas, JSON anidado, texto OCR ruidoso).
- Riesgo de falsos positivos en números que se parecen a identificadores (códigos de pedido, números de serie), aunque el modelo se entrenó para evitarlos.
- Solo cubre japonés e inglés; no debe usarse con otros idiomas.
- No se documenta la longitud máxima de contexto soportada; para documentos largos habrá que fragmentar y gestionar entidades que cruzan fragmentos.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías; para cumplimiento normativo estricto conviene auditar los falsos negativos en el dominio propio.
- La pseudonimización consistente puede filtrar información por estructura (número de entidades, relaciones), por lo que no equivale a anonimización irreversible.
- Modelo con muy poca adopción (40 descargas, 0 likes) y sin validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shibuya03/ja-pii-masker-130m
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Variante de 30M: https://huggingface.co/shibuya03/ja-pii-masker-30m
- Demo en el navegador (Space): https://huggingface.co/spaces/shibuya03/ja-pii-masker
- Archivos del Space (incluye `pii.js`): https://huggingface.co/spaces/shibuya03/ja-pii-masker/tree/main
- Dataset de entrenamiento: https://huggingface.co/datasets/shibuya03/ja-pii-masking-synth
- Modelo comparable CheezOne: https://huggingface.co/CheezOne/pii-detector-chinese-japanese-korean-english-small
- Modelo comparable OpenMed BigMed: https://huggingface.co/OpenMed/OpenMed-PII-Japanese-BigMed-Large-560M-v1
- Modelo comparable OpenMed NomicMed: https://huggingface.co/OpenMed/OpenMed-PII-Japanese-NomicMed-Large-395M-v1
