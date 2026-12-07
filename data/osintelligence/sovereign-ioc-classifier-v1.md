# OSINTelligence/sovereign-ioc-classifier-v1

## Resumen

Sovereign IOC Classifier v1 es un adaptador LoRA de rango 16 desarrollado por OSINTelligence que clasifica cadenas de indicadores de compromiso (IOC) en un enum de seis valores (`ip`, `domain`, `cve`, `email`, `hash`, `unknown`) y emite JSON con forma garantizada mediante una gramática GBNF de 665 bytes aplicada a nivel de logits. No es un modelo autónomo: requiere el checkpoint base `Qwen/Qwen3.5-0.8B-Base`, sobre el que se aplica un update de bajo rango de 6.389.760 parámetros entrenables (0,74% del total del base).

El adaptador se entrenó sobre un corpus curado por el operador de solo 56 filas, en 229,84 segundos sobre una única RTX 5070 de 12 GB, con 15 épocas y 60 pasos. La model card lo presenta explícitamente como una "prueba de existencia" (capability probe con calificación Admiralty B2) y no como un resultado estadístico: la comparación A/B se realizó sobre 9 filas reservadas, con un intervalo de Wilson al 95% de [0,701, 1,000] para el 9/9 obtenido.

Su relevancia reside en el patrón técnico: combinar un modelo base pequeño con un adaptador especializado y decodificación restringida por gramática para obtener salidas estructuradas deterministas en una tarea acotada de ciberseguridad, con un coste de entrenamiento inferior a cuatro minutos en hardware de consumo. Es una pieza de infraestructura para pipelines de threat intelligence, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer híbrido Mamba-SSM + atención + visión (base Qwen3.5-0.8B-Base) |
| Parametros totales | 6.389.760 entrenables en el adaptador; 859.375.680 en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud de secuencia de entrenamiento; configuración de servicio en llama.cpp con `-c 2048`) |
| Tipos de cuantizacion | Adaptador en safetensors (25.587.104 bytes) y GGUF (12.793.216 bytes) para `--lora` en llama.cpp; el base se sirve en f16 según el ejemplo de la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (adaptador para llama.cpp) |

Parámetros de entrenamiento del adaptador: rango 16, alpha 32, dropout 0,05, módulos objetivo q, k, v, o, gate, up y down.

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-0.8B-Base`, un checkpoint base sin instrucciones ni plantilla de chat, de arquitectura híbrida que combina bloques Mamba-SSM, proyecciones de atención completa y una torre de visión. El LoRA se adhiere únicamente a las proyecciones de atención completa y a los MLP; los bloques Mamba y la torre de visión quedan fuera del alcance del adaptador, lo que la propia model card señala como limitación de cobertura.

El entrenamiento se realizó con Unsloth FastModel: 15 épocas, 60 pasos, batch 4 con acumulación 4 (efectivo 16), learning rate 2e-4 con schedule coseno y 5 pasos de warmup, optimizador paged AdamW de 8 bits, longitud de secuencia 2048 y semilla 42. El corpus consta de 56 filas de entrenamiento, 7 de validación y 9 de test reservado. La pérdida final registrada en el manifiesto en disco es 0,37887541819363835; la model card advierte de una discrepancia no resuelta con el valor de 0,06 que reporta el abstract del capítulo asociado, y opta por citar el valor del artefacto en disco.

La innovación técnica destacable es la decodificación restringida: la gramática `schema.gbnf` impone la forma de la salida a nivel de logits, de modo que una secuencia de tokens inválida respecto al esquema es inemisible. La gramática garantiza la estructura; el adaptador aporta el contenido.

## Capacidades

- Clasificación de cadenas IOC en seis tipos: `ip`, `domain`, `cve`, `email`, `hash` y `unknown`.
- Emisión de JSON con el esquema `{type, value, confidence}` con forma garantizada por gramática GBNF.
- Decodificación restringida a nivel de logits: cero fallos de parseo y cero violaciones de esquema en 21/21 emisiones registradas (9 A/B + 5 live-fire + 7 validación).
- Inferencia sobre el endpoint de completado crudo del modelo base, sin plantilla de chat.
- Servicio mediante PEFT/transformers o mediante llama.cpp con `--lora` y `--grammar-file`.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente ni multimodalidad efectiva (la torre de visión del base no recibe adaptación).
- Cobertura multilingüe: no disponible; la tarea es de clasificación de cadenas técnicas, en gran medida independiente del idioma.

## Casos de uso

- Enriquecimiento de pipelines de threat intelligence: ingerir cadenas extraídas de informes, correos de phishing o feeds STIX y etiquetarlas automáticamente como IP, dominio, CVE, correo o hash antes de su correlación, con salida JSON validada por gramática que elimina el parseo defensivo aguas abajo.
- Normalización en SIEM/SOAR: clasificar indicadores entrantes de fuentes heterogéneas para enrutarlos al playbook correcto (bloqueo de IP en firewall, consulta de CVE en gestor de vulnerabilidades, búsqueda de hash en EDR) sin intervención manual.
- Preprocesado de tickets de seguridad: extraer y tipar los IOC que los analistas pegan en texto libre en una cola de triaje, aprovechando que la salida siempre cumple el esquema y puede insertarse directamente en base de datos.
- Filtrado en ingesta de correo: clasificar cadenas sospechosas de cabeceras y cuerpos para separar dominios, IPs y hashes de adjuntos antes de pasarlas a motores de reputación, con latencia p50 de 3,6 s en el hardware de referencia.
- Etiquetado de datasets OSINT: usar el adaptador como anotador asistido sobre corpus de informes para generar campos tipados que luego se revisan por un analista, dado el bajo coste de despliegue (adaptador de 25 MB sobre un base de 0,8B).
- Despliegue en entornos con requisitos de soberanía: al ser un adaptador Apache 2.0 que corre en llama.cpp sobre hardware de consumo, puede ejecutarse en infraestructura propia sin dependencia de APIs externas, un escenario coherente con el nombre del proyecto.
- Prueba de concepto para decodificación restringida: servir de plantilla reproducible para aplicar gramáticas GBNF a tareas de extracción estructurada con modelos pequeños.

## Benchmarks y rendimiento

Datos de la model card (sellado 2026-04-11, preservado literalmente). A/B sobre 9 filas reservadas, temperatura 0,01 en ambos brazos:

| Metrica | Baseline 2B con prompting | Este adaptador + GBNF | Delta |
|---|---|---|---|
| Accuracy | 0,222 (2/9) | 1,000 (9/9) | +0,778 |
| F1 macro | 0,152 | 1,000 | +0,848 |
| Gramatica valida | 1,000 (JSON libre) | 1,000 (forzada en logits) | paridad, garantías distintas |
| Latencia p50 / p95 | 5.457 / 9.288 ms | 3.618 / 6.024 ms | −33,7% / −35,1% |

La validez gramatical del baseline es solo de forma: según la model card, su salida era estructuralmente válida pero con tipo o valor incorrecto el 78% de las veces. La validez de gramática agregada en todas las emisiones candidatas fue 21/21 sin fallos de parseo ni violaciones de esquema, y el live-fire sobre 5 cadenas fuera de muestra que cubren todos los tipos canónicos dio 5/5 correctos. El intervalo de Wilson al 95% para el 9/9 es [0,701, 1,000]; la réplica con potencia estadística está pre-registrada y no se ha ejecutado.

## Requisitos de hardware

- El adaptador pesa 25,6 MB en safetensors y 12,8 MB en GGUF; el grueso del coste es el modelo base de 0,8B (859.375.680 parámetros).
- Entrenamiento verificado en una única RTX 5070 de 12 GB (Blackwell sm_120) en 229,84 s.
- Inferencia: el base en f16 ocupa aproximadamente 1,7 GB de pesos; con overhead de contexto de 2048 tokens cabe holgadamente en GPUs de consumo de 8 GB o menos, aunque no se publican mediciones de VRAM específicas.
- GPU recomendadas: cualquier GPU de consumo con al menos 8 GB para el base en f16; el adaptador en sí no añade requisitos significativos. No hay datos de despliegue en A100/H100.
- Despliegue soportado: PEFT + transformers (carga del adaptador sobre el base) y llama.cpp mediante `llama-server` con `--lora ioc_classifier-v1.gguf --grammar-file schema.gbnf -c 2048`.
- Latencia observada en el hardware de referencia: p50 3.618 ms y p95 6.024 ms por clasificación. No se publica throughput agregado ni métricas de batching.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El único punto de comparación documentado es el baseline de la propia model card (Qwen 2B con prompting, accuracy 0,222 y F1 0,152 frente a 1,000 y 1,000 del adaptador), que no constituye una comparativa con modelos especializados de la misma categoría.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sovereign IOC Classifier v1 (adaptador) | 6,39M entrenables sobre base de 859M | 2048 | Accuracy 1,000 y F1 1,000 en N=9 | Apache 2.0 | Hugging Face |
| Baseline Qwen 2B con prompting | no disponible | no disponible | Accuracy 0,222 y F1 0,152 en N=9 | no disponible | no disponible |
| Alternativas especializadas en clasificación IOC | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- N=9 en la comparación principal: el propio autor advierte que gobierna todas las cifras de la model card y que el intervalo de confianza impide afirmaciones ajustadas. Es una prueba de existencia, no una estimación poblacional.
- Una sola semilla (42), una sola GPU y un solo base; la varianza entre cualquiera de los tres no está medida.
- Cobertura limitada de la arquitectura híbrida: el LoRA solo se adhiere a las proyecciones de atención completa y a los MLP; los bloques Mamba y la torre de visión no reciben adaptación.
- Corpus de entrenamiento de 56 filas, muy pequeño; el riesgo de sobreajuste y de generalización pobre a formatos de IOC no representados es alto.
- Discrepancia no resuelta entre la pérdida final del manifiesto (0,3789) y la reportada en el abstract del capítulo asociado (0,06).
- El modelo base es un checkpoint Base sin instrucciones ni plantilla de chat: debe usarse el endpoint de completado crudo, no chat completions.
- Los metadatos del GGUF conservan rutas del sistema de ficheros local del operador; según la model card no exponen credenciales ni contenido del corpus, pero revelan la estructura de directorios.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre la exactitud de la clasificación en producción recae en el integrador; no se documentan sesgos específicos.
- No se documentan capacidades multilingües ni comportamiento fuera de la tarea de clasificación IOC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OSINTelligence/sovereign-ioc-classifier-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
