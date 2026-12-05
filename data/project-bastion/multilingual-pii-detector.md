# Project-Bastion/multilingual-pii-detector

## Resumen

multilingual-pii-detector es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en texto multilingüe. Lo desarrolla Project-Bastion y se construye sobre XLM-RoBERTa-base de FacebookAI, con 277 millones de parámetros totales. El modelo resuelve un problema concreto: localizar y etiquetar datos sensibles como nombres, correos, teléfonos, direcciones, números de tarjeta, contraseñas o direcciones IP para poder redactarlos o anonimizarlos en pipelines de privacidad.

Su relevancia actual radica en dos factores. Primero, ofrece licencia Apache-2.0, frente a alternativas populares como piiranha (CC-BY-NC-ND-4.0), lo que permite uso comercial sin restricciones adicionales. Segundo, incluye pesos ONNX (int8 y fp32) que permiten ejecución en CPU o directamente en el navegador mediante transformers.js, sin necesidad de servidor, de modo que el texto analizado no abandona el dispositivo del usuario.

El modelo cubre siete idiomas (inglés, alemán, francés, español, italiano, neerlandés y sueco) y declara un micro F1 de 0,976 sobre el test de nvidia/Nemotron-PII. No es un modelo generativo: es un extractor de entidades orientado a producción en tareas de cumplimiento y protección de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base), token classification |
| Parametros totales | 277.464.591 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens por ventana (procesamiento con ventanas solapadas, stride=64) |
| Tipos de cuantizacion | ONNX weight-only int8 (281 MB) y ONNX fp32 (1,1 GB); pesos safetensors en PyTorch |
| Idiomas soportados | en, de, fr, es, it, nl, sv |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (int8 y fp32) |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens basado en XLM-RoBERTa-base, un transformer encoder multilingüe. La cabeza de clasificación produce las etiquetas de entidad NAME, EMAIL, PHONE, ADDRESS, SSN, CARD, PASSWORD, USERNAME, DOB, DRIVER, IP, ACCOUNT, ID_NUM y SECRET. Para textos que superan los 256 tokens, el pipeline procesa el documento en ventanas solapadas con stride de 64 tokens, lo que permite cubrir documentos largos sin truncar entidades en los límites de ventana.

El entrenamiento se realizó sobre los splits de entrenamiento de gretelai/synthetic_pii_finance_multilingual (Apache-2.0), gretelai/gretel-pii-masking-en-v1 (Apache-2.0), nvidia/Nemotron-PII (CC-BY-4.0) y Project-Bastion/log-pii-synthetic (Apache-2.0, líneas de log sintéticas). No se detalla en la información disponible el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; al tratarse de una tarea de etiquetado, el ajuste es supervisado sobre anotaciones de entidades. Existen revisiones v1 (solo datos financieros de Gretel) y v2 (sin datos de estilo log).

## Capacidades

- Detección de entidades PII en texto: nombres, correos, teléfonos, direcciones, SSN, tarjetas, contraseñas, nombres de usuario, fechas de nacimiento, números de carné de conducir, IP, cuentas bancarias, identificadores y secretos/API keys.
- Clasificación a nivel de carácter con etiquetado BIO, adecuada para redacción por sustitución de spans.
- Multilingüe en siete idiomas europeos, con un único modelo en lugar de uno por idioma.
- Procesamiento de documentos largos mediante ventanas solapadas (stride configurable).
- Ejecución en CPU y en navegador mediante ONNX y transformers.js.
- No soporta tool calling ni razonamiento multi-paso: es un extractor de entidades, no un modelo de agente.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Redacción de PII en logs de aplicación: el modelo detecta correos, IP, nombres de usuario y números de tarjeta en líneas de log y permite sustituirlos por etiquetas antes de enviarlos a un sistema de observabilidad; su F1 de 0,941 en texto estilo log lo hace adecuado para este escenario.
- Cumplimiento de RGPD en atención al cliente: antes de almacenar transcripciones de chats o correos, se pasa el texto por el modelo para enmascarar nombres, teléfonos y direcciones, reduciendo el riesgo de conservar datos personales no minimizados.
- Anonimización previa al entrenamiento de modelos: en pipelines de preparación de datasets, el modelo limpia corpus multilingües de PII antes de usarlos para ajuste, con la ventaja de la licencia Apache-2.0 para uso comercial.
- Procesamiento en el navegador para herramientas internas: gracias a los pesos ONNX int8 (281 MB) y transformers.js, se puede ofrecer una utilidad de redacción que funcione localmente sin enviar el texto a ningún servidor.
- Enmascaramiento en documentos financieros multilingües: el modelo cubre cuentas bancarias, tarjetas y SSN en siete idiomas, útil para preprocesar extractos o formularios antes de su archivo.
- Filtro de secretos en repositorios y tickets: la clase SECRET y la de contraseñas permiten detectar API keys o credenciales en texto libre antes de publicarlo o compartirlo.
- Preprocesado en sistemas de DLP (data loss prevention): integrado como paso de clasificación en un pipeline de inspección de correo saliente para marcar mensajes con datos personales.

## Benchmarks y rendimiento

Datos declarados por el autor (micro F1 a nivel de carácter, sobre los 10 grupos comunes a los tres modelos comparados):

| Benchmark | multilingual-pii-detector | piiranha | gliner_multi_pii |
|---|---|---|---|
| nvidia/Nemotron-PII test (1.000 docs) | 0,976 | 0,780 | 0,871 |
| gretelai/gretel-pii-masking-en-v1 test (1.000 docs) | 0,964 | 0,706 | 0,846 |
| gretelai/synthetic_pii_finance_multilingual test (1.500 docs, 7 idiomas) | 0,869 | 0,658 | 0,633 |

F1 por grupo sobre nvidia/Nemotron-PII:

| Grupo | multilingual-pii-detector | piiranha | gliner_multi_pii |
|---|---|---|---|
| NAME | 0,983 | 0,788 | 0,572 |
| EMAIL | 0,998 | 0,739 | 0,985 |
| PHONE | 0,953 | 0,764 | 0,945 |
| ADDRESS | 0,887 | 0,840 | 0,833 |
| SSN | 0,978 | 0,800 | 0,989 |
| CARD | 0,912 | 0,931 | 0,945 |
| PASSWORD | 0,990 | 0,455 | 0,779 |
| USERNAME | 0,996 | 0,660 | 0,807 |
| DOB | 0,997 | 0,939 | 0,989 |

Texto estilo log (3.000 líneas sintéticas; micro F1 sobre correo, teléfono, SSN, tarjeta, usuario e IP):

| Modelo | F1 |
|---|---|
| multilingual-pii-detector | 0,941 |
| piiranha | 0,423 |
| gliner_multi_pii | 0,615 |

Nota del autor: parte de la ventaja se debe a entrenamiento in-domain (los benchmarks son documentos sintéticos de los mismos generadores que el conjunto de entrenamiento), por lo que los resultados sobre texto real pueden ser inferiores.

## Requisitos de hardware

- VRAM estimada: el modelo fp32 ocupa aproximadamente 1,1 GB en ONNX y unos 1,1 GB en safetensors; la versión int8 requiere unos 281 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre sirve para fp32; una RTX 3060 o superior ofrece margen holgado. Para lotes grandes, A100 o H100 permiten mayor throughput, aunque el modelo es pequeño y no las requiere.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU.
- Despliegue: transformers con pipeline de token-classification, onnxruntime, transformers.js en navegador. Compatible con servidores de inferencia basados en transformers; no se documenta integración específica con vLLM o TGI (orientados a modelos generativos).
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que funciona en CPU y en navegador, pero no publica cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | F1 Nemotron-PII | Disponibilidad |
|---|---|---|---|---|---|
| multilingual-pii-detector | 277 M | 7 | Apache-2.0 | 0,976 | Hugging Face, ONNX, transformers.js |
| iiiorg/piiranha-v1-detect-personal-information | no disponible | multilingüe (no detallado) | CC-BY-NC-ND-4.0 | 0,780 | Hugging Face, 247k descargas |
| urchade/gliner_multi_pii-v1 | no disponible | multilingüe (no detallado) | no disponible en la información | 0,871 | Hugging Face, 89k descargas |

La diferencia principal frente a piiranha es la licencia: Apache-2.0 permite uso comercial y modificación, mientras que CC-BY-NC-ND-4.0 lo restringe. Frente a gliner_multi_pii, el modelo de Project-Bastion obtiene mejor F1 global en los tres benchmarks, aunque gliner es superior en SSN y CARD sobre Nemotron-PII.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo por idioma, género o procedencia; al entrenar sobre datos sintéticos, la distribución puede no reflejar texto real.
- Alucinación: al ser un clasificador, no genera texto, pero puede producir falsos positivos y falsos negativos en la detección de entidades.
- Rendimiento sobre texto real: el propio autor advierte que los benchmarks son sintéticos y provienen de los mismos generadores que el entrenamiento; la puntuación en producción puede ser inferior.
- Puntos débiles declarados: los números de tarjeta (F1 0,912) y las direcciones (0,887) son los grupos con peor rendimiento; se recomienda complementar con expresiones regulares para correos en texto estilo log.
- Contexto limitado a 256 tokens por ventana; documentos largos dependen del solapamiento, lo que puede duplicar entidades en los límites si no se deduplica.
- Cobertura lingüística limitada a siete idiomas europeos; no cubre español latinoamericano de forma específica ni idiomas fuera de la lista.
- Licencia Apache-2.0 sin restricciones comerciales conocidas, pero el modelo base XLM-RoBERTa se distribuye bajo MIT y los datos de entrenamiento incluyen Nemotron-PII bajo CC-BY-4.0, lo que conviene verificar para atribuciones.
- Para uso en cumplimiento normativo, el autor recomienda medir la exhaustividad (recall) sobre el texto propio antes de confiar en el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Bastion/multilingual-pii-detector
- Demo en navegador: https://huggingface.co/spaces/Project-Bastion/multilingual-pii-detector-demo
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset gretelai/synthetic_pii_finance_multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset gretelai/gretel-pii-masking-en-v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Project-Bastion/log-pii-synthetic: https://huggingface.co/datasets/Project-Bastion/log-pii-synthetic
- Modelo comparado piiranha: https://huggingface.co/iiiorg/piiranha-v1-detect-personal-information
- Modelo comparado gliner_multi_pii: https://huggingface.co/urchade/gliner_multi_pii-v1
