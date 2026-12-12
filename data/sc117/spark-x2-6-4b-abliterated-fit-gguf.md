# SC117/Spark-X2.6-4B-abliterated-FIT-GGUF

## Resumen

Spark-X2.6-4B-abliterated-FIT-GGUF es una cuantización en formato GGUF del modelo denso XHToken/Spark-X2.6-4B, publicada por el usuario SC117 bajo licencia Apache-2.0. El modelo base es un transformer denso de 4.112.079.360 parámetros (aproximadamente 4,1 mil millones) con atención híbrida, orientado a razonamiento, contexto largo y uso como agente, y con soporte para chino e inglés. Esta versión concreta aplica una "abliteración" (eliminación de la dirección de rechazo en el espacio de activaciones) que da lugar a un modelo sin censura, etiquetado como uncensored.

La aportación principal del repositorio no es el modelo en sí, sino el proceso de cuantización: los archivos han sido generados con FIT-GGUF, una herramienta de planificación determinista a nivel de tensor construida sobre la cuantización de llama.cpp. En lugar de ofrecer los presets habituales (Q4_K_M, Q5_K_M, etc.), FIT-GGUF define un contrato de fidelidad: para cada uno de los cinco niveles (tiers) publicados, se busca y verifica el GGUF más pequeño que cumple un umbral de divergencia KL medido contra el BF16 del propio modelo en cinco dominios fijos. El repositorio ocupa 22,0 GB e incluye cinco tiers FIT más una versión BF16, con cuantización imatrix y verificación de puerta (gate-verified) en los cinco niveles.

El resultado es relevante para desarrolladores que despliegan modelos pequeños en local: ofrece un rango de 2,18 GiB (tier MINI) a 7,66 GiB (BF16), cada uno con una garantía medible de calidad respecto al modelo original, lo que permite elegir el tamaño en función de la VRAM disponible sin adivinar el impacto en calidad. El modelo acumula 25.091 descargas y 48 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (hybrid-attention) |
| Parámetros totales | 4.112.079.360 (≈4,1 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la model card lo etiqueta como long-context, sin cifra concreta) |
| Tipos de cuantización | Cinco tiers FIT (desde 2,18 GiB hasta 7,66 GiB) más BF16; cuantización con imatrix sobre llama.cpp |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama-cpp) |

## Arquitectura y entrenamiento

El modelo base XHToken/Spark-X2.6-4B es un transformer denso de aproximadamente 4,1 mil millones de parámetros con un esquema de atención híbrida, según indican las etiquetas del repositorio (dense, long-context, reasoning, agent). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; la model card del repositorio de cuantización no incluye esos datos y no se han proporcionado los del modelo base.

La innovación técnica destacable de esta publicación es el pipeline FIT-GGUF: una capa de planificación determinista a nivel de tensor sobre la cuantización de llama.cpp que predice el tamaño de salida con precisión de bytes (validado con una puerta G2 y delta = 0) y selecciona, para cada tier de fidelidad, la combinación de tipos de cuantización por tensor que minimiza el tamaño cumpliendo un umbral de KL macro medido contra el BF16 del modelo en cinco dominios fijos. Los archivos incorporan además una abliteración "input-gated", es decir, la eliminación de la dirección de rechazo se aplica de forma condicionada a la entrada, y se reportan métricas de KL y de coincidencia de top (same-top) medidas sobre los bytes efectivamente publicados.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Razonamiento multi-paso (etiquetado como reasoning en el repositorio).
- Uso como agente y soporte de flujos multi-paso (etiqueta agent).
- Manejo de contexto largo (etiqueta long-context; sin cifra publicada).
- Modo sin censura (abliterated/uncensored): responde a peticiones que el modelo base rechazaría.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Inferencia vía llama.cpp y ecosistema GGUF.
- No se documentan capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: el tier MINI de 2,18 GiB permite ejecutar el modelo en GPUs de consumo con 4-6 GB de VRAM, útil para prototipado rápido de asistentes conversacionales sin conexión.
- Asistentes conversacionales en chino e inglés: el modelo cubre ambos idiomas de forma nativa, adecuado para chatbots bilingües en atención al cliente o herramientas internas.
- Agentes autónomos de investigación: la etiqueta agent y el contexto largo permiten encadenar pasos de razonamiento y mantener el estado de una tarea en conversaciones extensas, aunque conviene validar empíricamente la ventana real.
- Generación de contenido sin restricciones de rechazo: el carácter abliterated lo hace apto para escritura creativa, roleplay o generación de escenarios donde el modelo base aplicaría filtros, siempre con revisión humana.
- Evaluación de cuantizaciones: los cinco tiers con contrato de KL permiten a un equipo medir el compromiso tamaño-calidad en su propio dominio antes de fijar un tier para producción.
- Fine-tuning ligero sobre GGUF: el tier BF16 (7,66 GiB) sirve como referencia de fidelidad para comparar salidas y detectar degradación introducida por la cuantización.
- Inferencia en CPU: los tiers pequeños de llama.cpp permiten ejecución en CPU con RAM modesta, útil para entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta métricas internas del pipeline de cuantización (KL macro por tier y coincidencia de top contra el BF16), pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~2,5-3 GB para el tier MINI (2,18 GiB de pesos más overhead de contexto) hasta ~9-10 GB para el tier BF16 (7,66 GiB de pesos más KV cache).
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para los tiers altos y BF16; RTX 3050 8 GB o GTX 1660 6 GB para tiers intermedios; A100/H100 no son necesarias para un modelo de 4 B.
- Cabe en GPU de consumo: sí, todos los tiers caben en GPUs consumer de 8 GB o más; el tier MINI cabe en 4-6 GB.
- Opciones de despliegue: llama.cpp (nativo), Ollama, LM Studio, y servidores compatibles con la API de endpoints; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B-abliterated-FIT-GGUF | 4,1 B (denso) | No disponible | Apache-2.0 | GGUF (5 tiers + BF16) | Abliterado, zh/en, pipeline FIT con contrato KL |
| Qwen2.5-3B-Instruct (GGUF) | 3,1 B (denso) | 32 K | Apache-2.0 | GGUF | Multilingüe amplio, sin abliteración |
| Llama-3.2-3B-Instruct (GGUF) | 3,2 B (denso) | 128 K | Llama 3.2 Community | GGUF | Solo inglés/europeo, licencia con restricciones |
| Phi-3.5-mini-instruct (GGUF) | 3,8 B (denso) | 128 K | MIT | GGUF | Fuerte en razonamiento y código, sin abliteración |

La comparación de rendimiento no está disponible: no se han publicado benchmarks del modelo en la información proporcionada, por lo que no es posible situarlo cuantitativamente frente a estas alternativas.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo del modelo base; esto puede producir contenido dañino, ofensivo o inexacto sin advertencia, y traslada toda la responsabilidad de filtrado al despliegue.
- Riesgo de alucinación inherente a un modelo de 4 B: la capacidad de razonamiento y de conocimiento factual es limitada en comparación con modelos mayores.
- Solo se declaran chino e inglés; el rendimiento en castellano no está garantizado ni evaluado.
- La longitud de contexto no se especifica; la etiqueta long-context no debe tomarse como una cifra verificada y conviene medirla antes de confiar en ventanas amplias.
- La licencia Apache-2.0 del repositorio de cuantización no exime de verificar la licencia y las condiciones del modelo base XHToken/Spark-X2.6-4B para uso comercial.
- Los tiers FIT garantizan fidelidad respecto al BF16 del propio modelo, no calidad absoluta: un tier que reproduce fielmente un modelo mediocre sigue siendo mediocre.
- El repositorio tiene 22 GB; descargar solo el tier necesario para evitar consumo innecesario de disco.
- No se documentan capacidades de tool calling ni de visión; no asumirlas en producción sin pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SC117/Spark-X2.6-4B-abliterated-FIT-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Herramienta FIT-GGUF: https://github.com/Scorp1o117/FIT-GGUF
- README en inglés: https://huggingface.co/SC117/Spark-X2.6-4B-abliterated-FIT-GGUF/blob/main/README.md
- README en chino: https://huggingface.co/SC117/Spark-X2.6-4B-abliterated-FIT-GGUF/blob/main/README.zh-CN.md
