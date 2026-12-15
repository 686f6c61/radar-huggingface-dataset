# sebekblessing/klein-qnn-8elite

## Resumen

`sebekblessing/klein-qnn-8elite` es una conversión para móvil del modelo de generación y edición de imágenes FLUX.2 [klein] 4B, compilada como binarios de contexto QNN para la unidad neuronal Hexagon v79 del Snapdragon 8 Elite (por ejemplo, iQOO 13). El autor, sebekblessing, publica los pesos convertidos a ONNX, cuantizados y compilados para ejecutarse en la NPU del teléfono, de modo que el dispositivo puede generar imágenes de 512x512 en 4 pasos y editar una imagen a partir de una instrucción.

El paquete incluye el lector de prompts basado en Qwen3-4B (`text0.bin` a `text2.bin`, `klein_qwen_q8.raw`, `qwen_tokenizer.json`), el modelo de dibujo (`part0.bin` a `part3.bin`) y el codificador/decodificador de imágenes taef2 (`enc.bin`, `dec.bin`), además de un `manifest.json` con tamaños y hashes SHA-256 para la descarga desde la aplicación. El repositorio ocupa 5,0 GB y se distribuye bajo licencia Apache 2.0.

Es relevante porque demuestra la viabilidad de ejecutar un modelo de difusión de 4B parámetros en la NPU de un SoC móvil de gama alta, con cuantización y compilación específicas para Hexagon, lo que abre la puerta a generación y edición de imágenes totalmente locales en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión text-to-image (FLUX.2 [klein] 4B) convertido a ONNX y compilado como binarios de contexto QNN para Hexagon v79; incluye lector de prompts Qwen3-4B y codec de imágenes taef2 |
| Parametros totales | 4B (modelo base FLUX.2 [klein] 4B); el lector de prompts Qwen3-4B se añade aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización QNN (el prompt reader usa `klein_qwen_q8.raw`, indicando cuantización de 8 bits); no se detallan otros esquemas |
| Idiomas soportados | no disponible (el prompt reader es Qwen3-4B, multilingüe, pero la model card no lo especifica) |
| Licencia | Apache 2.0 (FLUX.2 [klein] 4B y Qwen3-4B); taef2 bajo MIT |
| Formato de pesos | Binarios de contexto QNN (`.bin`), ONNX intermedio, `klein_qwen_q8.raw`, `qwen_tokenizer.json`, `manifest.json` |

## Arquitectura y entrenamiento

El modelo base es FLUX.2 [klein] 4B, un modelo de difusión text-to-image de 4B parámetros desarrollado por Black Forest Labs. En esta conversión, los pesos se transformaron a ONNX, se cuantizaron y se compilaron como binarios de contexto QNN para la unidad neuronal Hexagon v79 del Snapdragon 8 Elite. La tubería se divide en tres componentes: un lector de prompts Qwen3-4B (cuantizado a 8 bits en `klein_qwen_q8.raw`), el modelo de dibujo repartido en cuatro particiones (`part0.bin` a `part3.bin`) y el codec de imágenes taef2 (`enc.bin`, `dec.bin`) de madebyollin.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original. La model card advierte de que, al haberse cuantizado y compilado para la NPU, las imágenes generadas pueden diferir ligeramente de las del modelo original.

## Capacidades

- Generación de imágenes text-to-image a 512x512 píxeles en 4 pasos de muestreo.
- Edición de imágenes a partir de una instrucción en lenguaje natural.
- Lectura de prompts mediante un codificador Qwen3-4B cuantizado a 8 bits.
- Codificación y decodificación de imágenes mediante el codec taef2.
- Ejecución local en la NPU Hexagon v79 del Snapdragon 8 Elite.
- Integración con la aplicación Anima para Android, que descarga los archivos automáticamente usando `manifest.json`.
- No se documentan capacidades de tool calling, agentes, visión de entrada ni modo de razonamiento.

## Casos de uso

- Generación de imágenes en el dispositivo: el modelo produce imágenes de 512x512 en 4 pasos directamente en la NPU del teléfono, sin conexión a la nube, lo que permite crear ilustraciones o avatares en local con baja latencia.
- Edición de fotos por instrucción: el usuario puede modificar una imagen existente describiendo el cambio en lenguaje natural, aprovechando la capacidad de image-editing del modelo base.
- Aplicaciones de privacidad: al ejecutarse íntegramente en el dispositivo, las imágenes del usuario no salen del teléfono, lo que resulta adecuado para edición de fotos personales o sensibles.
- Prototipado de apps móviles de IA generativa: los desarrolladores pueden integrar los binarios QNN en aplicaciones Android mediante el manifest y los scripts de `build/`, usando el Snapdragon 8 Elite como plataforma de pruebas.
- Demostraciones de inferencia en NPU: sirve como referencia para evaluar el rendimiento de modelos de difusión de 4B en Hexagon v79 y comparar con ejecuciones en CPU o GPU.
- Creación de contenido para redes sociales: generación rápida de imágenes cuadradas de 512x512 para publicaciones, con la ventaja de funcionar sin red.
- Investigación en cuantización y compilación QNN: el repositorio incluye los scripts de conversión a ONNX y compilación, útiles para estudiar el impacto de la cuantización en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Snapdragon 8 Elite con unidad neuronal Hexagon v79 (por ejemplo, iQOO 13).
- VRAM/RAM estimada: el repositorio ocupa 5,0 GB, por lo que se requiere espacio de almacenamiento y memoria del orden de varios GB en el dispositivo; no se detalla el consumo exacto en inferencia.
- GPU recomendadas: no aplica; el modelo está compilado para la NPU Hexagon v79, no para GPU de escritorio.
- Cabe en consumer GPU: no disponible; los binarios QNN son específicos de Hexagon v79 y no están pensados para GPU de consumo.
- Opciones de despliegue: aplicación Anima para Android (descarga automática mediante `manifest.json`); los scripts de compilación están en `build/` del repositorio.
- Latencia y throughput: no disponibles; la model card indica 4 pasos de muestreo para 512x512, pero no ofrece tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FLUX.2 [klein] 4B (original) | 4B | no disponible | Apache 2.0 | Hugging Face (black-forest-labs) | Modelo base sin compilar para NPU; ejecución en GPU/CPU |
| klein-qnn-8elite (este) | 4B + Qwen3-4B | no disponible | Apache 2.0 | Hugging Face (sebekblessing) | Compilado para Hexagon v79 del Snapdragon 8 Elite |
| taef2 (codec) | no disponible | no disponible | MIT | Hugging Face (madebyollin) | Codec de imágenes usado por este paquete |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización y compilación para QNN pueden provocar diferencias en las imágenes generadas respecto al modelo original, según advierte la model card.
- El modelo está compilado específicamente para la unidad Hexagon v79 del Snapdragon 8 Elite; no funcionará en otros SoC o versiones de Hexagon sin recompilación.
- No se especifican los idiomas soportados ni la longitud de contexto del lector de prompts.
- No hay benchmarks publicados que permitan evaluar la calidad de salida frente al modelo original.
- Riesgo de sesgos y alucinaciones visuales inherente a los modelos de difusión; no se documentan análisis específicos.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse también las licencias de los componentes: Qwen3-4B (Apache 2.0) y taef2 (MIT).
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.
- No se documentan requisitos exactos de memoria en el dispositivo durante la inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sebekblessing/klein-qnn-8elite
- Modelo base FLUX.2 [klein] 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Aplicación Anima para Android: https://github.com/adiirfan/anima-android
- Scripts de compilación: `build/README.md` dentro del repositorio
- Codec taef2 (madebyollin): no disponible en la información proporcionada
