# Project-Bastion/english-pii-detector

## Resumen

english-pii-detector es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en textos en inglés. Lo desarrolla Project-Bastion y se construye sobre distilroberta-base, un transformer encoder de tipo RoBERTa destilado. Con 81,5 millones de parámetros, su objetivo es localizar y etiquetar fragmentos sensibles (nombres, correos, teléfonos, direcciones, números de la seguridad social, tarjetas, contraseñas, usuarios, fechas de nacimiento, permisos de conducir, IPs, cuentas bancarias, identificadores y secretos) para poder redactarlos o anonimizarlos en pipelines de privacidad.

El modelo resulta relevante porque ofrece una licencia Apache-2.0 permisiva, a diferencia de alternativas populares como piiranha (CC-BY-NC-ND-4.0), y declara superar a piiranha y a gliner_multi_pii en tres benchmarks públicos de PII. Además, con solo 82M de parámetros y versiones ONNX (int8 de 83 MB y fp32 de 326 MB), está pensado para ejecutarse localmente, incluso en el navegador mediante transformers.js, sin que el texto salga del dispositivo.

La ventana de contexto efectiva es de 256 tokens, con procesamiento por ventanas solapadas (stride de 64) para textos más largos. Es un modelo monolingüe (inglés) y de tamaño pequeño, orientado a tareas de redacción y cumplimiento de privacidad más que a generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilRoBERTa, base distilroberta-base) |
| Parametros totales | 81.539.343 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (ventanas solapadas con stride de 64) |
| Tipos de cuantizacion | int8 (weight-only, ONNX) y fp32 (ONNX); pesos PyTorch en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model_quantized.onnx int8, model.onnx fp32) |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens basado en distilroberta-base, un encoder transformer de tipo RoBERTa destilado. La cabeza de clasificación predice, para cada token, una de 14 etiquetas: NAME, EMAIL, PHONE, ADDRESS, SSN, CARD, PASSWORD, USERNAME, DOB, DRIVER, IP, ACCOUNT, ID_NUM y SECRET. Los textos que superan los 256 tokens se procesan en ventanas solapadas con un stride de 64 para no perder entidades en los límites.

El entrenamiento utiliza las particiones de entrenamiento de gretelai/synthetic_pii_finance_multilingual (parte en inglés), gretelai/gretel-pii-masking-en-v1, nvidia/Nemotron-PII y Project-Bastion/log-pii-synthetic (líneas de log sintéticas). La evaluación se realiza sobre las particiones de test de esos mismos conjuntos. La revisión `v1` corresponde a la primera entrega, entrenada sin datos de estilo log. No se detalla en la información disponible el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un modelo de clasificación de tokens).

## Capacidades

- Detección y etiquetado de entidades PII en inglés: nombres, correos electrónicos, teléfonos, direcciones, SSN, tarjetas, contraseñas, nombres de usuario, fechas de nacimiento, permisos de conducir, IPs, cuentas bancarias, identificadores y secretos/API keys/PINs.
- Clasificación a nivel de carácter para delimitar con precisión los fragmentos a redactar.
- Procesamiento de textos largos mediante ventanas solapadas (stride de 64).
- Detección en texto de estilo log (correo, teléfono, SSN, tarjeta, usuario e IP).
- Ejecución local en navegador mediante transformers.js y ONNX int8.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales (visión o audio); es un modelo exclusivamente de clasificación de tokens.
- Capacidad multilingüe: no, solo inglés (existe un modelo hermano multilingüe de Project-Bastion).

## Casos de uso

- Redacción de PII en logs de aplicaciones: el modelo detecta correos, teléfonos, SSN, tarjetas, usuarios e IPs en líneas de log (F1 de 0,949 en texto sintético de estilo log) para sustituirlos por marcadores antes de almacenarlos o enviarlos a sistemas de observabilidad.
- Cumplimiento de privacidad en pipelines de datos: preprocesado de documentos en inglés para eliminar datos personales antes de entrenar modelos o compartir datasets, aprovechando su licencia Apache-2.0 para uso comercial.
- Enmascarado en atención al cliente: redacción automática de conversaciones y tickets antes de su análisis o archivo, aunque conviene validar la recall en textos reales de chat.
- Anonimización de documentos financieros: detección de cuentas, tarjetas e identificadores en extractos y formularios en inglés, con la advertencia de que es más débil en números de tarjeta y direcciones.
- Filtrado de secretos en repositorios y textos: la etiqueta SECRET permite localizar API keys y PINs en contenido textual antes de publicarlo.
- Ejecución en el navegador o en el borde: gracias al ONNX int8 de 83 MB, puede integrarse en aplicaciones web que redactan texto localmente sin enviar datos a un servidor.
- Preprocesado para modelos generativos: redactar PII de prompts y contextos antes de enviarlos a un LLM de mayor tamaño, reduciendo la exposición de datos sensibles.

## Benchmarks y rendimiento

Resultados declarados por el autor (micro F1 a nivel de carácter, sobre los grupos comunes a los tres modelos). Los datos proceden del model-index y de la model card; no están verificados de forma independiente.

| Benchmark | english-pii-detector | piiranha | gliner_multi_pii |
|---|---|---|---|
| nvidia/Nemotron-PII test (1.000 docs) | 0,976 | 0,780 | 0,871 |
| gretelai/gretel-pii-masking-en-v1 test (1.000 docs) | 0,967 | 0,706 | 0,846 |
| gretelai/synthetic_pii_finance_multilingual test, inglés (1.000 docs) | 0,902 | 0,685 | 0,650 |
| Texto estilo log (3.000 líneas sintéticas) | 0,949 | 0,423 | 0,615 |

F1 por grupo en nvidia/Nemotron-PII:

| Grupo | Este modelo | piiranha | gliner_multi_pii |
|---|---|---|---|
| NAME | 0,984 | 0,788 | 0,572 |
| EMAIL | 0,998 | 0,739 | 0,985 |
| PHONE | 0,958 | 0,764 | 0,945 |
| ADDRESS | 0,887 | 0,840 | 0,833 |
| SSN | 0,981 | 0,800 | 0,989 |
| CARD | 0,913 | 0,931 | 0,945 |
| PASSWORD | 0,983 | 0,455 | 0,779 |
| USERNAME | 0,991 | 0,660 | 0,807 |
| DOB | 1,000 | 0,939 | 0,989 |

El autor advierte de que parte de la ventaja se debe a entrenamiento en dominio, ya que el modelo se entrenó con las particiones de entrenamiento de esos mismos conjuntos, y de que todas las pruebas son documentos sintéticos.

## Requisitos de hardware

- VRAM estimada: muy baja. El modelo ONNX int8 ocupa 83 MB y el fp32 326 MB; la inferencia puede ejecutarse con menos de 1 GB de memoria en la mayoría de configuraciones.
- GPU recomendadas: no requiere GPU dedicada. Funciona en CPU y en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) sin problemas de memoria.
- Cabe en cualquier GPU consumer e incluso en dispositivos de borde y en el navegador.
- Opciones de despliegue: transformers (pipeline de token-classification), onnxruntime, transformers.js para navegador. No se mencionan integraciones específicas con vLLM, TGI o llama.cpp (este último no aplica a un encoder de clasificación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | F1 (Nemotron-PII) | Disponibilidad |
|---|---|---|---|---|---|
| english-pii-detector | 81,5M | 256 tokens | Apache-2.0 | 0,976 | Hugging Face, ONNX, demo en navegador |
| iiiorg/piiranha-v1-detect-personal-information | no disponible | no disponible | CC-BY-NC-ND-4.0 | 0,780 | Hugging Face (247k descargas) |
| urchade/gliner_multi_pii-v1 | no disponible | no disponible | no disponible | 0,871 | Hugging Face (89k descargas) |
| Project-Bastion/multilingual-pii-detector | no disponible | no disponible | no disponible | iguala el score en Nemotron-PII según el autor | Hugging Face (modelo hermano multilingüe) |

La ventaja principal de english-pii-detector frente a piiranha es la licencia Apache-2.0 (frente a CC-BY-NC-ND-4.0, que restringe el uso comercial) y un tamaño menor que el modelo multilingüe de la misma familia, con un rendimiento declarado superior en los benchmarks citados.

## Limitaciones y advertencias

- Entrenado y evaluado principalmente con documentos sintéticos; el rendimiento en texto real puede ser inferior.
- Parte de la ventaja en los benchmarks se debe a entrenamiento en dominio (mismos conjuntos de datos para entrenamiento y test).
- Es más débil en números de tarjeta y direcciones; el autor recomienda comprobar la recall en textos propios antes de usarlo con fines de cumplimiento.
- En fragmentos cortos de estilo chat puede perder parte de un nombre o dividir números de tarjeta o IBAN; el modelo multilingüe de la familia es más fiable en ese escenario.
- Solo admite inglés; no cubre otros idiomas.
- Ventana de contexto de 256 tokens, con posible pérdida de entidades en los límites pese al solapamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación.
- No se detallan sesgos específicos en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datos de entrenamiento (Nemotron-PII es CC-BY-4.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Bastion/english-pii-detector
- Demo en navegador: https://huggingface.co/spaces/Project-Bastion/english-pii-detector-demo
- Modelo hermano multilingüe: https://huggingface.co/Project-Bastion/multilingual-pii-detector
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- Dataset nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset gretelai/gretel-pii-masking-en-v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset gretelai/synthetic_pii_finance_multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset Project-Bastion/log-pii-synthetic: https://huggingface.co/datasets/Project-Bastion/log-pii-synthetic
- Modelo comparado piiranha: https://huggingface.co/iiiorg/piiranha-v1-detect-personal-information
- Modelo comparado gliner_multi_pii: https://huggingface.co/urchade/gliner_multi_pii-v1
