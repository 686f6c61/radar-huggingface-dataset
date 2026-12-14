# stijnvandoornum/Ternary-Bonsai-2-27B-OpenVINO

## Resumen

Ternary-Bonsai-2-27B-OpenVINO es una exportación experimental del checkpoint ternario Q2_0 de Prism (modelo base `prism-ml/Ternary-Bonsai-2-27B-gguf`) a grafos OpenVINO, publicada por el usuario stijnvandoornum. El objetivo no es ofrecer un servidor listo para producción, sino demostrar la viabilidad de ejecutar un modelo de 27.000 millones de parámetros cuantizado a dos bits (formato ternario con escalas de grupo) sobre la pila de inferencia de Intel, manteniendo los pesos en su forma original sin recuantizar.

La conversión sigue la implementación de operaciones Qwen3.5 y el layout empaquetado del fork de llama.cpp de Prism. El paquete se compone de un grafo de embeddings, 64 grafos de capas decodificadoras y 16 shards de proyección de vocabulario, con un almacenamiento total de aproximadamente 7,7 GB. Incluye transformadas de Hadamard y vectores de signo explícitos dentro de los propios grafos.

Es relevante ahora como prueba de concepto de inferencia de bajo ancho de bits fuera del ecosistema GGUF/llama.cpp, pero debe tratarse como material de investigación: solo admite texto, lote de tamaño uno, una única generación concurrente y no ofrece compatibilidad con OpenVINO GenAI ni con `from_pretrained()` de Optimum. La validación publicada se limita a pruebas de humo muy acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder basado en operaciones Qwen3.5, pesos ternarios Q2_0 con escalas de grupo |
| Parametros totales | 27B (según el nombre del modelo base; no se detalla el desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_0 ternario (dos bits con escalas de grupo); sin recuantizacion adicional en esta exportación |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts de conversión); se incluyen LICENSE y NOTICE.txt del modelo original de Prism |
| Formato de pesos | Grafos OpenVINO por capas (embedding + 64 capas + 16 shards de vocabulario), ~7,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a un transformer decoder con las operaciones definidas para Qwen3.5, tal como las implementa el fork de llama.cpp de Prism. Los pesos provienen del checkpoint `Ternary-Bonsai-2-27B-Q2_0.gguf` (revisión `839bd57023c1558945afea70a74fa83c054f35f9`, SHA-256 `4f99aed01b8a877e153f9aa6569a4440fe17c59701cc0953e36d7f460549e70e`), que almacena los pesos en forma ternaria de dos bits junto con sus escalas de grupo originales.

Esta publicación no entrena ni ajusta el modelo: es una conversión de formato. Los grafos incorporan transformadas de Hadamard y vectores de signo explícitos, y el runner carga y compila una capa cada vez para reducir el pico de memoria. El tokenizador y la plantilla de chat se toman de la release MLX equivalente de Prism, y el runner no aplica la plantilla automáticamente. No se dispone de información sobre el corpus de entrenamiento, el número de tokens, ni sobre fases de RLHF o DPO del modelo original.

## Capacidades

- Generación de texto mediante decodificación greedy sobre un prompt de completion en bruto.
- Inferencia por capas con caché KV y estado recurrente, validada numéricamente en las capas reales 0 y 3 durante tres tokens sucesivos.
- Coincidencia del siguiente token con el modelo llama.cpp original en un prompt corto: `The capital of France is` produce ` Paris` (token 11751), con una diferencia absoluta máxima de 0,048624 en las 20 log-probabilidades de referencia.
- API HTTP experimental con `/v1/models`, `/v1/completions` y `/v1/chat/completions`, con streaming SSE y autenticación Bearer.
- Muestreo opcional de los 20 tokens más probables cuando la temperatura es distinta de cero.
- No soporta visión, tool calling, parsers de herramientas ni análisis de razonamiento estructurado.
- El modo de razonamiento (etiquetas think) está desactivado por defecto en el formateo de chat.
- Capacidades multilingües: no disponibles en la información publicada.

## Casos de uso

- Investigación sobre cuantización ternaria: permite estudiar cómo se comportan los pesos de dos bits con escalas de grupo al ejecutarse sobre OpenVINO, comparando log-probabilidades contra la implementación de referencia en llama.cpp.
- Validación de portabilidad de kernels: sirve para comprobar si las operaciones de Qwen3.5 y el layout empaquetado de Prism se reproducen correctamente en grafos OpenVINO, capa a capa.
- Pruebas de humo en CPU Intel: con `OV_DEVICE=CPU` se puede verificar la corrección del siguiente token en prompts cortos, aceptando tiempos de minutos por generación.
- Evaluación de despliegue en GPU integrada Intel: la opción `--device GPU` es experimental y permite medir si una UHD o una B580 ejecutan las proyecciones con pesos `u2` sin fallos numéricos.
- Banco de pruebas de gestión de memoria: el patrón de carga y compilación capa a capa es útil para estudiar estrategias de inferencia con pico de memoria reducido en máquinas limitadas.
- Integración en pipelines de evaluación internos: la API HTTP experimental con streaming y Bearer permite conectar clientes OpenAI-compatibles para pruebas controladas de latencia y estabilidad, nunca para tráfico de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas aportadas son de validación funcional:

| Prueba | Resultado |
|---|---|
| Coincidencia de siguiente token (prompt `The capital of France is`) | ` Paris` (token 11751), idéntico a llama.cpp Q2_0 |
| Diferencia absoluta máxima en top-20 log-probabilidades | 0,048624 |
| Prueba de humo en CPU (prompt de 5 tokens + 1 token generado) | 10,7 minutos, incluida la compilación |
| Capas validadas de forma independiente en PyTorch | Capas 0 y 3, tres tokens sucesivos |
| Filas de embedding verificadas numéricamente | 9 filas del grafo de origen |

El tiempo de 10,7 minutos no es un benchmark de decodificación en régimen estacionario.

## Requisitos de hardware

- Almacenamiento: aproximadamente 7,7 GB de pesos en grafos OpenVINO.
- VRAM/RAM: no se publica una cifra oficial; el runner carga y compila una capa a la vez precisamente para contener el pico de memoria, por lo que el requisito depende del backend y de la capa de mayor tamaño.
- CPU: backend validado mediante prueba de humo (`OV_DEVICE=CPU`).
- GPU: la ruta `--device GPU` es experimental; se verificó numéricamente una proyección pequeña en CPU y en GPU Intel UHD con pesos `u2`. La inferencia completa en GPU B580 no está validada.
- GPU dedicadas tipo A100, H100 o RTX 4090: no disponible; no se han documentado pruebas en estas plataformas.
- Despliegue: runner propio en Python (`run_bonsai.py`) y API experimental (`bonsai_api.py`). No hay soporte de vLLM, llama.cpp, Ollama, TGI, OpenVINO GenAI ni Optimum `from_pretrained()`.
- Latencia: la primera respuesta puede tardar minutos; los clientes necesitan timeouts largos. Solo se ejecuta una generación a la vez.
- Throughput: no disponible; no se ha medido decodificación sostenida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-27B-OpenVINO | 27B | no disponible | Grafos OpenVINO por capas | Apache-2.0 (scripts) | Exportación experimental, validación mínima |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | no disponible | GGUF Q2_0 | Según Prism (incluida en el repo) | Modelo de referencia, ejecutable en llama.cpp |
| Release MLX de Prism | 27B | no disponible | MLX | Según Prism | Origen del tokenizador y plantilla de chat |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la coincidencia del siguiente token en un prompt corto.

## Limitaciones y advertencias

- Exportación explícitamente experimental y no optimizada; el propio autor la describe como implementación de viabilidad, no como servidor.
- Solo texto: no admite entrada de visión.
- Tamaño de lote uno y un único token por llamada de inferencia; una sola generación concurrente en la API.
- Sin tool calling, sin parsers de herramientas y sin análisis de razonamiento estructurado; el modo de razonamiento está desactivado por defecto.
- No hay compatibilidad con OpenVINO GenAI ni con Optimum `from_pretrained()`; requiere el runner propio.
- Validación limitada: no se han probado prompts largos, conversaciones extendidas, generación de múltiples tokens con el modelo completo ni ejecución completa en GPU.
- Estabilidad de GPU no establecida: procesos de prueba de proyección mostraron fallos de apagado tras las comprobaciones numéricas.
- La API HTTP se probó con respuestas simuladas; la calidad de chat y el despliegue en contenedores no están validados.
- Posible divergencia numérica frente a llama.cpp, que cuantiza activaciones, mientras esta implementación usa activaciones en float32.
- Riesgo de alucinación y sesgos del modelo original: no documentados en la información disponible.
- Licencia: los scripts de conversión son Apache-2.0, pero el uso del modelo está sujeto a la licencia y avisos de Prism incluidos en `LICENSE` y `NOTICE.txt`; conviene revisarlos antes de cualquier uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stijnvandoornum/Ternary-Bonsai-2-27B-OpenVINO
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork de llama.cpp de Prism: https://github.com/PrismML-Eng/llama.cpp
