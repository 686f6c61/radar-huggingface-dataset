# UniversalMetricMismatch/Qwen2.5-0.5B-Instruct-V-CORE-L1-GGUF

## Resumen

Qwen2.5-0.5B-Instruct-V-CORE-L1-GGUF es una compilacion cuantizada en formato GGUF del modelo Qwen2.5-0.5B-Instruct de Alibaba Qwen, publicada por el usuario UniversalMetricMismatch. No se trata de un modelo entrenado desde cero, sino de un artefacto de compresion derivado del checkpoint original de 630 millones de parametros, generado con la herramienta V-CORE (L1)-Certified v3.0.0, que el autor describe como respaldada por 21 modulos formalmente verificados en Lean 4. El objetivo declarado es reducir el tamano del modelo manteniendo la fidelidad de las distribuciones de salida, mediante una cuantizacion "data-free" que no requiere un corpus de calibracion.

El modelo hereda la arquitectura transformer decoder-only del Qwen2.5-0.5B-Instruct original, con una ventana de contexto de 32.768 tokens y capacidades de instruccion, tool calling y generacion de codigo. La relevancia de esta ficha reside en que permite evaluar el coste real de la compresion: el autor reporta una compresion de 2,08x respecto al FP16 (942,32 MB a 453,75 MB empaquetado) pero con un incremento de perplejidad de 15,315 a 22,396 y un error L1 relativo del 10,76%, lo que sitúa al artefacto por debajo de las cuantizaciones estandar en cuanto a fidelidad.

Con 476 descargas y 2 likes en el momento de la consulta, se trata de un experimento de investigacion mas que de un modelo de produccion. La licencia Apache 2.0 del modelo base se mantiene, pero las metricas publicadas por el autor deben interpretarse con cautela porque no se acompanan de una evaluacion en tareas downstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 630.167.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | Q4_0 + F16 (GGUF empaquetado); el autor denomina al esquema "L1 median quantization" |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano del artefacto: 717,79 MB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU, embeddings rotatorios (RoPE) y attention con query-key-value sesgados, entrenado por Alibaba Qwen sobre un corpus multilingue y posteriormente ajustado con instrucciones y preferencias humanas. Esta ficha no modifica ni reentrena esos pesos: el autor aplica una cuantizacion post-entrenamiento sobre el checkpoint FP16.

La innovacion declarada es el metodo V-CORE (L1)-Certified v3.0.0, que el autor presenta como una cuantizacion "data-free" certificada por 21 modulos en Lean 4. Segun la model card, el proceso reduce el checkpoint de 942,32 MB a 453,75 MB (2,08x) y produce un GGUF de 717,79 MB con mezcla Q4_0 + F16. Las metricas de fidelidad reportadas son: error L1 relativo del 10,76%, similitud coseno de logits de 0,9542 sobre un vocabulario de 151.936 tokens y perplejidad de 22,396 frente a 15,315 del FP16. No se especifica el dataset de evaluacion de la perplejidad, ni el numero de tokens de calibracion (coherente con el caracter data-free), ni si se aplicaron tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto e instruccion: conserva las capacidades del Qwen2.5-0.5B-Instruct original, aunque degradadas por la cuantizacion.
- Razonamiento basico y matematicas elementales: el modelo base de 0,5B tiene un rendimiento limitado en tareas complejas y la cuantizacion agresiva lo reduce adicionalmente.
- Generacion de codigo: el modelo base soporta generacion de codigo en varios lenguajes, pero no se han publicado evaluaciones del artefacto cuantizado.
- Tool calling / function calling: el modelo base Qwen2.5-Instruct soporta function calling estructurado; se desconoce si la cuantizacion preserva el formato exacto de las llamadas.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada; el modelo base no esta optimizado para agentes largos.
- Capacidades multilingues: no disponibles en la model card; el modelo base soporta mas de 29 idiomas, pero no se ha verificado el impacto de la cuantizacion.
- Capacidad especial: el autor etiqueta el artefacto con "lean4" y "formal-verification", pero esto describe la herramienta de cuantizacion, no una capacidad del modelo para verificar formalmente.

## Casos de uso

- Despliegue en dispositivos con recursos muy limitados: el GGUF de 717,79 MB cabe en moviles, Raspberry Pi 5 o routers con 1 GB de RAM, permitiendo inferencia local de un modelo de instruccion sin conexion.
- Prototipado rapido de pipelines de generacion de texto: util para validar integraciones con llama.cpp u Ollama antes de migrar a un modelo mayor, gracias al bajo coste de descarga y arranque.
- Clasificacion y extraccion de informacion simple: el modelo puede etiquetar textos cortos o extraer campos estructurados en entornos de borde donde no es viable un modelo de 7B.
- Educacion y demostraciones de cuantizacion: sirve como caso de estudio reproducible para comparar la fidelidad de V-CORE frente a Q4_K_M o Q5_K_M de llama.cpp.
- Generacion de texto asistida en aplicaciones de escritorio: integrable en editores o asistentes locales mediante el binario llama-cli, con latencia baja en CPU.
- Filtrado y preprocesado en pipelines de datos: el modelo puede generar resumenes o reformateos de registros antes de pasarlos a un modelo mayor, reduciendo coste de tokens en la nube.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion, no resultados en tareas downstream (MMLU, HumanEval, GSM8K u otras). Se presentan a continuacion los datos disponibles:

| Metrica | FP16 (original) | V-CORE L1 (artefacto) |
|---|---|---|
| Tamano del checkpoint | 942,32 MB | 453,75 MB empaquetado / 717,79 MB GGUF |
| Error L1 relativo | referencia | 10,76% |
| Similitud coseno de logits (vocab 151.936) | 1,0 | 0,9542 |
| Perplejidad | 15,315 | 22,396 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_0 + F16 ocupa 717,79 MB en disco; en ejecucion con llama.cpp se requieren aproximadamente 1,0-1,3 GB de RAM/VRAM considerando el contexto y el estado de la KV cache.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, A100, H100); el modelo no aprovecha GPUs de gama alta por su tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos 10 anos, asi como en iGPU (Intel Iris Xe, Apple Silicon) y en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en CPU moderna se espera un throughput de decenas de tokens por segundo por el reducido tamano, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (FP16) | 630 M | 32.768 | safetensors | Apache 2.0 | Referencia de fidelidad; perplejidad 15,315 |
| Qwen2.5-0.5B-Instruct-V-CORE-L1-GGUF | 630 M | no disponible | GGUF Q4_0 + F16 | Apache 2.0 | Perplejidad 22,396; similitud de logits 0,9542 |
| Qwen2.5-0.5B-Instruct-GGUF (cuantizacion estandar, p. ej. Q4_K_M) | 630 M | 32.768 | GGUF | Apache 2.0 | No se dispone de metricas de fidelidad en la informacion proporcionada para comparar directamente |

La comparativa con cuantizaciones estandar de llama.cpp no puede completarse con datos: no se han publicado en la model card los valores de perplejidad de Q4_K_M ni Q5_K_M para este mismo modelo base, por lo que no es posible determinar si V-CORE mejora o empeora la relacion compresion/fidelidad frente a metodos consolidados.

## Limitaciones y advertencias

- Degradacion medible de fidelidad: la perplejidad aumenta un 46% (15,315 a 22,396) y la similitud de logits es 0,9542, lo que implica divergencias en la distribucion de salida respecto al modelo original.
- Error L1 relativo del 10,76%: un valor alto para cuantizaciones de 4 bits; las cuantizaciones Q4_K_M habituales suelen reportar errores menores en modelos de este tamano, aunque no hay datos comparativos publicados por el autor.
- Riesgo de alucinacion incrementado: el modelo base de 0,5B ya es propenso a inventar datos y la cuantizacion agresiva puede amplificar este comportamiento.
- Idiomas no verificados: la model card no declara idiomas soportados; el rendimiento multilingue del artefacto cuantizado no ha sido evaluado.
- Contexto no declarado: aunque el modelo base soporta 32.768 tokens, la model card no confirma que la cuantizacion preserve esa ventana ni su comportamiento en contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la calidad del artefacto; el modelo base conserva su propia licencia Apache 2.0.
- Procedencia del metodo: la herramienta V-CORE y los 21 modulos Lean 4 se alojan en repositorios de GitHub del autor (fomamarkov-creator) sin publicacion academica revisada por pares en la informacion disponible, por lo que las afirmaciones de "verificacion formal" deben tratarse como no auditadas independientemente.
- Fecha de creacion futura: el repositorio figura creado el 2026-11-25, lo que puede indicar un error de metadatos o una fecha manipulada; conviene verificar la integridad del artefacto antes de usarlo en produccion.
- No apto para produccion critica: sin evaluacion en tareas downstream ni benchmarks estandar, no se recomienda su uso en sistemas donde la precision sea requisito.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UniversalMetricMismatch/Qwen2.5-0.5B-Instruct-V-CORE-L1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Herramienta V-CORE (L1)-Certified v3.0.0: https://github.com/fomamarkov-creator/vcore-l1-certified
- Modulos Lean 4 de verificacion: https://github.com/fomamarkov-creator/l1-projection-complexity-lean4
