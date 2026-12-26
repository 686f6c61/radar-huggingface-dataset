# Outlier-Ai/Outlier-Nano-1.7B-MLX-4bit

## Resumen

Outlier-Nano-1.7B-MLX-4bit es una cuantización en 4 bits del modelo base Qwen/Qwen3-1.7B, preparada por Outlier-Ai con el formato MLX para su ejecución local en equipos con Apple Silicon (M1, M2, M3 y M4). El modelo resuelve el problema de desplegar un LLM de 1.700 millones de parámetros en Mac sin conexión a la nube, con una huella de memoria reducida gracias a la cuantización a 4 bits y a la integración nativa con Metal.

La model card lo describe explícitamente como un artefacto de investigación de una línea anterior de Outlier, no como un modelo recomendado para producción: el repositorio está marcado como superseded y el autor remite a los modelos actualmente distribuidos en su aplicación (Nano 4B, Lite 9B, Quick 26B, Core 27B y Vision 3.8 27B). Aun así, conserva interés para desarrolladores que necesiten reproducir experimentos, evaluar cuantizaciones MLX de modelos Qwen3 de tamaño reducido o probar capacidades de chat, tool calling y multilingüismo en hardware de consumo.

El modelo soporta generación de texto, conversación y llamadas a funciones, con una ventana de contexto heredada de la familia Qwen3. La licencia Apache 2.0 permite uso comercial sin restricciones relevantes, aunque la advertencia de "research checkpoint" debe tenerse en cuenta antes de integrarlo en un producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B), no disponible más detalle |
| Parametros totales | 1.700 millones (modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX 4-bit; tags mencionan AWQ) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen3-1.7B: un transformer denso de 1.700 millones de parámetros de la familia Qwen3, del que este repositorio es una cuantización a 4 bits realizada por Outlier-Ai. La model card no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base pasó por RLHF, DPO u otras etapas de alineamiento; esos datos son responsabilidad del autor original del modelo base y no se incluyen aquí.

La innovación técnica de este repositorio es la cuantización en formato MLX-compatible, pensada para ejecutarse sobre Apple Silicon mediante Metal. La model card advierte que se trata de un "research checkpoint" cuyos números provienen de experimentos internos y no de las pruebas de lanzamiento del autor; asimismo, indica que el artefacto puede contener adaptadores, overlays o variantes de cuantización experimentales que nunca llegaron al producto final.

## Capacidades

- Generación de texto conversacional en modo chat o instruct.
- Soporte de function calling y tool use según los tags del repositorio.
- Multilingüismo declarado en 15 idiomas: en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl y pl.
- Ejecución local offline en macOS sobre Apple Silicon.
- Optimizado para cuantización a 4 bits con bajo consumo de memoria.
- No se declaran capacidades de visión, audio ni decodificación especulativa en la información disponible.

## Casos de uso

- **Asistente conversacional local en Mac**: el modelo puede gestionar conversaciones multi-turno sin salida a la nube, ejecutándose con MLX en Apple Silicon; es adecuado cuando la privacidad o la desconexión de red son requisitos, aunque la ventana de contexto no está documentada en la model card y conviene verificarla en tiempo de ejecución.
- **Prototipado de llamadas a herramientas**: los tags de function-calling y tool-use permiten probar integraciones de agentes ligeros en local antes de migrar a versions mayores de Outlier o a modelos Qwen3 más grandes, aunque el aviso de research checkpoint obliga a validar la fiabilidad de las llamadas.
- **Evaluación y reproducción de cuantizaciones MLX**: el repositorio sirve como referencia reproducible para comparar la degradación de calidad entre el modelo base Qwen3-1.7B en precisión original y la versión cuantizada a 4 bits en MLX.
- **Generación de borradores en edición de texto**: para resúmenes, reescritura o generación corta de contenido multilingüe en aplicaciones de escritorio para macOS, con baja latencia esperable al ejecutarse sobre Apple Silicon y sin coste de servidor.
- **Pruebas de integración en pipelines de aplicación Mac**: integrándolo mediante la librería MLX en una app nativa para validar prompts y flujos de chat antes de utilizar los modelos recomendados por el autor (Nano 4B, Lite 9B, etc.).
- **Análisis histórico y trazabilidad de versiones**: dado que el autor conserva el repositorio por razones de reproducibilidad, resulta útil para auditorías de modelos o para estudios que comparen la evolución de la línea Outlier entre versiones.
- **Aplicaciones educativas offline**: dado su tamaño reducido y su soporte multilingüe, puede desplegarse en puestos de formación sin conectividad para practicar conversación o explicación en varios idiomas sobre el ordenador del alumno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los números de las revisiones anteriores eran experimentales y provisionales y remite a outlier.host para los benchmarks verificados de la línea actual, que corresponde a modelos distintos del aquí descrito.

## Requisitos de hardware

- Ejecución dirigida exclusivamente a Apple Silicon: los tags y la librería MLX apuntan a chips de la serie M (M1, M2, M3 y M4) mediante Metal.
- VRAM/memoria unificada estimada: no se puede calcular a partir del recuento de parámetros sin verificar; el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM desde ese dato. Como referencia, el tamaño del repositorio (1,9 GB) da una cota superior del espacio en disco que ocupan los ficheros, no de la memoria en ejecución.
- GPU recomendadas: no aplica en el sentido convencional; no se declara compatibilidad con CUDA, NVIDIA o AMD.
- Cabe en equipos de consumo: sí, siempre que sean Mac con chip Apple Silicon y memoria unificada suficiente, aunque no se indica cifra mínima.
- Opciones de despliegue: la librería `mlx` (Apple) es la única indicada en el repositorio; no se mencionan vLLM, llama.cpp, Ollama, TGI ni llama.cpp-GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Nano-1.7B-MLX-4bit | 1,7 B | no disponible | MLX safetensors (4 bit) | Apache 2.0 | HF, research checkpoint |
| Qwen/Qwen3-1.7B (modelo base) | 1,7 B | según modelo base | safetensors originales | Apache 2.0 | HF |
| Outlier Nano 4B MLX 4-bit | 4 B | no disponible | MLX safetensors (4 bit) | Apache 2.0 (según author) | HF |
| Outlier Lite 9B MLX 4-bit | 9 B | no disponible | MLX safetensors (4 bit) | Apache 2.0 (según autor) | HF |

Los modelos de la propia línea Outlier (Nano 4B, Lite 9B, Quick 26B y Core 27B) se ofrecen como alternativas recomendadas por el autor en sustitución de este checkpoint. No se aportan datos de benchmarks comparativos entre ellos en la información disponible.

## Limitaciones y advertencias

- Artefacto de investigación: la model card advierte explícitamente de que es un "research checkpoint" no distribuido con la aplicación y que no se recomienda como descarga de producción.
- Estado superseded: el repositorio está marcado como obsoleto y el autor remite a outlier.host y a los modelos actuales (Nano 4B, Lite 9B, Quick 26B, Core 27B, Vision 3.8 27B).
- Posibles adaptadores y overlays experimentales: el autor indica que el checkpoint puede incluir variantes no graduadas en el producto final.
- Longitud de contexto no documentada: no se publica en la model card, lo que dificulta dimensionar aplicaciones con contexto largo.
- Riesgo de alucinación: no se documenta en la información disponible; conviene asumir el comportamiento estándar de un modelo de 1,7 B, con mayor tendencia a la deriva que modelos de mayor tamaño.
- Sesgos: no se aporta información específica sobre sesgos conocidos ni sobre mitigaciones aplicadas.
- Idiomas: se declaran 15, sin métricas de calidad por idioma; el rendimiento real en cada uno debería validarse.
- Licencia: Apache 2.0 permite uso comercial, aunque la advertencia de research checkpoint y la falta de benchmarks actualizados desaconsejan el despliegue en producción sin evaluación propia.
- Compatibilidad: solo Apple Silicon vía MLX; no hay formato GGUF ni soporte declarado para otras plataformas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Nano-1.7B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo recomendado sustituto (Nano 4B): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Modelo recomendado sustituto (Lite 9B): https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Modelo recomendado sustituto (Quick 26B): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Modelo recomendado sustituto (Core 27B): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Modelo recomendado sustituto (Vision 3.8 27B): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del autor: https://outlier.host/?utm_source=huggingface&utm_medium=modelcard&utm_campaign=outlier_nano_1_7b_mlx_4bit
