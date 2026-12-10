# OneScience-Group/pysteps

## Resumen

pysteps es un marco de trabajo (framework) de código abierto para la predicción probabilística de precipitación a muy corto plazo (nowcasting). No se trata de un modelo de lenguaje ni de una red neuronal con pesos preentrenados, sino de una reproducción de ingeniería del método STEPS (Short-Term Ensemble Prediction System), que combina flujo óptico, descomposición en cascada, modelos autorregresivos AR(2) y generación de conjuntos (ensembles) para estimar la incertidumbre de la predicción.

El método original fue desarrollado por equipos del Instituto Meteorológico Finlandés, MeteoSwiss, ETH Zúrich, la Universidad Estatal de Colorado y colaboradores, y se publicó en el artículo "Pysteps: an open-source Python library for probabilistic precipitation nowcasting (v1.0)" (Geoscientific Model Development, 2019). Esta reproducción, alojada por OneScience-Group, se centra en los componentes de flujo óptico, cascada, AR(2) y STEPS.

La relevancia de este repositorio es práctica: permite ejecutar un pipeline completo de nowcasting probabilístico (estimación de movimiento, descomposición de escala, parametrización autorregresiva y generación de ensembles) sobre secuencias de radar con intervalos de cinco minutos, con horizontes de una a tres horas. Al no depender de pesos neuronales preentrenados, los parámetros se estiman en línea a partir de los propios datos de radar, lo que simplifica el despliegue pero limita su naturaleza a un sistema estadístico clásico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flujo óptico + descomposición en cascada + modelo autorregresivo AR(2) + generación de ensembles STEPS (no es una red neuronal transformer) |
| Parámetros totales | No disponible (no hay pesos neuronales; los parámetros se estiman en línea) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; opera sobre secuencias de radar con intervalos de 5 minutos y horizontes de 1 a 3 horas |
| Tipos de cuantización | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | en (inglés) en la documentación y etiquetas |
| Licencia | Apache-2.0 (repositorio); el software original pysteps es BSD-3-Clause y el artículo CC BY 4.0 |
| Formato de pesos | No disponible (no se incluyen pesos en `weight/`) |

## Arquitectura y entrenamiento

La arquitectura no es la de un modelo de aprendizaje profundo convencional. El sistema estima en línea tres componentes a partir de secuencias de radar: el campo de movimiento mediante flujo óptico, una descomposición en cascada de las escalas espaciales de la precipitación y un modelo autorregresivo de orden 2, AR(2), que captura la evolución temporal de cada nivel de la cascada. Sobre esta base, el módulo STEPS genera un conjunto finito de miembros de ensemble que representa la incertidumbre de la predicción.

No existe entrenamiento por gradiente offline: la model card indica explícitamente que STEPS no requiere entrenamiento con gradientes y que los parámetros se estiman en línea. La inferencia produce un ensemble de forma `[24,12,128,128]` (24 miembros, 12 pasos temporales y rejilla de 128×128), y la evaluación reporta RMSE y dispersión (spread) del ensemble. Los datos de referencia proceden de secuencias de radar de cinco minutos recogidas en varios países.

## Capacidades

- Predicción probabilística de precipitación a muy corto plazo (nowcasting) con horizontes de una a tres horas.
- Estimación de movimiento mediante flujo óptico sobre secuencias de radar.
- Descomposición en cascada de escalas espaciales de la precipitación.
- Modelado autorregresivo AR(2) de la evolución temporal por nivel de cascada.
- Generación de ensembles STEPS para análisis de incertidumbre.
- Evaluación cuantitativa mediante RMSE y dispersión del ensemble.
- Ejecución en GPU, DCU (aceleradores compatibles con DTK 25.04.2) y CPU para validación de conectividad con configuración de muestra pequeña.
- Soporte de entrenamiento distribuido mediante `torchrun` con múltiples procesos (por ejemplo, `--nproc_per_node=2`).
- No dispone de tool calling, capacidades de agente, visión general ni audio; su dominio es exclusivamente meteorológico.

## Casos de uso

- Nowcasting operativo de precipitación en servicios meteorológicos: el sistema estima el movimiento y la evolución de las células de lluvia a partir de radar y genera un ensemble a una a tres horas, adecuado para avisos de lluvia intensa a corto plazo.
- Análisis de incertidumbre en predicciones de precipitación: la generación de 24 miembros permite cuantificar la dispersión de la predicción y comunicar rangos de probabilidad en lugar de una única trayectoria determinista.
- Validación y calibración de sistemas de alerta temprana: el cálculo de RMSE y spread del ensemble sirve para evaluar la fiabilidad del sistema antes de integrarlo en un pipeline de alertas.
- Investigación académica en nowcasting: al ser una reproducción del método STEPS, permite reproducir experimentos del artículo original y comparar variantes de flujo óptico, cascada o AR(2).
- Procesamiento por lotes de archivos de radar históricos: el pipeline (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) permite ejecutar sobre secuencias de cinco minutos y obtener métricas agregadas.
- Despliegue en infraestructura con aceleradores variados: la compatibilidad con GPU y DCU (DTK 25.04.2) facilita su uso en clústeres heterogéneos, y la validación en CPU con muestra pequeña permite pruebas de conectividad sin acelerador.
- Integración en cadenas de procesamiento hidrológico: las predicciones probabilísticas de lluvia a corto plazo pueden alimentar modelos de escorrentía o de crecidas urbanas que necesiten escenarios de precipitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que la evaluación reporta RMSE y dispersión del ensemble, sin cifras concretas ni comparación con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al no haber pesos neuronales, el consumo depende del tamaño de la rejilla, del número de miembros del ensemble y de la implementación; el ensemble de referencia es `[24,12,128,128]`.
- GPU recomendadas: la model card recomienda GPU o DCU de forma genérica, sin especificar modelos concretos.
- DCU: requiere DTK 25.04.2 o una versión compatible recomendada por OneScience.
- CPU: válida para validación de conectividad con la configuración de muestra pequeña por defecto.
- Cabe en GPU de consumo: no disponible (no se especifican requisitos de memoria).
- Opciones de despliegue: scripts de Python del repositorio (`fake_data.py`, `train.py`, `inference.py`, `result.py`), con soporte de `torchrun` para ejecución distribuida; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de sistema.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Tipo | Horizonte | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pysteps (esta reproducción) | Nowcasting probabilístico por radar | 1-3 h | Flujo óptico + cascada + AR(2) + STEPS | Apache-2.0 (repo); BSD-3-Clause (software original) | Hugging Face y GitHub oficial |
| pysteps oficial (pySTEPS/pysteps) | Nowcasting probabilístico por radar | 1-3 h | Implementación de referencia del mismo método | BSD-3-Clause | GitHub |
| Modelos de nowcasting basados en aprendizaje profundo (por ejemplo, variantes tipo U-Net o ConvLSTM) | Nowcasting determinista o probabilístico | Variable | Redes neuronales entrenadas con gradientes | Variable | Variable |

La comparación con alternativas de aprendizaje profundo no puede cuantificarse porque no se han proporcionado datos de rendimiento de ninguno de los sistemas en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no hace código ni matemáticas; cualquier uso fuera del nowcasting de precipitación por radar es inadecuado.
- No incluye pesos preentrenados en `weight/`; los parámetros se estiman en línea, por lo que no se puede "cargar" como un modelo neuronal convencional.
- El horizonte útil está acotado a una a tres horas; más allá, la habilidad del nowcasting por radar decae.
- Depende de la calidad y disponibilidad de secuencias de radar con intervalos de cinco minutos; datos ausentes o ruidosos degradan la estimación de movimiento y la cascada.
- La licencia del repositorio es Apache-2.0, pero el software original es BSD-3-Clause, el artículo CC BY 4.0 y los datos de radar conservan sus propios términos; es necesario revisar cada uno para uso comercial o redistribución.
- La documentación y las etiquetas están en inglés; no se declaran capacidades multilingües.
- No se han publicado cifras de benchmarks, latencia ni requisitos de memoria, lo que dificulta planificar un despliegue en producción sin pruebas propias.
- Al ser una reproducción independiente, puede divergir de la implementación oficial de pysteps en detalles de implementación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OneScience-Group/pysteps
- Artículo original (DOI): https://doi.org/10.5194/gmd-12-4185-2019
- Software oficial pysteps: https://github.com/pySTEPS/pysteps
