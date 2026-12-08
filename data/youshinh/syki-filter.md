# youshinh/syki-filter

## Resumen
syki-filter es un modelo de extraccion de entidades sensibles (PII y terminos confidenciales) para japones e ingles, desarrollado por youshinh como componente del ecosistema syki (herramienta local de pseudonimizacion previa al envio de texto a LLMs en la nube). Se trata de un fine-tuning del encoder ModernBERT japones de 130M parametros de SB Intuitions, convertido a ONNX y cuantizado selectivamente a INT8, con un peso final de 127,42 MiB. Resuelve un problema concreto: detectar nombres de personas no registradas, organizaciones, direcciones y identificadores dependientes de contexto en notas, correos y tablas Markdown antes de que el texto salga del dispositivo.

La relevancia del modelo esta en su perfil de despliegue: una sola pasada de encoder en CPU (P50 de 55,70 ms con 8 hilos para 500 caracteres) sin generacion de texto, lo que permite pseudonimizacion determinista y rehidratacion sin perdida. Frente a soluciones basadas en expresiones regulares o diccionarios, anade reconocimiento de entidades no listadas; frente a LLMs generativos, ofrece latencia y coste muy inferiores.

La version documentada es la v1.1, bilingue JA/EN, con licencia MIT. El modelo se publica como artefacto ONNX (opset 17) acompanado de tokenizer, manifest de integridad y configuracion con 9 clases BIO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tune de sbintuitions/modernbert-ja-130m |
| Parametros totales | 130M (modelo base); peso ONNX INT8 de 127,42 MiB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 selectiva (MatMul + Embedding por fila en INT8, cabeza classifier en FP32) |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (model_int8_full.onnx, opset 17, batch y seq_len dinamicos) + tokenizer.json |

## Arquitectura y entrenamiento
El modelo es un encoder ModernBERT de 130M parametros, la variante japonesa publicada por SB Intuitions, reentrenado como clasificador de tokens con esquema BIO de 9 clases: O, B/I-ORG, B/I-PER, B/I-LOC y B/I-ID. La salida es una extraccion de spans en una unica pasada, sin decodificacion autoregresiva, lo que explica la latencia baja en CPU.

El fine-tuning combina los datasets nvidia/Nemotron-PII-Japan y nvidia/Nemotron-PII (ingles), complementados con notas Markdown, codigo y memorandos coloquiales del dominio syki, asi como hard negatives tecnicos para reducir falsos positivos sobre terminologia tecnica. La cuantizacion es selectiva: se aplica INT8 a las operaciones MatMul y a la capa de embeddings por filas, manteniendo la cabeza de clasificacion en FP32 para preservar la precision de las fronteras de entidad. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO (no aplicable a un modelo de clasificacion de tokens).

## Capacidades
- Extraccion de spans de PII y entidades sensibles en japones e ingles: personas (PER), organizaciones (ORG), direcciones y ubicaciones especificas (LOC) e identificadores dependientes de contexto (ID).
- Normalizacion de honorificos japoneses (様, さん, 部長) al delimitar el span de persona.
- Procesamiento de notas, correos, tablas Markdown y documentos con mezcla de codigo y texto.
- Funcionamiento como capa 2 de un pipeline de tres capas (capa 0 de secretos, capa 1 de regex y diccionario, capa 2 de NER), con placeholders deterministas tipo [人物A], [組織A].
- Inferencia 100% local en CPU sin generacion de texto, apta para entornos con requisitos de privacidad estrictos.
- Salida BIO compatible con rehidratacion sin perdida tras la llamada a servicios externos.
- No incluye tool calling, razonamiento multi-paso ni capacidades multimodales: es un modelo de clasificacion de tokens.

## Casos de uso
- Pseudonimizacion previa a APIs de LLM en la nube: el modelo sustituye nombres, organizaciones y direcciones por placeholders antes de enviar el prompt y permite rehidratar la respuesta, con latencia de decenas de milisegundos por documento.
- Cumplimiento de privacidad en entornos sanitarios o legales: deteccion local de nombres de pacientes o clientes en notas japonesas e inglesas sin que el texto abandone la maquina.
- Enmascarado de correos corporativos: procesamiento por lotes de hilos de email bilingues para eliminar contactos y empresas antes de archivarlos o analizarlos.
- Preparacion de datasets de entrenamiento: limpieza de PII en corpus mixtos JA/EN y en tablas Markdown antes de publicarlos o compartirlos.
- Integracion en pipelines de CI/CD o pre-commit: ejecucion en CPU como paso de verificacion que bloquea la salida de repositorios o logs con identificadores sensibles.
- Filtrado previo a generacion de imagenes: eliminacion de nombres y direcciones en prompts enviados a APIs de generacion, evitando fugas de datos personales.
- Anonimizacion en herramientas de escritorio: al caber en 127 MiB y ejecutarse en CPU, puede embeberse en aplicaciones locales sin GPU ni servicios externos.

## Benchmarks y rendimiento
Datos publicados en la model card (tau = 0,50, ONNX INT8 de 127,42 MiB):

| Benchmark | Tasa de fuga por caracter | Tasa de fuga por entidad | Exact F1 | Tasa de falsos positivos sin PII |
|---|---|---|---|---|
| Memorandos japoneses (ja_memo, 100 docs) | 0,00% (cota 0,07%) | 0,00% | 99,61% | 0,00% |
| Hard negatives tecnicos JA (ja_hard_neg, 300 docs) | 0,00% (cota 0,04%) | 0,00% | 99,18% | 0,00% |
| Memorandos ingleses (en_memo, 100 docs) | 0,43% (cota 0,68%) | 4,58% | 93,28% | 0,00% |
| Holdout Nemotron ingles (en_nemotron, 300 docs) | 2,71% (cota 3,02%) | 3,89% | 95,68% | 0,00% |

Latencia en CPU (500 caracteres, padding dinamico): 8 hilos, P50 55,70 ms y P95 61,18 ms; 4 hilos, P50 88,05 ms y P95 89,93 ms. No se han publicado comparaciones con otros modelos NER en la informacion disponible.

## Requisitos de hardware
- Inferencia exclusivamente en CPU: no requiere GPU; el artefacto ONNX ocupa 127,42 MiB en disco y en memoria.
- Latencia de referencia: 55,70 ms (P50) con 8 hilos y 88,05 ms (P50) con 4 hilos para entradas de 500 caracteres.
- Cabe en cualquier equipo de consumo, incluidos portatiles modestos y entornos de escritorio; no necesita A100, H100 ni RTX 4090.
- Despliegue mediante ONNX Runtime; el ecosistema syki incluye un cargador fail-closed que verifica el manifest de integridad (sha256 y tau).
- No se documentan opciones para vLLM, llama.cpp, Ollama o TGI, al no ser un modelo generativo.
- Throughput estimado: no disponible mas alla de las latencias P50/P95 publicadas.

## Comparativa con modelos similares
No se dispone de datos de benchmarks comparativos con otros modelos NER de PII en la informacion proporcionada. Como referencia estructural, el modelo base sbintuitions/modernbert-ja-130m es un encoder japones de 130M parametros con licencia MIT, del que este fine-tuning hereda tamano y arquitectura, anadiendo la cabeza de clasificacion BIO y la cuantizacion INT8. Para alternativas como modelos NER multilingues de mayor tamano o clasificadores basados en regex y diccionarios, la comparacion cuantitativa figura como no disponible.

## Limitaciones y advertencias
- Cobertura limitada a japones e ingles; otros idiomas no estan soportados.
- El rendimiento en ingles es inferior al japones: tasa de fuga por entidad del 4,58% en memorandos y 3,89% en el holdout Nemotron, frente al 0,00% en japones.
- Riesgo de fuga residual en entidades no vistas o con formatos atipicos; las cotas superiores de fuga por caracter alcanzan el 3,02% en el holdout ingles.
- No se documentan sesgos especificos, pero al entrenarse sobre datasets de PII y notas de dominio podria presentar sesgos de dominio o de estilo de redaccion.
- El modelo no genera texto, por lo que no puede explicar sus decisiones; la salida son etiquetas BIO que requieren postprocesado para construir spans.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad para cumplimiento normativo; debe validarse en el dominio concreto antes de produccion.
- Depende de la version del tokenizer y del manifest de integridad; modificaciones en los ficheros pueden romper el cargador fail-closed de syki.
- No sustituye a las capas 0 y 1 del pipeline (secretos y regex/diccionario); su alcance es la capa 2 de entidades no registradas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-filter
- Ficheros del repositorio: https://huggingface.co/youshinh/syki-filter/tree/main
- Modelo ONNX: https://huggingface.co/youshinh/syki-filter/resolve/main/model_int8_full.onnx
- Tokenizer: https://huggingface.co/youshinh/syki-filter/resolve/main/tokenizer.json
- Manifest de integridad: https://huggingface.co/youshinh/syki-filter/resolve/main/manifest.json
- Repositorio syki: https://github.com/youshinh/syki
- Repositorio syki-gate: https://github.com/youshinh/syki-gate
- Video de presentacion (EN): https://youtu.be/EKQ3n2gvK8s
- Video de presentacion (JA): https://youtu.be/Oflt-sd5Lps
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
