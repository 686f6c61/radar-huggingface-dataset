# SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-GGUF

## Resumen

SZL-Forge-1.5B-ReceiptAgent-GGUF es la version cuantizada en formato GGUF (Q4_K_M) del modelo base SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent, publicada por el colectivo SZLHOLDINGS. Se trata de un modelo de generacion de texto de tipo conversacional con 1.543.714.304 parametros totales, derivado de una familia denominada "Forge" y orientada, segun el nombre, a tareas de agente sobre recibos y documentacion financiera.

El modelo se distribuye bajo licencia Apache 2.0 y esta empaquetado para inferencia local con llama.cpp y derivados (Ollama, LM Studio, etc.), lo que lo situa en el segmento de modelos pequenos ejecutables en hardware de consumo. El repositorio ocupa aproximadamente 1,0 GB, coherente con una cuantizacion de 4 bits sobre un modelo de 1,5B parametros.

La model card es extremadamente escueta y de caracter burocratico: se limita a declarar el origen de la cuantizacion (realizada el 2026-12-02 sobre GPUs A6000 en el marco de una "estate acceleration campaign") y a enlazar registros de procedencia internos del colectivo. No aporta informacion sobre arquitectura, datos de entrenamiento, idiomas ni capacidades, por lo que buena parte de esta ficha debe marcarse como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base. Por el tamano (1,5B parametros) y el pipeline declarado (text-generation, conversacional), lo mas probable es que se trate de un transformer decoder-only de escala pequena, pero el autor no lo confirma en la model card. Tampoco se detalla si emplea atencion agrupada (GQA), atencion lineal, mezcla de expertos u otra innovacion.

Respecto al entrenamiento, la model card no indica numero de tokens, composicion del dataset, ni si hubo fases de RLHF, DPO o instruccion supervisada. El nombre "ReceiptAgent" sugiere un ajuste fino orientado a tareas de extraccion y procesamiento de recibos, pero se trata de una inferencia a partir del nombre y no de un dato documentado. La unica informacion tecnica verificable es el proceso de cuantizacion: Q4_K_M generado a partir del modelo original mediante llama.cpp en GPUs A6000.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: text-generation, tag conversational).
- Presunta especializacion en tareas de agente sobre recibos y documentos financieros, segun el nombre del modelo; no confirmado en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Extraccion de campos de recibos y facturas: el modelo podria emplearse para estructurar importes, fechas, comercios e impuestos a partir de texto OCR, dado su nombre y su ajuste presumiblemente orientado a esta tarea.
- Clasificacion de gastos en flujos contables: integrado en un pipeline que reciba texto de recibos y devuelva categorias normalizadas para sistemas de contabilidad.
- Procesamiento local en dispositivos con recursos limitados: al ser un GGUF de 1,5B en Q4_K_M (aprox. 1 GB), puede ejecutarse en portatiles sin GPU dedicada mediante llama.cpp u Ollama, util para prototipos offline.
- Automatizacion de atencion al cliente en dominios financieros acotados: con contexto suficiente (no documentado) podria gestionar conversaciones multi-turno sobre consultas de recibos y reembolsos.
- Asistente de validacion documental en back-office: como primer filtro para detectar recibos incompletos o inconsistentes antes de la revision humana.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse localmente, permite procesar documentacion sensible sin enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,0-1,5 GB para el fichero Q4_K_M; en la practica, 2-3 GB de RAM/VRAM considerando contexto y overhead de llama.cpp.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.); tambien funciona en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; vLLM y TGI solo si se convierte a safetensors (no incluido en este repo).
- Latencia y throughput: no disponibles; por tamano, se espera decodificacion de decenas de tokens por segundo en GPU consumer y de varios tokens por segundo en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZL-Forge-1.5B-ReceiptAgent-GGUF | 1,5B | no disponible | Apache 2.0 | GGUF | Especializado (presuntamente) en recibos |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Modelo generalista con benchmarks publicados |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community | safetensors, GGUF | Generalista, requiere aceptacion de licencia |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Generalista ligero con benchmarks publicados |

La comparacion es aproximada: no hay datos de rendimiento del modelo SZL que permitan contrastarlo objetivamente con estas alternativas.

## Limitaciones y advertencias

- Ausencia casi total de documentacion: la model card no describe arquitectura, entrenamiento, idiomas ni capacidades, lo que dificulta evaluar su idoneidad para produccion.
- Riesgo de alucinacion: inherente a modelos de 1,5B parametros; en tareas de extraccion de datos financieros requiere validacion posterior.
- Sesgos: no documentados; al no conocerse el dataset de entrenamiento no es posible evaluar sesgos linguisticos o culturales.
- Limitaciones de contexto e idioma: no disponibles; no se puede confirmar el soporte de castellano ni la ventana maxima.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad recae en el integrador.
- Procedencia opaca: la model card remite a registros internos del colectivo SZLHOLDINGS y no a documentacion tecnica estandar (paper, dataset card del corpus de entrenamiento).
- Nombre potencialmente enganoso: "ReceiptAgent" sugiere una especializacion no verificada; conviene probar el modelo en la tarea concreta antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-GGUF
- Modelo base: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent
- Registro de procedencia (dataset): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Repositorio de recibos del colectivo: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
