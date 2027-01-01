# zeekay/zen-designer-gguf

## Resumen
Zen Designer 235B-A22B (GGUF) es la cuantización en formato GGUF del especialista en diseño y visión-lenguaje de 235B parámetros de la familia Zen LM, desarrollada conjuntamente por Hanzo AI, Inc. y Zoo Labs Foundation. Esta variante concreta (`zeekay/zen-designer-gguf`) es un fork de investigación personal de Zach Kelling (zeekay) derivado del repositorio canónico `zenlm/zen-designer-gguf`.

El modelo está orientado a comprensión visual local, OCR y flujos de trabajo de interfaz y diseño, y combina una arquitectura de mezcla de expertos (MoE) con capacidades multimodales (texto e imagen). Soporta ocho idiomas (inglés, chino, japonés, coreano, francés, alemán, español y portugués) y se distribuye bajo licencia Apache-2.0.

Su relevancia radica en que ofrece un checkpoint de 235B con ~22B parámetros activos en formato GGUF listo para ejecución local con runtimes de inferencia cuantizada, lo que reduce drásticamente los requisitos de VRAM frente al checkpoint completo. La variante está marcada como "abliterated", lo que implica que se han eliminado o atenuado mecanismos de rechazo, un factor importante a considerar en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), multimodal (texto e imagen) |
| Parámetros totales | 235.093.634.560 (~235B) |
| Parámetros activos | ~22B (según la denominación A22B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | Inglés, chino, japonés, coreano, francés, alemán, español, portugués |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de mezcla de expertos (MoE) con un total de ~235.000 millones de parámetros y ~22.000 millones activos por token, lo que permite un coste computacional por token equivalente a un modelo denso de ~22B pese al tamaño total. Incorpora capacidad multimodal para procesar texto e imágenes, y está especializado en tareas de OCR, comprensión de documentos y flujos de diseño e interfaz.

Esta variante es un finetune derivado de `zenlm/zen-designer-gguf` (relación `finetune` respecto al modelo base), con etiqueta "abliterated" que indica la eliminación de comportamientos de rechazo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Los checkpoints completos asociados se publican como Zen Designer 235B-A22B Instruct (generación de diseño) y Zen Designer 235B-A22B Thinking (razonamiento de diseño con plantilla de razonamiento dedicada).

## Capacidades
- Generación de texto y comprensión visual (visión-lenguaje multimodal).
- OCR y comprensión de documentos.
- Razonamiento y asistencia en flujos de diseño e interfaz.
- Capacidad multilingüe en ocho idiomas (en, zh, ja, ko, fr, de, es, pt).
- Conversación multi-turno (etiqueta `conversational`).
- Variante "abliterated" (sin mecanismos de rechazo, con las implicaciones que ello conlleva).
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documenta explícitamente en la información disponible el soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso
- Comprensión de capturas de pantalla y maquetas: el modelo puede analizar imágenes de interfaces para describir componentes, jerarquía visual y problemas de diseño, gracias a su capacidad multimodal.
- OCR de documentos: extracción de texto de imágenes y documentos escaneados, apoyándose en las etiquetas de OCR y document-understanding.
- Asistencia en revisión de diseño: análisis de propuestas visuales y generación de comentarios o alternativas textuales en un flujo de producto.
- Generación de código de interfaz a partir de imágenes: describir o reconstruir componentes de UI a partir de referencias visuales (para la generación completa de diseño, la model card remite al checkpoint Instruct).
- Atención al cliente multimodal: gestión de conversaciones donde el usuario adjunta capturas o documentos, con soporte multilingüe en ocho idiomas.
- Documentación técnica multilingüe: resumen y traducción de contenido visual o documental entre los idiomas soportados.
- Razonamiento de diseño: uso de la variante Thinking con plantilla de razonamiento dedicada para tareas que requieren pasos intermedios explícitos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. Con ~235B parámetros totales y ~22B activos, el peso en disco del repositorio es de 143,3 GB; la VRAM necesaria dependerá del nivel de cuantización GGUF elegido y del soporte de offloading de expertos del runtime.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del checkpoint, se requiere hardware de gama alta o entornos con memoria agregada para cargar los pesos cuantizados.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del modelo (143,3 GB de repo) excede la VRAM de las GPU de consumo habituales salvo con cuantizaciones agresivas y offloading a CPU/RAM.
- Opciones de despliegue: GGUF compatible con runtimes de inferencia cuantizada; la model card muestra el arranque mediante `hanzo model serve -m zeekay/zen-designer-gguf --port 36900` tras instalar con `curl -fsSL https://hanzo.sh | sh`. No se detallan otros runtimes específicos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zeekay/zen-designer-gguf (este) | ~235B totales / ~22B activos | No disponible | Apache-2.0 | GGUF en Hugging Face |
| zenlm/zen-designer-gguf (base canónico) | ~235B / ~22B activos | No disponible | Apache-2.0 | GGUF en Hugging Face |
| Zen Designer 235B-A22B Instruct | ~235B / ~22B activos | No disponible | Apache-2.0 | Checkpoint completo |
| Zen Designer 235B-A22B Thinking | ~235B / ~22B activos | No disponible | Apache-2.0 | Checkpoint completo |

No se dispone de datos de benchmarks ni de modelos externos comparables en la información proporcionada, por lo que la comparación se limita a las variantes de la propia familia Zen Designer.

## Limitaciones y advertencias
- La variante está marcada como "abliterated": se han atenuado los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o no alineado en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; especialmente relevante en OCR y comprensión de documentos, donde conviene validar la salida.
- Longitud de contexto no disponible, por lo que no se puede garantizar el manejo de entradas largas.
- Es un fork de investigación personal de zeekay, no el checkpoint canónico; conviene valorar el soporte y la trazabilidad frente a `zenlm/zen-designer-gguf`.
- Licencia Apache-2.0 permite uso comercial, pero deben revisarse los ficheros `LICENSE` y `NOTICE` del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y comunidad limitadas.
- El despliegue recomendado en la model card depende de la herramienta propietaria `hanzo.sh`.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/zeekay/zen-designer-gguf
- Repositorio base canónico: https://huggingface.co/zenlm/zen-designer-gguf
- Zen Designer 235B-A22B Instruct: https://huggingface.co/zenlm/zen-designer-235b-a22b-instruct
- Zen Designer 235B-A22B Thinking: https://huggingface.co/zenlm/zen-designer-235b-a22b-thinking
- Colección Zen Designer: https://huggingface.co/collections/zenlm/zen-designer-interfaces-and-visual-design
- Sitio Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog Zen LM: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- zeekay.io: https://zeekay.io
- blog.zeekay.io: https://blog.zeekay.io
- Instalador Hanzo: https://hanzo.sh
