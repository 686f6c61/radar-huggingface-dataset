# Project-Bastion/multilingual-pii-detector-small

## Resumen

multilingual-pii-detector-small es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en texto multilingüe. Lo desarrolla Project-Bastion como hermano pequeño de su modelo multilingual-pii-detector, construido sobre XLM-R. Este modelo se apoya en distilbert-base-multilingual-cased y detecta entidades como nombres, correos electrónicos, teléfonos, direcciones, números de la seguridad social, tarjetas, contraseñas, nombres de usuario, fechas de nacimiento, permisos de conducir, direcciones IP, números de cuenta y claves de API en siete idiomas.

La relevancia del modelo está en su relación tamaño/rendimiento: con 134,7 millones de parámetros y un archivo ONNX int8 de 137 MB, ofrece puntuaciones dentro de 0,006 puntos F1 respecto a su hermano mayor basado en XLM-R en cuatro benchmarks. Está pensado para despliegues en CPU y en el navegador mediante transformers.js, donde el tamaño y el tiempo de carga son críticos.

La licencia Apache-2.0 permite uso comercial sin las restricciones de modelos competidores como piiranha (CC-BY-NC-ND-4.0). El modelo se publicó en diciembre de 2026 y, según los datos disponibles, no registra descargas ni interacciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT multilingüe, 6 capas) |
| Parametros totales | 134.745.615 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens por ventana (procesamiento con ventanas solapadas, stride 64) |
| Tipos de cuantizacion | int8 (weight-only) y fp32; se distribuye en ONNX cuantizado y ONNX fp32 |
| Idiomas soportados | en, de, fr, es, it, nl, sv |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model_quantized.onnx int8 de 137 MB; model.onnx fp32 de 539 MB) |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens basado en DistilBERT multilingüe, una versión destilada del BERT multilingüe con 6 capas y 134,7 millones de parámetros. La tarea es token-classification con etiquetas BIO sobre 10 grupos de entidades compartidos: nombre, correo electrónico, teléfono, dirección, SSN, tarjeta, contraseña, nombre de usuario, fecha de nacimiento y permiso de conducir. La evaluación se realiza a nivel de carácter con micro F1.

El entrenamiento se realizó sobre los splits de entrenamiento de gretelai/synthetic_pii_finance_multilingual, gretelai/gretel-pii-masking-en-v1, nvidia/Nemotron-PII y 25.000 líneas de log sintéticas del propio Project-Bastion (Project-Bastion/log-pii-synthetic). Todos los benchmarks de evaluación son sintéticos y provienen de los splits de test de esos mismos datasets, salvo las líneas de log, que proceden del mismo generador que los datos de entrenamiento añadidos. El autor indica que se trata de una única ejecución de entrenamiento, sin estudio de semillas. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo encoder de clasificación.

## Capacidades

- Detección de PII en texto multilingüe en siete idiomas europeos (inglés, alemán, francés, español, italiano, neerlandés y sueco).
- Identificación de 12 tipos de entidades: nombre, correo electrónico, teléfono, dirección, SSN, número de tarjeta, contraseña, nombre de usuario, fecha de nacimiento, permiso de conducir, dirección IP, número de cuenta/ID y claves de API.
- Clasificación a nivel de token con etiquetas BIO, apta para pipelines de redacción y anonimización.
- Procesamiento de textos largos mediante ventanas solapadas de 256 tokens con stride 64.
- Ejecución en navegador mediante transformers.js con el modelo int8 (unos 137 MB descargados una vez).
- Inferencia en CPU con ONNX, sin necesidad de GPU.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo puramente extractivo de NER.

## Casos de uso

- Redacción de PII en logs de aplicaciones: el modelo detecta correos, teléfonos, SSN, tarjetas, nombres de usuario e IP en líneas de log (F1 0,947 en el benchmark sintético de 3.000 líneas) y permite sustituir cada entidad por una etiqueta antes de enviar los logs a un sistema de observabilidad.
- Cumplimiento de RGPD en pipelines de datos: se puede integrar como paso previo al almacenamiento o al envío de texto a servicios de terceros, marcando las entidades personales para su anonimización.
- Enmascarado de datos en atención al cliente: procesamiento de transcripciones de chat y correos para eliminar datos personales antes de que se analicen o se archiven, con la ventaja de que el modelo cabe en CPU y no requiere GPU dedicada.
- Anonimización en el navegador: la demo con transformers.js permite redactar texto localmente sin enviar los datos a un servidor, útil en formularios web o herramientas internas donde la privacidad es crítica.
- Preprocesado para entrenamiento de modelos: limpieza de datasets que contienen PII (nombres, correos, direcciones) antes de usarlos para fine-tuning, reduciendo el riesgo de memorización de datos personales.
- Detección de secretos en repositorios y configuraciones: el modelo reconoce claves de API, contraseñas y nombres de usuario, por lo que puede usarse como filtro previo en hooks de commit o escaneos de código, aunque con las limitaciones de precisión indicadas.
- Procesamiento multilingüe en finanzas: el benchmark sintético de finanzas en siete idiomas (F1 0,865) respalda su uso en la redacción de documentos financieros multilingües, con especial atención a nombres y tarjetas, donde el rendimiento baja.

## Benchmarks y rendimiento

Datos declarados por el autor (micro F1 a nivel de carácter sobre 10 grupos compartidos; la fila de logs usa correo, teléfono, SSN, tarjeta, nombre de usuario e IP):

| Benchmark | Este modelo | multilingual-pii-detector (XLM-R) | piiranha (CC-BY-NC-ND-4.0) | gliner_multi_pii |
|---|---|---|---|---|
| nvidia/Nemotron-PII test (1.000 docs) | 0,976 | 0,976 | 0,780 | 0,871 |
| gretelai/gretel-pii-masking-en-v1 test (1.000 docs) | 0,966 | 0,964 | 0,706 | 0,846 |
| gretelai/synthetic_pii_finance_multilingual test (1.500 docs, 7 idiomas) | 0,865 | 0,869 | 0,658 | 0,633 |
| Líneas de log sintéticas (3.000) | 0,947 | 0,941 | 0,423 | 0,615 |

Puntos débiles declarados por el autor: en el benchmark de finanzas, NAME 0,83, CARD 0,83 (precisión 0,75) y PASSWORD 0,85. En líneas de log, USERNAME (0,82) y CARD (0,82) presentan muchos falsos positivos (precisión en torno a 0,7); correo, SSN, IP y teléfono superan 0,97. Las diferencias con el modelo XLM-R están dentro de 0,006 y el autor las considera empates estadísticos dada la única ejecución de entrenamiento.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ocupa 137 MB y el fp32 539 MB, por lo que cabe en memoria RAM de cualquier equipo.
- GPU recomendadas: no son necesarias. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) aceleraría la inferencia, pero el diseño está orientado a CPU.
- Cabe en cualquier GPU consumer y en CPU de portátil; el despliegue en navegador requiere descargar unos 137 MB una vez.
- Opciones de despliegue: transformers (pipeline de token-classification), ONNX Runtime, transformers.js en Node y navegador. No se documenta soporte específico para vLLM, TGI, llama.cpp ni Ollama, que no son adecuados para un encoder de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 Nemotron-PII | F1 finanzas multilingüe | Licencia |
|---|---|---|---|---|---|
| multilingual-pii-detector-small (este) | 134,7 M | 256 tokens/ventana | 0,976 | 0,865 | Apache-2.0 |
| multilingual-pii-detector (XLM-R) | No disponible (repo de 1,1 GB en fp32) | 256 tokens/ventana | 0,976 | 0,869 | Apache-2.0 |
| piiranha | No disponible | No disponible | 0,780 | 0,658 | CC-BY-NC-ND-4.0 |
| gliner_multi_pii | No disponible | No disponible | 0,871 | 0,633 | No disponible |

La ventaja principal frente a piiranha y gliner_multi_pii es la licencia Apache-2.0 y el tamaño reducido; frente a su hermano XLM-R, la diferencia de rendimiento es marginal (dentro de 0,006 F1) a cambio de un modelo cuatro veces menor en fp32 (539 MB frente a 1,1 GB).

## Limitaciones y advertencias

- Todos los benchmarks son sintéticos y provienen de los mismos datasets usados en entrenamiento (salvo el test de log, generado por el mismo sistema que las líneas añadidas); el rendimiento en texto real puede ser inferior.
- El autor recomienda verificar la recall sobre texto propio antes de usar el modelo con fines de cumplimiento normativo.
- Puntos débiles: direcciones postales y números de tarjeta; textos cortos de chat y formatos poco habituales pueden no detectarse o dividirse incorrectamente.
- En líneas de log, USERNAME y CARD presentan precisión en torno a 0,7 por falsos positivos.
- Una sola ejecución de entrenamiento, sin estudio de semillas; las diferencias con el modelo XLM-R deben tratarse como empates.
- El procesamiento por ventanas de 256 tokens con stride 64 puede fragmentar entidades que crucen los límites de ventana.
- En el stack de transformers.js, la alineación de offsets de tokens provoca pequeñas diferencias: int8 produce 115/126 conjuntos de spans idénticos frente a fp32 (precisión 0,975, recall 0,962).
- No es un modelo generativo: no razona, no hace tool calling ni procesa imágenes o audio.
- Aunque la licencia es Apache-2.0, los datos de entrenamiento incluyen nvidia/Nemotron-PII bajo CC-BY-4.0; conviene revisar las obligaciones de atribución si se redistribuye el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Bastion/multilingual-pii-detector-small
- Modelo hermano (XLM-R): https://huggingface.co/Project-Bastion/multilingual-pii-detector
- Demo en el navegador: https://huggingface.co/spaces/Project-Bastion/multilingual-pii-detector-small-demo
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Dataset de logs sintéticos: https://huggingface.co/Project-Bastion/log-pii-synthetic
- Dataset gretelai/synthetic_pii_finance_multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset gretelai/gretel-pii-masking-en-v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
