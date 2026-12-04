# Spatenfe/animal-live-weights

## Resumen

Animal Live weights es un repositorio de pesos que recopila copias sin modificar de dos modelos publicados de bioacústica: WhAM (Whale Acoustics Model), desarrollado por Project CETI y presentado en NeurIPS 2025, y Perch 2.0, el clasificador de vocalizaciones de aves de Google exportado para CPU. El autor del repositorio, Spatenfe, no entrena ni modifica ninguno de los dos modelos: su función es servir como espejo de descarga para el Space Animal Live, que los obtiene al arrancar.

El repositorio no constituye un modelo único ni una arquitectura propia, sino un contenedor de artefactos heterogéneos: los pesos de WhAM en formato PyTorch (`coarse.pth` y `codec.pth`) y el export de Perch 2.0 en formato TensorFlow/Keras para CPU. Por ello, la ficha describe el conjunto como distribución de pesos y detalla por separado las características de cada componente cuando la información disponible lo permite.

Su relevancia es acotada y práctica: facilita el despliegue reproducible de un pipeline de bioacústica (detección y clasificación de vocalizaciones animales) sin depender de descargas desde Zenodo o Kaggle, a costa de mezclar dos licencias distintas (CC-BY-NC-ND-4.0 para WhAM y Apache-2.0 para Perch 2.0). No hay información sobre parámetros, contexto ni idiomas, porque no se trata de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (contenedor de dos modelos: WhAM y Perch 2.0) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de audio, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (entrada de audio; etiquetas de especies) |
| Licencia | Mixta: CC-BY-NC-ND-4.0 (WhAM) y Apache-2.0 (Perch 2.0) |
| Formato de pesos | PyTorch (`wham/coarse.pth`, `wham/codec.pth`) y TensorFlow/Keras (`perch/perch_v2_cpu/`) |
| Tamano del repositorio | 2,4 GB |
| Libreria declarada | tf-keras |
| Fecha de creacion | 2026-11-29 |

## Arquitectura y entrenamiento

El repositorio no define arquitectura ni proceso de entrenamiento propios. Contiene dos artefactos de terceros. WhAM es el modelo de acústica de ballenas de Project CETI, publicado en NeurIPS 2025 (arXiv 2512.02206), distribuido como dos checkpoints PyTorch: `coarse.pth`, presumiblemente la etapa de representación o agrupamiento grueso, y `codec.pth`, un codificador/decodificador de audio. La model card no detalla capas, dimensión de embedding ni datos de entrenamiento; esa información debe consultarse en el paper y el repositorio de código originales.

Perch 2.0 es el clasificador de vocalizaciones de aves de Google, exportado para CPU en formato TensorFlow 2 (`perch_v2_cpu/`). Es un modelo supervisado de clasificación de audio, entrenado sobre un corpus de grabaciones de aves; la model card de este repositorio no aporta cifras de tokens, horas de audio ni composición del dataset. No hay indicios de RLHF, DPO ni técnicas de alineación, ya que no son modelos generativos de lenguaje.

## Capacidades

- Clasificación y análisis de audio bioacústico: WhAM está orientado a vocalizaciones de ballenas y Perch 2.0 a vocalizaciones de aves.
- Extracción de representaciones de audio mediante el codificador de WhAM (`codec.pth`).
- Agrupamiento o representación gruesa de señales acústicas mediante `coarse.pth`.
- Clasificación de especies de aves a partir de audio con Perch 2.0 en CPU.
- Integración en un Space de Hugging Face con descarga automática de pesos al arranque.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No es un modelo multilingüe ni de texto: no genera lenguaje natural.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Monitorización de cetáceos: desplegar WhAM sobre grabaciones hidrofónicas para detectar y caracterizar vocalizaciones de ballenas en estudios de conservación, aprovechando que los pesos están disponibles como descarga directa sin depender de Zenodo.
- Inventario de avifauna: usar Perch 2.0 en CPU para clasificar grabaciones de campo y estimar presencia de especies en programas de ciencia ciudadana, con la ventaja de que el export CPU funciona en servidores sin GPU.
- Pipeline de bioacústica en el Space Animal Live: el repositorio sirve como origen de pesos para el Space `Spatenfe/Animal_Transltor`, que los descarga al iniciar; útil para replicar el entorno sin configuración manual.
- Investigación reproducible: citar y reutilizar los checkpoints originales en experimentos académicos, dado que son copias sin modificar y la model card remite explícitamente a las fuentes y a su citación.
- Prototipado de clasificadores de audio: emplear Perch 2.0 como extractor de características congelado para tareas downstream de clasificación de sonidos animales.
- Docencia y demostraciones: montar un ejemplo educativo de análisis bioacústico combinando ambos modelos en un mismo entorno de descarga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, recall, mAP ni comparaciones numéricas para WhAM ni para Perch 2.0; estos datos deben consultarse en el paper de WhAM (arXiv 2512.02206) y en la documentación de Perch 2.0 en Kaggle.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio pesa 2,4 GB en disco y Perch 2.0 está exportado para CPU, por lo que la inferencia de Perch no requiere GPU.
- GPU recomendadas: no disponibles para WhAM; al ser checkpoints PyTorch, se puede usar CUDA si el código original lo soporta, pero la model card no lo especifica.
- GPU de consumo: Perch 2.0 puede ejecutarse en CPU; WhAM no tiene requisitos documentados en esta ficha.
- Opciones de despliegue: TensorFlow/Keras para Perch 2.0 (etiqueta `tf-keras`), PyTorch para WhAM; el Space Animal Live los descarga en tiempo de arranque.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animal Live weights (este repo) | Contenedor de pesos de audio | No disponible | No aplica | Mixta (CC-BY-NC-ND-4.0 + Apache-2.0) | Hugging Face, 2,4 GB |
| WhAM (original) | Modelo de bioacústica de ballenas | No disponible | No aplica | CC-BY-NC-ND-4.0 | Zenodo 17633708 y GitHub Project-CETI/wham |
| Perch 2.0 (original) | Clasificador de aves | No disponible | No aplica | Apache-2.0 | Kaggle google/bird-vocalization-classifier |
| BirdNET | Clasificador de aves | No disponible | No aplica | No disponible en esta ficha | Distribución propia del proyecto |

La comparativa se limita a la procedencia y licencia, ya que no hay datos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo único: mezcla dos artefactos con licencias incompatibles para muchos usos; WhAM es CC-BY-NC-ND-4.0, lo que prohíbe uso comercial y obras derivadas.
- La licencia declarada es "other/mixed"; verificar la licencia de cada subcarpeta antes de cualquier despliegue en producción.
- El repositorio no aporta documentación técnica propia: parámetros, arquitectura y métricas deben obtenerse de las fuentes originales.
- Riesgo de desactualización: al ser copias estáticas, no recibe mejoras ni correcciones de los modelos originales.
- Perch 2.0 está limitado a clasificación de aves; WhAM a vocalizaciones de ballenas; ninguno cubre otros taxones de forma general.
- No hay garantías de soporte ni mantenimiento por parte del autor del repositorio.
- El tamaño de 2,4 GB y la descarga en el arranque del Space pueden ralentizar el inicio y consumir ancho de banda.
- No se dispone de información sobre sesgos, tasas de alucinación (no aplica a clasificación) ni cobertura geográfica o de especies.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Spatenfe/animal-live-weights
- Space Animal Live: https://huggingface.co/spaces/Spatenfe/Animal_Transltor
- WhAM en Zenodo: https://zenodo.org/records/17633708
- Código de WhAM: https://github.com/Project-CETI/wham
- Paper de WhAM: arXiv 2512.02206
- Perch 2.0 en Kaggle: https://www.kaggle.com/models/google/bird-vocalization-classifier
