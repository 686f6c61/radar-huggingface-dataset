# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo denso Muse-Glimmer-1.5-30B de Meta, publicada por netprojects y orientada a Macs con Apple Silicon. El modelo base está diseñado para código y tareas de agente, con razonamiento de esfuerzo ajustable y una ventana de contexto de hasta 1 millón de tokens. Esta build mantiene la entrada de imagen y el tool calling, y emplea la receta propietaria LayerFit v3 para acercar el resultado a los pesos originales.

LayerFit v3 ajusta el rango de redondeo de cada grupo de pesos según la importancia de cada entrada en texto de muestra y después reentrena las escalas de los pesos redondeados frente a las respuestas del modelo original. Frente a una conversión 4-bit convencional, reduce la divergencia KL en documentos de 0,142 a 0,086. El encoder de visión conserva los pesos 4-bit y 8-bit propios de Meta sin modificar, y la build es MLX estándar, sin runtime personalizado.

La relevancia práctica está en ejecutar un modelo de 30B con visión y tool calling en equipos de 32 GB de memoria unificada, con una degradación medida y documentada respecto al modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo denso; arquitectura interna no detallada en la información disponible |
| Parametros totales | 30B (según el nombre y la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4-bit LayerFit v3 (pesos de lenguaje); encoder de visión en 4-bit y 8-bit propios de Meta |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros, con una ventana de contexto de 1M tokens y capacidad de entrada de imagen, según la información disponible. No se detalla en la model card la composición del dataset de entrenamiento, el número de tokens ni si hubo etapas de RLHF o DPO. Tampoco se describen innovaciones de arquitectura como atención lineal o decodificación especulativa.

La cuantización sí está documentada: LayerFit v3 busca, para cada grupo de pesos, el rango de redondeo que minimiza el impacto de la cuantización usando la importancia de cada entrada sobre texto de muestra; posteriormente ajusta las escalas de los pesos redondeados para alinearse con las respuestas del modelo original. En esta build concreta, todos los pesos de lenguaje usan 4 bits, mientras que el encoder de visión mantiene los pesos 4-bit y 8-bit de Meta intactos.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable (degradación controlada del nivel de pensamiento).
- Entrada de imagen (pipeline image-text-to-text) mediante el encoder de visión.
- Tool calling / function calling, integrable en pipelines de agente.
- Tareas de código y trabajo agéntico, para los que el modelo base está optimizado.
- Conversación multi-turno con contexto de hasta 1M tokens.
- Ejecución local en Apple Silicon mediante MLX, sin runtime personalizado.
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Autocompletado y agentes de código en entornos locales de desarrollo: el modelo soporta tool calling y tiene contexto de 1M tokens, lo que permite cargar repositorios completos y razonar sobre múltiples ficheros en una sola sesión.
- Asistente de terminal y automatización de tareas con funciones controladas: el tool calling permite exponer scripts, APIs o comandos y dejar que el modelo decida secuencias de pasos.
- Análisis de capturas de pantalla y documentación en imagen dentro de un flujo de desarrollo: la entrada de imagen permite describir errores de interfaz o extraer información de diagramas y diagramas de arquitectura.
- Investigación con documentación extensa: los 1M tokens de contexto hacen viable cargar manuales o papers completos y hacer preguntas sobre ellos en una sola pasada.
- Atención al cliente sobre Macs con 32 GB: permite ejecutar un modelo de 30B con visión y tool calling en local, útil para entornos con requisitos de privacidad o sin acceso a la nube.
- Resolución de problemas matemáticos paso a paso: la model card documenta un resultado de 193/200 preguntas del GSM8K en esta build, lo que la hace adecuada para tareas de cálculo con verificación manual.
- Generación y edición de contenido multimodal en Mac: los pesos de visión están preservados, así que se puede combinar texto e imágenes en la misma conversación.

## Benchmarks y rendimiento

La model card incluye resultados propios de esta build comparados con otras cuantizaciones del mismo modelo. La siguiente tabla recoge los datos disponibles para builds MLX del mismo autor (GSM8K con 200 preguntas, coincidencia de siguiente token y KL sobre respuestas propias y documentos).

| Build | Tamaño | Siguiente token (respuestas propias) | Siguiente token (documentos) | KL (respuestas) | KL (documentos) | GSM8K (200) |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1% | 97,1% | 0,001 | 0,011 | 193/200 |
| 6-bit LayerFit | 24,3 GB | 98,1% | 95,4% | 0,004 | 0,021 | 193/200 |
| 5-bit LayerFit | 20,9 GB | 97,1% | 92,9% | 0,009 | 0,042 | 193/200 |
| 4-bit LayerFit (esta build) | 17,4 GB | 94,0% | 88,4% | 0,037 | 0,086 | 193/200 |
| 4-bit Meta INT4 | 16,5 GB | 93,3% | 84,4% | 0,053 | 0,133 | 194/200 |
| 3-bit LayerFit | 13,9 GB | 88,2% | 80,7% | 0,137 | 0,220 | 195/200 |

No hay resultados publicados de MMLU, HumanEval u otros benchmarks estándar en la información disponible. La model card indica que cualquier build LayerFit es más fiel al modelo de precisión completa que una conversión 4-bit convencional.

## Requisitos de hardware

- Memoria estimada para esta build: 17,4 GB de descarga y 18,8 GB de pico de memoria observado en los ensayos del autor.
- Equipo objetivo según la model card: Mac con Apple Silicon de 32 GB (el autor la sitúa como la build para 32 GB).
- GPUs NVIDIA (A100, H100, RTX 4090) no aplican a esta build; el modelo está formateado para MLX y Apple Silicon.
- Para equipos con NVIDIA se enlaza desde la model card una versión GGUF del modelo base, pensada para llama.cpp.
- Opciones de despliegue: MLX y MLX-VLM (entrada de imagen); las builds solo texto se ejecutan con mlx-lm. No hay despliegue vLLM ni TGI documentado para esta build.
- Latencia y throughput: no disponibles; el autor no publica medidas.

## Comparativa con modelos similares

| Alternativa (mismo modelo base, build del autor) | Tamaño | Pico de memoria | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| 4-bit LayerFit (esta build) | 17,4 GB | 18,8 GB | 1M tokens | Apache-2.0 | Visión y tool calling activos |
| 4-bit Meta INT4 | 16,5 GB | 17,9 GB | 1M tokens | Apache-2.0 | Menos fiel (KL documentos 0,133) |
| 3-bit LayerFit | 13,9 GB | 15,3 GB | 1M tokens | Apache-2.0 | Para Macs de 24 GB; KL 0,220 |
| 5-bit LayerFit | 20,9 GB | 22,1 GB | 1M tokens | Apache-2.0 | Para Macs de 36 GB; KL 0,042 |
| 8-bit | 33,4 GB | 34,6 GB | 1M tokens | Apache-2.0 | Para Macs de 64 GB o más |
| 2-bit LayerFit TCQ (solo texto) | 7,5 GB | 9,1 GB | 1M tokens | Apache-2.0 | Para Macs de 16 GB; requiere --trust-remote-code |

No se dispone de comparativas con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Cuantización 4-bit: la coincidencia de siguiente token baja al 94,0% en respuestas y al 88,4% en documentos, con KL de 0,086 en documentos; para tareas sensibles conviene usar 5 o 6 bits.
- El encoder de visión mantiene pesos 4-bit y 8-bit de Meta; la fidelidad de la entrada de imagen depende de esos pesos, no de LayerFit.
- Licencia Apache-2.0: permite uso comercial, con las obligaciones habituales de atribución y de inclusión de la licencia.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización añade un pequeño margen de error que puede acumularse en conversaciones largas.
- Contexto de 1M tokens: los requisitos de memoria y latencia crecen con la longitud real de la ventana; no hay medidas publicadas para longitudes extremas.
- Idiomas soportados no documentados: no se puede asegurar calidad en castellano u otras lenguas sin verificación propia.
- Build orientada a MLX y Apple Silicon: no es portable a GPUs NVIDIA sin conversión previa (el autor publica una versión GGUF aparte).
- La receta LayerFit es una receta propietaria de NetProjects; el código está en GitHub, pero no se documenta la equivalencia exacta con la conversión de Meta.
- Algunas builds del autor (las TCQ) requieren `--trust-remote-code`; esta build 4-bit no lo necesita según la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de LayerFit: https://github.com/internet-projects/layerfit
- Build GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Builds 3-bit, 5-bit, 6-bit y 8-bit: enlazadas desde la model card del repositorio principal
- Otros modelos para Mac del mismo autor: https://huggingface.co/netprojects
