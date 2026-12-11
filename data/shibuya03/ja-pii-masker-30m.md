# shibuya03/ja-pii-masker-30m

## Resumen

`ja-pii-masker-30m` es un modelo de clasificación de tokens especializado en la detección y el enmascarado de información personal identificable (PII) en textos en japonés, con soporte parcial para texto mixto japonés-inglés. Lo desarrolla el usuario independiente shibuya03 y se publica bajo licencia MIT. El modelo resuelve un problema concreto y muy demandado en producción: anonimizar datos personales antes de enviarlos a servicios externos de LLM, registrar logs, compartir conjuntos de datos o almacenar historiales de chat.

Se construye sobre `sbintuitions/modernbert-ja-30m`, un encoder ModernBERT preentrenado en japonés, y se afina como clasificador token a token (BIO tagging) para 12 categorías de PII: persona, dirección, código postal, teléfono, correo electrónico, fecha de nacimiento, número de identidad nacional (My Number), tarjeta de crédito, cuenta bancaria, dirección IP, pasaporte y permiso de conducir. Con 36,8 millones de parámetros, está pensado para ejecutarse en CPU sin GPU, con latencias declaradas de unos 8 ms por frase en Python y unos 2 ms por frase en la versión ONNX int8.

Su relevancia actual radica en la combinación de tamaño reducido, licencia permisiva y distribución multiformato (safetensors, ONNX, transformers.js), lo que permite integrarlo tanto en backends Python con `transformers` como directamente en el navegador sin que los datos salgan del cliente. El repositorio incluye además una utilidad `pii.py` con funciones de enmascarado, pseudonimización y restauración, orientadas a un flujo de "ocultar antes de llamar al LLM y restaurar después".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional), cabeza de clasificación de tokens |
| Parametros totales | 36.777.753 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base ModernBERT soporta ventanas largas, pero no se confirma el valor exacto) |
| Tipos de cuantizacion | ONNX int8 (`onnx/model_quantized.onnx`); pesos safetensors en fp32/fp16 según repo |
| Idiomas soportados | japonés (principal) e inglés (texto mixto) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |
| Modelo base | sbintuitions/modernbert-ja-30m |
| Pipeline | token-classification |
| Etiquetas | PERSON, ADDRESS, POSTAL_CODE, PHONE, EMAIL, BIRTHDATE, MYNUMBER, CREDIT_CARD, BANK_ACCOUNT, IP_ADDRESS, PASSPORT, DRIVER_LICENSE |
| Dataset de entrenamiento | shibuya03/ja-pii-masking-synth (sintético, plantillas + PII falsa) |
| Tamaño del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `sbintuitions/modernbert-ja-30m`, un encoder ModernBERT adaptado al japonés. Sobre esa base se añade una cabeza de clasificación de tokens con esquema BIO para las 12 categorías de PII. ModernBERT emplea mejoras sobre el transformer clásico como rotary positional embeddings, atención con Flash Attention y alternancia de capas locales y globales, lo que permite contextos largos con coste computacional contenido; no obstante, la model card no detalla la longitud de contexto efectiva usada durante el ajuste.

El ajuste se realiza sobre el dataset sintético `shibuya03/ja-pii-masking-synth`, compuesto por plantillas con PII falsa generada. Según la model card, se entrena explícitamente para no marcar como PII nombres de famosos, personajes históricos, topónimos aislados, nombres de empresas ni números de pedido o códigos de producto, lo que reduce falsos positivos en textos reales. No se documenta en la información disponible el uso de RLHF, DPO ni un recuento exacto de tokens de entrenamiento. La evaluación se hace sobre dos conjuntos escritos manualmente (250 frases de desarrollo y 300 frases ciegas), con aproximadamente un 25 % de frases trampa sin PII.

## Capacidades

- Detección de 12 tipos de PII en japonés: nombres de persona (kanji, kana, romaji, nombres extranjeros, furigana, apodos), direcciones completas, códigos postales, teléfonos (incluido +81, paréntesis, ancho completo y notación leída), correos, fechas de nacimiento (occidental, era japonesa, 8 dígitos), My Number, tarjetas de crédito, cuentas bancarias, IPv4/IPv6, pasaportes y permisos de conducir.
- Clasificación token a token con etiquetas BIO, compatible con `pipeline("token-classification")` de `transformers`.
- Enmascarado y pseudonimización mediante la utilidad `pii.py`: reemplazo por etiquetas (`[PERSON]`, `[EMAIL]`), pseudónimos numerados estables (`[PERSON_1]`, `[PHONE_1]`) y restauración posterior desde una tabla de correspondencias.
- Postprocesado específico: recorte de tratamientos honoríficos (さん/様), fusión de fragmentos numéricos y manejo de solapamientos.
- Ejecución en navegador y Node.js mediante ONNX y `transformers.js` (incluye `pii.js` en el Space de demostración).
- Capacidad multilingüe limitada a texto japonés y mixto japonés-inglés.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento; es un modelo discriminativo, no generativo.

## Casos de uso

- Anonimización previa a APIs de LLM: el flujo `pseudonymize` → llamada al LLM → `restore` permite enviar texto sin PII a un proveedor externo y recuperar la respuesta con los datos originales, manteniendo la coherencia de identidades entre menciones.
- Saneado de logs y trazas de aplicación: integrado en pipelines de logging, detecta correos, teléfonos, IPs y números de tarjeta antes de persistir en sistemas de observabilidad, útil para cumplimiento de RGPD/APPI.
- Preparación de datasets y compartición de datos: enmascarar conversaciones de atención al cliente o tickets internos antes de compartirlos con equipos de investigación o terceros.
- Cumplimiento en la propia web: la versión ONNX int8 con `transformers.js` permite enmascarar formularios o chats en el navegador sin enviar el texto al servidor, con latencia de ~2 ms por frase.
- Preprocesado en pipelines de moderación o clasificación: eliminar PII antes de pasar texto a clasificadores o embeddings, evitando fugas en índices vectoriales.
- Generación de datos sintéticos seguros: sustituir PII real por pseudónimos estables para construir corpus de entrenamiento o pruebas sin exponer datos personales.
- Enmascarado en herramientas ofimáticas o correo: integrable como paso previo a resúmenes automáticos de correos o documentos, donde el modelo detecta nombres, direcciones y números sensibles.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre dos conjuntos escritos manualmente:

| Metrica | test (250 frases) | blind (300 frases) |
|---|---|---|
| F1 exacto | 0,964 | 0,889 |
| Precisión | 0,953 | 0,863 |
| Recall | 0,975 | 0,917 |
| Recall por solapamiento ("ocultado") | 1,000 | 0,973 |

F1 por etiqueta en `blind`:

| Etiqueta | F1 | Muestras |
|---|---|---|
| PERSON | 0,88 | 213 |
| ADDRESS | 0,77 | 48 |
| POSTAL_CODE | 0,86 | 17 |
| PHONE | 0,96 | 57 |
| EMAIL | 0,99 | 36 |
| BIRTHDATE | 0,91 | 39 |
| MYNUMBER | 1,00 | 6 |
| CREDIT_CARD | 0,95 | 10 |
| BANK_ACCOUNT | 0,80 | 13 |
| IP_ADDRESS | 0,82 | 23 |
| PASSPORT | 0,89 | 12 |
| DRIVER_LICENSE | 1,00 | 7 |

Comparativa con otros modelos de PII japonés (métrica a nivel de carácter, CPU 6 hilos):

| Modelo | Parámetros | F1 carácter (blind propio) | F1 carácter (validación ai4privacy) | ms/frase |
|---|---|---|---|---|
| ja-pii-masker-30m | 37M | 0,966 | 0,967 | 6-9 |
| ja-pii-masker-130m | 132M | 0,964 | 0,934 | 29-44 |
| CheezOne/pii-detector-…-small | 149M | 0,848 | 0,998 | 23-30 |
| OpenMed-PII-Japanese-BigMed-Large-560M-v1 | 560M | 0,795 | 0,833 | 73-136 |
| OpenMed-PII-Japanese-NomicMed-Large-395M-v1 | 395M | 0,779 | 0,751 | 101-222 |

Nota: el conjunto `blind` es propio del autor, por lo que favorece a este modelo; el conjunto ai4privacy es de la misma familia que los datos de entrenamiento de algunos competidores. El autor reconoce ambas asimetrías.

## Requisitos de hardware

- VRAM estimada: menos de 0,5 GB en fp32 para los 37 M de parámetros; en la práctica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta con ≥1 GB (GTX 1650, RTX 3050, RTX 4090, A100, H100) sirve sin problema.
- CPU: rendimiento declarado de ~8 ms por frase en Python (Ryzen 7 7700X3D, 4 hilos) y ~2 ms por frase con ONNX int8.
- Despliegue: `transformers` (pipeline token-classification), ONNX Runtime, `transformers.js` en navegador y Node.js, y servidores de inferencia estándar compatibles con `transformers`. No se menciona soporte explícito de vLLM o TGI (no aplica a modelos encoder de clasificación).
- Throughput estimado: no disponible de forma agregada; la latencia por frase permite estimar cientos de frases por segundo en CPU multihilo para la versión int8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 carácter (blind) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ja-pii-masker-30m | 37M | no disponible | 0,966 | MIT | HF, ONNX, transformers.js |
| ja-pii-masker-130m | 132M | no disponible | 0,964 | MIT (según repo hermano) | HF |
| CheezOne/pii-detector-chinese-japanese-korean-english-small | 149M | no disponible | 0,848 | no disponible en la información | HF |
| OpenMed-PII-Japanese-BigMed-Large-560M-v1 | 560M | no disponible | 0,795 | no disponible en la información | HF |
| OpenMed-PII-Japanese-NomicMed-Large-395M-v1 | 395M | no disponible | 0,779 | no disponible en la información | HF |

La ventaja principal del modelo frente a alternativas es la relación entre tamaño (37 M), latencia (ms por frase) y F1 en texto natural japonés, además de la licencia MIT y la disponibilidad en ONNX para navegador. El modelo CheezOne obtiene mejores cifras en la validación de ai4privacy, pero cae en texto natural japonés.

## Limitaciones y advertencias

- El conjunto de evaluación `blind` es propio del autor; los números pueden estar sesgados a favor del modelo. La validación con datos externos (ai4privacy) es más representativa para uso en producción.
- El entrenamiento es fundamentalmente sintético (plantillas + PII falsa). El rendimiento en dominios muy específicos (textos legales, médicos, conversaciones coloquiales) no está validado.
- F1 más bajo en ADDRESS (0,77) y BANK_ACCOUNT (0,80) en el conjunto ciego: revisar estos tipos en flujos críticos.
- Soporte multilingüe limitado: solo japonés y texto mixto japonés-inglés; no cubre otros idiomas.
- Riesgo de falsos negativos en formatos de PII no vistos durante el entrenamiento (variantes ortográficas, ofuscaciones, concatenaciones).
- Riesgo de falsos positivos en nombres propios de personas reales, topónimos o entidades que el modelo no haya aprendido a descartar.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías; para despliegues regulados conviene auditar el modelo con datos propios.
- No es un modelo generativo: no puede responder preguntas ni razonar; solo etiqueta tokens.
- No se documenta el comportamiento con texto truncado por longitud de contexto; conviene trocear entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shibuya03/ja-pii-masker-30m
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-30m
- Variante de mayor tamaño: https://huggingface.co/shibuya03/ja-pii-masker-130m
- Demo en el navegador (Space): https://huggingface.co/spaces/shibuya03/ja-pii-masker
- Archivos de la demo (incluye `pii.js`): https://huggingface.co/spaces/shibuya03/ja-pii-masker/tree/main
- Dataset de entrenamiento: https://huggingface.co/datasets/shibuya03/ja-pii-masking-synth
- Modelo comparable CheezOne: https://huggingface.co/CheezOne/pii-detector-chinese-japanese-korean-english-small
- Modelo comparable OpenMed BigMed: https://huggingface.co/OpenMed/OpenMed-PII-Japanese-BigMed-Large-560M-v1
- Modelo comparable OpenMed NomicMed: https://huggingface.co/OpenMed/OpenMed-PII-Japanese-NomicMed-Large-395M-v1
- Dataset de referencia ai4privacy: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
