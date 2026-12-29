# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit es una compilación cuantizada a 5 bits del modelo Muse-Glimmer-1.5-30B de Meta, empaquetada en formato MLX para su ejecución en Macs con Apple Silicon. El trabajo lo firma el usuario netprojects, que aplica su receta propia de cuantización denominada LayerFit v3, un método que busca el mejor rango de redondeo por grupo de pesos según la importancia de cada entrada y comprueba si conviene asignar más bits a determinadas capas. El resultado es un repositorio de 20,9 GB (frente a los 33,4 GB de la versión 8-bit) orientado a equipos con al menos 36 GB de memoria unificada.

El modelo base es denso, de 30.000 millones de parámetros, diseñado por Meta para tareas de programación y agentes. Admite razonamiento con esfuerzo ajustable y una ventana de contexto de 1 millón de tokens. La compilación conserva las capacidades multimodales originales (entrada de imagen y texto) y el soporte de tool calling, gracias a que el codificador de visión mantiene los pesos INT4 e INT8 de Meta sin modificar y se carga bajo demanda a través de un módulo complementario de 1,7 GB.

Su relevancia radica en que permite ejecutar localmente un modelo de 30B con visión y tool calling en un portátil Apple Silicon sin servidores externos, con una degradación medida de calidad moderada: el 97,1 % de coincidencia en el siguiente token sobre respuestas propias del modelo y una divergencia KL de 0,042 en documentos frente al modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con codificador de visión (basado en Muse-Glimmer-1.5-30B); empaquetado MLX |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 de tokens (según model card) |
| Tipos de cuantizacion | 5 bits (LayerFit v3) en el cuerpo del modelo; codificador de visión con pesos INT4/INT8 de Meta |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); el autor ofrece además conversiones GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo subyacente, Muse-Glimmer-1.5-30B, es un transformer denso de 30.000 millones de parámetros desarrollado por Meta para cargas de trabajo de programación y agentes, con razonamiento de esfuerzo configurable y contexto de 1 millón de tokens. Se incluye un codificador de visión que habilita la modalidad image-text-to-text. No hay información disponible en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición de los datos ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación principal de esta release es LayerFit v3, la receta de cuantización de netprojects. Busca el rango de redondeo óptimo de cada grupo de pesos evaluando la importancia de sus entradas sobre texto de muestra, aplica el redondeo y comprueba si asignar más bits a ciertas capas mejora la fidelidad. En este modelo, la asignación uniforme de bits resultó óptima en 3 y 4 bits, de modo que la versión de 5 bits mantiene 5 bits en todas las capas. Según el autor, con el mismo tamaño de archivo la receta reduce la divergencia KL de 0,057 a 0,042 en documentos respecto al redondeo independiente de cada peso. El build es MLX estándar y no requiere runtime personalizado; el codificador de visión conserva los pesos cuantizados originales de Meta.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable.
- Programación y asistencia de código, según el propósito declarado del modelo base.
- Comprensión de imágenes (entrada image-text-to-text) mediante el codificador de visión, operativo en MLX-VLM con el add-on de visión.
- Soporte de tool calling y function calling.
- Flujos de agentes y razonamiento multi-paso.
- Capacidades multilingües: no disponible (no se especifican idiomas en la documentación).
- Ejecución local en Apple Silicon con MLX y MLX-VLM.

## Casos de uso

- Asistente de programación local en un Mac Studio o MacBook Pro: con 5-bit y 20,9 GB de repositorio, cabe en equipos de 36 GB o más y permite autocompletado y refactorización de código sin conexión, manteniendo los pesos y el historial dentro del equipo.
- Agente de automatización con herramientas: el soporte de tool calling y de razonamiento multi-paso permite encadenar llamadas a scripts, APIs o ficheros locales en tareas tipo corrección de bugs guiada por tests.
- Análisis de documentos extensos: la ventana de 1 millón de tokens del modelo base permite resumir informes o repositorios completos en una sola pasada, aunque la precisión decae con cuantizaciones bajas (88 % de coincidencia en documentos en 4-bit frente al 92,9 % en 5-bit).
- Asistencia multimodal on-device: abriendo MLX-VLM con el add-on de visión, el modelo puede describir capturas de pantalla, diagramas o errores de consola para depuración guiada.
- Prototipado de aplicaciones MLX en macOS: al ser un build MLX estándar sin runtime personalizado, sirve como banco de pruebas para pipelines de inferencia locales con el framework de Apple.
- Investigación sobre cuantización: las métricas KL, coincidencia de siguiente token y GSM8K publicadas convierten este repositorio en una referencia reproducible para estudiar el compromiso entre tamaño y fidelidad.
- Evaluación matemática en local: los datos de GSM8K (193/200 en esta build) permiten usar el modelo como referencia local de razonamiento matemático en entornos sin GPU NVIDIA.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización y GSM8K comparadas con el modelo base en BF16 y con otras builds del mismo modelo. No se han publicado resultados de benchmarks externos (MMLU, HumanEval) en la información disponible.

| Build | Tamano | Coincidencia siguiente token (respuestas propias) | Coincidencia siguiente token (documentos) | KL (respuestas propias) | KL (documentos) | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,001 | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,004 | 0,021 | 193/200 | 25,6 GB |
| **5-bit LayerFit (esta build)** | **20,9 GB** | **97,1 %** | **92,9 %** | **0,009** | **0,042** | **193/200** | **22,1 GB** |
| 4-bit LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,037 | 0,086 | 193/200 | 18,8 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % | 91,3 % | 0,019 | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit | 13,9 GB | 88,2 % | 80,7 % | 0,137 | 0,220 | 195/200 | 15,3 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,260 | 0,322 | 187/200 | 10,6 GB |

Todas las comparaciones son frente al modelo BF16 de Meta. Las mediciones se hicieron en un MacBook Pro M5 Max de 128 GB entre el 19 y el 21 de diciembre de 2026. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada: el autor recomienda esta build para Macs de 36 GB; la memoria pico medida es de 22,1 GB.
- Modelos Apple Silicon: MacBook Pro M5 Max (128 GB) es el hardware de las mediciones publicadas; no hay datos de latencia o throughput para chips M1, M2, M3 ni M4 en la documentación.
- ¿Cabe en GPU de consumo? No está pensado para GPU NVIDIA ni tarjetas dedicadas; el formato MLX es específico de Apple Silicon. En Mac consumer, cuaja en modelos de 36 GB o superiores; para 16-32 GB el autor remite a builds de 2-bit a 4-bit.
- Opciones de despliegue: MLX y MLX-VLM para texto, imágenes y tool calling; existen conversiones GGUF para llama.cpp en el repositorio Muse-Glimmer-1.5-30B-GGUF de netprojects. Las builds TCQ y las variantes text-only requieren `--trust-remote-code`.
- Latencia y throughput: no disponible en la información proporcionada. Los tests no reportan tokens por segundo.
- El add-on de visión (1,7 GB) se descarga y carga al enviar la primera imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamaño | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit | 30B denso | 1M | MLX safetensors, 20,9 GB | 97,1 % match en respuestas propias; GSM8K 193/200 | Apache 2.0 | Hugging Face, 382 descargas, 16 likes |
| Muse-Glimmer-1.5-30B-MLX-8bit | 30B denso | 1M | MLX, 33,4 GB | 99,1 % match; GSM8K 193/200 | Apache 2.0 | HF (netprojects) |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit | 30B denso | 1M | MLX, 17,4 GB | 94,0 % match; GSM8K 193/200 | Apache 2.0 | HF (netprojects) |
| Muse-Glimmer-1.5-30B-GGUF | 30B denso | 1M | GGUF | No disponible | Apache 2.0 | HF (netprojects) |

Comparativas con modelos de otras familias (p. ej. Llama o Mistral) en el mismo tamaño: no disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 5 bits introduce pérdida de fidelidad: 97,1 % de coincidencia y KL de 0,042 en documentos frente al modelo BF16; en tareas sensibles a la precisión conviene comparar con la build de 6 u 8 bits.
- Riesgo de alucinación: inherente a este tipo de modelos; la model card no reporta tasas específicas.
- Idiomas soportados: no se especifican; no hay garantía de rendimiento multilingüe más allá del idioma de entrenamiento del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el modelo base de Meta mantenga la misma licencia; la documentación indica únicamente apache-2.0 como licencia del repositorio cuantizado.
- Dependencia de MLX: el formato es exclusivo de Apple Silicon; para NVIDIA, AMD o servidores Linux hay que usar las conversiones GGUF o el modelo base original.
- Build en descarga: las variantes TCQ, las text-only y las que incluyen visión bajo demanda requieren el flag `--trust-remote-code`, lo que implica ejecutar código del repositorio.
- La memoria pico de 22,1 GB deja margen reducido en equipos de 36 GB si se combinan otras aplicaciones.
- Contenido generado por IA: al ser un modelo base más cuantización, puede reproducir sesgos de los datos de entrenamiento; no hay análisis publicados de sesgos específicos.
- LayerFit™ es marca registrada de NetProjects; la receta se publica en su repositorio de GitHub, pero la marca tiene implicaciones en caso de uso derivado.

## Enlaces

- [Repositorio Hugging Face de esta build](https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit)
- [Modelo base Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Repositorio de la receta LayerFit](https://github.com/internet-projects/layerfit)
- [Build 6-bit LayerFit](https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit)
- [Build 4-bit LayerFit](https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit)
- [Build 3-bit LayerFit](https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit)
- [Build 8-bit](https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit)
- [Conversiones GGUF para llama.cpp](https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF)
- [Add-on de visión (1,7 GB)](https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX)
- [Perfil de netprojects en Hugging Face](https://huggingface.co/netprojects)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
