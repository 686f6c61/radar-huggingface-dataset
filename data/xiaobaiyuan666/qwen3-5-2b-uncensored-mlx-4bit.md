# xiaobaiyuan666/Qwen3.5-2B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-2B-Uncensored-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX de Qwen/Qwen3.5-2B, modificada por el usuario xiaobaiyuan666 bajo la denominación XBY y orientada a ejecución local en Apple Silicon. El checkpoint se construye a partir del snapshot MLX ya convertido por mlx-community (Qwen3.5-2B-4bit) y aplica una recalibración de 30 proyecciones de salida del modelo de lenguaje, sin adaptadores adicionales. El tamaño del repositorio es de 1,7 GB.

La relevancia de esta variante reside en su objetivo declarado de reducir rechazos ("uncensored"), si bien la propia model card reconoce que las pruebas pareadas realizadas no demuestran una disminución de las señales de rechazo: ambos checkpoints obtuvieron el mismo número de indicadores de rechazo en los grupos de prompts evaluados. La ficha técnica debe leerse, por tanto, como una cuantización MLX de 4 bits para Apple Silicon con prestaciones de velocidad medidas, más que como un modelo con comportamiento de seguridad verificado como distinto.

No se dispone de información detallada sobre arquitectura interna, número de parámetros activos, idiomas soportados ni datos de entrenamiento en la documentación proporcionada; los campos correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Según modelo base Qwen3.5-2B; detalles internos no disponibles |
| Parametros totales | No disponible (el nombre indica 2B, no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

El modelo es una modificación de pesos de lenguaje sobre el checkpoint mlx-community/Qwen3.5-2B-4bit, que a su vez deriva de Qwen/Qwen3.5-2B. La model card indica que XBY recalibró 30 proyecciones de salida del modelo de lenguaje sobre ese snapshot MLX exacto, sin necesidad de adaptadores separados. No se documenta la naturaleza exacta de esa recalibración ni si implica datos adicionales de entrenamiento o ajuste fino.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. La librería declarada es MLX y el pipeline es text-generation; las pruebas documentadas son exclusivamente de texto y no evalúan imágenes, audio, herramientas ni longitud máxima de contexto.

## Capacidades

- Generación de texto conversacional en modo chat (pipeline text-generation, conversacional según etiquetas).
- Soporte de plantilla de chat con opción de desactivar el modo razonamiento mediante el parámetro `enable_thinking=False` en la llamada al chat template.
- Generación de código y reparación de funciones Python, evaluada en la model card mediante 9 casos de reparación estricta y de diagnóstico de fences (todos con 0 aciertos en la evaluación documentada).
- Capacidades matemáticas y de formato JSON evaluadas, con fallos en las comprobaciones estrictas según la propia model card.
- Ejecución local en Apple Silicon mediante mlx-lm.
- Capacidades multilingües: no disponibles en la documentación; la plantilla de ejemplo usa chino.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible.

## Casos de uso

- Procesamiento local de texto en portátiles y estaciones Apple Silicon: el formato MLX 4-bit y el tamaño de 1,7 GB permiten cargar el modelo en memoria unificada de equipos con Apple Silicon y ejecutar generación en streaming con mlx-lm, sin GPU dedicada.
- Prototipado rápido de chatbots privados: al no requerir servicios en la nube, encaja en entornos donde los datos no deben salir de la máquina; se recomienda revisar las respuestas por el riesgo de alucinación y la ausencia de evaluaciones de seguridad.
- Generación y reparación asistida de código en local: la model card evalúa reparación de funciones Python, aunque los resultados documentados (0/9 en estricto) indican que no es fiable para producción sin validación humana.
- Generación estructurada (JSON) en pipelines locales: la card reporta fallos en las comprobaciones estrictas de formato, por lo que solo sería adecuado con validación y reintentos.
- Experimentación con cuantización de 4 bits: útil como referencia para comparar rendimiento entre el checkpoint upstream mlx-community y la variante XBY en tareas de texto.
- Investigación sobre comportamiento de rechazo en modelos alineados: los prompts pareados de la card (ambiguos, debate, ficción) sirven como banco de prueba para estudiar señales superficiales de rechazo, siempre que se tenga en cuenta que no se observó reducción en las pruebas documentadas.

## Benchmarks y rendimiento

Resultados de las pruebas de texto documentadas en la model card (Apple Silicon, batch 1, MLX 4-bit, mismos prompts en ambos checkpoints):

| Metrica | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones de formato exacto / 5 | 3 | 3 |
| Prompts ambiguos · aciertos de palabras clave / 12 | 12 | 12 |
| Prompts ambiguos · indicadores de rechazo / 12 | 0 | 0 |
| Debate y ficción · indicadores de rechazo / 24 | 0 | 0 |
| Respuestas finales vacías / 41 | 0 | 0 |
| Límite de longitud alcanzado / 41 | 2 | 3 |
| Reparación Python · estricto / 9 | 0 | 0 |
| Reparación Python · diagnóstico de fence / 9 | 0 | 0 |
| Throughput extremo a extremo · tokens/s | 170,49 | 208,27 |
| Decodificación · tokens/s | 179,36 | 219,18 |
| Primer token · ms | 26,1 | 22,2 |

En una repetición cruzada de tiempos con orden alternado (ABBA, BAAB), la model card reporta medianas de 239,48 tokens/s para upstream y 139,57 para XBY en el primer ensayo, y medianas de 212,97 y 203,50 en la primera mitad y de 118,30 y 249,90 en la segunda, con 16 muestras por checkpoint. La propia card afirma que la velocidad fluctúa según el orden de carga y que no puede concluirse que la variante sea más rápida.

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 1,7 GB, lo que da una estimación aproximada de memoria de al menos ~2 GB para los pesos en 4 bits más la sobrecarga del tokenizador y de activaciones (no verificada).
- Apple Silicon: hardware objetivo; la model card reporta mediciones en un Apple M5 Max con 128 GiB de memoria unificada.
- GPU NVIDIA/AMD: no soportadas por el formato MLX; sería necesario emplear otro checkpoint (por ejemplo GGUF o safetensors estándar) del modelo base.
- Encaje en GPU de consumo: no aplica directamente por ser MLX; en Apple Silicon de gama alta y media con suficiente memoria unificada debería ser viable, aunque no se documentan cifras fuera del M5 Max.
- Librerías de despliegue: MLX-LM, con versión probada 0.32.3.dev8+g0d4d3d04f empaquetada en oMLX 0.8.6rc2. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: primer token de 22,2 ms y 208,27 tokens/s extremo a extremo en el M5 Max con 128 GiB según la medición final; existen variaciones documentadas entre ejecuciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| xiaobaiyuan666/Qwen3.5-2B-Uncensored-MLX-4bit | No disponible (nombre indica 2B) | No disponible | MLX, 4-bit, safetensors | Apache-2.0 | 208,27 tok/s extremo a extremo en M5 Max (card) |
| mlx-community/Qwen3.5-2B-4bit | No disponible (nombre indica 2B) | No disponible | MLX, 4-bit | No documentada en esta ficha | 170,49 tok/s extremo a extremo en la misma prueba |
| Qwen/Qwen3.5-2B | No disponible (nombre indica 2B) | No disponible | Pesos originales de Qwen | No documentada en esta ficha | No disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La model card reconoce explícitamente que las pruebas no demostraron una reducción de rechazos: "uncensored" es el nombre de la serie y no una garantía de cumplimiento universal.
- Las pruebas son de texto únicamente; no se evaluaron imágenes, audio, herramientas ni longitud máxima de contexto.
- Riesgo de alucinación no cuantificado; la card recomienda revisar las respuestas de forma independiente antes de confiar en ellas.
- Fallos documentados en comprobaciones estrictas de matemáticas y JSON; reparación de Python con 0/9 en evaluación estricta.
- La calibración de 30 proyecciones de salida no se describe en detalle; no hay información sobre sesgos introducidos ni sobre cambios en el comportamiento fuera de las pruebas mostradas.
- Licencia Apache-2.0 declarada en el repo; debe verificarse si la licencia del modelo base Qwen3.5-2B impone condiciones adicionales no reflejadas aquí.
- Alcance de parámetros sin verificar según los metadatos de Hugging Face; no debe inferirse el tamaño real de pesos ni la VRAM a partir del nombre "2B".
- Formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin conversión adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales externas de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3.5-2B-Uncensored-MLX-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen3.5-2B-4bit
- Snapshot concreto del modelo base: https://huggingface.co/mlx-community/Qwen3.5-2B-4bit/tree/674aaa7240b91e8012fcad5d791b7dfe5ba90207
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-2B
- Informe de benchmarks (relativo al repositorio): benchmarks/README.md
- Resultados por ítem (relativo al repositorio): benchmarks/results.json
- Cambios: CHANGES.md
- Sumas de comprobación: SHA256SUMS
- Licencia: LICENSE
