# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-GGUF

## Resumen

szl-receiptagent-qwen35-0.8b-v3-GGUF es una cuantización GGUF en formato Q4_K_M de un modelo de generación de texto de aproximadamente 752 millones de parámetros, publicado por SZLHOLDINGS bajo licencia Apache 2.0. El nombre sugiere una adaptación del modelo Qwen3.5 de 0.8B orientada a tareas de "receipt agent" (procesamiento de recibos), aunque la model card no documenta explícitamente el proceso de ajuste ni el dataset utilizado.

El modelo se distribuye exclusivamente como pesos cuantizados en GGUF (0,5 GB de repositorio), lo que lo hace apto para inferencia en CPU y GPU de gama baja mediante llama.cpp u Ollama. La model card es deliberadamente minimalista: declara "facts only; no capability claims" y se limita a documentar la procedencia y el linaje del cuantizado, sin aportar información sobre arquitectura, datos de entrenamiento, idiomas o rendimiento.

Por su tamaño y formato, resulta relevante para desarrolladores que necesitan un modelo pequeño, desplegable en hardware modesto y con licencia permisiva para tareas de extracción de información estructurada a partir de documentos, si bien la ausencia de benchmarks y de documentación técnica limita seriamente su evaluación rigurosa antes de llevarlo a producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere base Qwen3.5; no confirmado en la model card) |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (no se documenta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado Q4_K_M); safetensors en el modelo base referenciado |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. El identificador "qwen35" apunta a una base de la familia Qwen3.5, y el recuento de parámetros (752 millones) es coherente con un modelo denso de escala sub-1B, pero no se confirma en la documentación proporcionada ni el tipo de transformer, ni la configuración de capas, ni la dimensión de atención.

Respecto al entrenamiento, no hay información sobre número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) ni proceso de ajuste fino para la tarea de recibos. La model card únicamente documenta la operación de cuantización: un GGUF Q4_K_M generado el 2026-12-02 en "Massed A6000" durante la "estate acceleration campaign 1", a partir del modelo SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3. No se declaran innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional (pipeline declarado: text-generation; tag "conversational").
- Orientación declarada por el nombre a tareas de agente sobre recibos (extracción y procesamiento de documentos), sin que la model card detalle el alcance real.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su integración tras una API compatible con el formato de Hugging Face.
- Soporte de tool calling: no disponible en la documentación.
- Razonamiento multi-paso y agentes: no disponible en la documentación.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Extracción de campos de recibos y facturas: dado el nombre del modelo, el uso previsto es la conversión de texto OCR de recibos en estructuras JSON (importe, fecha, comercio, impuestos); su tamaño de 752M permite ejecutarlo en local con baja latencia.
- Procesamiento por lotes en CPU: al distribuirse en GGUF Q4_K_M (0,5 GB), puede procesar grandes volúmenes de documentos en servidores sin GPU mediante llama.cpp, con coste por token muy reducido.
- Clasificación y etiquetado de documentos: uso como clasificador generativo de tickets y justificantes en pipelines de contabilidad, aprovechando la licencia Apache 2.0 para uso comercial interno.
- Asistente conversacional ligero embebido: despliegue en aplicaciones de escritorio o móviles con Ollama, donde el tamaño del modelo es el factor limitante principal.
- Preprocesamiento en pipelines RAG: normalización y resumen de documentos cortos antes de enviarlos a un modelo mayor, reduciendo coste y latencia en la etapa de ingestión.
- Prototipado rápido de agentes de gastos: validación de flujos de captura de recibos en entornos de desarrollo antes de escalar a un modelo mayor, gracias a la facilidad de despliegue del formato GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,8 GB con la cuantización Q4_K_M, más overhead de contexto KV; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4090); también funciona en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en dispositivos de placa única tipo Raspberry Pi con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere despliegue tras endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| szl-receiptagent-qwen35-0.8b-v3-GGUF | 752M | no disponible | Apache 2.0 | GGUF Q4_K_M | Sin benchmarks publicados |
| Qwen2.5-0.5B-Instruct | 494M | 32K (según documentación pública de Qwen) | Apache 2.0 | safetensors, GGUF | Base generalista con benchmarks publicados |
| Llama 3.2 1B Instruct | 1,2B | 128K (según documentación pública de Meta) | Llama 3.2 Community License | safetensors, GGUF | Requiere aceptar licencia de comunidad |

La comparación con alternativas se limita a datos públicos de sus respectivas documentaciones; para este modelo no hay información de contexto ni de rendimiento que permita una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de documentación técnica: no es posible evaluar su calidad frente a la base Qwen3.5 sin pruebas propias.
- La model card no declara idiomas soportados; el rendimiento en castellano es desconocido y debe validarse empíricamente.
- Riesgo de alucinación inherente a modelos de 752M parámetros, especialmente en extracción de campos numéricos de recibos; se recomienda validación determinista posterior.
- Sesgos desconocidos: no se documenta la composición del dataset de ajuste ni filtros de alineación.
- Longitud de contexto no documentada: no debe asumirse una ventana amplia para documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero la procedencia del ajuste fino (posible base Qwen) conviene verificarla con el autor antes de un despliegue crítico.
- El repositorio tiene 687 descargas y 0 likes, con documentación de gobernanza centrada en procedencia ("measured truth doctrine") más que en capacidades; tratar la model card como insuficiente para certificación en producción.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-GGUF
- Modelo base referenciado: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3
- Receipts ledger (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Estate receipts home: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
