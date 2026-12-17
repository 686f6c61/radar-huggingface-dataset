# sammlapp/BirdNET-v3.0

## Resumen
BirdNET v3.0 es un modelo de clasificación acústica de aves desarrollado por el K. Lisa Yang Center for Conservation Bioacoustics (Cornell Lab of Ornithology) en colaboración con la Chemnitz University of Technology. No es un modelo de lenguaje, sino un clasificador de audio entrenado para identificar especies de aves a partir de grabaciones de sonido ambiental, un caso de uso clave en bioacústica y monitorización de biodiversidad.

El repositorio de Hugging Face es una réplica de los artefactos publicados en Zenodo (versión 3.0.1, descargada el 3 de diciembre de 2026) que incluye los pesos en PyTorch (.pt), el modelo ONNX FP16 podado, el GeoModel v3.0.5, la tabla de etiquetas de especies y la taxonomía. El autor del repositorio (sammlapp) indica explícitamente que solo lo aloja para proporcionar una descarga estable desde el Bioacoustics Model Zoo.

La relevancia del modelo radica en su uso en proyectos de conservación: permite procesar grandes volúmenes de audio de campo para detectar y censar poblaciones de aves de forma automatizada, con licencia Apache 2.0 y una política de uso aceptable asociada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de audio; arquitectura no detallada en la información) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto) |
| Tipos de cuantización | FP16 (ONNX podado); formatos adicionales (tflite, coreml) en Zenodo |
| Idiomas soportados | No disponible (modelo de audio, no lingüístico) |
| Licencia | Apache 2.0 con política de uso aceptable |
| Formato de pesos | PyTorch (.pt), ONNX (FP16 podado), TFLite, CoreML |

## Arquitectura y entrenamiento
La información proporcionada no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención o representación de audio). Se trata de un clasificador de sonido entrenado para predecir especies de aves a partir de audio, pero no se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables a un clasificador de audio).

El repositorio incluye además el BirdNET GeoModel v3.0.5, un componente auxiliar que probablemente incorpora información geográfica para filtrar o priorizar especies según la ubicación, aunque su funcionamiento no se describe en la información disponible. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades
- Clasificación de especies de aves a partir de grabaciones de audio ambiental.
- Procesamiento de audio en múltiples formatos de despliegue: PyTorch, ONNX (FP16 podado), TFLite y CoreML.
- Integración con información geográfica mediante el GeoModel v3.0.5 para refinar las predicciones según la región.
- Uso en pipelines de análisis bioacústico a gran escala mediante el paquete BirdNET-Analyze.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling.
- No se documentan capacidades multilingües ni de agentes (no aplicables).

## Casos de uso
- Monitorización de biodiversidad en reservas naturales: el modelo procesa grabaciones continuas de sensores acústicos para censar especies de aves y detectar cambios en la comunidad a lo largo del tiempo.
- Estudios de conservación a gran escala: integrado en BirdNET-Analyze, permite analizar miles de horas de audio de campo de forma automatizada, reduciendo el trabajo manual de identificación por expertos.
- Evaluación de impacto ambiental: se emplea para caracterizar la avifauna presente en una zona antes y después de proyectos de infraestructura, usando el GeoModel para filtrar especies plausibles según la ubicación.
- Investigación ecológica y académica: los investigadores pueden usar los pesos ONNX o PyTorch para reproducir análisis y comparar resultados con la versión publicada en Zenodo.
- Aplicaciones móviles y de campo: los formatos TFLite y CoreML permiten desplegar el modelo en dispositivos móviles o embebidos para identificación de aves en tiempo real durante muestreos de campo.
- Educación y ciencia ciudadana: integrado en aplicaciones que ayudan a aficionados a identificar cantos de aves, contribuyendo a bases de datos de observaciones.
- Despliegue en servicios de análisis acústico: el formato ONNX FP16 podado facilita la inferencia en servidores con requisitos de memoria reducidos para procesamiento por lotes de audio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 1.6 GB, lo que sugiere que el modelo completo cabe holgadamente en GPU de consumo, aunque no se especifica el consumo exacto.
- GPU recomendadas: no disponibles en la información; al ser un clasificador de audio de tamaño moderado, es probable que funcione en GPU de consumo (RTX 3060 o superiores) y en CPU, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el formato ONNX FP16 podado y los formatos TFLite/CoreML apuntan a despliegue en dispositivos de recursos limitados.
- Opciones de despliegue: PyTorch, ONNX Runtime, TFLite, CoreML y el paquete BirdNET-Analyze.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. BirdNET es un proyecto de referencia en bioacústica, pero no se ofrecen datos de alternativas (como Perch, Google Bird Vocalization Classifier u otros) en la información disponible para establecer una comparativa con parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias
- Modelo especializado exclusivamente en clasificación de audio de aves; no es un modelo de lenguaje ni sirve para tareas de texto, código o visión.
- No se documentan sesgos conocidos, pero al ser un clasificador entrenado con datos de audio, su rendimiento puede degradarse con especies raras, grabaciones de baja calidad o sonidos superpuestos.
- Riesgo de falsos positivos y negativos en la identificación de especies; no se proporcionan métricas de precisión o recall en la información disponible.
- La licencia Apache 2.0 incluye una política de uso aceptable (ACCEPTABLE_USE.md) que debe revisarse antes de uso comercial o en producción.
- El repositorio de Hugging Face es una réplica de Zenodo; la versión canónica y los formatos adicionales (tflite) están en Zenodo, por lo que conviene verificar la versión antes de desplegar.
- No se especifican limitaciones de contexto ni de idioma porque no aplican a un modelo de audio, pero tampoco se documentan restricciones de cobertura geográfica o de especies.
- La fecha de creación del repositorio (diciembre de 2026) y la referencia a la descarga desde Zenodo v3.0.1 deben tenerse en cuenta para trazabilidad de versiones.

## Enlaces
- Hugging Face: https://huggingface.co/sammlapp/BirdNET-v3.0
- Proyecto BirdNET: https://birdnet.cornell.edu
- Zenodo (publicación del modelo): https://zenodo.org/records/24362980
- Repositorio BirdNET-Analyzer: https://github.com/birdnet-team/BirdNET-Analyzer
- Política de uso aceptable: https://github.com/birdnet-team/model-converter/blob/main/ACCEPTABLE_USE.md
