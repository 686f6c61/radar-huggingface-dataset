# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-GGUF

## Resumen

`szl-receiptagent-qwen35-0.8b-v3-GGUF` es la version cuantizada en formato GGUF (Q4_K_M) del modelo `SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3`, publicada por SZLHOLDINGS. Por el nombre se infiere que deriva de la familia Qwen 3.5 en su variante de 0,8 mil millones de parametros, y que esta orientado a tareas de tipo "receipt agent" (procesamiento de recibos o justificantes). Los metadatos del Hub registran 752.393.024 parametros de pesos completos y un tamano de repositorio de 0,5 GB.

El modelo se distribuye bajo licencia Apache 2.0 y con el tag `conversational`, lo que indica un uso previsto de generacion de texto conversacional. La model card es deliberadamente escueta: se limita a declarar la procedencia de la cuantizacion ("estate acceleration campaign 1 on Massed A6000, 2026-12-02") y enlaces de trazabilidad interna del "SZL estate", sin aportar afirmaciones de capacidades ni detalles de entrenamiento.

Su relevancia practica reside en que ofrece un checkpoint de menos de 1.000 millones de parametros, cuantizado a 4 bits y empaquetado en GGUF, ejecutable en CPU o en GPU de consumo, lo que lo hace apto para despliegues locales de extraccion estructurada de datos a partir de documentos. No obstante, la ausencia de documentacion tecnica y de benchmarks limita seriamente la evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por nomenclatura, familia Qwen 3.5; tipo transformer no confirmado en la card) |
| Parametros totales | 752.393.024 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0,5 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. El identificador sugiere una base Qwen 3.5 de 0,8B, lo que corresponderia a un transformer decoder-only denso de pequeno tamano, pero la model card no lo confirma ni aporta datos sobre numero de capas, dimensiones de atencion, mecanismo de atencion o uso de atencion lineal.

Tampoco se documentan los datos de entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si hubo etapas de ajuste supervisado, RLHF o DPO. La unica informacion de proceso es que la cuantizacion Q4_K_M se genero el 2026-12-02 en una "estate acceleration campaign 1" sobre GPUs A6000, y que el modelo base es `SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3`. La card incluye un aviso explicito de "Facts only; no capability claims", es decir, el autor renuncia a declarar capacidades.

## Capacidades

- Generacion de texto conversacional (tag `conversational` y pipeline `text-generation`).
- Procesamiento de recibos o justificantes, segun se desprende del nombre `receiptagent`; no se documenta el formato de entrada ni de salida.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas aparece vacio en el Hub).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Extraccion estructurada de recibos en local: el modelo puede recibir texto de un justificante (por ejemplo, OCR previo) y devolver campos como fecha, importe, comercio y concepto en JSON, ejecutandose en un portatil sin GPU dedicada gracias a su tamano de 0,5 GB en Q4_K_M.
- Clasificacion de gastos en pipelines contables: integrado en un flujo que categoriza documentos por tipo de gasto antes de enviarlos a un ERP, con latencia baja por el reducido numero de parametros.
- Asistente conversacional de soporte interno: el tag `conversational` permite usarlo en dialogos multi-turno acotados, siempre que el contexto requerido no supere la ventana real del modelo (no documentada).
- Prototipado rapido de agentes documentales: util como componente base en pruebas de concepto de agentes que leen facturas y responden consultas, antes de escalar a un modelo mayor.
- Despliegue en entornos con restricciones de privacidad: al ser Apache 2.0 y ejecutable offline con llama.cpp, encaja en escenarios donde los recibos no pueden salir de la infraestructura propia.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de Q4_K_M frente al checkpoint original en tareas de extraccion de campos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1 GB en Q4_K_M (pesos de ~0,5 GB mas cache KV), dependiendo de la longitud de contexto efectiva.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face Inference Endpoints o servidores compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| szl-receiptagent-qwen35-0.8b-v3-GGUF | 752 M | no disponible | Apache 2.0 | GGUF Q4_K_M | Sin benchmarks ni card tecnica |
| Qwen3-0.6B (familia Qwen) | ~600 M | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Referencia de la misma clase de tamano; documentacion publica amplia |
| Llama 3.2 1B | ~1.200 M | no disponible en esta ficha | Llama Community License | safetensors, GGUF | Alternativa de tamano cercano con soporte de tool calling documentado |

La comparativa es orientativa: para este modelo concreto no hay datos de contexto, rendimiento ni capacidades verificables, por lo que la comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- La model card no documenta arquitectura, contexto, idiomas ni datos de entrenamiento; cualquier uso en produccion exige evaluacion propia.
- Riesgo de alucinacion desconocido y no medido; en tareas de extraccion de importes o fechas conviene validar la salida con reglas o esquemas.
- No se declara soporte multilingue; el campo de idiomas esta vacio en el Hub, por lo que el rendimiento en castellano no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad sobre el comportamiento del modelo.
- El nombre sugiere especializacion en recibos, pero no hay evidencia publicada de que sea mejor que un modelo generalista del mismo tamano en esa tarea.
- El repo solo publica la cuantizacion Q4_K_M; no hay variantes Q8_0 o F16 en este repositorio para comparar perdida de precision.
- Los enlaces de trazabilidad de la card apuntan a artefactos internos del "SZL estate" cuya disponibilidad y contenido no se han verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-GGUF
- Modelo base: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3
- Receipts ledger (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Estate receipts home: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
