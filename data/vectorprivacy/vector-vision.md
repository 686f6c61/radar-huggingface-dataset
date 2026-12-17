# VectorPrivacy/Vector-Vision

## Resumen

Vector Vision es un paquete de modelos de reconocimiento óptico de caracteres (OCR) para ejecución en dispositivo, publicado por VectorPrivacy para el visor de imágenes de su aplicación Vector. No se trata de un modelo de lenguaje generativo, sino de dos componentes de visión por computador derivados de PP-OCRv3 de PaddleOCR: un detector de texto y un reconocedor de texto en inglés. Ambos se han convertido del formato original ONNX al formato de grafo propio de Vector (`.tgnn` v2) sin modificar los pesos, y se ejecutan mediante el intérprete propio de la aplicación.

El objetivo es permitir al usuario seleccionar y copiar texto contenido en una imagen sin enviar los datos a ningún servidor: todo el procesamiento ocurre localmente. El repositorio es extremadamente ligero (el tamaño total indicado es de 0,0 GB, con dos ficheros que suman unos 11,2 MB), lo que lo hace apto para integración en aplicaciones de escritorio o móviles con recursos limitados.

La relevancia actual radica en su enfoque de privacidad y despliegue local: al estar bajo licencia Apache-2.0 y basarse en PaddleOCR, ofrece una alternativa auditable y sin dependencias de red para funciones de extracción de texto en imágenes dentro de productos de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PP-OCRv3 (detector de texto + reconocedor) de PaddleOCR, convertida a grafo `.tgnn` v2 |
| Parámetros totales | no disponible (los ficheros pesan 2.307.316 bytes el detector y 8.850.232 bytes el reconocedor) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión/OCR, no de lenguaje) |
| Tipos de cuantización | no disponible (pesos sin modificar respecto a PP-OCRv3) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tgnn` v2 (grafo propio de Vector, convertido desde ONNX) |

## Arquitectura y entrenamiento

Vector Vision agrupa dos modelos de la familia PP-OCRv3 de PaddleOCR. El primero es un detector de texto (`vision-det-v2.tgnn`, 2.307.316 bytes) que localiza regiones con texto en una imagen; el segundo es un reconocedor en inglés (`vision-rec-v2.tgnn`, 8.850.232 bytes) que transcribe el contenido de esas regiones. Ambos se distribuyen como grafos en el formato `.tgnn` v2 de Vector, obtenidos mediante conversión desde ONNX y ejecutados por el intérprete propio de la aplicación. Los pesos son idénticos a los originales de PaddleOCR.

No se proporciona información sobre el conjunto de datos de entrenamiento, el número de tokens o imágenes, ni sobre procesos de ajuste fino, RLHF o DPO. La única innovación destacable es de empaquetado y verificación: Vector fija los hashes SHA-256 de cada fichero (`8ae14bcacb41abb6273d4738dc2dd22646870e5f6987bc3b9c875816c076bc84` para el detector y `6c4941a31e933f66c20cab7f19fa221a013375bb953641a67a32a45096a919cd` para el reconocedor) y comprueba tamaño y SHA-256 antes de cargarlos, descartando cualquier fichero que no coincida.

## Capacidades

- Detección de regiones de texto en imágenes (detector PP-OCRv3).
- Reconocimiento de texto en inglés a partir de las regiones detectadas (reconocedor PP-OCRv3).
- Ejecución completamente en dispositivo mediante el intérprete `.tgnn` v2 de Vector, sin llamadas de red.
- Integración con el visor de imágenes de Vector para seleccionar y copiar texto de una imagen.
- Verificación de integridad de los ficheros mediante tamaño y SHA-256 fijados.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No soporta visión general más allá de OCR, ni audio, ni modo de razonamiento.

## Casos de uso

- Copiar texto de capturas de pantalla en el visor de imágenes de Vector: el detector localiza las líneas y el reconocedor las transcribe para que el usuario seleccione y copie el texto sin salir de la aplicación ni enviar la imagen a un servidor.
- Digitalización de documentos escaneados en aplicaciones de escritorio con requisitos de privacidad: al ejecutarse en dispositivo con un intérprete local, los documentos no abandonan el equipo, lo que resulta adecuado para entornos con datos sensibles.
- Extracción de texto de facturas o recibos en inglés dentro de flujos de contabilidad personales: el reconocedor en inglés permite obtener campos de texto que luego pueden procesarse localmente.
- Indexación local de imágenes con texto: un buscador de escritorio puede ejecutar el OCR sobre la biblioteca de imágenes del usuario para construir un índice de búsqueda sin depender de servicios en la nube.
- Accesibilidad: lectura de texto contenido en imágenes para usuarios con dificultades visuales, integrada en un visor que ya muestra la imagen y puede exponer el texto reconocido.
- Automatización de pruebas de interfaz: extracción de etiquetas y textos visibles en capturas de pantalla para validar que la interfaz muestra los mensajes esperados, aprovechando el tamaño reducido de los modelos (unos 11,2 MB en total).
- Preprocesado en pipelines de visión documental: uso del detector y el reconocedor como etapa inicial para localizar y transcribir texto antes de un análisis posterior, con la ventaja de no requerir GPU ni conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los dos ficheros suman aproximadamente 11,2 MB, por lo que la huella de memoria es muy reducida y compatible con ejecución en CPU.
- GPU recomendadas: no se especifican; el diseño está orientado a ejecución en dispositivo y no requiere GPU.
- Cabe en GPU de consumo: sí, con cualquier GPU moderna e incluso sin GPU (CPU), dado el tamaño de los modelos.
- Opciones de despliegue: el formato `.tgnn` v2 solo se ejecuta con el intérprete propio de Vector; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI. Los originales PP-OCRv3 de PaddleOCR en ONNX pueden desplegarse con PaddleOCR o runtimes ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vector Vision (este) | OCR PP-OCRv3 en `.tgnn` v2 | ~11,2 MB (detector + reconocedor) | Inglés | Apache-2.0 | Hugging Face, para Vector |
| PaddleOCR PP-OCRv3 (original) | OCR en ONNX/Paddle | Similar (mismos pesos) | Multilingüe (incluye inglés) | Apache-2.0 | GitHub de PaddleOCR |
| Tesseract OCR | OCR clásico | no disponible | Multilingüe | Apache-2.0 | Repositorios públicos |

La diferencia principal frente a PaddleOCR original es el formato de grafo propio de Vector y la verificación de hashes; frente a Tesseract, Vector Vision se apoya en un pipeline de detección y reconocimiento basado en aprendizaje profundo, aunque no se dispone de datos comparativos de precisión en la información proporcionada.

## Limitaciones y advertencias

- Solo reconoce texto en inglés; no hay soporte declarado para otros idiomas.
- No es un modelo de lenguaje: no genera texto, no razona y no admite tool calling ni agentes.
- El formato `.tgnn` v2 es propietario de Vector; fuera de esa aplicación no es directamente utilizable y requeriría convertir de nuevo o usar los originales de PaddleOCR.
- No se publican métricas de precisión, latencia ni cobertura, por lo que el rendimiento real en producción no puede evaluarse con los datos disponibles.
- Riesgo de errores de reconocimiento en imágenes de baja calidad, texto manuscrito o tipografías no estándar, propio de los sistemas OCR; no se cuantifica en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda mantener la atribución a PaddlePaddle y a los autores de PaddleOCR, tal como indica la model card.
- El repositorio no presenta descargas ni likes y el tamaño indicado es 0,0 GB, lo que sugiere un proyecto muy reciente o poco difundido; conviene verificar la integridad de los ficheros con los SHA-256 publicados.

## Enlaces

- Hugging Face: https://huggingface.co/VectorPrivacy/Vector-Vision
- Repositorio de Vector: https://github.com/VectorPrivacy/Vector
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
