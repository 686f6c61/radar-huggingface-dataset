# yoinked/wan-22-experiments

## Resumen

`yoinked/wan-22-experiments` es un repositorio de experimentos publicado por el usuario `yoinked` el 19 de octubre de 2025, con pesos en formato safetensors y licencia MIT. Su nombre y la estructura del propio repositorio (un directorio raíz con pruebas de "wan22" y una carpeta `not-wan` con pruebas de "z-image") sugieren que se trata de una colección de checkpoints derivados o adaptados sobre la familia de modelos Wan 2.2, orientada a generar imágenes y vídeo, y no de un modelo base entrenado desde cero.

La relevancia práctica de este repositorio es limitada. La model card no aporta descripción técnica, no declara pipeline de inferencia, ni idiomas, y el repositorio acumula un total de 0 descargas y 0 likes desde su creación. El único contenido de la model card son dos enlaces internos a subdirectorios del propio repo y una nota de que las pruebas de `not-wan` "podrían necesitar un nodo personalizado para el padding", lo que apunta a que los pesos están pensados para flujos de trabajo de nodos (probablemente ComfyUI) y requieren ajustes manuales del autor.

Con un tamaño de repositorio de 267,7 GB, el contenido es voluminoso pero fraccionado, coherente con múltiples checkpoints experimentales de un modelo de difusión o de vídeo. A efectos de evaluación, conviene tratar este repositorio como material de investigación sin garantías de estabilidad, sin documentación verificable y sin evidencia pública de rendimiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los nombres de directorio apuntan a un modelo de difusión tipo Wan 2.2, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors; no se declaran cuantizaciones GGUF o FP8) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (267,7 GB en el repositorio) |

## Arquitectura y entrenamiento

No hay información publicada en el repositorio sobre la arquitectura concreta, el número de parámetros, los datos de entrenamiento ni si hubo fases de ajuste (RLHF, DPO o similares). La model card solo indica que el directorio raíz contiene "wan22 tests" y que la carpeta `not-wan` contiene un "z-image test", lo que sugiere experimentos con dos bases distintas: la familia Wan 2.2 y una segunda base de generación de imagen.

La referencia a que las pruebas de `not-wan` "might need custom node for padding" es el único detalle técnico explícito: implica una diferencia en el manejo del padding de tensores entre los checkpoints del directorio raíz y los de `not-wan`, y que estos últimos no se cargan correctamente en un entorno estándar sin un nodo adaptado. No se documenta el proceso de fusión, destilación o fine-tuning que ha llevado a estos pesos.

## Capacidades

- Generación de imágenes y/o vídeo experimental, presumiblemente basada en Wan 2.2, aunque el pipeline exacto no está declarado.
- Checkpoints de prueba separados por línea de trabajo: pruebas "wan22" en la raíz y "z-image test" en `not-wan`.
- Carga directa desde archivos safetensors.
- No se declaran capacidades de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo ni modos especiales.
- No se documenta soporte de vision, audio ni control de vídeo más allá de lo implícito en el nombre del repositorio.

## Casos de uso

- Experimentación en generación visual dentro de entornos de nodos: los checkpoints se cargan en flujos tipo ComfyUI, donde el autor ya advierte de la necesidad de un nodo personalizado de padding para la carpeta `not-wan`.
- Investigación comparativa sobre la familia Wan 2.2: los checkpoints de la raíz permiten comparar variantes experimentales del mismo modelo base en condiciones reproducibles si se documentan las semillas y los prompts.
- Pruebas de fusión de pesos y ajustes de precisión: al estar en safetensors, los archivos se pueden inspeccionar y combinar con utilidades estándar de difusión.
- Validación de pipelines de carga en infraestructura propia: el repositorio sirve para probar el manejo de checkpoints de gran tamaño (267,7 GB en total) y el reparto de pesos entre dispositivos.
- Reproducción de experimentos de terceros con la base z-image: la carpeta `not-wan` permite verificar si el ajuste de padding afecta a la calidad de salida.
- Estudio del impacto de la licencia MIT en derivados: al declararse MIT, los pesos experimentales se pueden redistribuir y modificar con esa misma licencia, lo que resulta útil para comparar políticas de licenciamiento en modelos de generación visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación. Como orientación, el repositorio ocupa 267,7 GB en disco, por lo que el tamaño por checkpoint individual puede requerir GPUs de gama alta o reparto entre varias.
- GPUs recomendadas: no disponible. Para modelos de difusión de esta escala se suele necesitar 24 GB o más por checkpoint (RTX 3090/4090, A100 40/80 GB, H100) o un flujo de VRAM compartida entre dispositivos.
- Compatibilidad con GPU de consumo: no confirmada por el autor; dentro del rango descrito puede ser viable en RTX 4090 si se trabajan los checkpoints por separado, pero el dato no está documentado.
- Despliegue: no se menciona ningún runtime. La nota sobre un "custom node for padding" sugiere un entorno basado en nodos (por ejemplo ComfyUI) más que vLLM, TGI, llama.cpp u Ollama, ninguno de los cuales es aplicable directo a un modelo de generación de imagen/vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| yoinked/wan-22-experiments | no disponible | no disponible | MIT | HF (0 descargas, 0 likes) | Colección experimental sin documentación |
| Familia Wan 2.2 | no disponible | no disponible | no disponible en la información | HF y repositorios asociados al proyecto Wan | Base sobre la que parecen montarse los "wan22 tests" |
| Modelo "z-image" | no disponible | no disponible | no disponible | no identificado | Referencia interna del directorio `not-wan` |

No hay información suficiente para una comparación numérica fiable con alternativas concretas; los datos de disponibilidad y licencia de las filas de referencia no proceden de la búsqueda web proporcionada.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay arquitectura, parámetros, contexto ni datos de entrenamiento.
- Repositorio con 0 descargas y 0 likes, lo que impide verificar su funcionamiento en condiciones reales.
- La model card advierte explícitamente de que la carpeta `not-wan` puede requerir un nodo personalizado para el padding; sin ese ajuste los pesos no se cargan correctamente.
- No hay forma de separar qué archivos corresponden a cada experimento más allá de la estructura de directorios.
- Riesgo de alucinación no evaluable en modelos de generación visual; el riesgo real es la generación de contenido no filtrado y la ausencia de salvaguardas documentadas.
- Licencia MIT en los pesos heredados de un modelo base: conviene verificar que la licencia del modelo original (Wan o la base de z-image) permite la redistribución con licencia MIT, ya que el metadato `license: mit` solo cubre el repositorio en su conjunto.
- Uso en producción desaconsejado: sin métricas, sin soporte y con avisos de dependencias manuales, los checkpoints son material de experimentación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yoinked/wan-22-experiments
- Carpeta de pruebas z-image (`not-wan`): https://huggingface.co/yoinked/wan-22-experiments/tree/main/not-wan
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios) en la información proporcionada.
