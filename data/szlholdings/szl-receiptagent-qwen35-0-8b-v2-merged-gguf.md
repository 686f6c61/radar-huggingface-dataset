# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged-GGUF

## Resumen

szl-receiptagent-qwen35-0.8b-v2-merged-GGUF es una cuantizacion en formato GGUF (Q4_K_M) del modelo base SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged, publicada por el mismo autor (SZLHOLDINGS) el 2 de diciembre de 2026. El nombre sugiere un modelo derivado de la familia Qwen con 0,8 mil millones de parametros, ajustado para tareas de tipo agente sobre recibos y documentos, aunque la model card no confirma ni la arquitectura original ni el proceso de entrenamiento.

El dato verificable es el recuento real de parametros en safetensors: 752.393.024 (aproximadamente 0,75 mil millones), coherente con la etiqueta "0.8b" del nombre. El repositorio ocupa 0,5 GB, lo que corresponde a una unica cuantizacion Q4_K_M de ese tamano. La licencia declarada es Apache 2.0.

La relevancia practica es limitada pero concreta: se trata de un modelo pequeno, cuantizado y con licencia permisiva, adecuado para inferencia en CPU o GPU de gama baja en tareas acotadas de extraccion y conversacion sobre recibos. La model card es deliberadamente escueta ("Facts only; no capability claims") y no documenta idiomas, contexto ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere base Qwen, sin confirmar) |
| Parametros totales | 752.393.024 (dato real en safetensors) |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo 0,5 GB); safetensors en el modelo base referenciado |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El nombre del modelo sugiere una base de la familia Qwen con aproximadamente 0,8 mil millones de parametros, y el sufijo "receiptagent" apunta a un ajuste orientado a tareas de agente sobre recibos, pero ninguno de estos extremos esta confirmado en la model card.

El unico proceso documentado es la cuantizacion: GGUF Q4_K_M generado a partir del modelo fusionado, descrito como parte de una "estate acceleration campaign 1" ejecutada sobre GPUs A6000 el 2026-12-02. La model card incluye referencias a un libro de recibos ("wave-logs mesh") y a auditorias de cobertura de tarjetas, que son metadatos del ecosistema del autor y no aportan detalles tecnicos sobre el entrenamiento.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: text-generation, tag "conversational").
- Procesamiento de recibos y documentos, segun el nombre del modelo; no hay evaluacion publicada que lo confirme.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue en infraestructuras de inferencia estandar.
- Capacidades multilingues: no disponibles.
- Tool calling, function calling, agentes multi-paso, vision, audio o modo de razonamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de campos de recibos en lotes: el modelo, por su tamano (0,75 mil millones de parametros) y su cuantizacion Q4_K_M, puede ejecutarse en CPU y procesar grandes volumenes de documentos con coste bajo, siempre que se valide la calidad de extraccion con datos propios.
- Clasificacion de gastos y tickets: uso como clasificador de texto corto en un pipeline previo a un sistema contable, aprovechando su naturaleza conversacional para normalizar descripciones.
- Asistente conversacional de soporte en movil o edge: con 0,5 GB de pesos en Q4_K_M cabe en dispositivos con poca memoria y permite respuestas locales sin conexion.
- Prototipado rapido de agentes documentales: su licencia Apache 2.0 y su formato GGUF permiten integrarlo en entornos de prueba con llama.cpp u Ollama sin coste de licencia.
- Preprocesado en pipelines de OCR mas LLM: uso del modelo para reformatear texto OCR ruidoso de recibos antes de pasarlo a un modelo mayor, reduciendo el coste del modelo grande.
- Filtrado y enrutado de consultas: al ser pequeno y rapido, puede actuar como primer nivel en un sistema de enrutado que derive consultas complejas a modelos de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1 GB con la cuantizacion Q4_K_M incluida en el repositorio (0,5 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual (GTX 1050, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints de inferencia estandar (el tag "endpoints_compatible" lo indica); vLLM y TGI no estan confirmados para este formato GGUF concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| szl-receiptagent-qwen35-0.8b-v2-merged-GGUF | 752 M | no disponible | Apache 2.0 | GGUF Q4_K_M | Ficha actual |
| Qwen2.5-0.5B-Instruct | 494 M | 32 768 | Apache 2.0 | safetensors, GGUF | Base generalista de referencia en este rango |
| Qwen2.5-1.5B-Instruct | 1 540 M | 32 768 | Apache 2.0 | safetensors, GGUF | Mayor capacidad, mas recursos |
| Llama-3.2-1B-Instruct | 1 240 M | 131 072 | Llama 3.2 Community | safetensors, GGUF | Contexto largo, licencia con restricciones |

La comparacion con Qwen y Llama es orientativa: no hay benchmarks publicados de este modelo que permitan una comparacion cuantitativa real.

## Limitaciones y advertencias

- La model card no documenta arquitectura, contexto, idiomas ni datos de entrenamiento, lo que impide evaluar su idoneidad para produccion sin pruebas propias.
- Riesgo de alucinacion elevado por el tamano reducido (0,75 mil millones de parametros); no debe usarse en tareas que exijan exactitud sin verificacion posterior.
- Sesgos desconocidos: no hay informacion sobre la composicion del dataset de entrenamiento ni sobre evaluaciones de sesgo.
- Idiomas soportados no declarados; el rendimiento en castellano no esta verificado.
- Aunque la licencia es Apache 2.0, conviene revisar la procedencia del modelo base referenciado antes de un uso comercial.
- La model card incluye enlaces a recursos del ecosistema del autor (wave-logs, auditorias) que no constituyen documentacion tecnica del modelo.
- El repositorio solo contiene una cuantizacion Q4_K_M; no hay pesos en precision completa en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged-GGUF
- Modelo base (referenciado en la model card): https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged
- Libro de recibos del autor: https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Home de recibos del autor: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
