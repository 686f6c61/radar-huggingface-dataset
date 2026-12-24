# tysirai/Prov-GigaPath

## Resumen

Prov-GigaPath es un modelo fundacional para patología digital desarrollado por el Providence Genomics Institute y Microsoft Research (Xu et al., Nature 2024). En el Hub aparece empaquetado bajo el identificador `tysirai/Prov-GigaPath`, un grafo "hosted" de TysirAI que no aloja los pesos, sino que carga en tiempo de ejecución el `pytorch_model.bin` del repositorio original `prov-gigapath/prov-gigapath` en el commit `64f9e26c`, verificando su SHA-256.

El artefacto expone únicamente el codificador de teselas (tile encoder): recibe recortes H&E de 224 x 224 píxeles y devuelve un vector de características de 1536 dimensiones (el token de clase). Es un ViT-g con parches de 16 x 16 y aproximadamente 1100 millones de parámetros. El codificador de laminas completas (slide encoder) del modelo original no se incluye.

Su relevancia es práctica: permite obtener representaciones densas de histopatología para clasificación mediante sondas lineales o para recuperación por similitud, sin necesidad de reentrenar el backbone. El autor advierte que el uso previsto es exclusivamente de investigación y que no está destinado a diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-g (Vision Transformer de gran tamaño) con parches de 16 x 16 |
| Parametros totales | ~1100 millones (1.1 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada fija: tesela de 224 x 224 píxeles) |
| Tipos de cuantizacion | no se documentan cuantizaciones; pesos en float32, inferencia con autocast en float16 |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: no divulgados |
| Formato de pesos | `pytorch_model.bin` en el repositorio original (descarga externa, repo con acceso restringido) |

## Arquitectura y entrenamiento

El componente expuesto es el codificador de teselas de Prov-GigaPath, un Vision Transformer gigante (ViT-g) que divide cada imagen de 224 x 224 píxeles en parches de 16 x 16 píxeles. La salida es el token de clase, un vector de 1536 valores que sirve como embedding de la tesela. El preprocesado especificado es: redimensionado bicúbico a 256 píxeles, recorte central a 224 y normalización con media y desviación estándar de ImageNet. Sobre este embedding se añade una sonda lineal para clasificación.

El modelo original se entrenó, según el artículo de Nature 2024, sobre datos de patología del mundo real a escala de miles de millones de imágenes; sin embargo, la composición exacta del conjunto de entrenamiento no está divulgada en la información disponible. Tampoco se documentan en la ficha el procedimiento de ajuste por instrucciones ni fases de RLHF o DPO. El grafo de TysirAI ejecuta el codificador bajo `torch.autocast` en float16 manteniendo los pesos en float32, con la opción de forzar float32 estableciendo el `dtype` del nodo `enc`.

## Capacidades

- Extracción de características de teselas histopatológicas H&E: entrada de imagen, salida de tensor `[B, 1536]`.
- Representaciones de 1536 dimensiones del token de clase, utilizables como base para sondas lineales de clasificación.
- Recuperación por similitud entre teselas mediante distancia coseno o producto escalar en el espacio de características.
- Empaquetado como nodo de grafo `tysirai` con interfaz tipada (entrada `images` de tipo image, salida `features` de tipo Tensor).
- Inferencia en precisión reducida (float16 con autocast) para acelerar el procesado por lotes en GPU.
- No soporta generación de texto, razonamiento, tool calling, agentes, visión general ni multimodalidad: es un codificador puro de imágenes.

## Casos de uso

- Clasificación de subtiipos tumorales mediante sonda lineal: se congelan los embeddings de 1536 dimensiones y se entrena un clasificador ligero sobre las características extraídas de miles de teselas, aprovechando la naturaleza fundacional del codificador.
- Recuperación de teselas morfológicamente similares: indexar los vectores de 1536 dimensiones en una base vectorial para buscar casos histológicamente parecidos en archivos de patología.
- Control de calidad de preparaciones: detectar automáticamente teselas con artefactos, tejido necrótico o zonas sin tejido comparando sus embeddings con prototipos de referencia.
- Agrupamiento no supervisado de regiones tisulares: aplicar clustering (k-means, HDBSCAN) sobre los embeddings para segmentar de forma aproximada distintos compartimentos morfológicos en una lámina.
- Preprocesado para pipelines de aprendizaje débilmente supervisado: generar representaciones por tesela que alimenten modelos de atención múltiple a nivel de lámina.
- Investigación en sesgos y robustez: analizar cómo varían las representaciones frente a cambios de tinción o de escáner antes de decidir su uso en un estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo documentado es la fidelidad frente a la implementación original: sobre 8 teselas sintéticas de 224 x 224, las características coinciden con tolerancia 0.0e+00 en float32 y 9.3e-03 en float16, con una tolerancia declarada de 0.05 (atol) para productos en float16 en otros dispositivos.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 4.4 GB solo para los pesos (1100 M de parámetros), más activaciones; con autocast en float16 los pesos permanecen en float32, por lo que el ahorro de memoria es limitado.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para lotes pequeños; A100, H100 o L40S para procesado masivo de teselas por lotes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares con 8-12 GB o más.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). El único camino documentado es el runtime `tysirai` con `tysirai.load("hf://tysirai/Prov-GigaPath@v1")`, que depende de un token de Hugging Face por el acceso restringido del repositorio original.
- Latencia y throughput: no disponibles. Sí se advierte que en CPU el autocast en float16 fue unas 10 veces más lento que float32 y que algunos núcleos de torch en precisión reducida han provocado instrucciones ilegales en ciertas CPU; en CPU debe fijarse `dtype` a float32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prov-GigaPath (tile encoder, empaquetado tysirai) | ~1.1 B | Tesela de 224 x 224 px, salida 1536-d | Apache-2.0 (pesos y código); datos no divulgados | Repo original con acceso restringido; grafo hosted en el Hub |
| H-optimus-0 | no disponible en la información proporcionada | no disponible | no disponible | Referenciado en la ficha como guía de autocast en float16 |
| Modelos ViT-B/16 de timm (referencia de velocidad) | ~86 M | 224 x 224 px | no disponible | Usado solo como punto de comparación de rendimiento en CPU |

Comparativa de rendimiento entre estos modelos: no disponible, no se aportan métricas comparativas en la información de la ficha.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card indica que cualquier despliegue, comercial o no, queda fuera del alcance previsto, y explícitamente que no es para diagnóstico.
- Los pesos no los aloja TysirAI: el grafo descarga `pytorch_model.bin` del repositorio `prov-gigapath/prov-gigapath` en el commit `64f9e26c` y verifica su SHA-256. El repositorio está restringido, por lo que hay que aceptar sus términos en el Hub y configurar un token de Hugging Face, lo que introduce una dependencia externa en producción.
- Solo se incluye el codificador de teselas: el codificador de láminas completas no forma parte del artefacto, de modo que tareas a nivel de lámina requieren agregar los embeddings por tesela por cuenta propia.
- La composición de los datos de entrenamiento está sin divulgar, lo que impide evaluar sesgos demográficos, de tinción o de origen de escáner.
- Riesgo de degradación fuera de distribución: el preprocesado asume teselas H&E normalizadas con media y desviación estándar de ImageNet; otros tipos de tinción o resoluciones pueden producir representaciones poco fiables.
- Ejecución en CPU problemática: rendimiento hasta 10 veces peor con autocast en float16 y riesgo de fallos por instrucción ilegal; debe usarse float32 en CPU.
- La ficha no documenta cuantización ni formatos alternativos, por lo que el despliegue en entornos con poca memoria depende de la gestión de precisión del runtime.
- Reputación del paquete: pocas descargas (36) y ninguna valoración en el momento de la consulta; conviene verificar la integridad frente al repositorio original.

## Enlaces

- Hugging Face (paquete): https://huggingface.co/tysirai/Prov-GigaPath
- Pesos originales (repo restringido): https://huggingface.co/prov-gigapath/prov-gigapath
- Commit concreto de los pesos: https://huggingface.co/prov-gigapath/prov-gigapath/resolve/64f9e26c15019f2d4f6d9113c6822f88bb16b01b/pytorch_model.bin
- Código original: https://github.com/prov-gigapath/prov-gigapath
- Artículo: Xu et al., A whole-slide foundation model for digital pathology from real-world data, Nature 2024
