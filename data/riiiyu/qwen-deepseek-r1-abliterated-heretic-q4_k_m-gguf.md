# riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic-Q4_K_M-GGUF

## Resumen

`riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic-Q4_K_M-GGUF` es una cuantización en formato GGUF (Q4_K_M) de un modelo derivado de la familia Qwen, publicado por el usuario `riiiyu` en Hugging Face. La conversión se ha realizado con `llama.cpp` a través del espacio `GGUF-my-repo` de ggml.ai, partiendo del checkpoint `riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic`, que a su vez parece combinar componentes o técnicas de Qwen y DeepSeek-R1 con un proceso de "abliteration" y "heretic" orientado a eliminar o reducir los mecanismos de rechazo del modelo.

El artefacto pesa 1,1 GB y los metadatos del Hub indican 1.777.088.000 parámetros de pesos completos, lo que sitúa al modelo en la categoría de aproximadamente 1,8 mil millones de parámetros, compatible con GPU de consumo. El repositorio no incluye model card técnica propia (solo instrucciones de uso con `llama.cpp`), no declara licencia ni idiomas, y no presenta descargas ni likes en el momento de la consulta, por lo que se trata de un artefacto de nicho y sin validación comunitaria.

Su relevancia es limitada pero concreta: ofrece una variante cuantizada Q4_K_M lista para ejecutarse localmente con `llama.cpp`, `Ollama` o servidores compatibles, de un modelo experimental con alineación modificada. No obstante, la ausencia de documentación, benchmarks y licencia explícita lo hace inadecuado para producción sin una evaluación previa propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen; detalles no publicados en la información disponible) |
| Parametros totales | 1.777.088.000 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de servidor usa `-c 2048`, no confirmado como máximo) |
| Tipos de cuantizacion | Q4_K_M (única variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura en la documentación proporcionada. El nombre del modelo base (`qwen-DeepSeek-R1-ABLITERATED-heretic`) sugiere una combinación o destilación que involucra la familia Qwen y DeepSeek-R1, junto con técnicas de abliteration (eliminación de direcciones de activación asociadas al rechazo) y un proceso etiquetado como "heretic". Sin embargo, no se especifican capas, tipo de atención, número de tokens de entrenamiento, composición del dataset ni si hubo RLHF, DPO o destilación de razonamiento.

La única información técnica verificable es el proceso de conversión: el checkpoint original se transformó a GGUF mediante `llama.cpp` y el espacio `GGUF-my-repo` de ggml.ai, con cuantización Q4_K_M. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento explícitos.

## Capacidades

- Generación de texto autoregresiva mediante `llama.cpp` (CLI y servidor).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible` en el Hub).
- Razonamiento y código: plausible por la ascendencia Qwen/DeepSeek-R1, pero no documentado ni verificado en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo "thinking" o etiquetas think: no documentado en la información proporcionada.
- Visión o audio: no disponible.
- Alineación modificada (abliteration/"heretic"): el nombre indica que se han reducido o eliminado mecanismos de rechazo, pero no hay documentación técnica que lo confirme ni cuantifique.

## Casos de uso

- Inferencia local en equipos de consumo: el modelo Q4_K_M de 1,1 GB puede ejecutarse en portátiles con GPU modesta o incluso en CPU mediante `llama.cpp`, usando los comandos `llama-cli` o `llama-server` incluidos en la model card.
- Experimentación con alineación y seguridad: útil para investigadores que estudian el efecto de la abliteration en la tasa de rechazo y en la calidad de las respuestas, comparando contra el modelo base sin modificar.
- Prototipado de asistentes conversacionales sin restricciones de contenido: para entornos de investigación controlados donde se necesita un modelo que no aplique filtros de rechazo, siempre con supervisión humana.
- Evaluación de cuantización Q4_K_M: sirve como caso de estudio para medir la degradación de calidad al cuantizar un modelo de ~1,8B parámetros a 4 bits frente al checkpoint original en safetensors.
- Integración en pipelines de CI/CD para pruebas de inferencia: el servidor `llama-server` expone una API compatible con clientes HTTP, útil para tests de integración de aplicaciones que consumen LLM.
- Despliegue en entornos con recursos limitados o air-gapped: al ser un único fichero GGUF de 1,1 GB, puede distribuirse y ejecutarse sin conexión a internet ni dependencias de nube.
- Generación de texto creativo o brainstorming sin censura: escenario donde la ausencia de mecanismos de rechazo puede ser deseada, aunque requiere revisión posterior por riesgo de contenido inapropiado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2,5 GB en Q4_K_M (1,1 GB de pesos más overhead de contexto KV y buffers de `llama.cpp`).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 3060, RTX 4060 y superiores; también en Apple Silicon con memoria unificada.
- Opciones de despliegue: `llama.cpp` (CLI y servidor), `Ollama` (importando el GGUF), `LM Studio`, `Jan` y cualquier runtime compatible con GGUF; no se menciona soporte verificado de vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del contexto configurado (el ejemplo usa `-c 2048`).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de documentación suficiente para comparar este modelo con alternativas concretas. Como referencia estructural, se indica la categoría:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic-Q4_K_M-GGUF | ~1,78B | no disponible | no disponible | GGUF en HF |
| Modelos Qwen de ~1,5-2B (p. ej. Qwen2.5-1.5B) | ~1,5B | no disponible en esta ficha | variable según variante | safetensors y GGUF en HF |
| DeepSeek-R1-Distill-Qwen-1.5B | ~1,5B | no disponible en esta ficha | MIT (según el modelo original) | safetensors y GGUF en HF |

La comparación cuantitativa de rendimiento no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica permiso de uso comercial; debe contactarse con el autor o asumirse uso solo de investigación hasta aclararlo.
- Modelo derivado con abliteration/"heretic": la eliminación de mecanismos de rechazo puede aumentar la probabilidad de generar contenido dañino, ilegal o sesgado; no es apto para productos orientados al público sin filtros adicionales.
- Sin benchmarks publicados: no hay evidencia de calidad en razonamiento, código, matemáticas ni multilingüismo.
- Sin model card técnica: se desconocen arquitectura exacta, datos de entrenamiento, contexto máximo real y comportamiento en idiomas distintos del inglés.
- Riesgo de alucinación: no evaluado; en modelos de ~1,8B parámetros suele ser elevado, especialmente en tareas de conocimiento factual.
- Contexto efectivo incierto: el ejemplo de servidor usa 2048 tokens, pero no se confirma el máximo soportado.
- Sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay reportes independientes de funcionamiento.
- Trazabilidad limitada del linaje: la combinación Qwen + DeepSeek-R1 + abliteration no está documentada paso a paso, lo que dificulta auditar su procedencia.
- Uso en producción desaconsejado sin evaluación propia de seguridad, calidad y cumplimiento legal.

## Enlaces

- Repositorio GGUF: https://huggingface.co/riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Instrucciones de uso de llama.cpp: https://github.com/ggerganov/llama.cpp?tab=readme-ov-file#usage
