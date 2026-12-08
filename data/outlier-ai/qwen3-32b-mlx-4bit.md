# Outlier-Ai/Qwen3-32B-MLX-4bit

## Resumen

Qwen3-32B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen3-32B, publicada por Outlier-Ai para su ejecución local en chips de Apple Silicon (familias M1, M2, M3 y M4). El modelo base es un transformer denso de 32.762.123.264 parámetros desarrollado por el equipo Qwen (Alibaba), orientado a generación de texto, razonamiento y uso de herramientas. Esta conversión no modifica la arquitectura ni los pesos más allá de la cuantización, sino que los adapta al runtime mlx-lm para que puedan cargarse en memoria unificada de un Mac sin depender de la nube.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 32B en hardware de consumo de Apple con un peso en disco de 18,4 GB (frente a los aproximadamente 65 GB en precisión bf16), manteniendo la licencia Apache 2.0 del modelo original. Está pensada para desarrolladores que quieren inferencia privada, sin claves de API ni límites de uso, con soporte para modo de razonamiento (etiquetas think), function calling y conversación multi-turno en 15 idiomas declarados.

El modelo se publicó en abril de 2026 y su última actualización es de diciembre de 2026. La model card indica explícitamente que las cifras que aparecen en ella provienen de experimentos internos del equipo Outlier y no de pruebas de release, por lo que deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), conversión MLX 4-bit |
| Parametros totales | 32.762.123.264 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (MLX); el modelo base admite otras cuantizaciones no detalladas aqui |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (runtime MLX / mlx-lm) |

## Arquitectura y entrenamiento

El modelo base Qwen3-32B es un transformer denso de 32,7B parámetros. Esta publicación es únicamente una conversión de pesos a 4 bits para MLX; no se ha reentrenado ni ajustado el modelo, y la model card no documenta detalles sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones de atención o decodificación más allá de las propias del Qwen3 original.

La model card sí declara capacidades funcionales del modelo base: modo de razonamiento con etiquetas think, soporte de tool use y function calling, y generación conversacional. La cuantización a 4 bits reduce el peso del repositorio a 18,4 GB, lo que hace viable la carga en memoria unificada de equipos Apple con 24 GB o más, a costa de una posible pérdida de precisión que no se cuantifica en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno en modo chat e instruct.
- Razonamiento explícito mediante modo thinking (etiquetas think).
- Soporte de tool calling y function calling.
- Uso como agente en flujos multi-paso (declarado en los tags del modelo).
- Capacidades multilingües en 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Ejecución local y offline en Apple Silicon mediante mlx-lm, sin claves de API.
- Tareas de resumen, explicación de conceptos y razonamiento general (según los ejemplos de la model card).

## Casos de uso

- Asistente de desarrollo local: cargar el modelo con mlx-lm en un MacBook Pro o Mac Studio para autocompletar, explicar y revisar código sin enviar el código fuente a servicios externos, aprovechando el soporte de function calling para integrarlo con herramientas locales.
- Atención al cliente con datos sensibles: desplegar el modelo en un Mac mini como backend de un chatbot interno, de modo que las conversaciones no salgan de la red corporativa; el multilingüismo cubre clientes en español, inglés, francés y alemán.
- Procesamiento de documentos confidenciales: resumen y extracción de información de contratos o informes en local, con la ventaja de que el peso de 18,4 GB cabe en la memoria unificada de equipos con 24-32 GB.
- Prototipado de agentes: usar el modo thinking y el tool calling para construir flujos multi-paso (consulta de APIs internas, lectura de ficheros, generación de informes) en un entorno de desarrollo sin coste por token.
- Investigación y evaluación de modelos: comparar el comportamiento del Qwen3-32B en 4 bits frente a otras cuantizaciones en tareas de razonamiento, midiendo la degradación introducida por la cuantización.
- Educación y demostraciones: ejecutar un modelo de 32B en un portátil para talleres o clases, sin dependencia de conectividad ni de cuotas de API.
- Automatización personal en macOS: integrar el modelo en scripts locales (por ejemplo, mediante la app Outlier o mlx-lm) para clasificar correos, redactar borradores o resumir notas, con privacidad total.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de latencia o throughput, y advierte que las cifras mencionadas en ella proceden de experimentos internos, no de pruebas de release.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 18,4 GB en 4 bits; se recomienda un Mac con al menos 24 GB de memoria unificada y, para margen de contexto y caché KV, 32 GB o más.
- GPU recomendadas: chips Apple Silicon M1 Pro/Max, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra y M4 Pro/Max; los tags del modelo citan M1, M2, M3 y M4, Mac mini, Mac Studio, MacBook Air y MacBook Pro.
- Compatibilidad con GPU de consumo: no está pensado para GPUs NVIDIA o AMD; el runtime es MLX (Metal) y requiere macOS.
- Opciones de despliegue: mlx-lm (comando `python -m mlx_lm.generate`), la app Outlier para macOS (instalable vía `brew install --cask outlier-host/tap/outlier`) y cualquier herramienta compatible con MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Entorno |
|---|---|---|---|---|---|
| Outlier-Ai/Qwen3-32B-MLX-4bit | 32,7B | No disponible | 4-bit MLX | Apache 2.0 | Apple Silicon (MLX) |
| Outlier-Ai/Qwen3-14B-MLX-4bit | 14B (aprox.) | No disponible | 4-bit MLX | Apache 2.0 | Apple Silicon (MLX) |
| Outlier-Ai/Qwen3-8B-MLX-4bit | 8B (aprox.) | No disponible | 4-bit MLX | Apache 2.0 | Apple Silicon (MLX) |
| Outlier-Ai/Outlier-Quick-26B-MLX-4bit | 26B (aprox.) | No disponible | 4-bit MLX | No disponible | Apple Silicon (MLX) |

La comparación se limita a otras conversiones del mismo publicador, ya que la información disponible no incluye datos de rendimiento que permitan contrastar con alternativas de otros autores. No se dispone de métricas comparativas de calidad.

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar la precisión en tareas de razonamiento matemático o de código; no se documenta la magnitud de esa pérdida.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fiabilidad en esta conversión.
- La model card no detalla sesgos conocidos del modelo base ni del proceso de cuantización.
- Longitud de contexto no especificada en la información disponible; conviene verificarla en la model card del modelo original antes de usarla en producción.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar la model card original de Qwen/Qwen3-32B para condiciones adicionales.
- Dependencia exclusiva de macOS y Apple Silicon: no es desplegable en servidores Linux con GPUs NVIDIA sin reconvertir los pesos.
- El publicador advierte que las cifras de la model card provienen de experimentos internos y no de pruebas de release; no deben tomarse como garantía de rendimiento.
- El modelo no se distribuye dentro de la app Outlier, según indica la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Qwen3-32B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- App Outlier: https://outlier.host/
- Conversión Qwen3-14B MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-14B-MLX-4bit
- Conversión Qwen3-8B MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-8B-MLX-4bit
- Conversión Qwen3-Coder-30B-A3B-Instruct MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Outlier-Core-27B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier-Lite-9B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier-Quick-26B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
