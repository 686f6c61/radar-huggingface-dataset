# zhouxzh/smart-album-ascend310

## Resumen

El repositorio `zhouxzh/smart-album-ascend310` contiene el paquete de modelos nativos del caso 7 ("智能相册", álbum inteligente) en su versión `case7-native-v1.0.0`, orientado a la extracción de características y la recuperación imagen-texto sobre hardware Ascend. No se trata de un modelo entrenado desde cero, sino de una distribución de artefactos derivados de modelos preexistentes (MobileCLIP-S0 de Apple, Chinese-CLIP RN50 y un extractor ResNet50 de TorchVision) exportados a ONNX y compilados a formato OM para su ejecución con PyACL bajo CANN 8.0.0.

El paquete se organiza en dos directorios independientes según el chip de destino: `8t-ascend310b4-v1.0.0` (Ascend 310B4, 8T) y `20t-ascend310b1-v1.0.0` (Ascend 310B1, 20T). Cada uno incluye cinco ficheros OM, cinco ONNX, dos ficheros de tokenización y un `registry.json`. El tamaño total del repositorio es de 1,4 GB.

Su relevancia es acotada y muy específica: sirve como referencia reproducible para desplegar encoders de imagen y texto con formas de entrada fijas en aceleradores Ascend, con sumas SHA-256 publicadas y un `manifest.json` que documenta bytes, origen y digest de cada artefacto. La licencia es de solo investigación no comercial (`mixed-research-only`), lo que restringe su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoders de imagen y texto separados (MobileCLIP-S0, Chinese-CLIP RN50) más ResNet50 como extractor de características; exportación ONNX de forma fija y compilación ATC a OM |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (formas de entrada fijas, sin contexto de texto libre) |
| Tipos de cuantización | Precisión mixta en la conversión ATC a OM; exportación ONNX en FP32 |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | `mixed-research-only` (solo investigación y desarrollo académico no comercial) |
| Formato de pesos | ONNX y OM (Ascend); tokenizadores asociados |
| Tamaño del repositorio | 1,4 GB |
| Hardware de destino | Ascend 310B4 (8T) y Ascend 310B1 (20T) |
| Entorno de ejecución | CANN 8.0.0 con PyACL |
| Pipeline | feature-extraction / image-text-retrieval |

## Arquitectura y entrenamiento

El paquete no entrena ningún modelo: agrega derivados de tres fuentes. De MobileCLIP-S0 (Apple) se separan los encoders de imagen y texto, se fijan las formas de entrada y se exportan a ONNX en FP32; el encoder de imagen emplea la estrategia C0 y la conversión a OM usa precisión mixta específica del chip. De Chinese-CLIP RN50 se exportan igualmente los encoders de imagen y texto a ONNX de forma fija y se compilan a OM en precisión mixta. El tercer componente es un extractor de características ResNet50 de TorchVision (IMAGENET1K_V1) sin la capa clasificadora, también exportado a ONNX y compilado a OM.

No se documentan en la información disponible detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO, ya que se heredan de los modelos originales y no se describen aquí. La innovación técnica del paquete es de despliegue: separación de encoders, formas de entrada fijas para permitir la compilación ATC, conversión a precisión mixta para Ascend y preservación byte a byte de los registros originales, con verificación mediante `sha256sum -c SHA256SUMS`.

## Capacidades

- Extracción de características de imagen y de texto mediante encoders independientes.
- Recuperación imagen-texto (image-text-retrieval) mediante similitud en espacio compartido.
- Tokenización en chino e inglés (el tokenizador inglés procede de `openai/clip-vit-base-patch32`).
- Extracción de características visuales genéricas con ResNet50 sin clasificador.
- Ejecución en aceleradores Ascend 310B4 y 310B1 mediante OM y PyACL.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, generación de texto libre, matemáticas ni visión generativa.
- No se documentan modos de pensamiento, audio ni otras capacidades especiales.

## Casos de uso

- Búsqueda semántica en álbumes fotográficos: indexar imágenes con el encoder visual y consultas en chino o inglés con el encoder de texto, y ordenar por similitud para localizar fotos por descripción.
- Etiquetado y agrupación de imágenes: usar las características de ResNet50 o del encoder visual para clustering y organización automática de colecciones.
- Filtrado de contenido en pipelines de ingesta: comparar embeddings de imagen y texto para descartar o marcar elementos que no coincidan con criterios definidos.
- Despliegue en entornos Ascend con recursos limitados: los OM de forma fija y precisión mixta permiten inferencia en placas 310B4/310B1 sin GPU, útil en dispositivos de borde.
- Reproducibilidad de experimentos académicos: las sumas SHA-256 y el `manifest.json` permiten verificar artefactos en estudios comparativos de recuperación multimodal.
- Base para prototipos de recuperación multimodal bilingüe: combinar el encoder de Chinese-CLIP para consultas en chino y el de MobileCLIP para inglés en un mismo servicio de búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware de destino: Ascend 310B4 (8T) y Ascend 310B1 (20T); no se indica compatibilidad con GPU NVIDIA.
- Entorno: CANN 8.0.0 con PyACL; los OM se compilan con ATC para cada chip.
- VRAM estimada: no disponible.
- GPU recomendadas: no aplica; el paquete está orientado a aceleradores Ascend.
- ¿Cabe en GPU de consumo? No se documenta; los artefactos son específicos de Ascend.
- Opciones de despliegue: ejecución de OM mediante PyACL; los ONNX pueden usarse con runtimes ONNX estándar, aunque no se detalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smart-album-ascend310 (este paquete) | no disponible | no disponible | zh, en | mixed-research-only | Hugging Face, 1,4 GB |
| apple/MobileCLIP-S0 | no disponible en la información | no disponible | en | Apple ML Research Model License | Hugging Face |
| OFA-Sys/chinese-clip-rn50 | no disponible en la información | no disponible | zh | Apache-2.0 (según la model card citada) | Hugging Face |
| ResNet50 (TorchVision IMAGENET1K_V1) | no disponible en la información | no aplica | no aplica | BSD-3-Clause (código) | TorchVision |

La comparación se limita a los modelos de origen, ya que no se aportan datos de rendimiento del paquete frente a alternativas.

## Limitaciones y advertencias

- Licencia `mixed-research-only`: uso exclusivamente no comercial y académico; no apta para producción comercial.
- Los artefactos derivan de modelos con licencias propias (Apple ML Research Model License, Apache-2.0 para Chinese-CLIP, BSD-3-Clause para TorchVision); deben respetarse todas.
- No se concede ningún derecho adicional sobre ImageNet ni sobre los pesos originales.
- Formas de entrada fijas: no admite entradas de tamaño variable sin recompilar.
- Idiomas limitados a chino e inglés; no se documenta cobertura adicional.
- No es un modelo generativo: no produce texto libre ni razonamiento; su función es la extracción de características.
- Riesgo de sesgos heredados de los modelos de origen (MobileCLIP, Chinese-CLIP, ResNet50), no evaluados en esta distribución.
- Las revisiones de código en los registros no identifican las revisiones de los checkpoints originales; para reproducibilidad deben usarse los artefactos fijados y sus SHA-256.
- El paquete no incluye código de servicio, galería ni datos de usuario; requiere integrar el runtime por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhouxzh/smart-album-ascend310
- Aviso de licencia: https://huggingface.co/zhouxzh/smart-album-ascend310/blob/main/8t-ascend310b4-v1.0.0/NOTICE.txt
- Código fuente del caso 7: https://github.com/zhouxzh/Ascend310/tree/9b7f87594a0bbbc9cd996572abbfe99a1052a860/samples/case7
- Modelo de origen MobileCLIP-S0: https://huggingface.co/apple/MobileCLIP-S0
- Repositorio MobileCLIP: https://github.com/apple/ml-mobileclip
- Tokenizador inglés: https://huggingface.co/openai/clip-vit-base-patch32
- Modelo de origen Chinese-CLIP RN50: https://huggingface.co/OFA-Sys/chinese-clip-rn50
