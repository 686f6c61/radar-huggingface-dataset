# OneScience-Group/DOFA

## Resumen

DOFA (Dynamic One-For-All) es un modelo fundacional de un solo backbone para imágenes de teledetección multisensor, desarrollado por un equipo de investigación con participación de la Universidad de Wuhan y distribuido a través de la organización OneScience-Group. El modelo aborda un problema estructural en la teledetección por satélite: cada sensor (Sentinel-1, Sentinel-2, NAIP, EnMAP, Gaofen) captura un número distinto de canales con respuestas espectrales diferentes, lo que tradicionalmente obliga a entrenar un modelo por sensor. DOFA genera pesos adaptativos por banda mediante una hiperred condicionada por longitud de onda, de modo que un único checkpoint procesa observaciones con cualquier número de canales.

La arquitectura es un transformer con patch-embedding y capas de decodificación dinámicas: las longitudes de onda centrales de cada canal actúan como condición de entrada para generar los pesos correspondientes. El preentrenamiento se realizó con enmascaramiento multimodal sobre cinco sensores, incluyendo entradas Gaofen de 4 canales y EnMAP de 202 canales.

Es relevante ahora porque el ecosistema OneScience ofrece una integración práctica (paquete `onescience[earth-gpu]` / `onescience[earth-dcu]`, scripts de entrenamiento e inferencia, soporte de `torchrun` para entrenamiento distribuido) orientada a validar flujos de trabajo de ciencia de datos terrestre. No obstante, en el momento de redactar esta ficha los pesos entrenados aún no están publicados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con hiperred condicionada por longitud de onda (dynamic patch-embedding y decoding weights) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada espacial de 224x224 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (metadatos del modelo; el modelo opera sobre datos de imagen, no texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`dofa.pt`); pesos aún no publicados en el repositorio |

## Arquitectura y entrenamiento

DOFA se apoya en la idea de "plasticidad neuronal" aplicada a modelos fundacionales: en lugar de fijar el número de canales de entrada, una hiperred recibe la longitud de onda central de cada canal y genera dinámicamente los pesos del patch-embedding y de las capas de decodificación. Esto permite que un mismo backbone procese Sentinel-1 (2 canales), Sentinel-2 (9 canales), NAIP (3 canales), EnMAP (202 canales) y Gaofen (4 canales) sin duplicar parámetros ni checkpoints.

El preentrenamiento es de tipo masked pretraining multisensor: se enmascaran regiones de la imagen y el modelo debe reconstruirlas, lo que fuerza el aprendizaje de representaciones compartidas entre sensores con resoluciones espectrales muy distintas. El protocolo de entrada definido por los autores es `images: float32 [N,C,224,224]`, `wavelengths: float32 [C]`, `modality: string` y `data_range: float`, lo que hace explícita la dependencia de la longitud de onda en cada muestra. El repositorio incluye datos sintéticos (una muestra de 224x224 por split y modalidad) para validar el flujo de entrenamiento, inferencia y evaluación, pero los autores advierten que esos resultados no representan el rendimiento del paper; los experimentos formales requieren la escala de datos y el calendario de entrenamiento originales.

## Capacidades

- Representación multimodal de teledetección: un único checkpoint procesa cinco modalidades con distinto número de canales.
- Reconstrucción enmascarada de imágenes por sensor (masked reconstruction).
- Clasificación de cobertura del suelo y de escenas de teledetección mediante fine-tuning de las representaciones compartidas.
- Segmentación semántica a nivel de píxel (inundaciones, cobertura del suelo) transfiriendo características conscientes de la longitud de onda.
- Adaptación cruzada entre sensores (cross-sensor downstream task adaptation).
- Entrenamiento distribuido multiacelerador mediante `torchrun`.
- Soporte de GPU y DCU (aceleradores nacionales, con DTK 25.04.2 o superior).
- No soporta tool calling, agentes, ni generación de texto: es un modelo de visión por satélite, no un LLM.

## Casos de uso

- Preentrenamiento multisensor: usar las longitudes de onda centrales como condición para generar los pesos dinámicos del patch-embedding y del decodificador, aprovechando datos de varios sensores en un solo ciclo de entrenamiento.
- Aprendizaje de representaciones entre modalidades: mantener un único checkpoint que procese Sentinel-1, Sentinel-2, NAIP, EnMAP y Gaofen, reduciendo el coste de mantenimiento frente a un modelo por sensor.
- Clasificación de cobertura del suelo: hacer fine-tuning de las representaciones compartidas sobre etiquetas de cobertura para distintos sensores, reutilizando el mismo backbone.
- Segmentación semántica de inundaciones: transferir las características conscientes de la longitud de onda a tareas de segmentación a nivel de píxel y ajustarlas con datos locales etiquetados.
- Validación de ingeniería local: ejecutar `scripts/fake_data.py`, `scripts/train.py`, `scripts/inference.py` y `scripts/result.py` con datos sintéticos para comprobar el pipeline completo antes de invertir en datos reales.
- Entrenamiento distribuido en clúster: lanzar `torchrun --nproc_per_node=8 scripts/train.py` para escalar el preentrenamiento en GPU o DCU, con el paquete `onescience[earth-gpu]` o `onescience[earth-dcu]`.
- Evaluación de reconstrucción: medir MSE, MAE, PSNR y ratio de máscara sobre regiones enmascaradas y generar figuras comparativas por modalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona métricas de evaluación (MSE, MAE, PSNR, mask ratio) pero solo sobre datos sintéticos, y los propios autores advierten que esos valores no representan el rendimiento del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del modelo no se especifica en la información proporcionada).
- GPU recomendadas: no disponible; los autores recomiendan GPU o DCU, sin modelos concretos.
- DCU: requiere DTK 25.04.2 o superior (o la versión recomendada por OneScience para el clúster actual).
- CPU: válida solo para validación de conectividad con configuración pequeña; entrenamiento e inferencia completos son más lentos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: scripts propios de PyTorch (`scripts/train.py`, `scripts/inference.py`), paquete `onescience[earth-gpu]` / `onescience[earth-dcu]`, entrenamiento distribuido con `torchrun`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos fundacionales de teledetección ni datos de rendimiento que permitan establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Los pesos entrenados no están publicados todavía: el repositorio indica que se subirán "en un futuro próximo", por lo que no es posible usar el modelo preentrenado en producción actualmente.
- Los datos sintéticos incluidos solo validan el flujo de ingeniería; sus métricas no son representativas del rendimiento real.
- El protocolo NPZ de entrada no coincide con el formato de descarga original de los datasets: los datos reales deben preprocesarse y convertirse.
- Las longitudes de onda sintéticas de EnMAP son aproximaciones equiespaciadas para validación del protocolo, no las longitudes de onda reales del sensor.
- El modelo está orientado a datos de imagen de teledetección; no es un modelo de lenguaje y no dispone de generación de texto, tool calling ni capacidades de agente.
- Idiomas: los metadatos declaran únicamente inglés; no hay información sobre otros idiomas.
- Riesgo de sesgo y alucinación: no evaluado en la información disponible; al ser un modelo de reconstrucción y clasificación, el riesgo se traduce en errores de reconstrucción o clasificación, no en alucinación textual.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los datasets de origen (Sentinel, NAIP, EnMAP, Gaofen) antes de reutilizar datos o derivados.
- El repositorio apunta a un espejo PyPI propio (`mirrors.onescience.ai`) y a un entorno online OneCode; conviene revisar la cadena de suministro antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/DOFA
- Paper: https://arxiv.org/abs/2403.15356
- Repositorio principal OneScience (Gitee): https://gitee.com/onescience-ai/onescience
- Repositorio de skills OneScience (Gitee): https://gitee.com/onesc (enlace truncado en la información disponible)
- Entorno online OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
