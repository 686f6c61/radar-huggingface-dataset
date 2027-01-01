# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit

## Resumen
Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit es una cuantización a 3 bits del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario netprojects para ejecutarse en equipos Mac con Apple Silicon mediante la librería MLX. El modelo base es un transformer denso de 30.000 millones de parámetros orientado a programación y tareas de agente, con un límite de contexto declarado de 1 millón de tokens y un esfuerzo de razonamiento ajustable. Esta variante conserva las capacidades de entrada de imagen (pipeline image-text-to-text) y tool calling, e incorpora una receta de cuantización propia denominada LayerFit v3.

La receta LayerFit v3 busca, para cada grupo de pesos, el rango de redondeo óptimo ponderado por la importancia de las entradas sobre texto de muestra y, después, ajusta las escalas de los pesos redondeados frente a las respuestas del modelo original. Según el autor, a igual tamaño esto reduce la divergencia KL sobre documentos de 0,330 a 0,220 en comparación con redondear cada peso por separado. El encoder de visión mantiene los pesos de Meta en 4 y 8 bits sin modificar, y el resultado es un build estándar de MLX sin necesidad de runtime personalizado.

Es relevante ahora porque permite ejecutar un modelo de 30.000 millones de parámetros en Macs de 24 GB de memoria unificada con un peso de descarga de 13,9 GB, manteniendo la entrada de imágenes y el tool calling activos. La licencia que aparece en el repositorio es Apache 2.0, si bien no se especifican los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer 1.5) |
| Parametros totales | 30B (dato declarado en la model card del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M de tokens |
| Tipos de cuantizacion | 3 bits MLX con receta LayerFit v3; el encoder de visión conserva pesos de 4 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo base trabaja con una arquitectura densa de 30.000 millones de parámetros, diseñada para tareas de código y de agente, con esfuerzo de razonamiento ajustable y una ventana de contexto de 1 millón de tokens. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del conjunto de datos ni si se empleó RLHF o DPO en el modelo base.

La modificación que introduce esta ficha es la cuantización. LayerFit v3 analiza la sensibilidad de cada grupo de pesos frente a entradas de muestra, redondea los pesos a 3 bits y a continuación afina las escalas de los pesos redondeados contrastando las respuestas con las del modelo original. El encoder de visión no se recalcula: se reutilizan los pesos de Meta en 4 y 8 bits. Todo el proceso se documenta en el repositorio github.com/internet-projects/layerfit y el paquete resultante funciona con la librería estándar MLX.

## Capacidades
- Generación de texto y razonamiento con esfuerzo ajustable.
- Entrada de imágenes (pipeline image-text-to-text); el encoder de visión se mantiene con los pesos originales de Meta.
- Tool calling y function calling, compatibles con el runtime MLX-VLM.
- Trabajo de agente y razonamiento en varios pasos, apoyado en la ventana de contexto de 1 millón de tokens.
- Generación de código, orientada al uso principal del modelo base.
- Capacidades multilingües: no disponible, no se declaran idiomas en la model card.

## Casos de uso
- Asistencia al desarrollo en local para desarrolladores con Mac: el modelo puede mantener sesiones largas de revisión de código y refactorizaciones gracias a la ventana de 1 millón de tokens, con un tamaño de descarga de 13,9 GB que cabe en un Mac de 24 GB de memoria unificada.
- Flujos de agente con tool calling: se integra en MLX-VLM y puede encadenar llamadas a funciones en varios pasos, útil para automatizar tareas locales de escritorio que combinan texto, imágenes y herramientas del sistema.
- Análisis de documentos e imágenes: al conservar el pipeline image-text-to-text, permite extraer información de capturas, diagramas o documentos escaneados y seguir con razonamiento textual en la misma conversación.
- Prototipado de asistentes conversacionales en Mac: el autor indica que la entrada de imagen y las llamadas a herramientas funcionan; la línea de modelos incluye una referencia comparativa entre builds (con 3 bits, el mismo siguiente token en las respuestas del modelo se mantiene en el 88,2 % frente al 8 bits).
- Tuya motor de inferencia offline para equipo portátil: al no requerir runtime personalizado, se puede desplegar con las herramientas MLX estándar en un portátil Apple Silicon, sin conexión a servicios en la nube.
- Evaluación de modelos previa a producción: los planes de cuantización del repositorio permiten comparar fidelidad frente a memoria y, con 3 bits, el mismo siguiente token sobre documentos se sitúa en el 80,7 % respecto a los 8 bits.

## Benchmarks y rendimiento
La model card ofrece datos propios orientados a la fidelidad de la cuantización: porcentaje de mismo siguiente token en las respuestas del modelo y en documentos, divergencia KL en ambos conjuntos y un conjunto propio de 200 preguntas de GSM8K. Para este build (3 bits LayerFit) se declaran: 88,2 % de mismo siguiente token en las respuestas del modelo, 80,7 % en documentos, KL de 0,137 en respuestas y 0,220 en documentos, y 195/200 en el conjunto GSM8K. En las tablas comparativas del repositorio no se presentan resultados en MMLU ni HumanEval.

| Metrica | 8 bits | 6-bit LayerFit | 5-bit LayerFit | 4-bit LayerFit | 3-bit LayerFit (este build) |
|---|---|---|---|---|---|
| Tamaño | 33,4 GB | 24,3 GB | 20,9 GB | 17,4 GB | 13,9 GB |
| Mismo siguiente token, respuestas del modelo | 99,1 % | 98,1 % | 97,1 % | 94,0 % | 88,2 % |
| Mismo siguiente token, documentos | 97,1 % | 95,4 % | 92,9 % | 88,4 % | 80,7 % |
| KL, respuestas del modelo | 0,001 | 0,004 | 0,009 | 0,037 | 0,137 |
| KL, documentos | 0,011 | 0,021 | 0,042 | 0,086 | 0,220 |
| GSM8K (200 preguntas) | 193/200 | 193/200 | 193/200 | 193/200 | 195/200 |
| Memoria pico en pruebas | 34,6 GB | 25,6 GB | 22,1 GB | 18,8 GB | 15,3 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval u otros) en la información disponible para el modelo base.

## Requisitos de hardware
- Memoria pico declarada en las pruebas del autor: 15,3 GB para el build de 3 bits LayerFit (frente a 34,6 GB del build de 8 bits).
- Equipo objetivo: Mac con Apple Silicon y al menos 24 GB de memoria unificada según la tabla orientativa de builds; la variante TCQ de 2 bits reduciría el requisito a 16 GB, pero requiere `--trust-remote-code`.
- No se documenta ejecución en GPU NVIDIA (A100, H100, RTX 4090): los pesos están en formato MLX y esta variante no está indicada para CUDA.
- Opciones de despliegue: librería MLX y MLX-VLM (el runtime estándar es suficiente; no se requiere runtime personalizado). Existen archivos GGUF del proyecto para llama.cpp en otro repositorio del mismo autor, aunque no se detallan en esta ficha.
- Latencia y tasa de generación (tokens por segundo): no disponible.

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer 1.5 30B 3-bit LayerFit (esta ficha) | Muse-Glimmer 1.5 30B 4-bit LayerFit | Muse-Glimmer 1.5 30B 8-bit |
|---|---|---|---|
| Parametros | 30B (denso) | 30B (denso) | 30B (denso) |
| Contexto | 1M tokens | 1M tokens | 1M tokens |
| Tamano | 13,9 GB | 17,4 GB | 33,4 GB |
| Fidelidad (mismo token, respuestas) | 88,2 % | 94,0 % | 99,1 % |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Memoria recomendada | 24 GB de memoria unificada | 32 GB | 64 GB o superior |

No se dispone de datos en la información proporcionada para comparar con modelos de otros fabricantes de tamaño similar.

## Limitaciones y advertencias
- La cuantización a 3 bits produce la mayor pérdida de fidelidad de la línea LayerFit (KL de 0,137 en respuestas, 0,220 en documentos; 80,7 % de acuerdo en documentos), por lo que puede degradar tareas sensibles a matices.
- El rendimiento mejorado en GSM8K (195/200) es anecdótico con 200 preguntas y no garantiza superioridad general; no hay datos de MMLU ni HumanEval.
- La licencia declarada es Apache 2.0, pero se trata de una cuantización creada por un tercero (netprojects); conviene verificar las condiciones del modelo base antes de uso comercial.
- No se declaran idiomas soportados; no hay información que garantice calidad en español ni en otros idiomas.
- Los benchmarks son de fidelidad del siguiente token y no valen para medir razonamiento de varios pasos, llamadas a herramientas ni calidad de visión.
- El formato es exclusivo de MLX, lo que limita su despliegue a Apple Silicon; para servidores de otra plataforma habría que recurrir a otros formatos.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; la model card no documenta evaluación de sesgos.
- No se describen requisitos de licencia para uso comercial más allá de la licencia declarada.

## Enlaces
- Página de Hugging Face del modelo: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de la receta LayerFit: https://github.com/internet-projects/layerfit
- Archivos GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Índice de builds para Mac del autor: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
