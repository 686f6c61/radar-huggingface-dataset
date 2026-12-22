# rong4ivy/Llama-pii-redactor-xlmr-base

## Resumen
Llama-pii-redactor-xlmr-base es un modelo de clasificación de tokens (token classification) obtenido al afinar XLM-RoBERTa-base sobre datos de identificación de información personal (PII). Lo desarrolla Rong Wang (usuario rong4ivy) como componente recomendado del proyecto open source `pii-redactor`, cuyo objetivo es sustituir datos personales por marcadores de posición antes de que el texto salga de la organización, por ejemplo antes de enviarlo a un LLM en la nube.

A pesar del nombre, no es un modelo Llama: el prefijo "Llama-" refleja que parte de los datos de entrenamiento (ai4privacy) se generaron con Llama 3.1/3.3 y están sujetos a la Llama Community License. El modelo tiene 277,5 millones de parámetros, una ventana de 512 tokens y etiqueta entidades en inglés y alemán con esquema BIO sobre nueve categorías (NAME, LOCATION, ORG, DATE, ID, CONTACT, DEMOGRAPHIC, NUMBER, OTHER).

Su relevancia práctica está en el rendimiento declarado en el conjunto de test TAB (127 sentencias judiciales no vistas): detecta el 99,3 % de los identificadores directos con una precisión del 88 %, frente al 17 % de Presidio o el 88 % de Mistral large en zero-shot, y solo deja identificadores en claro en el 2,0 % de los documentos. Es un modelo pequeño, entrenado en 4,5 minutos en una RTX 4090, pensado para desplegarse en CPU o en una única GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base), fine-tuning para token classification con etiquetas BIO |
| Parametros totales | 277.467.667 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32/fp16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles y aleman (en, de) |
| Licencia | llama-community-license-and-cc-by-4.0 (licencia "other"; textos en LICENSE-llama-3.1.txt y LICENSE-llama-3.3.txt del repo) |
| Formato de pesos | safetensors |
| Tarea / pipeline | token-classification (NER de PII) |
| Etiquetas | NAME, LOCATION, ORG, DATE, ID, CONTACT, DEMOGRAPHIC, NUMBER, OTHER |
| Modelo base | FacebookAI/xlm-roberta-base |
| Tamano del repositorio | 1,1 GB |
| Dataset de entrenamiento | TAB (Pilan et al., 2022) + 20.000 filas de ai4privacy/open-pii-masking-500k-ai4privacy (en/de) |

## Arquitectura y entrenamiento
El modelo es un encoder transformer XLM-RoBERTa-base afinado para etiquetado de secuencias con esquema BIO. No incorpora mecanismos de atención lineal, decodificación especulativa ni componentes generativos: produce una etiqueta por token, que el código del proyecto agrega en spans de entidades.

El entrenamiento consistió en 3 épocas durante 4,5 minutos en una única RTX 4090. Los datos combinan el conjunto de entrenamiento de TAB (Text Anonymization Benchmark, sentencias del TEDH, con un anotador por documento) y 20.000 filas en inglés y alemán de ai4privacy/open-pii-masking-500k. No se menciona RLHF, DPO ni otras fases de alineación, algo coherente con un modelo discriminativo de NER. Para documentos largos, el proyecto `pii-redactor` divide el texto en fragmentos solapados y fusiona los spans, ya que el modelo solo ve 512 tokens por pasada.

## Capacidades
- Detección de entidades PII en inglés y alemán con nueve categorías BIO: nombres, ubicaciones, organizaciones, fechas, identificadores, contactos, datos demográficos, números y otros.
- Clasificación de tokens por entidad, apta para pipelines de redacción (redaction) y anonimización previa a enviar texto a servicios externos.
- Integración directa con `transformers` mediante `pipeline("token-classification", aggregation_strategy="simple")`.
- Uso en el paquete `redactor` y en el servicio FastAPI del proyecto pii-redactor, que gestiona fragmentación y marcadores consistentes como `[NAME_1]`.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es exclusivamente un modelo de etiquetado.
- No se documenta un modo de razonamiento ni etiquetas think.

## Casos de uso
- Redacción previa al envío a LLM en la nube: el modelo sustituye nombres, correos y direcciones por placeholders antes de que el prompt salga de la organización, con una tasa declarada de fuga del 2,0 % de documentos en TAB.
- Cumplimiento del RGPD en pipelines de datos: procesar correos, formularios o expedientes para eliminar identificadores directos antes de almacenarlos o compartirlos con terceros.
- Anonimización de documentación legal en inglés: el modelo está evaluado sobre sentencias del TEDH y detecta el 99,3 % de identificadores directos con 88 % de precisión, adecuado para preprocesar expedientes judiciales.
- Preprocesado de datasets para entrenamiento: limpiar corpus en inglés y alemán de datos personales antes de publicarlos o reutilizarlos en modelos.
- Enmascarado en sistemas de atención al cliente: redactar conversaciones o tickets antes de pasarlos a herramientas de analítica o de un LLM externo, usando el servicio FastAPI del proyecto.
- Filtro de privacidad en pipelines de CI/CD de datos: ejecutar el modelo en CPU (el proyecto reporta 42 documentos/s en una RTX 4090 y alternativas en CPU) como paso previo a la exportación de registros.
- Evaluación comparativa de herramientas de redacción: usar el modelo como referencia frente a regex o Presidio en pruebas internas de fuga de PII.

## Benchmarks y rendimiento
Resultados declarados en el conjunto de test TAB (127 sentencias judiciales no vistas). Una mención cuenta como detectada si al menos el 90 % de sus caracteres se redactan; las métricas se promedian entre los anotadores de TAB. Una "fuga" es un documento con al menos un identificador directo en claro.

| Sistema | Identificadores directos detectados | Cuasi identificadores detectados | Precisión | Documentos con fuga | Docs/s |
|---|---|---|---|---|---|
| Expresiones regulares | 0,3 % | 35 % | 93 % | 99,8 % | 587 (CPU) |
| Presidio | 17 % | 73 % | 47 % | 99,5 % | 9 (CPU) |
| Mistral large, zero-shot (API) | 88 % | 86 % | 46 % | 25 % | – |
| Este modelo | 99,3 % | 82 % | 88 % | 2,0 % | 42 (1× RTX 4090) |
| Qwen3-4B + LoRA | 98,2 % | 82 % | 88 % | 3,7 % | 3 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo no es generativo y esas métricas no aplican.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 0,6 GB en fp16 para 277,5 M de parámetros (1,1 GB de pesos en fp32); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 4090 para el rendimiento reportado (42 documentos/s); funciona en GPUs consumer inferiores y en CPU.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 1-2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: `transformers` (pipeline token-classification), servicio FastAPI del proyecto pii-redactor; no se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: 42 documentos/s en una RTX 4090 según la model card; no se reportan cifras de latencia por petición ni throughput en CPU para este modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Deteccion directa (TAB) | Precision | Licencia |
|---|---|---|---|---|---|---|
| Llama-pii-redactor-xlmr-base | Encoder NER (XLM-R) | 277,5 M | 512 tokens | 99,3 % | 88 % | Llama Community + CC BY 4.0 |
| Qwen3-4B + LoRA (mismo proyecto) | LLM generativo con adaptador | ~4 B | No disponible | 98,2 % | 88 % | No disponible en la informacion |
| Presidio | Reglas + NER | No aplica | No aplica | 17 % | 47 % | Open source (MIT) |
| Mistral large zero-shot (API) | LLM generativo | No disponible | No disponible | 88 % | 46 % | Propietaria (API) |

Frente a Presidio, el modelo detecta 82 puntos porcentuales más de identificadores directos con precisión muy superior (88 % frente a 47 %). Frente a Mistral large en zero-shot, mejora la detección (99,3 % frente a 88 %) y reduce las fugas documentales del 25 % al 2,0 %, con un coste de inferencia mucho menor (42 docs/s en una RTX 4090 frente a llamadas a API). Frente al adaptador Qwen3-4B del mismo proyecto, ofrece detección ligeramente superior y es unas 14 veces más rápido (42 frente a 3 docs/s).

## Limitaciones y advertencias
- Los datos de entrenamiento en alemán son sintéticos y el conjunto de comprobación alemán también; fuera de dominio (cartas y correos cotidianos en alemán) el modelo no detectó datos personales en el 22-29 % de los textos.
- TAB está compuesto por lenguaje judicial en inglés; los resultados pueden no transferirse a correos, chats o historiales médicos.
- Un redactor reduce el riesgo, pero no garantiza el anonimato: hay que revisar las salidas antes de confiar en ellas.
- La licencia es una combinación de Llama Community License y CC BY 4.0; el uso comercial puede requerir permiso escrito de ai4privacy, según advierte la propia model card.
- El nombre "Llama-pii-redactor" puede llevar a confusión: no es un modelo Llama ni tiene capacidades generativas.
- Ventana de 512 tokens: los documentos largos requieren fragmentación solapada y fusión de spans mediante el código del proyecto.
- El modelo solo cubre inglés y alemán; no hay soporte declarado para castellano ni otros idiomas.
- No se han publicado métricas de sesgo ni evaluaciones fuera de TAB.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rong4ivy/Llama-pii-redactor-xlmr-base
- Repositorio del proyecto: https://github.com/rong4ivy/pii-redactor
- Adaptador Qwen3-4B del mismo proyecto: https://huggingface.co/rong4ivy/Llama-pii-redactor-qwen3-4b-lora
- Licencia Llama 3.3: https://huggingface.co/rong4ivy/Llama-pii-redactor-xlmr-base/blob/main/LICENSE-llama-3.3.txt
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset ai4privacy/open-pii-masking-500k-ai4privacy: https://huggingface.co/datasets/ai4privacy/open-pii-masking-500k-ai4privacy
