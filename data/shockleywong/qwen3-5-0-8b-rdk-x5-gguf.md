# ShockleyWong/Qwen3.5-0.8B-RDK-X5-GGUF

## Resumen

Qwen3.5-0.8B-RDK-X5-GGUF es una cuantización no oficial en formato GGUF del modelo Qwen/Qwen3.5-0.8B, publicada por el usuario ShockleyWong. El objetivo declarado es ejecutar el modelo en la placa D-Robotics RDK X5, un SoC con ocho núcleos Arm Cortex-A55, por lo que la inferencia se realiza íntegramente en CPU mediante llama.cpp (compilado con la release b13171). Se trata, por tanto, de un artefacto orientado al despliegue en hardware embebido de bajas prestaciones más que a un uso general en servidor.

El modelo base es Qwen3.5-0.8B, de la familia Qwen, con aproximadamente 772,8 millones de parámetros según los metadatos del Hub. La quantización mantiene la cabeza MTP (multi-token prediction) del modelo original y aplica una mezcla de precisión: el tensor `ssm_out` se cuantiza a Q8_0 y el resto de tensores (incluido el embedding de tokens) a Q4_0. El repositorio ocupa unos 0,5 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia es acotada pero concreta: permite probar un modelo conversacional de menos de mil millones de parámetros en una placa SBC con aceleración puramente CPU, sin GPU ni NPU, usando una matriz de importancia (imatrix) derivada de la cuantización de Unsloth para preservar calidad en un presupuesto de bits muy ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.5-0.8B (detalle no disponible en la informacion proporcionada); incluye tensor `ssm_out` y cabeza MTP |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como especificacion del modelo; el ejemplo de uso de llama.cpp emplea `-c 2048` |
| Tipos de cuantizacion | Mezcla: `ssm_out` en Q8_0, resto de tensores (incluido token embedding) en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero `qwen3.5-0.8b-x5-s8.gguf`) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantización, no a un entrenamiento. Los pesos originales de Qwen/Qwen3.5-0.8B se convirtieron a GGUF y se cuantizaron sin más modificaciones, según declara el autor. La arquitectura subyacente es la del modelo base Qwen3.5-0.8B; la model card no detalla su configuración interna (número de capas, atención, etc.), aunque la presencia de un tensor `ssm_out` y de una cabeza MTP sugiere componentes híbridos de state space y decodificación multi-token en el diseño original. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del corpus ni procesos de alineación (RLHF/DPO) en la información proporcionada.

La innovación técnica de esta publicación es la estrategia de cuantización mixta combinada con una importance matrix. El autor toma la imatrix de unsloth/Qwen3.5-0.8B-GGUF y renombra sus entradas para que coincidan con los nombres de tensores fusionados del GGUF resultante. Se preserva el tensor `ssm_out` en Q8_0 (mayor precisión) mientras el resto se comprime a Q4_0, un compromiso típico para hardware con poca memoria y ancho de banda limitado como el RDK X5.

## Capacidades

- Generación de texto conversacional en formato GGUF compatible con llama.cpp.
- Ejecución en CPU sin GPU, pensada para el SoC RDK X5 (8x Cortex-A55).
- Soporte de modo razonamiento desactivable mediante la opción `--reasoning off` de llama.cpp (la model card menciona etiquetas think en el modelo base).
- Cabeza MTP conservada en la cuantización, lo que permite, en principio, decodificación multi-token si el runtime la aprovecha.
- Compatibilidad con endpoints (tag `endpoints_compatible` del Hub).
- Capacidades multilingües: no disponible.
- Tool calling, function calling, agentes y visión: no disponible en la información proporcionada.

## Casos de uso

- Prototipado en robótica embebida: desplegar un asistente conversacional local en la placa RDK X5 para interacción básica por voz o texto, aprovechando que el modelo corre en CPU con llama.cpp y no requiere GPU.
- Procesamiento de lenguaje en el borde (edge): resumir o clasificar texto de sensores y registros directamente en el dispositivo, sin enviar datos a la nube, con un presupuesto de memoria de unos 0,5 GB.
- Pruebas de concepto de LLM en SBC: validar pipelines de inferencia con llama.cpp en hardware Arm de bajo consumo antes de escalar a plataformas mayores.
- Asistente de línea de comandos local: usar `llama-cli` con contexto de 2048 tokens para tareas de ayuda interactiva en terminal dentro de entornos con recursos limitados.
- Evaluación comparativa de cuantizaciones: servir como referencia para medir la pérdida de calidad de una mezcla Q4_0/Q8_0 con imatrix frente a cuantizaciones estándar del mismo modelo base.
- Generación de texto offline en dispositivos aislados: escenarios sin conectividad donde se necesita un modelo pequeño y con licencia permisiva (Apache 2.0) para generar o reformular texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para inferencia en CPU. El repositorio ocupa 0,5 GB, por lo que la RAM necesaria para cargar los pesos ronda esa cifra más el overhead de llama.cpp y la caché KV.
- GPU recomendadas: no disponible; el autor no menciona soporte GPU y el destino es la CPU del RDK X5.
- Consumer GPU: no se documenta; al ser un GGUF de llama.cpp podría ejecutarse en CPU de escritorio, pero no hay datos de rendimiento en GPU.
- Despliegue: llama.cpp (release b13171 según el autor), con el binario `llama-cli`. Ejemplo: `llama-cli -m qwen3.5-0.8b-x5-s8.gguf -t 8 -c 2048 --reasoning off`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ShockleyWong/Qwen3.5-0.8B-RDK-X5-GGUF | 772.845.888 | no disponible (ejemplo con 2048) | GGUF mixto Q4_0/Q8_0 | Apache 2.0 | Cuantización específica para RDK X5, CPU |
| Qwen/Qwen3.5-0.8B (base) | 772.845.888 | no disponible | safetensors (original) | Apache 2.0 | Modelo original sin cuantizar |
| unsloth/Qwen3.5-0.8B-GGUF | 772.845.888 | no disponible | GGUF | Apache 2.0 | Fuente de la imatrix usada; cuantizaciones estándar de Unsloth |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización no oficial: el autor no está afiliado a Qwen y no garantiza paridad con el modelo original.
- La cuantización Q4_0 en la mayoría de tensores, incluido el embedding, puede degradar la calidad frente a precisiones mayores; no se aportan métricas de la pérdida.
- El ejemplo de uso fija contexto de 2048 tokens; no se documenta la longitud máxima soportada por el modelo base en este formato.
- El objetivo es la CPU del RDK X5; el rendimiento en otras plataformas no está caracterizado.
- Idiomas soportados no especificados; no se puede asumir un rendimiento multilingüe concreto.
- Riesgo de alucinación inherente a un modelo de menos de mil millones de parámetros; no apto para tareas de alta fiabilidad sin verificación.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base enlazada por el autor.
- La fecha de creación del repositorio (2026-12-14) y la ausencia de descargas o likes indican que es una publicación muy reciente y sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ShockleyWong/Qwen3.5-0.8B-RDK-X5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Imatrix de referencia: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
