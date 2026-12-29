# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit es una cuantización a 3 bits del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por netprojects y optimizada para Apple Silicon mediante la librería MLX. El modelo base es un transformer denso de 30.000 millones de parámetros orientado a programación y flujos agénticos, con ventana de contexto de 1M tokens y esfuerzo de razonamiento ajustable. Esta variante emplea la receta propietaria LayerFit v3, que busca el rango de redondeo de cada grupo de pesos según la importancia de las entradas de muestra y afina las escalas resultantes contra las respuestas del modelo original.

El resultado es un paquete de 13,9 GB que cabe en Macs con 24 GB de memoria unificada y mantiene operativa la entrada de imágenes y el tool calling. En las pruebas del autor sobre un MacBook Pro M5 Max, la cuantización LayerFit a 3 bits mantiene el mismo próximo token que el modelo de referencia en el 88,2 % de los casos sobre respuestas propias y el 80,7 % sobre documentos, con una KL de 0,137 y 0,220 respectivamente, frente a 0,330 de KL en documentos al redondear cada peso de forma independiente al mismo tamaño.

La relevancia actual radica en que permite ejecutar localmente un modelo de 30B con capacidades de visión y agentes en hardware de consumo de Apple, sin runtime personalizado (MLX estándar) y con licencia Apache 2.0. El encoder de visión conserva los pesos originales de Meta en 4 y 8 bits sin modificar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B) |
| Parámetros totales | 30B (modelo base; recuento sin verificar) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | 3 bits LayerFit v3 (pesos del LLM); encoder de visión en 4 y 8 bits originales de Meta |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); disponible versión GGUF separada para llama.cpp |

| Parámetro adicional | Valor |
|---|---|
| Librería | mlx (mlx-vlm para imagen) |
| Pipeline | image-text-to-text |
| Tamaño del repo | 27,8 GB |
| Descarga de este build | 13,9 GB |
| Memoria pico medida | 15,3 GB (M5 Max, 128 GB) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Relación con el base | quantized |
| Fecha de creación | 2026-12-19 |
| Última actualización | 2026-12-28 |
| Descargas / likes | 1.393 / 14 |

## Arquitectura y entrenamiento

El modelo subyacente, Muse-Glimmer-1.5-30B, es un transformer denso de 30B parámetros diseñado para código y trabajo agéntico, con esfuerzo de razonamiento configurable y contexto de 1M tokens. No hay información en la model card sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La aportación específica de este repositorio es LayerFit v3, una receta de cuantización de netprojects (código en github.com/internet-projects/layerfit). El procedimiento busca el rango de redondeo de cada grupo de pesos ponderando la importancia de cada entrada en texto de muestra, aplica el redondeo y después ajusta las escalas de los pesos redondeados frente a las respuestas del modelo original. Todas las capas usan 3 bits según el archivo `layerfit-recipe.json`. Frente al redondeo independiente peso a peso al mismo tamaño, el autor reporta una reducción de KL en documentos de 0,330 a 0,220. El encoder de visión no se recuantiza: mantiene los pesos 4 y 8 bits de Meta. La build es MLX estándar y no requiere runtime personalizado.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable (niveles de razonamiento configurables según el autor).
- Generación y asistencia de código, tarea principal declarada del modelo base.
- Comprensión de imagen: pipeline image-text-to-text, con encoder de visión en 4/8 bits y carga bajo MLX-VLM.
- Tool calling / function calling: el autor indica explícitamente que las llamadas a herramientas funcionan en esta build.
- Trabajo agéntico y razonamiento multi-paso orientado a programación ("coding and agent work").
- Contexto de 1M tokens para documentos largos y conversaciones extensas.
- Multilingüe: no disponible en la información proporcionada.
- No se mencionan capacidades de audio, vídeo ni modo «thinking» explícito con etiquetas dedicadas.

## Casos de uso

- Asistente de programación local en macOS: con 1M de tokens de contexto puede cargar repositorios completos o varios módulos a la vez y responder preguntas de refactorización sin fragmentar el contexto; sus 15,3 GB de memoria pico permiten ejecutarlo en un Mac de 24 GB.
- Agente de automatización de tareas sobre APIs: su soporte de tool calling y de razonamiento multi-paso permite orquestar llamadas encadenadas (leer un ticket, consultar un sistema, escribir un parche) en ejecución local sin enviar datos a la nube.
- Análisis de capturas y diagramas técnicos: al conservar el encoder de visión original, puede describir arquitecturas, leer mensajes de error en pantallazos o extraer información de diagramas dentro de un flujo de desarrollo.
- Documentación técnica de gran volumen: el contexto de 1M tokens permite resumir o responder sobre manuales, expedientes o logs extensos en una sola pasada.
- Prototipado de agentes con privacidad estricta: al ser Apache 2.0 y ejecutarse íntegramente en el Mac, es adecuado para entornos donde el código o los documentos no pueden salir del dispositivo.
- Evaluación y benchmarks de cuantización: el repositorio incluye comparativas de KL y tasa de coincidencia de próximo token entre builds (2 a 8 bits), útil para investigar el compromiso precisión/memoria en Apple Silicon.
- Alternativa con menor huella: para equipos Mac de 16 GB, el autor enlaza builds TCQ de 2 bits (texto solo, 7,5 GB, requieren `--trust-remote-code`).

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el autor para comparar builds de cuantización del mismo modelo base (medidos en un MacBook Pro M5 Max de 128 GB, del 19 al 21 de diciembre de 2026). Todas las comparativas son frente a la release BF16 de Meta.

| Build | Tamaño | Coincidencia próximo token (respuestas propias) | Coincidencia próximo token (documentos) | KL (respuestas) | KL (documentos) | GSM8K (200) | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,001 | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,004 | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,009 | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,037 | 0,086 | 193/200 | 18,8 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % | 91,3 % | 0,019 | 0,061 | 194/200 | 18,2 GB |
| 3,5-bit LayerFit TCQ | 14,3 GB | 94,2 % | 88,2 % | 0,036 | 0,088 | 192/200 | 16,3 GB |
| **3-bit LayerFit (esta build)** | **13,9 GB** | **88,2 %** | **80,7 %** | **0,137** | **0,220** | **195/200** | **15,3 GB** |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5 % | 85,6 % | 0,066 | 0,129 | 192/200 | 14,2 GB |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0 % | 81,3 % | 0,131 | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,260 | 0,322 | 187/200 | 10,6 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible; GSM8K solo aparece como métrica comparativa entre builds del propio repositorio.

## Requisitos de hardware

- Memoria pico medida para esta build: 15,3 GB en las pruebas del autor; el autor recomienda un Mac de 24 GB para esta build de 3 bits.
- Hardware de destino: Apple Silicon exclusivamente (mlx / mlx-vlm). No está pensada para GPU NVIDIA o AMD.
- Equipos de referencia con builds alternativas del mismo repositorio: 16 GB → 2-bit TCQ texto-solo (7,5 GB, requiere `--trust-remote-code`); 32 GB → 4-bit LayerFit (17,4 GB); 36 GB → 5-bit (20,9 GB); 48 GB → 6-bit (24,3 GB); 64 GB o más → 8-bit (33,4 GB).
- Cabe en GPU de consumo Apple: sí, en Macs desde 24 GB de memoria unificada con esta build.
- Opciones de despliegue: MLX-VLM para imagen y tool calls; mlx-lm para las builds solo-texto; para llama.cpp existe una conversión GGUF enlazada por el autor (Muse-Glimmer-1.5-30B-GGUF).
- Para imágenes en builds solo-texto, se descarga y carga un complemento de visión (1,7 GB) al enviar la primera imagen.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo / build | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit (esta build) | 30B, 3 bits (~13,9 GB) | 1M tokens | Apache 2.0 | HF, Apple Silicon / MLX | Coincidencia de próximo token 88,2 % / 80,7 %; memoria pico 15,3 GB |
| Muse-Glimmer-1.5-30B-MLX-8bit (mismo autor) | 30B, 8 bits (33,4 GB) | 1M tokens | Apache 2.0 | HF, Apple Silicon / MLX | Prácticamente sin pérdida (KL 0,001/0,011), requiere 64 GB o más |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit (mismo autor) | 30B, 3 bits TCQ (12,7 GB) | 1M tokens | Apache 2.0 | HF, requiere `--trust-remote-code` | Mejor fidelidad que esta build (92,5 % / 85,6 %) a menor tamaño, con requisito de código remoto |
| Muse-Glimmer-1.5-30B-MLX-4bit con pesos INT4 de Meta (mismo autor) | 30B, 4 bits (16,5 GB) | 1M tokens | Apache 2.0 | HF, Apple Silicon / MLX | Alternativa descatalogada por el autor en favor de LayerFit; coincidencia 93,3 % / 84,4 % |
| Modelos de otros fabricantes de 30B con visión | No disponible | No disponible | No disponible | No disponible | No hay datos de comparación en la información proporcionada |

Nota: la principal alternativa real a esta build es la variante TCQ de 3 bits del mismo repositorio, que ofrece mejor fidelidad (KL 0,066/0,129 frente a 0,137/0,220) y menor tamaño a cambio de requerir `--trust-remote-code`. Las comparaciones son siempre dentro de la familia Muse-Glimmer 1.5.

## Limitaciones y advertencias

- Pérdida de fidelidad apreciable: con 3 bits se conserva el mismo próximo token en el 88,2 % de casos en respuestas propias y solo el 80,7 % en documentos, con KL en documentos de 0,220; para tareas sensibles a la precisión conviene subir a 4 bits o más.
- La comparativa de GSM8K no discrimina entre builds (192-195/200 en todos), por lo que no debe usarse para justificar que 3 bits es equivalente al modelo completo en razonamiento.
- Riesgo de alucinación inherente a un modelo de 30B cuantizado a baja precisión; no se han publicado evaluaciones de seguridad ni de sesgos.
- Idiomas soportados: no disponibles; no hay evidencia en la ficha de que el castellano esté optimizado o verificado en esta cuantización.
- Exclusivo de Apple Silicon (MLX); fuera de macOS se necesita una conversión alternativa, como los GGUF publicados por el autor.
- Las builds TCQ y las versiones solo-texto requieren `--trust-remote-code`, lo que implica ejecutar código del repositorio; esta build de 3 bits LayerFit, según el autor, no lo necesita.
- Recuento de parámetros sin verificar según los metadatos de Hugging Face; los tamaños de descarga y la memoria pico son los datos fiables.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos; no se indican restricciones adicionales, pero conviene revisar las condiciones del modelo base de Meta.
- Las métricas de rendimiento proceden del propio autor y de un único entorno (MacBook Pro M5 Max de 128 GB); no hay réplica independiente.
- «LayerFit» es una marca registrada de NetProjects según la model card; la técnica está publicada en GitHub, pero la marca tiene implicaciones legales si se reutiliza el nombre.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Receta LayerFit (código): https://github.com/internet-projects/layerfit
- Build 2-bit LayerFit TCQ texto-solo (16 GB de memoria): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 3,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3.5bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Build 2,5-bit LayerFit TCQ texto-solo: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 4-bit con pesos INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Complemento de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Perfil del autor con el resto de builds: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
