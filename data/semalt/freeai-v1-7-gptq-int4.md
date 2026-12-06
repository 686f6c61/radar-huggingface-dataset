# semalt/FreeAI-v1.7-GPTQ-Int4

## Resumen

FreeAI v1.7 GPTQ Int4 es un checkpoint cuantizado a 4 bits del modelo FreeAI v1.7, publicado por el usuario semalt en Hugging Face. El modelo base es multimodal (acepta texto, imagen y vídeo) y se apoya en una arquitectura Qwen3.5-MoE con un cabezal de predicción multi-token (MTP) pensado para decodificación especulativa. Según la model card, el backbone textual tiene 40 capas, tamaño oculto 2048 y atención GQA con 16 cabezales de atención y 2 de clave/valor, mientras que la capa MoE despliega 256 expertos con 8 activos por token. El repositorio declara 35.951.822.704 parámetros totales y un tamaño de 22,4 GB repartidos en seis shards de safetensors.

La relevancia de esta ficha es doble. Por un lado, muestra un caso práctico de cuantización GPTQ 4 bits sobre un modelo MoE multimodal de clase A3B, con el cabezal MTP deliberadamente excluido de la cuantización para preservar la tasa de aceptación de la decodificación especulativa. Por otro, conviene advertir de que la model card se describe como "internal build" con "private weights for internal use", no declara licencia ni idiomas soportados y no se han publicado benchmarks. Esto limita seriamente su uso en producción fuera del entorno del autor.

El contexto declarado alcanza los 262.144 tokens (256k) y el vocabulario es de 248.320 entradas. La información disponible no permite confirmar la procedencia exacta del modelo base ni el volumen o composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con MoE (Qwen3.5-MoE, `qwen3_5_moe`), 40 capas, hidden size 2048, GQA 16/2, 256 expertos con 8 activos, cabezal MTP |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Clase A3B según la model card (valor exacto no disponible) |
| Longitud de contexto | 262.144 tokens (256k) |
| Tipos de cuantizacion | GPTQ 4 bits, group_size 128, `desc_act: false`; MTP sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card indica "private weights for internal use") |
| Formato de pesos | Safetensors (6 shards, ~20 GB en disco; repo de 22,4 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre la clase `Qwen3_5MoeForConditionalGeneration`, un transformer multimodal que acepta entradas de texto, imagen y vídeo. El backbone textual consta de 40 capas con tamaño oculto 2048 y atención con grouped-query attention (16 cabezales de consulta y 2 de clave/valor). La capa de mezcla de expertos contiene 256 expertos con 8 activos por token y un tamaño intermedio de experto de 512, lo que sitúa al modelo en la categoría A3B (aproximadamente 3.000 millones de parámetros activos por token, aunque el dato exacto no se detalla). El vocabulario es de 248.320 entradas y el contexto máximo declarado es de 262.144 tokens.

La innovación técnica destacable es el cabezal de Multi-Token-Prediction (MTP), un único cabezal que permite decodificación especulativa. En esta versión cuantizada, el autor excluye explícitamente los tensores del MTP de la cuantización GPTQ mediante la regla `dynamic: {"-:.*mtp.*": {}}`, de modo que el MTP conserva su precisión original y mantiene la tasa de aceptación de la decodificación especulativa. La cuantización se realizó con `gptqmodel` 7.12.0 en modo 4 bits, group_size 128 y `desc_act: false`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni la procedencia exacta del modelo base.

## Capacidades

- Generación de texto conversacional y continuaciones de contexto largo, hasta 262.144 tokens.
- Entrada multimodal: procesamiento de imágenes y vídeo junto con texto (configuraciones de preprocesador incluidas en el repositorio).
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen3.5-MoE, aunque no se han publicado evaluaciones específicas.
- Decodificación especulativa mediante cabezal MTP, activable en vLLM con `--speculative-config '{"method":"qwen3_5_mtp","num_speculative_tokens":2}'`.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo "thinking": no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente con contexto largo: el modelo puede mantener conversaciones multi-turno con historiales extensos gracias a sus 262.144 tokens de ventana, útil para asistentes que necesitan recordar interacciones previas o documentación adjunta.
- Análisis de documentos extensos con imágenes: al ser multimodal, puede procesar informes, contratos o manuales que combinen texto e imágenes en una sola pasada, sin fragmentar el contenido.
- Procesamiento de vídeo para descripción y resumen: la entrada de vídeo permite generar descripciones, resúmenes o extraer información estructurada de grabaciones, adecuado para moderación de contenido o análisis de material audiovisual.
- Generación de código asistida en entornos de desarrollo: el modelo puede integrarse en asistentes de programación, aunque conviene validar su comportamiento en tool calling antes de desplegarlo en pipelines de CI/CD.
- Despliegue en infraestructura con GPUs Ampere o superior: al usar kernels Marlin para GPTQ, encaja en servidores con A100, H100 o RTX 4090, lo que facilita su integración en clústeres existentes de inferencia.
- Prototipado de aplicaciones multimodales con vLLM: la configuración de servicio documentada (prefix caching, decodificación especulativa MTP) permite montar un endpoint compatible con la API de OpenAI para pruebas internas.
- Investigación sobre cuantización de modelos MoE: el repositorio sirve como referencia de cómo excluir selectivamente tensores (MTP) de la cuantización GPTQ para preservar el rendimiento de la decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa unos 20 GB en disco; en vLLM con GPTQ Int4 se requiere espacio adicional para caché KV y overhead, por lo que se recomienda al menos 24 GB de VRAM para contextos moderados y bastante más para aprovechar los 256k tokens.
- GPUs compatibles con kernels Marlin: Ampere o superior (compute capability >= 8.0), como A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) para contextos reducidos; para contextos largos o múltiples secuencias concurrentes conviene usar A100/H100.
- Opciones de despliegue: vLLM es la vía documentada por el autor, con `--max-model-len`, `--enable-prefix-caching`, `--speculative-config` y ajuste de `--gpu-memory-utilization` y `--max-num-seqs`. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FreeAI v1.7 GPTQ Int4 (semalt) | 35,95 B totales (A3B activos) | 262.144 | Texto, imagen, vídeo | No disponible ("private weights for internal use") | Hugging Face, 5.583 descargas, 2 likes |
| Qwen3.5-MoE base | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con modelos alternativos concretos de la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada y model card que indica "private weights for internal use": no hay autorización explícita para uso comercial ni para redistribución.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento adecuado en castellano ni en otros idiomas distintos del que se haya usado en el modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K ni tareas multimodales, lo que impide comparar con alternativas.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan medidas específicas de mitigación.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto: aunque se declaran 256k tokens, en la práctica el rendimiento y la VRAM necesaria empeoran con contextos muy largos; el autor recomienda ajustar `--max-model-len` al hardware.
- Restricciones de producción: la cuantización GPTQ con `desc_act: false` puede degradar ligeramente la calidad frente al modelo original; el cabezal MTP se mantiene sin cuantizar, pero el resto de pesos sí está cuantizado a 4 bits.
- Dependencia de hardware: los kernels Marlin requieren Ampere o superior; no funcionará en GPUs más antiguas con esta configuración.
- Fecha de creación del repositorio (2026-11-24) y actualización (2026-12-06): verificar la vigencia de la información antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/semalt/FreeAI-v1.7-GPTQ-Int4
- gptqmodel (herramienta de cuantización): https://github.com/modelcloud/gptqmodel
- Semalt (sitio del autor): https://semalt.com/
- Semalt analytics: https://semalt.com/analytics
- Semalt about: https://old.semalt.com/about
- Semalt webpage analyzer: https://old.semalt.com/analyzer
