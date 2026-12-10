# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-GGUF

## Resumen

szl-receiptagent-qwen35-0.8b-v3-GGUF es una cuantizacion en formato GGUF (Q4_K_M) del modelo base SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3, publicada por el mismo autor (SZLHOLDINGS) el 2 de diciembre de 2026. El nombre sugiere un modelo afinado para tareas de agente sobre recibos ("receipt agent") y una base derivada de la familia Qwen, aunque la model card no confirma explicitamente ni la arquitectura de origen ni el proceso de entrenamiento. El repositorio ocupa 0,5 GB y acumula 583 descargas.

El dato mas fiable disponible es el recuento de parametros del modelo original en safetensors: 752.393.024 parametros (aproximadamente 0,75B), lo que lo situa en la categoria de modelos pequenos aptos para inferencia en CPU y GPU de consumo. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La model card es deliberadamente escueta: declara "facts only; no capability claims" y se limita a documentar la procedencia de la cuantizacion (campana de aceleracion sobre GPUs A6000) y enlaces a un libro de recibos ("receipts ledger") del autor. No incluye informacion sobre datos de entrenamiento, idiomas, benchmarks ni capacidades, por lo que buena parte de esta ficha debe marcarse como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (nombre sugiere base Qwen; no confirmado) |
| Parametros totales | 752.393.024 (modelo base en safetensors) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizacion); safetensors en el modelo base |
| Tamano del repositorio | 0,5 GB |
| Fecha de creacion | 2026-12-02 |
| Ultima actualizacion | 2026-12-09 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base. El nombre del repositorio incluye "qwen35", lo que sugiere una derivacion de la familia Qwen (posiblemente una variante de 0,8B), pero la model card no lo confirma ni detalla si se trata de un transformer denso, un modelo hibrido o una arquitectura con atencion lineal. Tampoco se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado.

Lo unico documentado es el proceso de cuantizacion: el modelo se convirtio a GGUF Q4_K_M durante una "estate acceleration campaign 1" ejecutada sobre GPUs A6000 el 2 de diciembre de 2026. La model card indica explicitamente que no realiza afirmaciones sobre capacidades ("no capability claims"), por lo que cualquier innovacion tecnica (decodificacion especulativa, atencion lineal, modo thinking) debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" y el pipeline text-generation indican uso previsto para dialogo.
- Orientacion a tareas de agente sobre recibos: el nombre "receiptagent" sugiere extraccion o procesamiento de datos de recibos, aunque no se documenta formalmente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el nombre sugiere uso agente, sin confirmacion).
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Procesamiento de recibos en local: dado su tamano (0,75B) y cuantizacion Q4_K_M, puede ejecutarse en CPU o GPU de consumo para extraer campos estructurados de tickets y facturas en entornos con requisitos de privacidad.
- Clasificacion de documentos financieros: el modelo puede integrarse en pipelines de preprocesado para etiquetar tipos de recibo antes de un sistema OCR de mayor tamano.
- Asistente conversacional ligero: su etiqueta "conversational" permite desplegarlo como chatbot de bajo coste en dispositivos con recursos limitados.
- Prototipado rapido de agentes: al ser Apache 2.0 y caber en 0,5 GB, sirve para validar flujos de agente antes de escalar a modelos mayores.
- Inferencia en el borde (edge): su reducido tamano permite desplegarlo en portatiles o mini-PC sin GPU dedicada mediante llama.cpp u Ollama.
- Filtrado o enrutamiento previo: puede actuar como clasificador barato que decida que consultas requieren un modelo mayor, reduciendo costes de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente "no capability claims", por lo que no existen datos de MMLU, HumanEval, GSM8K ni comparativas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en Q4_K_M (tamano del repo); en FP16 el modelo base de 0,75B requeriria en torno a 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el modelo se ejecuta comodamente en RTX 3060, RTX 4090, A6000, H100 o incluso GPUs integradas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera una latencia baja en hardware modesto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| szl-receiptagent-qwen35-0.8b-v3-GGUF | 0,75B | no disponible | Apache 2.0 | GGUF Q4_K_M | Ficha actual |
| Qwen2.5-0.5B | 0,49B | 32K (segun version) | Apache 2.0 | safetensors, GGUF | Base probable de la familia; datos oficiales publicados |
| Qwen2.5-1.5B | 1,54B | 32K (segun version) | Apache 2.0 | safetensors, GGUF | Alternativa de tamano superior con benchmarks publicados |
| Llama 3.2 1B | 1,24B | 128K | Llama 3.2 Community | safetensors, GGUF | Alternativa con contexto largo y benchmarks publicados |

La comparativa es orientativa: no se dispone de benchmarks del modelo evaluado, por lo que no puede establecerse una comparacion de rendimiento real con las alternativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de documentacion de capacidades: la model card no realiza afirmaciones de rendimiento, por lo que no debe asumirse calidad en ninguna tarea sin evaluacion propia.
- Riesgo de alucinacion: inherente a los modelos de lenguaje pequenos; no hay datos sobre mitigaciones.
- Idiomas no especificados: no puede garantizarse soporte de castellano ni de otros idiomas.
- Contexto desconocido: se desconoce la ventana maxima, lo que limita el diseno de aplicaciones con documentos largos.
- Procedencia del modelo base no verificada: el nombre sugiere Qwen pero no se confirma; conviene validar la trazabilidad antes de uso en produccion.
- Licencia Apache 2.0: permite uso comercial, pero al ser una cuantizacion de un modelo base, deben respetarse tambien las condiciones del modelo original.
- Model card con contenido de procedencia ("receipts ledger") que no aporta informacion tecnica util para evaluacion.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-GGUF
- Modelo base: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3
- Libro de recibos (dataset): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Hogar de recibos del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
