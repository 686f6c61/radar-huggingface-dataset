# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-GGUF

## Resumen

szl-receiptagent-qwen35-0.8b-v3-GGUF es la version cuantizada en formato GGUF (Q4_K_M) del modelo szl-receiptagent-qwen35-0.8b-v3, publicado por SZLHOLDINGS. Se trata de un modelo conversacional de pequeno tamano (752.393.024 parametros reales segun los safetensors del modelo base) derivado de la familia Qwen, segun indica su nombre, y afinado especificamente para tareas de agente sobre recibos (receipt agent). El repositorio contiene unicamente los pesos cuantizados; la model card es minima y se limita a declarar la licencia y el proceso de cuantizacion.

La relevancia de este modelo radica en su perfil de despliegue: con menos de mil millones de parametros y una cuantizacion Q4_K_M, cabe en GPUs de consumo y puede ejecutarse en CPU, lo que lo hace adecuado para extraccion de datos estructurados de documentos en entornos con recursos limitados. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

No obstante, la informacion publicada es muy escasa: no hay datos sobre el dataset de entrenamiento, idiomas soportados, benchmarks ni capacidades declaradas mas alla de la etiqueta "conversational". Cualquier evaluacion de su calidad debe hacerse mediante pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen, segun el nombre del modelo; no confirmado en la model card) |
| Parametros totales | 752.393.024 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card no aporta detalles sobre la arquitectura interna, el proceso de entrenamiento ni los datos utilizados. El nombre del modelo sugiere una base Qwen de aproximadamente 0,8 mil millones de parametros, afinada para actuar como agente sobre recibos, pero esta afirmacion no esta confirmada por documentacion tecnica. El unico dato verificable es el proceso de cuantizacion: Q4_K_M generado a partir del modelo base szl-receiptagent-qwen35-0.8b-v3 el 2026-12-02 en infraestructura con GPUs A6000, segun la model card.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o attention lineal. La model card indica explicitamente "facts only; no capability claims", lo que confirma la ausencia de declaraciones de capacidad por parte del autor.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational" en Hugging Face).
- Procesamiento de recibos y documentos, segun el nombre del modelo (receiptagent); no confirmado con documentacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Extraccion de campos de recibos: el modelo puede procesar texto de tickets y devolver campos estructurados (comercio, fecha, importe, impuestos) en un pipeline de digitalizacion contable, aprovechando su afinado declarado para tareas de agente sobre recibos.
- Clasificacion de gastos en aplicaciones de finanzas personales: con menos de 1 GB en Q4_K_M, puede desplegarse en el dispositivo o en un servidor modesto para categorizar transacciones a partir de texto OCR.
- Asistente conversacional embebido: su tamano permite integrarlo en aplicaciones de escritorio o moviles con llama.cpp u Ollama, ofreciendo respuestas multi-turno sin conexion a la nube.
- Preprocesado en pipelines de contabilidad automatizada: el modelo puede normalizar y resumir descripciones de lineas de recibo antes de enviarlas a un sistema ERP, reduciendo el coste frente a modelos mayores.
- Prototipado rapido de agentes documentales: util como componente barato para validar flujos de agente antes de escalar a modelos de mayor tamano, gracias a su licencia Apache 2.0 y su bajo requisito de VRAM.
- Filtrado y enrutamiento en sistemas RAG: puede actuar como clasificador o generador de consultas en un sistema de recuperacion sobre documentos financieros, donde la latencia y el coste por token son criticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,7 GB con cuantizacion Q4_K_M (el repo ocupa 0,5 GB); en FP16 el modelo base requeriria alrededor de 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A6000, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta moderna e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; vLLM y TGI son compatibles con GGUF en configuraciones recientes, aunque para este tamano llama.cpp es la opcion mas directa.
- Latencia y throughput estimados: no disponibles; por tamano, se espera decodificacion en el orden de decenas a cientos de tokens por segundo en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| szl-receiptagent-qwen35-0.8b-v3-GGUF | 752 M | no disponible | Apache 2.0 | GGUF Q4_K_M | Afinado declarado para recibos; documentacion minima |
| Qwen2.5-0.5B-Instruct | 494 M | 32 768 tokens | Apache 2.0 | safetensors, GGUF | Base generalista bien documentada |
| Qwen2.5-1.5B-Instruct | 1 540 M | 32 768 tokens | Apache 2.0 | safetensors, GGUF | Mayor capacidad, requiere algo mas de VRAM |
| Llama-3.2-1B-Instruct | 1 240 M | 131 072 tokens | Llama 3.2 Community | safetensors, GGUF | Contexto muy largo, licencia con restricciones |

La comparacion con los modelos Qwen de referencia es orientativa: no hay benchmarks publicados de este modelo que permitan establecer una equivalencia de rendimiento.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no hay model card tecnica, datos de entrenamiento ni evaluaciones, lo que impide verificar sus capacidades reales.
- Riesgo de alucinacion: en modelos de menos de mil millones de parametros es elevado, especialmente en extraccion de importes o fechas; se recomienda validacion posterior con reglas o esquemas.
- Sesgos conocidos: no disponibles; al no documentarse el dataset de afinado, no se puede evaluar su comportamiento en dominios fuera de los recibos.
- Limitaciones de contexto e idioma: no disponibles; el nombre sugiere foco en ingles o en el mercado de SZLHOLDINGS, pero no se confirma.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin regalias, pero conviene verificar la procedencia del modelo base por si arrastra condiciones adicionales no reflejadas en la model card.
- Caveat para produccion: al ser un modelo afinado para una tarea concreta, su rendimiento en conversacion general puede ser deficiente; se recomienda evaluar con un conjunto propio de recibos antes de desplegarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-GGUF
- Modelo base: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3
- Perfil del autor: https://huggingface.co/SZLHOLDINGS
