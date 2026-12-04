# shoresh-labs/seter-pii-he-ar-fast

## Resumen

Seter PII Fast es un modelo de clasificación de tokens (token classification) especializado en la detección y redacción de datos personales (PII) en hebreo, árabe e inglés, incluido texto con mezcla de idiomas. Lo desarrolla Shoresh Labs y se distribuye con licencia MIT. Está construido sobre el modelo base multilingüe jhu-clsp/mmBERT-base y cuenta con 307.538.699 parámetros totales. Su propósito es cubrir el hueco de los detectores de PII gratuitos, que rinden bien en inglés pero fallan con nombres propios en hebreo y árabe, especialmente nombres de pila aislados, nombres con prefijos adjuntos (ל/ו/ש), títulos (עו"ד, د.) y kunyas árabes (أبو …).

La versión actual del repositorio es la v1.1.2 (25 de noviembre de 2026), que incluye los pesos de la v1.1, un `config.json` compatible con transformers 4.x y un archivo ONNX int8 de 369 MB. El modelo está pensado como opción por defecto para ejecución local en CPU de portátil y para tráfico de guardrail en vivo: mide 18 ms en una frase corta y 275 ms en un registro de 1.500 caracteres con 4 hilos, consumiendo 603 MB de RAM. Para trabajos por lotes sin conexión que requieran mayor precisión, el autor remite a la variante grande seter-pii-he-ar v1.2 (559M).

La relevancia del modelo radica en su orientación a cumplimiento normativo (RGPD, ley israelí de privacidad y enmienda 13) y en que la inferencia se ejecuta íntegramente en local, sin enviar el texto a ningún servicio externo. Emite cinco etiquetas: `private_person`, `private_address`, `private_phone`, `private_email` y `account_number`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | mmBERT-base (transformer encoder, base_model jhu-clsp/mmBERT-base) |
| Parámetros totales | 307.538.699 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ~8k tokens |
| Tipos de cuantización | int8 ONNX (`onnx/model_quantized.onnx`, 369 MB); pesos fp32 en safetensors |
| Idiomas soportados | he (hebreo), ar (árabe), en (inglés), incluido texto mixto |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (incluye variante int8 cuantizada) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo mmBERT-base con 308M parámetros y una ventana de contexto de aproximadamente 8k tokens, adaptado mediante fine-tuning para token classification (reconocimiento de entidades nombradas orientado a PII). La cabeza de clasificación emite las cinco etiquetas de PII mencionadas. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO; el modelo card indica que el conjunto de evaluación de 150 documentos se escribió de forma independiente a REDACT y al generador de datos de entrenamiento.

El autor publica un decodificador propio, `seter_entities.py`, que incluye una limpieza de números de cuenta y un preset opcional `strict-ids` que enmascara únicamente identidades y números financieros. Las cifras de benchmark se refieren a este decodificador publicado. El modelo card advierte que el conjunto de evaluación es pequeño, fue redactado y etiquetado por un modelo de IA a partir de una política escrita y revisado por un segundo revisor de IA por idioma, no por una persona, y que la política la escribió el mismo autor que las clases de entrenamiento, lo que favorece a estas.

## Capacidades

- Detección de PII en hebreo, árabe e inglés, incluido texto con mezcla de idiomas.
- Reconocimiento de nombres de pila aislados, nombres con prefijos adjuntos (ל/ו/ש), títulos (עו"ד, د.) y kunyas árabes (أبو …).
- Clasificación en cinco etiquetas: `private_person`, `private_address`, `private_phone`, `private_email`, `account_number`.
- Ejecución local en CPU de portátil mediante ONNX int8 (369 MB en disco, 603 MB de RAM).
- Uso en navegador: el demo en línea no envía el texto escrito fuera de la página; compatible con transformers-js.
- Despliegue detrás de seter-guard para guardrails en vivo.
- Decodificador publicado con limpieza de números de cuenta y preset `strict-ids`.
- No se documentan en la información disponible capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un modelo exclusivamente de token classification.

## Casos de uso

- Redacción de PII en atención al cliente: el modelo detecta nombres, direcciones, teléfonos, correos y números de cuenta en tickets y chats multi-turno en hebreo, árabe e inglés, y permite enmascararlos antes de almacenar o reenviar la conversación.
- Guardrail en vivo en aplicaciones web: con 18 ms por frase corta en CPU de 4 hilos, se puede integrar en el flujo de entrada para bloquear o anonimizar datos personales antes de que lleguen a un LLM o a un registro.
- Cumplimiento de RGPD y ley israelí de privacidad (enmienda 13): sirve para anonimizar registros de RR. HH., notas médicas y formularios antes de su tratamiento o conservación.
- Procesamiento de documentos legales: detección de nombres, direcciones y números de cuenta en cartas legales y expedientes, con el preset `strict-ids` para enmascarar solo identidades y números financieros.
- Anonimización de logs y datos de telemetría: el modelo puede ejecutarse localmente sobre lotes de logs para eliminar PII antes de su análisis o compartición.
- Redacción en el navegador: mediante transformers-js y el archivo ONNX int8, se puede ofrecer una herramienta de anonimización que nunca envía el texto del usuario fuera de la página.
- Preprocesado para pipelines de datos: limpieza de PII en conjuntos de datos de entrenamiento o evaluación en hebreo y árabe antes de su publicación.

## Benchmarks y rendimiento

Documentos reservados (150 documentos: 50 hebreo, 50 árabe, 50 inglés; 2.480 spans etiquetados; 672-1.819 caracteres cada uno):

| Métrica | fast v1.0 | fast v1.1 (pesos publicados) | fast v1.1, media de 3 semillas | fast v1.1 con decodificador publicado | large v1.2 |
|---|---|---|---|---|---|
| F1 de caracteres | 0.870 | 0.947 | 0.942 | 0.953 | 0.968 |
| Precisión de caracteres | 0.799 | 0.916 | 0.907 | 0.929 | 0.962 |
| Recuerdo de caracteres | 0.955 | 0.980 | 0.980 | 0.979 | 0.975 |
| Entidades cubiertas por completo | 0.885 | 0.956 | 0.954 | 0.954 | 0.961 |
| Spans predichos sin entidad etiquetada | 984 | 317 | 350 | 259 | 117 |
| F1 hebreo / árabe / inglés | 0.833 / 0.886 / 0.889 | 0.943 / 0.945 / 0.953 | 0.929 / 0.944 / 0.952 | 0.947 / 0.951 / 0.962 | 0.969 / 0.973 / 0.963 |

El archivo int8 de la v1.1.2 con el decodificador publicado obtiene F1 0.954 (precisión 0.931, recuerdo 0.979), y los pesos de la large v1.2 alcanzan 0.972. Sobre 150 documentos reservados, la large v1.2 puntúa F1 de caracteres 0.972 con el decodificador publicado, frente a 0.954 del archivo int8 de la fast.

Benchmark independiente REDACT (subconjuntos hebreo, árabe e inglés; solo evaluación, nunca usado para entrenamiento):

| Idioma | openai/privacy-filter F1 | seter-pii-he-ar-fast v1.0 F1 | seter-pii-he-ar-fast v1.1 F1 |
|---|---|---|---|
| Hebreo | no disponible | no disponible | no disponible |
| Árabe | no disponible | no disponible | no disponible |
| Inglés | no disponible | no disponible | no disponible |

Otras cifras publicadas: REDACT con los pesos publicados (fp32) en árabe, 0.911. Recuerdo de nombres de pila aislados con recall@50%: hebreo 0.886, árabe 0.940, inglés 0.990. El archivo int8 de la v1.1.2 obtiene F1 final de hebreo 0.897, árabe 0.909 e inglés 0.871. Conjunto de 50 frases (F1 de caracteres permisivo, fp32): 0.991.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el archivo int8 ONNX ocupa 369 MB en disco y 603 MB de RAM con 4 hilos. Los pesos fp32 en safetensors requieren aproximadamente 1,2 GB en memoria (307,5M parámetros × 4 bytes).
- GPU recomendadas: no se especifican en la información disponible; el modelo está optimizado para CPU.
- Cabe en cualquier portátil convencional: el modelo card indica ejecución local en CPU de portátil con 603 MB de RAM.
- Opciones de despliegue: ONNX Runtime (archivo int8), transformers (safetensors), transformers-js en navegador, y detrás de seter-guard.
- Latencia: 18 ms en una frase corta y 275 ms en un registro de 1.500 caracteres, con 4 hilos. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 (documentos reservados) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seter-pii-he-ar-fast v1.1.2 | 307,5M | ~8k | 0.953 (0.954 int8 con decodificador) | MIT | Hugging Face |
| seter-pii-he-ar (large) v1.2 | 559M | no disponible | 0.968 (0.972 con decodificador) | no disponible en la información | Hugging Face |
| openai/privacy-filter | no disponible | no disponible | no disponible (comparado en REDACT) | no disponible | no disponible |

## Limitaciones y advertencias

- El conjunto de evaluación es pequeño (150 documentos) y fue redactado y etiquetado por un modelo de IA, revisado por un segundo revisor de IA, no por personas; la política de etiquetado la escribió el mismo autor que las clases de entrenamiento, lo que puede favorecerlas.
- El modelo fast etiqueta aproximadamente 2,7 veces más spans espurios que el large; el hebreo es su punto más débil en precisión (0.906 con los pesos publicados, 0.884 de media entre semillas).
- Riesgo de alucinación de entidades: los spans predichos que no tocan ninguna entidad etiquetada son 317 con los pesos publicados, frente a 117 del large.
- Cobertura limitada a tres idiomas (hebreo, árabe, inglés); no se documenta soporte de otros idiomas.
- El decodificador recomendado incluye limpieza de números de cuenta; sin él, las cifras de F1 bajan ligeramente (0.947 frente a 0.953).
- Para producción se recomienda fijar la revisión (`revision="v1.1.2"`); las versiones anteriores quedan disponibles como revisiones v1.1.1, v1.1 y v1.0.
- Licencia MIT: permite uso comercial, pero no se detallan en la información disponible garantías ni limitaciones adicionales de responsabilidad.
- No se documentan sesgos específicos por grupo demográfico en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shoresh-labs/seter-pii-he-ar-fast
- Variante large: https://huggingface.co/shoresh-labs/seter-pii-he-ar
- Demo en navegador: https://huggingface.co/spaces/yinonov/seter-demo
- Repositorio seter-guard: https://github.com/Shoresh-Labs/seter-guard
- Paper REDACT: https://arxiv.org/abs/2606.19881
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Organización: https://huggingface.co/shoresh-labs
