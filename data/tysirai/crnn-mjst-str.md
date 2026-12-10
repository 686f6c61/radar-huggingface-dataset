# tysirai/CRNN-MJST-STR

## Resumen

CRNN-MJST-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por TysirAI bajo el identificador `tysirai/CRNN-MJST-STR`. Se trata de una implementación desde cero de la arquitectura CRNN descrita por Shi, Bai y Yao en el artículo "An End-to-End Trainable Neural Network for Image-based Sequence Recognition and Its Application to Scene Text Recognition" (arXiv:1507.05717, IEEE TPAMI 2017). El modelo recibe una imagen y devuelve las etiquetas de texto reconocidas, con una interfaz de tipo image-to-text.

Con 8.333.861 parámetros, es un modelo compacto orientado a la transcripción de palabras en imágenes, no a la generación de lenguaje. Se entrenó desde cero con 300.000 pasos, batch de 192 y una única GPU NVIDIA L4, usando los conjuntos MJSynth-STR y SynthText-STR. Su relevancia radica en ser un componente ligero y desplegable para pipelines de OCR de palabras, con pesos en safetensors y licencia Apache-2.0, aunque con la advertencia de que parte de los datos de entrenamiento (SynthText) tiene restricciones de uso comercial.

La model card reporta métricas de precisión a nivel de palabra: 75,9 de media en el conjunto clásico, 62,8 en el conjunto más difícil y 24,0 en Union14M-Benchmark. El modelo se distribuye a través de la librería propietaria `tysirai` y se carga con `tysirai.load("hf://tysirai/CRNN-MJST-STR@v1")`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente), según arXiv:1507.05717 |
| Parametros totales | 8.333.861 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión image-to-text, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento con restricciones (ver limitaciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CRNN original: una pila de capas convolucionales que extraen características de la imagen de entrada, seguida de una red recurrente que modela la secuencia de características y una capa de salida CTC para la decodificación de la secuencia de caracteres. Esta combinación permite reconocer texto de longitud variable sin segmentación explícita de caracteres, lo que la hace adecuada para palabras en escena.

El entrenamiento se realizó desde cero por TysirAI con la receta `src/tysirai/packs/str/recipes/crnn-mjst-v1.yaml`, durante 300.000 pasos con batch de 192 en una única NVIDIA L4, sobre los conjuntos MJSynth-STR y SynthText-STR (ambos en split de entrenamiento). No se documentan en la información disponible detalles sobre el número total de tokens, composición exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de reconocimiento). La model card menciona un conjunto de fidelidad de 16 palabras renderizadas (8 limpias y 8 dificultadas) que verifica que las versiones posteriores de TysirAI cargan y ejecutan estos pesos sin cambios, con tolerancias atol=0 y rtol=0 sobre la salida `text:labels`.

## Capacidades

- Reconocimiento de texto en escena (STR): recibe una imagen y devuelve las etiquetas de texto correspondientes, a nivel de palabra.
- Transcripción de palabras renderizadas o capturadas en imágenes, incluyendo variantes "más difíciles" (según el conjunto de fidelidad).
- Salida de tipo `Text(B) [text]`, lo que permite procesar lotes de imágenes.
- No dispone de generación de texto libre, razonamiento, código, matemáticas ni visión general más allá del reconocimiento de texto.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Digitalización de documentos escaneados: el modelo puede transcribir palabras recortadas de facturas, formularios o recibos, integrándose en un pipeline de OCR que detecte primero las regiones de texto y luego las reconozca con este CRNN.
- Lectura de matrículas y señalización: con 8,3M de parámetros, es lo bastante ligero para ejecutarse en dispositivos de borde o en servidores modestos, reconociendo texto en imágenes de cámaras de tráfico o vigilancia.
- Indexación de archivos fotográficos: extraer el texto visible en fotografías (carteles, pizarras, etiquetas) para hacerlas buscables, usando la salida de etiquetas por imagen.
- Preprocesado en pipelines de visión artificial: como etapa de reconocimiento de palabras dentro de un sistema mayor de comprensión de documentos, donde la detección de texto la realiza otro modelo.
- Automatización de la entrada de datos: transcribir lotes de imágenes de formularios o tickets en un proceso batch, aprovechando la interfaz por lotes (`Text(B)`).
- Pruebas y validación de pipelines de OCR: al ser un modelo pequeño y con conjunto de fidelidad, sirve para verificar la integración y la reproducibilidad de salidas en entornos de desarrollo y CI.
- Investigación en reconocimiento de texto: como línea base reproducible (receta y commit documentados) para comparar con arquitecturas STR más recientes.

## Benchmarks y rendimiento

La model card reporta precisión a nivel de palabra en `str/benchmark@v1`:

| Conjunto | Precisión (word accuracy) |
|---|---|
| Media clásica | 75,9 |
| Media más difícil | 62,8 |
| Union14M-Benchmark (media) | 24,0 |

No se proporcionan resultados por dataset individuales ni comparaciones con otros modelos en la información disponible. El desglose por dataset se remite a `docs/training.md`, sección 1.2, no incluido en la información facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 8,3M de parámetros, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer (estimación orientativa, no confirmada en la información).
- GPU recomendadas: el entrenamiento se realizó en una única NVIDIA L4; para inferencia, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, aunque no se documentan requisitos oficiales.
- Cabe en GPU consumer: sí, por tamaño de parámetros; no se confirma en la documentación.
- Opciones de despliegue: la librería propietaria `tysirai` (`tysirai.load("hf://tysirai/CRNN-MJST-STR@v1")`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Como referencia cualitativa, la arquitectura CRNN original (Shi et al., 2017) es la base de este modelo, pero no se aportan datos de otros modelos STR comparables (por ejemplo, basados en attention o transformers) en la documentación facilitada.

## Limitaciones y advertencias

- Licencia de datos: SynthText está licenciado solo para investigación (VGG Terms of Access, grupo 2, sin uso comercial); MJSynth tiene licencia desconocida. Aunque los pesos son Apache-2.0, debe revisarse la licencia de los datos de entrenamiento antes de cualquier uso comercial.
- Rendimiento limitado en benchmarks difíciles: la precisión cae a 24,0 de media en Union14M-Benchmark, lo que indica dificultades en escenas complejas.
- Reconocimiento a nivel de palabra: no está pensado para líneas o párrafos completos; requiere detección previa de regiones de texto.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe.
- Riesgo de errores de transcripción en texto borroso, rotado o con fuentes poco habituales, coherente con las métricas reportadas.
- Dependencia de la librería propietaria `tysirai`, lo que limita la portabilidad a otros frameworks de inferencia.
- Sin datos de benchmarks comparativos ni requisitos de hardware oficiales; validar en el entorno de destino antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/CRNN-MJST-STR
- Paper de referencia: https://arxiv.org/abs/1507.05717
- Código original (según model card): https://github.com/tysirai/tysirai
- Dataset MJSynth-STR: https://huggingface.co/datasets/tysirai/MJSynth-STR
- Dataset SynthText-STR: https://huggingface.co/datasets/tysirai/SynthText-STR
