# paradoxailab/pwm-dyn-v0.6-metr-la

## Resumen

PWM-Dyn v0.6 (variante METR-LA) es un modelo de predicción de series temporales espacio-temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de la serie Paradox World Model, concretamente el modelo número 11 de 56 publicados en el repositorio de la organización. Su tarea concreta es predecir los 12 pasos siguientes de tráfico sobre el conjunto de datos METR-LA, que recoge mediciones de 207 sensores de bucle en las autopistas de Los Ángeles.

El modelo es extremadamente compacto: 321.636 parámetros en un único checkpoint en formato PyTorch (`.pt`) de 1,3 MB. Se entrenó el 2-3 de noviembre de 2026 en un cuaderno de Kaggle y se publicó el 17 de noviembre de 2026 bajo licencia Apache-2.0. La versión v0.6 elimina la entrada de climatología presente en versiones anteriores (v0.4) y, según el autor, supera a v0.3 en los conjuntos PEMS08 y PEMS04, además de obtener los mejores resultados en PEMS04, PEMS07, METR-LA y PEMS-BAY frente a reejecuciones de STID, Graph WaveNet y STAEformer.

Su relevancia es de nicho: no es un modelo de lenguaje ni un modelo fundacional general, sino un checkpoint de investigación especializado en forecasting de tráfico con un tamaño mínimo, pensado para reproducir y comparar experimentos en el benchmark propio del autor (ParadoxBench-1.1, Track A).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el código está en el repositorio de GitHub del autor; la configuración se guarda en `ck['cfg']`) |
| Parámetros totales | 321.636 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (tarea de forecasting: predice 12 pasos hacia delante sobre 207 sensores) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, 1.314.354 bytes, SHA-256 `5c65bb2986ef4e5e8da4d492bb2ed629f6d21d283e971c41e94f4a3997a9fe4f`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Se sabe que el código de la arquitectura de esta versión está en el repositorio de GitHub `paradoxailab/paradox-world-model` y que la configuración de entrenamiento se almacena dentro del propio checkpoint en la clave `ck['cfg']`. El modelo pertenece a la familia PWM-Dyn, etiquetada como "paradox-world-model" y "spatiotemporal", y está orientado a forecasting de tráfico y series temporales espacio-temporales. Con 321.636 parámetros, se trata de un modelo de escala muy reducida, coherente con modelos especializados en grafos espacio-temporales para datos de sensores.

El entrenamiento se realizó los días 2 y 3 de noviembre de 2026 en un cuaderno de Kaggle (identificador `d0ba070ac4`, versión 365009705). Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y términos se documentan en `DATA_SOURCES.md` del repositorio de GitHub. El conjunto de datos de evaluación y entrenamiento es METR-LA (207 sensores de bucle en autopistas de Los Ángeles). El cambio principal de la versión v0.6 respecto a versiones anteriores es la eliminación de la entrada de climatología, que era la causa de la pérdida en v0.4. No se dispone de información sobre el número de tokens, composición del dataset, ni sobre si se aplicó RLHF, DPO u otras técnicas de ajuste.

## Capacidades

- Predicción de series temporales espacio-temporales: genera los 12 pasos siguientes de tráfico a partir de datos de 207 sensores.
- Forecasting multivariante sobre grafos de sensores (tráfico en autopistas).
- Evaluación en el benchmark propio ParadoxBench-1.1, Track A.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No dispone de soporte de tool calling ni function calling.
- No dispone de soporte de agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües (es un modelo numérico sin componente lingüístico).
- No dispone de modo de pensamiento (thinking) ni de etiquetas think.

## Casos de uso

- Predicción de congestión en autopistas: el modelo toma el estado actual de los 207 sensores de METR-LA y predice los 12 pasos siguientes, lo que permite anticipar atascos con hasta 12 intervalos de antelación en corredores concretos de Los Ángeles.
- Investigación reproducible en forecasting espacio-temporal: al ser un checkpoint de 1,3 MB con configuración embebida y código público, sirve como línea base ligera para comparar arquitecturas de grafos espacio-temporales en el benchmark del autor.
- Sistemas de gestión de tráfico en tiempo real: integrado en un pipeline que lea lecturas de sensores de bucle, puede alimentar paneles de control de tráfico con predicciones a corto plazo.
- Evaluación comparativa de modelos de tráfico: el autor lo compara frente a STID, Graph WaveNet y STAEformer en PEMS04, PEMS07, METR-LA y PEMS-BAY, por lo que es útil como referencia en estudios comparativos.
- Prototipado en entornos con recursos muy limitados: al ocupar 1,3 MB y tener 321.636 parámetros, puede ejecutarse en CPU o en GPU de gama baja para pruebas de concepto de predicción de tráfico.
- Enseñanza y experimentación académica: su tamaño reducido y su licencia Apache-2.0 permiten usarlo en cursos y talleres sobre series temporales espacio-temporales sin requisitos de hardware significativos.
- Extensión a otros conjuntos de tráfico: dado que la familia incluye variantes para PEMS07 y PEMS-BAY (modelos #10 y #12 de la serie), el mismo enfoque puede aplicarse a otras redes de sensores.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Notas |
|---|---|---|---|
| ParadoxBench-1.1 Track A (test) | MAE | 2,92 | Ensemble de 3 semillas (semillas frescas 100-102); este archivo corresponde a la semilla 100 |
| METR-LA | no disponible | no disponible | Se indica que es el mejor frente a reejecuciones de STID, Graph WaveNet y STAEformer, sin cifras concretas |
| PEMS04 | no disponible | no disponible | Se indica que es el mejor frente a reejecuciones de STID, Graph WaveNet y STAEformer, sin cifras concretas |
| PEMS07 | no disponible | no disponible | Se indica que es el mejor frente a reejecuciones de STID, Graph WaveNet y STAEformer, sin cifras concretas |
| PEMS-BAY | no disponible | no disponible | Se indica que es el mejor frente a reejecuciones de STID, Graph WaveNet y STAEformer, sin cifras concretas |

No se han publicado en la información disponible resultados numéricos de benchmarks para MMLU, HumanEval, GSM8K ni similares, ya que el modelo no es de lenguaje. Los resultados completos se encuentran en `RESULTS.md` y `v0.6-conference/README.md` del repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint pesa 1,3 MB y el modelo tiene 321.636 parámetros, por lo que cabe holgadamente en cualquier GPU y en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo, y también en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=False`) y `huggingface_hub.hf_hub_download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-Dyn v0.6 METR-LA | 321.636 | no disponible (predice 12 pasos sobre 207 sensores) | MAE 2,92 en ParadoxBench-1.1 Track A (ensemble de 3 semillas) | Apache-2.0 | Hugging Face y GitHub de paradoxailab |
| STID | no disponible | no disponible | Reejecutado por el autor; PWM-Dyn v0.6 reporta mejores resultados en PEMS04, PEMS07, METR-LA y PEMS-BAY, sin cifras | no disponible | no disponible |
| Graph WaveNet | no disponible | no disponible | Reejecutado por el autor; PWM-Dyn v0.6 reporta mejores resultados en PEMS04, PEMS07, METR-LA y PEMS-BAY, sin cifras | no disponible | no disponible |
| STAEformer | no disponible | no disponible | Reejecutado por el autor; PWM-Dyn v0.6 reporta mejores resultados en PEMS04, PEMS07, METR-LA y PEMS-BAY, sin cifras | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrena exclusivamente con datos de sensores de autopistas de Los Ángeles (METR-LA), por lo que su comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones poco fiables fuera de la distribución de entrenamiento o con sensores ausentes.
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje; su "contexto" es la ventana de observaciones de los 207 sensores y el horizonte de predicción es de 12 pasos. No hay datos sobre la longitud de la ventana de entrada.
- Restricciones de licencia para uso comercial: la licencia Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; los datos de entrenamiento no se incluyen y sus términos se documentan en `DATA_SOURCES.md`, por lo que el uso comercial de los datos subyacentes debe verificarse por separado.
- Caveat importante para producción: el modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, y su resultado principal (MAE 2,92) corresponde a un ensemble de 3 semillas, mientras que este archivo es solo la semilla 100; el rendimiento individual de la semilla 100 no se reporta por separado. La arquitectura no está descrita en la model card y depende del repositorio de GitHub del autor. El identificador de Hugging Face en la model card (`PARADOXAIlabs/pwm-dyn-v0.6-metr-la`) difiere en mayúsculas del ID proporcionado (`paradoxailab/pwm-dyn-v0.6-metr-la`), lo que puede afectar a la descarga directa.
- El modelo se entrenó en un cuaderno de Kaggle y no se documentan procesos de validación independientes ni revisión por pares.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-dyn-v0.6-metr-la
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Resultados: https://github.com/paradoxailab/paradox-world-model/blob/main/RESULTS.md
- Conferencia v0.6: https://github.com/paradoxailab/paradox-world-model/blob/main/v0.6-conference/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#10): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.6-pems07
- Modelo siguiente (#12): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.6-pems-bay
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
