# tysirai/MAERec-B-STR

## Resumen

MAERec-B-STR es un modelo de reconocimiento de texto en escenas (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face bajo el formato de modelo alojado de su propia librería. No es un modelo de lenguaje: es un sistema de visión por computador que recibe una imagen y devuelve la cadena de texto contenida en ella. Se trata de una conversión a safetensors de los pesos originales de MAERec-B entrenados sobre Union14M-L, el conjunto de datos presentado por Jiang et al. en el artículo "Revisiting Scene Text Recognition: A Data Perspective" (ICCV 2023).

El modelo tiene 142.265.182 parámetros (aproximadamente 142 M) y un tamaño de repositorio de 0,6 GB en precisión completa. Internamente combina un backbone ViT con un decodificador MAERec y un posprocesador de atención, siguiendo la implementación de referencia de MMOCR 1.x. Su relevancia radica en que pone a disposición, en un formato estandarizado y con verificación de fidelidad numérica frente al modelo original, un checkpoint de STR de referencia para la investigación y para pipelines de digitalización de documentos.

La ficha se basa exclusivamente en la información de la model card y en los metadatos de Hugging Face. No se han publicado resultados de benchmarks propios en esa información, por lo que los apartados correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión (backbone ViT) con decodificador MAERec y posprocesador de atención |
| Parametros totales | 142.265.182 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de imagen 32 x 128 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (predice 91 caracteres: letras en mayúscula y minúscula, dígitos, puntuación y espacio) |
| Licencia | MIT (código y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |
| Tarea | str/recognition (reconocimiento de texto en escenas) |
| Entrada | imagen (slot `images`) |
| Salida | `text:labels` (texto por lote) |
| Dataset de entrenamiento | Union14M-L (split de entrenamiento) |
| Librería | tysirai |
| Tamaño del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño de MAERec descrito en el artículo de Union14M: un backbone ViT que extrae características de la imagen de entrada, un decodificador MAERec y un posprocesador basado en atención. La imagen se procesa con el pipeline de test de MMOCR: conversión a BGR, redimensionado a 32 x 128 píxeles con interpolación bilineal sin antialiasing (equivalente a OpenCV, calculado con torch con una tolerancia de como máximo un nivel de gris respecto a OpenCV) y normalización con las estadísticas de ImageNet.

El entrenamiento se realizó sobre el split de entrenamiento de Union14M-L, un conjunto de datos a gran escala diseñado específicamente para reconocimiento de texto en escenas y presentado en el artículo ICCV 2023. La model card no detalla el número de tokens ni la composición exacta del dataset, y no indica si hubo fases de ajuste fino adicionales, RLHF o DPO (no aplicables en esta tarea). La conversión a safetensors se verificó contra la implementación original de MMOCR, con un conjunto de fidelidad que compara las salidas del modelo convertido con las del modelo original y tolerancias atol y rtol de 0 para la salida `text:labels`.

## Capacidades

- Reconocimiento de texto en imágenes de escenas naturales: devuelve la cadena de texto contenida en una imagen de entrada.
- Cobertura de 91 caracteres: letras en mayúscula y minúscula, dígitos, signos de puntuación y espacio.
- Procesamiento por lotes: la interfaz declara una salida `Text(B)` con dimensión de lote.
- Integración con la librería tysirai mediante `tysirai.load("hf://tysirai/MAERec-B-STR@v1")`.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión general, audio ni modo de pensamiento; es un modelo especializado de una sola tarea.
- El protocolo de evaluación compara palabras en minúscula y sin puntuación, lo que conviene tener en cuenta al interpretar sus salidas.

## Casos de uso

- Digitalización de documentos escaneados: el modelo extrae líneas de texto de recortes de imágenes y puede encadenarse con un detector de texto para reconstruir documentos completos; su entrenamiento en Union14M-L lo hace adecuado para texto en escenas no controladas.
- Lectura de matrículas, señales y carteles: al reconocer texto en imágenes naturales con fondo complejo, sirve como componente de reconocimiento en pipelines de visión para entornos urbanos o industriales.
- Procesamiento de tickets y recibos: el reconocimiento de cadenas cortas con dígitos y puntuación encaja con la extracción de importes, fechas y códigos en imágenes de recibos.
- Indexado y búsqueda de archivos de imágenes: permite generar metadatos textuales de fotografías y capturas para sistemas de búsqueda o catalogación.
- Automatización de la entrada de datos desde formularios fotografiados: combinado con un detector, reduce la transcripción manual de campos de texto en formularios y etiquetas.
- Verificación de fidelidad en investigación: el checkpoint convertido, con tolerancia cero frente al original de MMOCR, sirve como referencia reproducible para comparar implementaciones o para integrarse en estudios sobre STR con Union14M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 142 M de parámetros, los pesos en fp32 ocupan aproximadamente 0,57 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con al menos 2-4 GB de VRAM efectiva (sin contar overhead de framework).
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 3060, RTX 4090 o una GPU integrada con soporte CUDA son opciones razonables.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: la vía documentada es la librería tysirai (`tysirai.load`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no son adecuadas para un modelo de visión de este tipo. La implementación de referencia original está en MMOCR 1.x.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAERec-B-STR (este) | 142.265.182 | STR | imagen 32 x 128 | MIT (pesos y código); datos desconocidos | Hugging Face, librería tysirai |
| MAERec-B original (Union14M) | mismo checkpoint original | STR | imagen 32 x 128 | según repositorio original | GitHub (Mountchicken/Union14M) |
| Otros modelos STR de MMOCR | no disponible | STR | variable | según modelo | MMOCR / Hugging Face |

No se han identificado en la información proporcionada alternativas comparables con datos de rendimiento verificables; cualquier comparación cuantitativa adicional se marca como no disponible.

## Limitaciones y advertencias

- Modelo de una sola tarea: no genera texto libre, no razona y no admite instrucciones; solo reconoce texto en imágenes.
- Sesgos conocidos: no documentados en la model card; al entrenarse en Union14M-L, puede heredar los sesgos de dominio y de idioma de ese conjunto.
- Riesgo de error en caracteres ambiguos: la cobertura se limita a 91 caracteres (letras latinas en ambos casos, dígitos, puntuación y espacio); no se documenta soporte para alfabetos no latinos ni para caracteres acentuados más allá de lo incluido en ese conjunto.
- Protocolo de evaluación en minúsculas y sin puntuación: las métricas publicadas del modelo original no reflejan el rendimiento con mayúsculas y puntuación, por lo que la comparación directa con las salidas reales puede diferir.
- Licencia de los datos de entrenamiento desconocida: aunque código y pesos son MIT, la procedencia y licencia de Union14M-L no se especifican, lo que conviene revisar antes de un uso comercial.
- Fidelidad verificada solo frente a la implementación de MMOCR 1.x con una configuración concreta; cambios en el preprocesado (por ejemplo, interpolación con antialiasing) pueden alterar las salidas.
- Sin datos de benchmarks, latencia ni throughput publicados en la información disponible; no se recomienda asumir rendimiento sin evaluarlo en el dominio objetivo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/MAERec-B-STR
- Artículo (arXiv): https://arxiv.org/abs/2307.08723
- Código original (Union14M): https://github.com/Mountchicken/Union14M
- Pesos originales: https://github.com/Mountchicken/Union14M/releases/download/Checkpoint/maerec_b_union14m.pth
