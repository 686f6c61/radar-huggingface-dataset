# Tiendat88/vi-pii-mmbert-small

## Resumen

`vi-pii-mmbert-small` es un modelo de clasificación de tokens (token classification) para la detección de información personal identificable (PII) en texto en vietnamita, desarrollado por el usuario Tiendat88. Se apoya en el modelo base jhu-clsp/mmBERT-small y se distribuye con licencia MIT. Su finalidad es localizar y redactar datos sensibles antes de que el texto se envíe a un LLM o se escriba en ficheros de log.

La versión 0.3 cubre 15 etiquetas con identificadores específicos de Vietnam: nombres de persona, teléfono, correo electrónico, dirección (en formatos anteriores y posteriores a la reforma administrativa de julio de 2025), fecha de nacimiento, CCCD/CMND, código fiscal, cuenta y tarjeta bancaria, matrícula de vehículo, pasaporte, número de seguro social, tarjeta de seguro de salud, permiso de conducir y secretos como contraseñas, OTP, PIN, CVV o claves de API.

Es relevante porque la versión 0.3 se reentrenó desde cero sin los datos de UIT-ViHSD, un corpus restringido a uso de investigación con el que se habían entrenado las versiones 0.1 y 0.2. El cambio permite un uso comercial amable bajo MIT, a costa de renunciar a parte de la precisión de las versiones anteriores. El modelo tiene 140.653.471 parámetros según los metadatos del Hub y un tamaño de repositorio de 2,0 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modernbert), clasificación de tokens |
| Parametros totales | 140.653.471 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX int8 (onnx/model_quantized.onnx, 142 MB frente a 563 MB en FP32); safetensors en el repositorio |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia ModernBERT, construido sobre `jhu-clsp/mmBERT-small`, adaptado a una tarea de token classification con 15 etiquetas de entidad. La inferencia se expone mediante la librería `transformers` con `pipeline("token-classification")` y también en formato ONNX int8.

Según la model card, la versión 0.3 se entrenó desde cero sin ningún dato restringido a investigación: los comentarios de redes sociales de versiones anteriores se sustituyeron por frases en vietnamita procedentes de Tatoeba. Las fuentes de datos declaradas son `wikimedia/wikipedia`, `Helsinki-NLP/tatoeba` y el conjunto de evaluación `Tiendat88/vi-pii-bench`. El autor advierte de que la mayor parte de los datos de entrenamiento y los conjuntos de prueba son de autoría o generación por IA y no han sido revisados por personas. No se indica si se empleó RLHF, DPO u otra técnica de ajuste por preferencias.

## Capacidades

- Detección de entidades PII con etiquetado a nivel de token y reconstrucción de los límites de cada entidad.
- 15 categorías: `PERSON`, `PHONE`, `EMAIL`, `ADDRESS`, `DATE_OF_BIRTH`, `ID_CARD`, `TAX_CODE`, `BANK_ACCOUNT`, `BANK_CARD`, `LICENSE_PLATE`, `PASSPORT`, `SOCIAL_INSURANCE`, `HEALTH_INSURANCE`, `DRIVER_LICENSE` y `SECRET`.
- Reconocimiento de identificadores nacionales vietnamitas: CCCD de 12 dígitos, CMND de 9 dígitos, código fiscal, matrícula de vehículo, número de seguro social y tarjeta de seguro de salud.
- Direcciones en formatos antiguos y en el formato posterior a la reorganización administrativa de julio de 2025.
- Detección de secretos en texto: contraseñas, OTP, PIN, CVV y claves de API.
- Redacción mediante el script auxiliar `vi_pii.py`, que trocea textos largos y recompone los fragmentos.
- No dispone de soporte de tool calling, agentes, visión ni audio: es exclusivamente un clasificador de tokens.

## Casos de uso

- Redacción previa al envío a un LLM: pasar el texto del usuario por `vi_pii.py` para sustituir nombres, teléfonos o CCCD por etiquetas como `[PERSON]` o `[PHONE]` antes de llamar a un modelo de generación externo.
- Saneado de ficheros de log: procesar por lotes los registros de una aplicación para eliminar secretos (claves de API, OTP, CVV) y datos personales antes de almacenarlos o de exportarlos a una plataforma de observabilidad.
- Cumplimiento de privacidad en atención al cliente: enmascarar en tiempo real los datos que aparecen en conversaciones multi-turno antes de pasarlas a un bot o a un sistema de ticketing.
- Anonimización de conjuntos de datos: limpiar corpus de texto en vietnamita procedentes de Wikipedia o de fuentes propias antes de publicarlos o de usarlos para entrenamiento.
- Filtro de entrada en pipelines de ingesta documental: detectar números de documento y cuentas bancarias en formularios o correos entrantes para enrutar los que requieran tratamiento protegido.
- Evaluación de exposiciones en auditorías de seguridad: ejecutar el modelo sobre los datos de una base para localizar secretos y PII filtrados accidentalmente.
- Inferencia en el borde con ONNX int8: desplegar la versión cuantizada de 142 MB en un servidor o dispositivo con CPU para redacción en local sin GPU.

## Benchmarks y rendimiento

F1 a nivel de entidad (coincidencia exacta de etiqueta y límites), según la model card del autor. Las puntuaciones se midieron con el helper `vi_pii.py`; el uso del `pipeline` simple da 0.954 en vez de 0.971 sobre el conjunto escrito a mano en 0.3.

| Etiqueta | Escrito a mano, 0.3 | n | Sintetico, 0.3 |
|---|---|---|---|
| PERSON | 0.947 | 57 | 0.926 |
| PHONE | 0.950 | 20 | 0.995 |
| EMAIL | 1.000 | 8 | 1.000 |
| ADDRESS | 0.944 | 18 | 0.923 |
| DATE_OF_BIRTH | 1.000 | 14 | 0.997 |
| ID_CARD | 1.000 | 9 | 0.998 |
| TAX_CODE | 1.000 | 5 | 0.995 |
| BANK_ACCOUNT | 1.000 | 7 | 0.979 |
| BANK_CARD | 1.000 | 5 | 0.932 |
| LICENSE_PLATE | 1.000 | 6 | 1.000 |
| PASSPORT | 1.000 | 3 | 1.000 |
| SOCIAL_INSURANCE | 1.000 | 3 | 0.990 |
| HEALTH_INSURANCE | 1.000 | 3 | 0.989 |
| DRIVER_LICENSE | 1.000 | 3 | 1.000 |
| SECRET | 1.000 | 12 | 0.905 |
| Micro total | 0.971 (P 0.971, R 0.971) | 173 | 0.961 |

| Conjunto de evaluacion | 0.2 | 0.3 |
|---|---|---|
| Escrito a mano | 0.971 | 0.971 |
| Held-out | 0.981 | 0.962 |
| Held-out, frases limpias marcadas | 1/33 | 3/33 |
| Escrito a mano, frases limpias marcadas | 0/50 | 0/50 |
| Validation escrita a mano | 0.926 | 0.947 |
| Sintetico | 0.972 | 0.961 |

Comparación FP32 frente a ONNX int8 en versión 0.3, con la misma estrategia de unión del helper: escrito a mano 0.971 → 0.945, validation 0.947 → 0.918 y 600 muestras sintéticas 0.961 → 0.952.

## Requisitos de hardware

- Pesos FP32 en safetensors: aproximadamente 563 MB, lo que permite inferencia en CPU sin GPU.
- Versión ONNX int8: 142 MB, cerca de cuatro veces menor, apta para entornos sin GPU o con memoria muy limitada.
- Latencia declarada por el autor: unos 15 ms por frase corta en CPU Apple M3 Max.
- Cabe sobradamente en GPU de consumo de cualquier generación reciente (por ejemplo RTX 3060, RTX 4090) y también en CPU de portátiles y servidores.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, runtime de ONNX, o el helper `vi_pii.py` incluido en el repositorio. No se mencionan integraciones con vLLM, TGI o Ollama por tratarse de un encoder de clasificación y no de un modelo generativo.
- Throughput en GPU no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Rendimiento PII en vietnamita |
|---|---|---|---|---|---|
| Tiendat88/vi-pii-mmbert-small (0.3) | Encoder, token classification | 140.653.471 | no disponible | MIT | F1 0.971 en conjunto escrito a mano; 0.961 sintético |
| Tiendat88/vi-pii-mmbert-small (revision v0.2) | Encoder, token classification | no disponible | no disponible | MIT (datos de entrenamiento restringidos) | F1 0.981 en held-out, 0.971 escrito a mano; no apto para uso comercial |
| jhu-clsp/mmBERT-small | Encoder base | no disponible | no disponible | no disponible en la información facilitada | no disponible (modelo base sin ajuste a PII) |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La versión 0.3 está etiquetada como tal en la model card: la mayor parte de los datos de entrenamiento y de prueba es de autoría o generación por IA y no ha sido revisada por personas. Se recomienda validar con datos propios antes de usar en producción.
- El autor indica explícitamente que no es más preciso que la versión 0.2: igual en el conjunto escrito a mano (0.971), mejor en direcciones (0.865 → 0.944), peor en nombres de persona (0.982 → 0.947) y peor en el conjunto held-out (0.981 → 0.962). El motivo del lanzamiento es la licencia de los datos.
- Las versiones 0.1 y 0.2 se entrenaron parcialmente con UIT-ViHSD, de uso exclusivamente investigador, y no deben emplearse con fines comerciales.
- Peor precisión en la detección de nombres de persona (0.947) respecto a la versión anterior.
- Falsos positivos: 3 de 33 frases limpias marcadas en el conjunto held-out y 0 de 50 en el escrito a mano.
- El uso del `pipeline` estándar de `transformers` reduce la F1 de 0.971 a 0.954 en el conjunto escrito a mano frente al helper `vi_pii.py`; si se usa directamente, la precisión será menor.
- La cuantización ONNX int8 reduce la F1 en todos los conjuntos evaluados (hasta 0,029 puntos en validation escrita a mano).
- El idioma soportado es únicamente vietnamita; no se declaran otros idiomas.
- La longitud de contexto del modelo no se especifica; el helper trocea textos largos, pero el modelo subyacente tiene un límite no documentado.
- Los conjuntos de evaluación son pequeños (por ejemplo, pasaporte, seguro social, seguro de salud y permiso de conducir tienen 3 muestras cada uno), por lo que las métricas de esas etiquetas tienen alta varianza.
- Riesgo de alucinación como etiquetado erróneo de entidades inexistentes, especialmente en texto de dominios distintos a los de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/vi-pii-mmbert-small
- Datasets de entrenamiento y evaluación citados: https://huggingface.co/datasets/wikimedia/wikipedia , https://huggingface.co/datasets/Helsinki-NLP/tatoeba , https://huggingface.co/datasets/Tiendat88/vi-pii-bench
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
