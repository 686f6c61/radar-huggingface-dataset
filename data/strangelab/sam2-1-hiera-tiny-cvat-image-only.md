# strangelab/sam2.1-hiera-tiny-cvat-image-only

## Resumen

SAM 2.1 Hiera Tiny para imágenes estáticas en CVAT es un checkpoint derivado de facebook/sam2.1-hiera-tiny, publicado por el usuario strangelab. No se trata de un modelo reentrenado, sino de una poda de los módulos de memoria de vídeo del SAM 2.1 original de Meta, conservando los pesos FP32 que utiliza el interactor de imágenes estáticas de CVAT. El resultado es un modelo de segmentación interactiva por prompts (puntos positivos y negativos) orientado exclusivamente a imágenes fijas, sin capacidad de seguimiento temporal.

La relevancia práctica es acotada pero concreta: elimina los módulos de memoria de vídeo que el flujo de trabajo de imágenes estáticas de CVAT no necesita, reduciendo la descarga de pesos de 155,9 MB a 125,8 MB (un 19,3% menos). El autor reporta que el interactor de CPU de CVAT devolvió máscaras binarias idénticas píxel a píxel en 197 pasos de clic sobre 48 imágenes de validación de COCO, con secuencias de clic fijas.

El modelo emplea la arquitectura SAM 2 con backbone Hiera tiny, con 31.441.233 parámetros totales y un repositorio de 0,1 GB. Se distribuye bajo licencia Apache-2.0, igual que el modelo original, y se integra mediante las clases `Sam2Model` y `Sam2Processor` de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2 (Segment Anything Model 2) con backbone Hiera tiny, sin módulos de memoria de vídeo |
| Parametros totales | 31.441.233 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no generativo) |
| Tipos de cuantizacion | no disponible (el checkpoint conserva pesos FP32) |
| Idiomas soportados | no disponible (no procesa lenguaje; los prompts son puntos sobre la imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | mask-generation (segmentación interactiva por puntos) |
| Modelo base | facebook/sam2.1-hiera-tiny |
| Tamano del repo | 0,1 GB |
| Descarga de pesos | 125,8 MB (frente a 155,9 MB del original) |

## Arquitectura y entrenamiento

El modelo es una derivación estructural del SAM 2.1 Hiera Tiny de Meta. SAM 2 combina un codificador de imagen basado en el backbone jerárquico Hiera con un decodificador de máscaras guiado por prompts, y en su versión completa incorpora un módulo de memoria que permite el seguimiento de objetos a lo largo de secuencias de vídeo. Esta versión elimina precisamente esos módulos de memoria, conservando la parte del codificador de imagen y el decodificador de prompts necesarios para la segmentación de imágenes estáticas.

No hubo entrenamiento ni ajuste fino: el autor indica explícitamente que no se modificaron los pesos y que se parte de los pesos originales de Meta (revisión de431c4043854a71d8101e17995dfe596bf101a5). La innovación es, por tanto, de empaquetado y poda de módulos, no de aprendizaje. La validación reportada es de equivalencia funcional: con secuencias de clic fijas, el interactor de CPU de CVAT produjo máscaras binarias idénticas píxel a píxel en los 197 pasos de clic registrados sobre 48 imágenes de validación de COCO.

## Capacidades

- Segmentación interactiva de imágenes estáticas mediante puntos positivos y negativos que refinan la máscara de forma iterativa.
- Generación de máscaras binarias de objetos a partir de prompts de clic, adecuada para anotación asistida.
- Integración con el interactor SAM2 de CVAT para trabajos de anotación en imágenes fijas.
- Compatibilidad con la librería Transformers mediante `Sam2Model` y `Sam2Processor`.
- Ejecución en CPU: el autor documenta el uso con `device=cpu` en el interactor de CVAT.
- No soporta seguimiento de vídeo: los módulos de memoria han sido eliminados, por lo que para el rastreador de vídeo SAM2 debe usarse el checkpoint original.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión descriptiva, tool calling, agentes ni multilingüismo.

## Casos de uso

- Anotación asistida en CVAT sobre imágenes fijas: el modelo se registra como interactor SAM2 con `model_id=strangelab/sam2.1-hiera-tiny-cvat-image-only` y `device=cpu`, y el anotador refina la máscara con clics positivos y negativos dentro del trabajo de anotación.
- Etiquetado de datasets de visión por computador: permite generar máscaras de instancias en lotes de imágenes estáticas para entrenar modelos de segmentación posteriores, reduciendo el tiempo de anotación manual.
- Segmentación en entornos sin GPU: al ejecutarse en CPU con un checkpoint de 125,8 MB, encaja en estaciones de trabajo de anotación sin acelerador dedicado.
- Despliegue en pipelines de preetiquetado: puede integrarse como paso de generación de máscaras iniciales que luego se revisan humanamente, gracias a su bajo coste de almacenamiento y descarga.
- Herramientas de edición de imagen con selección por clic: la lógica de puntos positivos y negativos sirve para implementar selección de objetos en aplicaciones de retoque o recorte.
- Prototipado e investigación en segmentación promptable: al ser un derivado ligero y con licencia permisiva, es útil para experimentar con el flujo de SAM 2 en imágenes sin cargar los módulos de vídeo.
- Validación de equivalencia en flujos de anotación: sirve como sustituto directo del checkpoint completo en configuraciones de CVAT donde solo se anotan imágenes, con menor peso de descarga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta una prueba de equivalencia funcional: máscaras binarias idénticas píxel a píxel en 197 pasos de clic sobre 48 imágenes de validación de COCO, usando el interactor de CPU de CVAT con secuencias de clic fijas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 31,4 millones de parámetros en FP32 el checkpoint ocupa 125,8 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible; el autor documenta y valida la ejecución en CPU.
- Cabe en cualquier GPU de consumo: el tamaño del checkpoint (125,8 MB) es muy inferior a la memoria de cualquier GPU consumer actual, aunque no se han publicado requisitos oficiales de VRAM.
- Opciones de despliegue: interactor SAM2 de CVAT (documentado por el autor), Transformers con `Sam2Model` y `Sam2Processor`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; solo se documenta que el interactor de CPU de CVAT produjo resultados idénticos al checkpoint original en la prueba de equivalencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/sam2.1-hiera-tiny-cvat-image-only | 31.441.233 | no aplica | Segmentación interactiva de imágenes estáticas | Apache-2.0 | Hugging Face |
| facebook/sam2.1-hiera-tiny | no disponible en la informacion proporcionada | no aplica | Segmentación interactiva de imágenes y seguimiento de vídeo | Apache-2.0 | Hugging Face |
| SAM 2.1 (otras variantes de tamano) | no disponible en la informacion proporcionada | no aplica | Segmentación interactiva de imágenes y vídeo | Apache-2.0 | Hugging Face |

La comparación directa más relevante es con el checkpoint original de Meta: misma arquitectura base y mismos pesos, pero el derivado elimina los módulos de memoria de vídeo, reduce la descarga un 19,3% y queda restringido a imágenes estáticas. Para vídeo debe usarse el original.

## Limitaciones y advertencias

- No soporta seguimiento de vídeo: los módulos de memoria han sido eliminados; para el rastreador SAM2 de vídeo hay que usar el checkpoint original de facebook/sam2.1-hiera-tiny.
- No es un modelo de lenguaje: no procesa texto ni responde a prompts en lenguaje natural; la interacción es mediante puntos sobre la imagen.
- La validación de equivalencia se limita a 48 imágenes de COCO y 197 pasos de clic con secuencias fijas; no constituye una evaluación exhaustiva de calidad de segmentación.
- No se han publicado métricas de precisión de máscaras (IoU, etc.) ni benchmarks en la información disponible.
- El modelo tiene un número muy bajo de descargas (25) y ningún like, lo que sugiere una adopción limitada y poca validación por parte de la comunidad.
- Sesgos conocidos: no documentados en la información disponible; al heredar los pesos de SAM 2.1, podría arrastrar los sesgos del dataset de entrenamiento original, no especificados aquí.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la segmentación puede producir máscaras incorrectas ante objetos ambiguos, oclusiones o imágenes de baja calidad, requiriendo revisión humana.
- Licencia Apache-2.0: permite uso comercial y modificación, con obligación de conservar el aviso de licencia y atribución; conviene verificar las condiciones del modelo base de Meta.
- Para producción, fijar la revisión concreta del checkpoint y validar el comportamiento en el dominio de imágenes propio antes de sustituir el modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/sam2.1-hiera-tiny-cvat-image-only
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Revisión de pesos originales usada: https://huggingface.co/facebook/sam2.1-hiera-tiny/tree/de431c4043854a71d8101e17995dfe596bf101a5
- Documentación de configuración del interactor SAM2 en CVAT: https://docs.cvat.ai/docs/annotation/auto-annotation/ai-models/
