# Tiendat88/vi-pii-mmbert-small

## Resumen

vi-pii-mmbert-small es un modelo de clasificación de tokens (token classification) afinado a partir de jhu-clsp/mmBERT-small que detecta información de identificación personal (PII) en textos en vietnamita, con especial atención a identificadores propios de Vietnam como el CCCD (cédula de ciudadanía de 12 dígitos), códigos fiscales, números de la seguridad social, matrículas de vehículos, cuentas y tarjetas bancarias, pasaportes o direcciones. Lo desarrolla el usuario Tiendat88 y se publica bajo licencia MIT con 140,65 millones de parámetros.

El problema que resuelve es el redactado (redaction) previo de datos personales antes de enviar texto a un LLM o de escribir registros en logs. Incluye un script auxiliar (`vi_pii.py`) que trocea textos largos y sustituye las entidades detectadas por marcadores como `[PERSON]` o `[PHONE]`. Es relevante porque el ecosistema de modelos de privacidad para vietnamita es escaso y este cubre formatos de identificador específicos del país, incluyendo direcciones en formato anterior y posterior a la reorganización administrativa de julio de 2025.

Se trata de una versión 0.1: todos los PII del conjunto de entrenamiento son sintéticos y el conjunto de evaluación escrito a mano no ha sido revisado por personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder BERT (base: jhu-clsp/mmBERT-small, ModernBERT) |
| Parametros totales | 140.653.471 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; pesos en safetensors (fp32/bf16 segun uso de transformers) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder multilingüe basado en ModernBERT, y se especializa en clasificación de tokens secuencial con 15 etiquetas de PII: `PERSON`, `PHONE`, `EMAIL`, `ADDRESS`, `DATE_OF_BIRTH`, `ID_CARD`, `TAX_CODE`, `BANK_ACCOUNT`, `BANK_CARD`, `LICENSE_PLATE`, `PASSPORT`, `SOCIAL_INSURANCE`, `HEALTH_INSURANCE`, `DRIVER_LICENSE` y `SECRET` (contraseñas, OTP, PIN, CVV).

El entrenamiento se realizó con 146.000 muestras sintéticas generadas a partir de plantillas de frases y valores aleatorios con formatos vietnamitas correctos (los números de tarjeta bancaria usan a propósito un dígito de verificación Luhn incorrecto para no colisionar con números reales). Los datos incluyen texto sin tildes, minúsculas, mayúsculas, teencode, errores tipográficos, formularios, JSON, logs y frases deliberadamente confusas (códigos de pedido, líneas de atención al cliente, precios, nombres de calles). Además se añadieron 10.240 fragmentos reales sin PII como ejemplos negativos: 5.820 de Wikipedia en vietnamita (CC BY-SA) y 4.420 comentarios de `huyleit/vietnamese-social-moderation` (MIT, incluye UIT-ViHSD). No se menciona en la información disponible si hubo RLHF, DPO u otra fase de alineación posterior.

## Capacidades

- Detección de entidades PII en vietnamita con etiquetado a nivel de token y agregación de entidades.
- Reconocimiento de identificadores vietnamitas específicos: CCCD de 12 dígitos y CMND de 9, código fiscal, número de seguridad social (BHXH), tarjeta sanitaria (BHYT), permiso de conducir, pasaporte, matrícula de vehículo, cuentas y tarjetas bancarias.
- Detección de datos de contacto: nombre de persona, teléfono (móvil y fijo), correo electrónico y dirección postal (formatos antiguo y posterior a julio de 2025).
- Detección de secretos: contraseñas, códigos OTP, PIN y CVV (`SECRET`).
- Redacción automática mediante el script auxiliar `vi_pii.py`, que trocea textos largos y reemplaza las entidades por marcadores.
- Robustez ante texto sin tildes, teencode y errores tipográficos, según la composición declarada del conjunto de entrenamiento.
- No incluye tool calling, ni razonamiento multi-paso, ni capacidades de visión o audio: es un modelo puramente extractivo de etiquetado.

## Casos de uso

- Redacción previa antes de llamadas a LLM: se pasa el texto del usuario por `ViPII().redact()` antes de reenviarlo a un modelo generativo, de modo que nombre, teléfono o CCCD se sustituyen por `[PERSON]`, `[PHONE]` u otros marcadores y no salen de la infraestructura propia.
- Enmascarado de logs de producción: el modelo se puede insertar en el pipeline de loguru o de cualquier logger como filtro previo al volcado, detectando teléfonos y cuentas bancarias que aparezcan en mensajes de error o trazas de aplicación.
- Moderación de comunidades: sobre comentarios de redes sociales (conjunto de prueba con 800 comentarios, 0,2% con etiquetas no `PERSON`), permite ocultar o advertir cuando un usuario publica datos personales propios o ajenos.
- Cumplimiento de protección de datos en formularios y JSON: la robustez declarada ante JSON y formularios permite usarlo en pipelines de ingesta para marcar campos que contengan identificadores vietnamitas antes de almacenarlos en un lago de datos.
- Anonimización de corpus para investigación: al ser MIT y ligero, se puede aplicar por lotes sobre corpus en vietnamita para liberar datasets anonimizados o crear conjuntos de evaluación sin PII.
- Detección de secretos filtrados: la etiqueta `SECRET` permite alertar cuando un ticket de soporte o un correo contiene contraseñas, OTP o CVV antes de que el mensaje se envíe o archive.
- Filtro guardrail en cuadernos y herramientas internas: por su latencia declarada de ~16 ms por frase corta en CPU Apple M3 Max, puede ejecutarse en el portátil del analista como paso previo a pegar texto sensible en herramientas colaborativas.

## Benchmarks y rendimiento

El autor publica resultados F1 a nivel de entidad, con correspondencia exacta de etiqueta y límites, sobre un conjunto escrito a mano (`Tiendat88/vi-pii-bench`, 151 frases, 50 sin PII) y sobre un conjunto sintético de 1.500 muestras:

| Etiqueta | F1 en escrito a mano | n | F1 en sintético |
|---|---|---|---|
| `PERSON` | 0,911 | 57 | 0,903 |
| `PHONE` | 0,950 | 20 | 0,978 |
| `EMAIL` | 1,000 | 8 | 1,000 |
| `ADDRESS` | 0,833 | 18 | 0,913 |
| `DATE_OF_BIRTH` | 0,897 | 14 | 0,995 |
| `ID_CARD` | 1,000 | 9 | 0,994 |
| `TAX_CODE` | 1,000 | 5 | 0,995 |
| `BANK_ACCOUNT` | 1,000 | 7 | 0,979 |
| `BANK_CARD` | 1,000 | 5 | 0,962 |
| `LICENSE_PLATE` | 1,000 | 6 | 0,993 |
| `PASSPORT` | 1,000 | 3 | 1,000 |
| `SOCIAL_INSURANCE` | 1,000 | 3 | 1,000 |
| `HEALTH_INSURANCE` | 1,000 | 3 | 1,000 |
| `DRIVER_LICENSE` | 1,000 | 3 | 1,000 |
| `SECRET` | 0,889 | 12 | 0,905 |
| Micro total | 0,931 (P 0,926, R 0,936) | 173 | 0,955 |

Falsos positivos declarados: 1 de 50 frases limpias en el conjunto escrito a mano y 24 de 382 en el sintético. Sobre texto real no etiquetado se reportan 2 de 800 comentarios de redes sociales con alguna etiqueta distinta de `PERSON` (0,2%) y 59 de 800 con etiqueta `PERSON` (7,4%); en Wikipedia en vietnamita, 1 de 471 con etiqueta no `PERSON` (0,2%) y 11 de 471 con `PERSON` (2,3%).

Comparación a nivel de carácter (¿es PII o no?), sobre el mismo conjunto escrito a mano:

| Modelo | Precisión | Recall | F1 | Frases limpias marcadas |
|---|---|---|---|---|
| vi-pii-mmbert-small | 0,983 | 0,971 | 0,977 | 1/50 |
| OpenMed PII Vietnamese SuperClinical Small 44M (todas las etiquetas) | 0,697 | 0,822 | 0,755 | 43/50 |
| OpenMed PII Vietnamese SuperClinical Small 44M (etiquetas fuera de alcance eliminadas) | 0,832 | 0,807 | 0,819 | 30/50 |

## Requisitos de hardware

- VRAM estimada para inferencia: 140,65 millones de parámetros en fp32 ocupan alrededor de 560 MB; en fp16/bf16, unos 280 MB; en int8, unos 140 MB. El tamaño del repositorio es de 0,6 GB.
- GPU recomendadas: no disponible en la información proporcionada, pero por tamaño cabe en cualquier GPU consumer.
- Cabe en GPU consumer (RTX 3060, RTX 4060, RTX 4090) y se ejecuta en CPU sin problema.
- Despliegue: es compatible con la librería transformers (`pipeline` de token-classification), con el endpoint de Hugging Face (tag `endpoints_compatible`) y con el script `vi_pii.py` incluido en el repositorio. No se documenta el formato GGUF ni integración con Ollama, llama.cpp, vLLM o TGI.
- Latencia declarada: aproximadamente 16 ms por frase corta en CPU Apple M3 Max con 141 millones de parámetros.
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 (carácter, escrito a mano) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vi-pii-mmbert-small | 140,65 M | no disponible | 0,977 | MIT | Hugging Face (esta ficha) |
| OpenMed-PII-Vietnamese-SuperClinical-Small-44M-v1 | 44 M (según nombre) | no disponible | 0,755 con todas las etiquetas; 0,819 con filtrado | no disponible en la información proporcionada | Hugging Face |
| Alternativas adicionales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación tiene sesgo a favor de vi-pii-mmbert-small: el conjunto escrito a mano se definió siguiendo sus etiquetas, mientras que OpenMed está orientado a texto clínico y cubre más tipos de información.

## Limitaciones y advertencias

- Es una versión 0.1, con todos los datos de entrenamiento sintéticos y un conjunto de prueba escrito por la IA sin revisión humana.
- Los resultados del conjunto escrito a mano se observaron tras las cinco ejecuciones de entrenamiento, por lo que pueden ser optimistas.
- Varias etiquetas del conjunto escrito a mano tienen solo entre 3 y 9 ejemplos; un F1 de 1,000 en esas etiquetas tiene poca significación estadística.
- Falsos positivos en la etiqueta `PERSON`: el 7,4% de comentarios de redes sociales y el 2,3% de fragmentos de Wikipedia en vietnamita llevan alguna etiqueta `PERSON`, que mezcla nombres reales y confusiones sin distinguir una categoría de la otra.
- Solo cubre vietnamita; no está evaluado en otros idiomas.
- Al ser un modelo extractivo con etiquetas de entidad, no puede tener alucinaciones generativas, pero sí puede fallar por omisión (falsos negativos) o por confusión de etiquetas, y no se publican métricas de recall sobre texto real no etiquetado.
- Es un modelo de clasificación de tokens para PII, no un modelo de conversación: no tiene tool calling, ni razonamiento, ni capacidades generativas.
- La licencia MIT permite uso comercial, pero la versión no está validada en producción según la propia model card; el autor recomienda probar sobre datos propios antes de usarlo.
- Los datos base incluyen Wikipedia bajo CC BY-SA y comentarios bajo MIT; el modelo derivado mantiene la licencia MIT según la información disponible.

## Enlaces

- Hub de Hugging Face: https://huggingface.co/Tiendat88/vi-pii-mmbert-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Conjunto de evaluación escrito a mano: https://huggingface.co/datasets/Tiendat88/vi-pii-bench
- Conjunto de moderación social vietnamita: https://huggingface.co/datasets/huyleit/vietnamese-social-moderation
- Dataset de Wikipedia en vietnamita: https://huggingface.co/datasets/wikimedia/wikipedia
- Modelo comparable OpenMed: https://huggingface.co/OpenMed/OpenMed-PII-Vietnamese-SuperClinical-Small-44M-v1
- Dataset UIT-ViHSD (incluido en vietnamese-social-moderation): no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
