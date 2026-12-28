# youshinh/syki-filter

## Resumen

syki-filter v1.1 es un modelo de clasificación de tokens (extracción de entidades sensibles y PII) desarrollado por youshinh, pensado como segunda capa de filtrado dentro del ecosistema syki y syki::gate. Su función es detectar en una sola pasada de encoder local nombres de persona no registrados (`PER`), organizaciones (`ORG`), direcciones concretas (`LOC`) e identificadores dependientes del contexto (`ID`) en textos en japonés y en inglés, incluyendo notas, correos, tablas Markdown y documentos con mezcla de idiomas (code-mixed).

El modelo se construye como un fine-tune de `sbintuitions/modernbert-ja-130m` sobre los conjuntos `nvidia/Nemotron-PII-Japan` y `nvidia/Nemotron-PII` (inglés), complementados con datos propios del dominio syki (notas informales, Markdown, código y negativos técnicos duros). El resultado se distribuye como ONNX cuantizado selectivamente a INT8 en un único archivo de 127,42 MiB, con un tiempo de latencia en CPU de 55,70 ms de mediana (P50) para 500 caracteres con 8 hilos.

Su relevancia ahora radica en que permite pseudonimización determinista y rehidratación sin pérdida antes de enviar texto a LLM en la nube o a API de generación de imágenes, manteniendo el dato sensible en local y con un coste computacional mínimo (sin generación de texto, sin GPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base `sbintuitions/modernbert-ja-130m`) |
| Parametros totales | No disponible (modelo base de 130M; el artefacto publicado pesa 127,42 MiB en INT8 ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada dinámica `[batch, seq_len]` en ONNX, opset 17) |
| Tipos de cuantizacion | INT8 selectivo (MatMul + Embedding por fila en INT8; cabeza `classifier` en FP32) |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_int8_full.onnx`, 127,42 MiB, opset 17, batch y secuencia dinámicos) + `tokenizer.json` (fast tokenizer, `normalizer: null`, offsets UTF-8) |

## Arquitectura y entrenamiento

syki-filter se basa en `sbintuitions/modernbert-ja-130m`, un encoder ModernBERT de 130M de parámetros adaptado al japonés, y se ajusta para token classification con 9 clases BIO: `O`, `B/I-ORG`, `B/I-PER`, `B/I-LOC` y `B/I-ID`. El entrenamiento combina `nvidia/Nemotron-PII-Japan` y `nvidia/Nemotron-PII` (inglés) con datos propios del dominio syki: notas Markdown, fragmentos de código, memorandos coloquiales bilingües y negativos técnicos duros diseñados para evitar falsos positivos sobre términos técnicos.

La innovación técnica principal es la cuantización selectiva a INT8: se cuantizan las operaciones `MatMul` y los `Embedding` por fila, manteniendo la cabeza de clasificación en FP32, lo que reduce el artefacto a 127,42 MiB sin degradar la precisión en japonés. El modelo realiza una única pasada de encoder (sin generación de tokens), lo que garantiza latencia determinista incluso en CPU. El pipeline se describe como Layer 2 dentro de un esquema de tres capas (Layer 0 de secretos, Layer 1 de regex y diccionario personalizado, Layer 2 con este modelo). No se indica en la documentación disponible el uso de RLHF o DPO; el ajuste es supervisado sobre etiquetas BIO.

## Capacidades

- Extracción de entidades sensibles y PII en una pasada: nombres de persona (`PER`), organizaciones (`ORG`), direcciones concretas (`LOC`) e identificadores dependientes del contexto (`ID`).
- Funciona sobre notas informales, correos, tablas Markdown, fragmentos de código y documentos con mezcla de japonés e inglés.
- Etiquetado BIO con 9 clases (`O`, `B/I-ORG`, `B/I-PER`, `B/I-LOC`, `B/I-ID`), con recorte de honoríficos japoneses (様, さん, 部長) en los nombres de persona.
- Salida por spans de caracteres con offsets UTF-8, apta para pseudonimización determinista y rehidratación posterior.
- Ejecución 100% local en CPU, orientada a privacidad (sin salida de datos a servicios externos).
- No realiza generación de texto, ni razonamiento, ni tool calling, ni capacidades multimodales.

## Casos de uso

- Enmascarado de PII antes de enviar prompts a LLM en la nube: el modelo sustituye nombres, organizaciones, direcciones e identificadores por marcadores (`[人物A]`, `[組織A]`), de modo que el prompt enviado al API no contiene datos personales y la respuesta puede rehidratarse sin pérdida en local.
- Cumplimiento de privacidad en flujos de atención al cliente: filtra nombres y datos de contacto de correos y conversaciones antes de almacenarlos o procesarlos, usando la baja latencia en CPU (55,70 ms para 500 caracteres con 8 hilos) para ejecutarse en línea en tiempo real.
- Redacción de documentos internos y memorandos: elimina nombres de empleados, clientes y direcciones en actas, notas y Markdown antes de compartirlos con terceros o subirlos a repositorios.
- Preprocesado para tareas de evaluación o publicación de datos: se aplica sobre corpus bilingües (notas, tablas, código comentado) para eliminar datos identificativos antes de compartir conjuntos de datos o logs de desarrollo.
- Pipeline de seguridad en agentes y herramientas internas: actúa como capa de filtrado entre la aplicación y servicios externos, especialmente en entornos donde no hay GPU y se requiere privacidad 100% local.
- Protección en flujos de generación de imágenes: enmascara nombres e identificadores de personas en prompts antes de llamar a API de generación de imágenes, evitando filtrar datos reales.
- Anonimización de documentos mixtos japonés-inglés: su soporte bilingüe permite procesar correos y minutas que mezclan ambos idiomas en una sola pasada, sin cambiar de modelo.
- Rehidratación de respuestas: tras recibir la respuesta de un servicio externo, se restauran los marcadores con los valores originales almacenados en local, manteniendo la coherencia del flujo.

## Benchmarks y rendimiento

| Benchmark (tau = 0,50, 127,42 MiB INT8 ONNX) | Tasa de fuga de caracteres | Tasa de fuga de entidades | Exact F1 | Tasa de falsos positivos sin PII |
|---|---:|---:|---:|---:|
| Japanese Memos (`ja_memo`, 100 docs) | 0,00% (cota superior 0,07%) | 0,00% | 99,61% | 0,00% |
| Japanese Tech Hard Negatives (`ja_hard_neg`, 300 docs) | 0,00% (cota superior 0,04%) | 0,00% | 99,18% | 0,00% |
| English Memos (`en_memo`, 100 docs) | 0,43% (cota superior 0,68%) | 4,58% | 93,28% | 0,00% |
| English Nemotron Holdout (`en_nemotron`, 300 docs) | 2,71% (cota superior 3,02%) | 3,89% | 95,68% | 0,00% |

Latencia en CPU (500 caracteres, padding dinámico): 8 hilos, P50 55,70 ms y P95 61,18 ms; 4 hilos, P50 88,05 ms y P95 89,93 ms.

## Requisitos de hardware

- VRAM estimada: el modelo se ejecuta en CPU; en GPU, el artefacto ONNX ocupa 127,42 MiB, por lo que la memoria necesaria es mínima (del orden de cientos de MiB incluyendo overhead del runtime).
- GPU recomendadas: no se especifican; al ser un modelo orientado a CPU, cualquier GPU (A100, H100, RTX 4090, RTX 3060, etc.) es sobrada, pero no es necesaria.
- Cabe en GPU consumer: sí, en cualquier GPU consumer, e incluso en CPU sin GPU. No se indica soporte específico para otros aceleradores.
- Opciones de despliegue: runtime ONNX (con `tokenizer.json` de Hugging Face Fast Tokenizer), integración en syki y syki::gate mediante `manifest.json` con verificación fail-closed; no se documenta disponibilidad de formatos GGUF, vLLM, Ollama o TGI.
- Latencia y throughput estimados: P50 55,70 ms y P95 61,18 ms con 8 hilos en CPU para 500 caracteres; P50 88,05 ms y P95 89,93 ms con 4 hilos. No se proporciona throughput por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| **syki-filter v1.1** | no disponible (base 130M) | no disponible | ja, en | MIT | ONNX INT8 (127,42 MiB) | F1 99,61% en ja_memo; 0% falsos positivos sin PII; latencia CPU 55,70 ms P50 |
| `sbintuitions/modernbert-ja-130m` (base) | 130M | no disponible | ja | MIT | safetensors (base) | Modelo base sin ajuste específico para PII |
| `nvidia/Nemotron-PII-Japan` | no disponible | no disponible | ja | no disponible en la información | no disponible | Dataset de entrenamiento; no es un modelo comparable directamente |
| `nvidia/Nemotron-PII` | no disponible | no disponible | en | no disponible en la información | no disponible | Dataset de entrenamiento; no es un modelo comparable directamente |

No se dispone de información sobre modelos comparables de extracción de PII bilingüe ja/en en el material proporcionado; la comparativa con alternativas queda limitada a la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al derivar de un corpus japonés moderno y de datasets de PII de NVIDIA, puede presentar sesgos propios de esos datos.
- Riesgo de alucinación: el modelo no genera texto, por lo que no alucina en sentido generativo; sin embargo, puede producir falsos positivos o falsos negativos en la detección de entidades. La documentación reporta 0% de falsos positivos en los conjuntos evaluados, pero las tasas de fuga en inglés son no nulas (hasta 4,58% de entidades en `en_memo` y 3,89% en `en_nemotron`).
- Limitaciones de contexto o idioma: cobertura exclusiva de japonés e inglés; no se indica soporte para otras lenguas. La longitud máxima de contexto en tokens no está documentada en la información disponible, aunque la entrada ONNX es dinámica en secuencia.
- Restricciones de licencia para uso comercial: licencia MIT, permisiva para uso comercial, con las obligaciones estándar de atribución y aviso de licencia.
- Caveats para producción: el modelo se describe como Layer 2 de un esquema de tres capas; no es un filtro completo por sí solo. El integrador debe gestionar el `manifest.json` (fail-closed), el umbral `tau = 0,50` y verificar el sha256 del archivo ONNX. En inglés la precisión es menor que en japonés; para flujos sensibles conviene combinarlo con las capas deterministas inferiores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-filter
- Archivos del repositorio: https://huggingface.co/youshinh/syki-filter/tree/main
- Archivo ONNX INT8: https://huggingface.co/youshinh/syki-filter/resolve/main/model_int8_full.onnx
- Tokenizer: https://huggingface.co/youshinh/syki-filter/resolve/main/tokenizer.json
- Manifest: https://huggingface.co/youshinh/syki-filter/resolve/main/manifest.json
- Configuración: https://huggingface.co/youshinh/syki-filter/resolve/main/config.json
- Repositorio GitHub syki: https://github.com/youshinh/syki
- Repositorio GitHub syki::gate: https://github.com/youshinh/syki-gate
- Product film (EN): https://youtu.be/EKQ3n2gvK8s
- Vídeo de presentación (JA): https://youtu.be/Oflt-sd5Lps
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Dataset NVIDIA Nemotron-PII-Japan: https://huggingface.co/datasets/nvidia/Nemotron-PII-Japan
- Dataset NVIDIA Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
