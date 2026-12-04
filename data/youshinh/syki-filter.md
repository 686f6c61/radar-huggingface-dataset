# youshinh/syki-filter

## Resumen

syki-filter es un modelo de extraccion de entidades con fines de privacidad (PII y entidades sensibles) especializado en texto japones, publicado por el desarrollador youshinh como componente del proyecto syki. Se trata de un fine-tuning de sbintuitions/modernbert-ja-130m (130 millones de parametros, licencia MIT) sobre el dataset nvidia/Nemotron-PII-Japan y memorandos propios del dominio syki, cuantizado selectivamente a INT8 y exportado a ONNX para inferencia en CPU. Su proposito es actuar como capa 2 de un pipeline de pseudonimizacion: detectar nombres de personas, organizaciones, direcciones concretas e identificadores contextuales que las expresiones regulares y los diccionarios no capturan, antes de enviar un prompt a una API de LLM o de generacion de imagenes en la nube.

El modelo no genera texto: realiza clasificacion de tokens con etiquetado BIO en una sola pasada y devuelve spans, lo que permite sustituirlos por marcadores reversibles como [組織A] o [人物A] y reconstruirlos localmente despues. Con 127,42 MiB en disco y una latencia P50 de 55,70 ms para 500 caracteres con 8 hilos en CPU, esta disenado para ejecutarse en portatiles sin GPU y mantener los datos sensibles fuera de servicios externos.

Es relevante ahora porque la mayoria de las soluciones de redaccion de PII dependen de modelos grandes o de servicios en la nube, lo que contradice el objetivo de privacidad. syki-filter demuestra que un encoder de 130M cuantizado a INT8 puede alcanzar cero fugas de caracteres en un conjunto de validacion japones, a costa de un alcance linguistico muy restringido que el propio autor documenta con transparencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base sbintuitions/modernbert-ja-130m) con cabeza de clasificacion de tokens BIO |
| Parametros totales | 130 millones (modelo base); el artefacto ONNX INT8 ocupa 127,42 MiB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana unica con padding dinamico; evaluado con entradas de 500 caracteres) |
| Tipos de cuantizacion | INT8 selectiva: MatMul y Embedding por filas en INT8, cabeza classifier en FP32; exportacion ONNX opset 17 |
| Idiomas soportados | japones (principal); ingles solo parcial y no fiable para enmascaramiento de PII |
| Licencia | MIT |
| Formato de pesos | ONNX (model_int8_full.onnx); tokenizer.json en formato Hugging Face fast tokenizer |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/modernbert-ja-130m, un encoder ModernBERT de 130M parametros orientado a japones. Sobre esa base se aplica un fine-tuning en dos etapas: la primera con nvidia/Nemotron-PII-Japan (dataset de NVIDIA con licencia CC BY 4.0) y la segunda con memorandos Markdown, codigo y texto coloquial del dominio syki, incorporando hard negatives mixtos para reducir falsos positivos sobre terminos tecnicos y fragmentos de codigo. La cabeza de salida clasifica 9 etiquetas BIO: O, B/I-ORG, B/I-PER, B/I-LOC y B/I-ID.

La innovacion principal no esta en la arquitectura sino en el empaquetado para produccion: cuantizacion selectiva (se mantiene la cabeza de clasificacion en FP32 para no degradar la calibracion), tokenizador con normalizer nulo y offsets en bytes UTF-8, manifiesto de integridad con hash SHA-256 y umbral tau de 0,60 para el cargador fail-closed de syki. El modelo opera como una unica pasada de extraccion de spans, sin generacion autoregresiva, lo que explica su baja latencia en CPU.

## Capacidades

- Extraccion de spans de PII en texto japones mediante etiquetado BIO: organizaciones, personas, localizaciones concretas e identificadores contextuales.
- Deteccion de identificadores alfanumericos con alta cobertura: 97,6 % de recall de caracteres en patrones como EMP-90421 u ORD-2026-551.
- Exclusion de honorificos y cargos del span de persona (por ejemplo, los sufijos de tratamiento y los titulos quedan fuera de la entidad).
- Distincion entre localizaciones concretas (con numero de bloque y edificio) y menciones genericas de prefectura, que se etiquetan como O.
- Tratamiento de terminos tecnicos publicos (GitHub, Rust, PostgreSQL) y sintaxis de codigo como no-PII, con una tasa de falsos positivos del 1,33 % medida sobre 300 hard negatives mixtos.
- Soporte de texto mixto japones con terminos tecnicos en ingles dentro de memorandos.
- No soporta tool calling, function calling, razonamiento multi-paso, vision ni audio: es exclusivamente un extractor de entidades.

## Casos de uso

- Pseudonimizacion previa a APIs de LLM en la nube: el modelo detecta nombres de clientes, proveedores y direcciones en un memorando japones y los sustituye por marcadores reversibles antes de enviar el prompt, de modo que el proveedor externo nunca recibe los datos originales.
- Cumplimiento de proteccion de datos en empresas japonesas: integrado en pipelines de registro o atencion al cliente, permite redactar identificadores de empleado y numeros de pedido en logs antes de almacenarlos o compartirlos con terceros.
- Anonimizacion de corpus para entrenamiento: al procesar documentacion interna o transcripciones, el modelo elimina entidades personales y organizativas manteniendo la estructura del texto, lo que facilita reutilizar el corpus en tareas de ajuste fino.
- Enmascaramiento en herramientas de soporte tecnico: en memorandos que mezclan japones y terminos de ingenieria (nombres de repositorios, comandos), el modelo evita marcar el vocabulario tecnico como PII y solo redacta las entidades reales.
- Filtrado local en estaciones de trabajo sin GPU: con 127 MiB y 55 ms por cada 500 caracteres en 8 hilos, puede ejecutarse en el propio portatil del empleado como paso previo a cualquier envio externo, sin depender de infraestructura de servidor.
- Generacion de imagenes con prompts sensibles: antes de enviar una descripcion a una API de difusion, el modelo extrae nombres y direcciones del prompt para que el proveedor no reciba informacion identificable.
- Auditoria de ficheros historicos: procesamiento por lotes de archivos Markdown o correos para localizar y cuantificar exposicion de PII antes de una migracion o publicacion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (tau = 0,60, ONNX Runtime CPU EP):

| Metrica | Resultado v1.0 | Notas |
|---|---|---|
| Tamano del fichero | 127,42 MiB (133.613.962 bytes) | MatMul y Embedding INT8, classifier FP32 |
| Latencia CPU, 500 caracteres, 8 hilos | P50 55,70 ms / P95 61,18 ms | Inferencia de ventana unica con padding dinamico |
| Latencia CPU, 500 caracteres, 4 hilos | P50 88,05 ms / P95 89,93 ms | Escenario de portatil de bajo consumo |
| Holdout de 100 memorandos reales | Fuga de caracteres 0,00 % (cota superior 0,07 %) | Fuga de entidades 0,00 %; zero_fp 0,00 % |
| Hard negatives mixtos, 300 casos | Fuga de caracteres 0,00 % (cota superior 0,04 %) | Tasa de falsos positivos sobre terminos tecnicos y codigo: 1,33 % |
| Benchmark ingles de 14 muestras | Fuga de caracteres 71,12 % | LOC 100 %, ORG 82,0 %, PER 55,3 %, ID 2,4 %; 16,7 % de falsos positivos en notas tecnicas sin PII |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no esta orientado a generacion ni a razonamiento general.

## Requisitos de hardware

- VRAM: no requiere GPU; el artefacto ONNX INT8 ocupa 127,42 MiB y la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica; el modelo esta disenado explicitamente para CPU (ONNX Runtime CPU Execution Provider).
- Cabe en cualquier equipo consumer: portatiles de bajo consumo con 4 hilos alcanzan P50 de 88,05 ms por 500 caracteres.
- Despliegue: ONNX Runtime con el fichero model_int8_full.onnx y tokenizer.json; el ecosistema syki incluye un cargador fail-closed que verifica el manifiesto SHA-256 y el umbral tau.
- Latencia y throughput: P50 de 55,70 ms y P95 de 61,18 ms con 8 hilos; P50 de 88,05 ms y P95 de 89,93 ms con 4 hilos, medidos sobre entradas de 500 caracteres.
- No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syki-filter v1.0 | 130M (INT8 ONNX, 127,42 MiB) | no disponible | NER de PII japones, CPU-first | MIT | Hugging Face (youshinh/syki-filter) |
| sbintuitions/modernbert-ja-130m | 130M | no disponible | Encoder japones base, sin ajuste de PII | MIT | Hugging Face |
| Modelos NER multilingues tipo XLM-R base | ~278M | 512 tokens | NER generico, no especifico de PII japonesa | MIT / Apache 2.0 segun variante | Hugging Face |

La comparacion directa con alternativas de la misma categoria es limitada: no se dispone de datos publicados de otros extractores de PII japoneses en la informacion proporcionada, por lo que las cifras de rendimiento relativo no estan disponibles.

## Limitaciones y advertencias

- Diseno japones primero: en el benchmark ingles propio del autor la fuga de caracteres alcanza el 71,12 %, con LOC al 100 % y ORG al 82,0 %; no debe usarse para proteger PII en texto exclusivamente en ingles.
- El 16,7 % de falsos positivos en notas tecnicas en ingles se atribuye a la tokenizacion Metaspace con espacio inicial.
- Riesgo de fuga en entidades no vistas: aunque el holdout reporta 0,00 % de fuga, las cotas superiores (0,07 % y 0,04 %) indican que el cero absoluto no esta garantizado estadisticamente.
- Dependencia del umbral tau = 0,60: modificar este valor altera el equilibrio entre fuga y falsos positivos, y el cargador de syki lo verifica mediante manifiesto.
- El modelo solo extrae spans; la sustitucion por marcadores y la reconstruccion reversible las implementa el pipeline syki, no el modelo.
- Ambito de etiquetas limitado a ORG, PER, LOC e ID; no cubre otras categorias de datos sensibles como datos de salud, biometricos o financieros mas alla de numeros de cuenta.
- Licencia MIT para pesos y codigo, con atribucion obligatoria del dataset de entrenamiento nvidia/Nemotron-PII-Japan bajo CC BY 4.0 (NVIDIA Corporation).
- Sin datos publicados sobre sesgos demograficos o geograficos especificos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-filter
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-PII-Japan
- Repositorio del proyecto syki: https://github.com/youshinh/syki
- Video de presentacion (EN): https://youtu.be/EKQ3n2gvK8s
- Video de presentacion (JA): https://youtu.be/Oflt-sd5Lps
- Licencia MIT: https://opensource.org/licenses/MIT
