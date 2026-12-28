# renyxin/LocalAlbum-Models

## Resumen

LocalAlbum-Models es un repositorio de paquetes de modelos de IA preempaquetados para la aplicación Android LocalAlbum (edición full) y su compañero de escritorio (pc_scanner). Lo publica el usuario renyxin en Hugging Face y agrupa, en un único repositorio de 18,9 GB, una colección heterogénea de modelos ONNX y TFLite orientados a la gestión local de una biblioteca de fotografías: búsqueda semántica, reconocimiento y agrupación de rostros, clasificación de escenas y OCR. El problema que resuelve es puramente operativo: ofrecer una fuente única, verificable con SHA-256 y descargable sin conexión, de todos los paquetes que la aplicación necesita para funcionar íntegramente en local sin enviar datos a servicios en la nube.

El repositorio no contiene un modelo generativo propio ni un transformador de lenguaje de gran tamaño; contiene varios modelos pequeños y medianos, cada uno con su licencia upstream independiente, empaquetados como archivos `.zip` que el usuario importa mediante el selector de archivos SAF de Android o copia en `dist/model_packages/` en el PC. La gestión se articula a través de un `catalog.json` con URLs oficiales y de espejo (hf-mirror.com) y de un script `model_hub.py` de descarga por línea de comandos. La relevancia actual está en la tendencia hacia el procesamiento de imágenes completamente offline por motivos de privacidad, y este repositorio actúa como catálogo de referencia de ese ecosistema concreto.

La información disponible no especifica parámetros, arquitecturas internas detalladas ni resultados de benchmarks de los modelos incluidos; las especificaciones se limitan al tipo de arquitectura declarada en el catálogo, el tamaño en MB de cada paquete y las licencias upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heterogénea: CLIP dual encoder (ONNX), SCRFD+ArcFace (ONNX), clasificador de imágenes TFLite (MobileNetV3), PP-OCR DB+CTC (ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (los paquetes se distribuyen en formato ONNX/TFLite; no se detallan niveles de cuantización) |
| Idiomas soportados | OCR equilibrado chino-inglés (paquete `ppocr-v6det-v5rec`); resto no aplica o no disponible |
| Licencia | other (repositorio); licencias upstream por paquete: MIT, Apache-2.0 y Non-Commercial Research Only |
| Formato de pesos | ONNX y TFLite empaquetados en archivos `.zip` |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica un modelo uniforme: redistribuye paquetes de terceros. Cada slot funcional corresponde a una familia arquitectónica distinta. El slot `semantic` usa codificadores duales CLIP basados en EVA-02 (variantes B/16 a 224 y L/14 a 336, 97,6 MB y 268,6 MB respectivamente) para búsqueda semántica texto-imagen. El slot `face` usa el pipeline SCRFD para detección más ArcFace para extracción de embeddings, con variantes de InsightFace (buffalo-s, buffalo-m, buffalo-l), AntelopeV2 (Glint360K-R100) y AuraFace v1. El slot `scene` usa MobileNetV3-Large en TFLite (19,4 MB) para clasificación de escenas sobre ImageNet-1K. El slot `ocr` usa PP-OCR con detector DB y reconocedor CTC (21,2 MB) para chino e inglés.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición de los datasets upstream, ni procesos de ajuste fino como RLHF o DPO, porque los modelos son redistribuciones de checkpoints preexistentes de sus respectivos autores. Tampoco se documentan innovaciones técnicas propias del repositorio salvo el sistema de empaquetado, la verificación de integridad por SHA-256 y la doble fuente de descarga oficial y espejo.

## Capacidades

- Búsqueda semántica de imágenes mediante texto con codificadores CLIP duales (EVA-02), en dos niveles de precisión.
- Detección y agrupación de rostros con SCRFD y ArcFace en varias variantes de tamaño y precisión, desde ~14 MB hasta ~246 MB.
- Clasificación de escenas y objetos con MobileNetV3-Large sobre ImageNet-1K.
- OCR en chino e inglés con PP-OCR (detector DB más reconocedor CTC), apto tanto en móvil como en PC.
- Ejecución completamente offline en Android y en PC, sin llamadas de red desde la aplicación móvil.
- Importación de paquetes `.zip` mediante SAF en Android y carga en caliente en el compañero de escritorio.
- Verificación de integridad mediante SHA-256 y descarga programática con `scripts/model_hub.py`.
- No incluye generación de texto, razonamiento, código, tool calling, capacidades de agentes ni modo thinking.

## Casos de uso

- Organización de bibliotecas fotográficas personales: los paquetes CLIP permiten indexar miles de fotos en el dispositivo y recuperarlas escribiendo consultas en lenguaje natural, sin subir imágenes a la nube. El paquete ligero de 97,6 MB es adecuado para móviles de gama media; el de 268,6 MB para mayor precisión.
- Agrupación automática de personas en álbumes: los modelos InsightFace y AntelopeV2 detectan y agrupan rostros por identidad; la variante buffalo-s (~14 MB) sirve para dispositivos antiguos y AntelopeV2 R100 para colecciones grandes donde la precisión es crítica.
- Digitalización de documentos con reconocimiento de texto: PP-OCR en 21,2 MB procesa tarjetas, recibos o capturas de pantalla en chino e inglés e inserta el texto como metadatos buscables en la biblioteca.
- Clasificación por escena y etiquetado automático: MobileNetV3-Large en 19,4 MB etiqueta cada imagen con categorías de ImageNet y permite filtros rápidos por playa, montaña, comida o animales.
- Despliegue en dispositivos sin conectividad o con restricciones de privacidad: la arquitectura de paquetes importables por SAF y la ausencia de llamadas de red hacen del repositorio la opción para entornos de empresa o personales con requisitos estrictos de confidencialidad.
- Integración en un pipeline de escritorio con `pc_scanner`: los modelos de cara, escena y OCR pueden cargarse en `dist/model_packages/` y combinarse con el escaneo por lotes del compañero de PC para procesar bibliotecas grandes en lote.
- Descarga programática en entornos con acceso restringido a Hugging Face: el script `model_hub.py` con opción `--hf-mirror` automatiza la obtención de los paquetes desde el espejo chino con verificación de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; los modelos son de visión, no de lenguaje, y pueden ejecutarse en CPU o con aceleración gráfica opcional. Las estimaciones de memoria dependen del runtime (ONNX Runtime, ONNX Runtime Mobile o TFLite) y de la cuantización, que no se detalla.
- GPU recomendadas: no se especifican; los paquetes están diseñados para ejecutarse en el propio teléfono Android o en CPU de PC. Cualquier GPU compatible con ONNX Runtime o con el acelerador NNAPI de Android puede aprovecharse.
- Cabe en consumer GPU: sí, por las dimensiones de los modelos (los mayores superan por poco los 200 MB), aunque no es requisito.
- Opciones de despliegue: ONNX Runtime (móvil y escritorio), NNAPI en Android para TFLite, y el companion `pc_scanner` con carga en caliente desde `dist/model_packages/`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos formatos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Uso offline | Notas |
|---|---|---|---|---|---|
| LocalAlbum-Models (este repositorio) | Colección de paquetes ONNX/TFLite para visión | 18,9 GB total; paquetes individuales de 14 MB a 269 MB | Licencia del repositorio: other; licencias upstream variables | Sí | Catálogo integrado para Android y PC, con espejo en hf-mirror |
| Open CLIP (LAION / EVA-02) | Codificador dual CLIP | Variantes de ~97 MB a ~269 MB | MIT (en las variantes incluidas) | Sí, si se empaqueta | Componente individual equivalente al slot `semantic` |
| InsightFace (buffalo family) | Detección y reconocimiento facial | ~14 MB a ~167 MB según variante | MIT para código; modelos con restricciones de investigación | Sí | Componente individual equivalente al slot `face` |
| PP-OCR (PaddleOCR) | Detección + reconocimiento OCR | ~21 MB en la variante móvil | Apache-2.0 | Sí | Componente individual equivalente al slot `ocr` |

La diferencia clave de este repositorio frente a los paquetes upstream por separado es la curaduría: versiones concretas, empaquetado `.zip` para SAF, catálogo `catalog.json` con SHA-256 y doble URL oficial y espejo. No se ha encontrado un repositorio equivalente que agrupe estas mismas capacidades para bibliotecas fotográficas locales.

## Limitaciones y advertencias

- El repositorio no es un modelo único sino un catálogo: cada paquete tiene su propia licencia upstream, por lo que el uso comercial debe verificarse paquete a paquete. En particular, los modelos InsightFace y AntelopeV2 están marcados como "Non-Commercial Research Only"; solo AuraFace v1 (Apache-2.0) y los de búsqueda semántica (MIT) y OCR (Apache-2.0) admiten uso comercial en los términos declarados.
- La licencia global del repositorio es "other"; no se detalla el texto completo del acuerdo y conviene revisarlo antes de redistribuir o integrar los paquetes en productos propios.
- No se han publicado datos de benchmarks, parámetros exactos ni métricas de precisión por paquete; las descripciones de precisión son cualitativas.
- El OCR solo se especifica para chino e inglés; el rendimiento en castellano u otros idiomas no está confirmado.
- Los modelos de reconocimiento facial tienen sesgos conocidos de acuerdo con sus propios papers upstream, que no se detallan en esta información; deben considerarse antes de emplearlos en decisiones automatizadas sobre personas.
- La importación en Android está pensada exclusivamente mediante SAF y paquetes `.zip` sin descomprimir; un uso distinto del flujo previsto puede no ser soportado.
- El tamaño total de 18,9 GB implica consumo de almacenamiento considerable en móviles; los usuarios deben descargar solo los paquetes correspondientes a los slots que necesiten.
- El proyecto está en versión v0.5.0, por lo que la interfaz, los formatos y el catálogo pueden cambiar entre versiones.
- No se documenta soporte de aceleración gráfica concreta, latencias ni throughput, lo que dificulta estimar prestaciones en producción sin medirlas en cada dispositivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/renyxin/LocalAlbum-Models
- Espejo en China: https://hf-mirror.com/renyxin/LocalAlbum-Models
- Catálogo con hashes: https://hf-mirror.com/renyxin/LocalAlbum-Models/raw/main/catalog.json
- GitHub del proyecto: https://github.com/r-y-ren/Local-Album
- Release v0.5.0: https://github.com/r-y-ren/Local-Album/releases/tag/v0.5.0
- Guía Android: https://github.com/r-y-ren/Local-Album/blob/main/docs/ANDROID_GUIDE.md
- Guía Android (inglés): https://github.com/r-y-ren/Local-Album/blob/main/docs/ANDROID_GUIDE.en.md
- Guía del companion de PC: https://github.com/r-y-ren/Local-Album/blob/main/docs/PC_COMPANION_GUIDE.md
- Guía del companion de PC (inglés): https://github.com/r-y-ren/Local-Album/blob/main/docs/PC_COMPANION_GUIDE.en.md
