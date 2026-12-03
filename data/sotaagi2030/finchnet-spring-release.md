# SOTAagi2030/finchnet-spring-release

## Resumen

FinchNet (publicado como `finchnet-spring-release`) es un clasificador bioacústico desarrollado por el usuario SOTAagi2030 que identifica doce especies de aves a partir de grabaciones de campo cortas. El modelo se distribuye como release candidate aprobado para la temporada de monitorización actual, con un checkpoint base denominado `finchnet-base-v3` y la ejecución de entrenamiento `run_0115`. Con 21.845.376 parámetros, es un modelo compacto orientado a inferencia en producción sobre audio, no un modelo generativo de lenguaje.

La relevancia del modelo radica en su aplicación práctica: monitorización acústica pasiva de aves en bosques templados, con una latencia declarada de 74 ms por clip en cuantización int8 y un macro F1 de 0,8808 sobre las doce especies objetivo. La model card documenta además el proceso de selección de candidatos, descartando ejecuciones por artefactos incompletos, menor F1, latencia excesiva o restricciones de licencia.

La información disponible es limitada: no se detalla la arquitectura interna, la composición del dataset de entrenamiento ni los idiomas soportados. El repositorio aparece con tamaño de 0.0 GB, lo que sugiere que los pesos podrían no estar efectivamente alojados o que la información de tamaño no está actualizada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de audio; checkpoint base `finchnet-base-v3`) |
| Parámetros totales | 21.845.376 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio, no texto) |
| Tipos de cuantización | int8 |
| Idiomas soportados | no disponible (modelo de audio, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tag del repositorio); librería pytorch |
| Tarea | audio-classification |
| Latencia de inferencia | 74 ms/clip (int8) |
| Ejecución de entrenamiento | run_0115 |
| Checkpoint base | finchnet-base-v3 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo. La model card únicamente indica que se trata de un clasificador bioacústico construido sobre el checkpoint `finchnet-base-v3` y entrenado en la ejecución `run_0115`. No se especifica si emplea un backbone convolucional, un transformer de audio (tipo AST, Whisper encoder o similar) u otra familia de modelos. Tampoco se documentan el número de tokens o horas de audio de entrenamiento, la composición del dataset ni el uso de técnicas de aumento de datos.

El proceso de selección documentado en la model card revela parte del pipeline de desarrollo: se evaluaron múltiples ejecuciones y se descartaron por distintos motivos (artefactos incompletos en `run_0107`, menor macro F1 en `run_0112`, `run_0121` y `run_0160`, estado fallido en `run_0130`, latencia superior a 120 ms en `run_0142`, licencia no permitida en `run_0151` y restricción de redistribución en `run_0168`). Esto indica que el criterio de selección combinó rendimiento (macro F1), latencia y viabilidad legal. No se menciona el uso de RLHF, DPO ni técnicas de ajuste fino alineadas, algo esperable en un clasificador supervisado.

## Capacidades

- Clasificación de audio en doce especies de aves: Barred Warbler, Common Chiffchaff, Eurasian Blackbird, European Robin, Great Tit, Marsh Warbler, Mistle Thrush, Northern Lapwing, Song Thrush, Spotted Flycatcher, Willow Warbler y Wood Pigeon.
- Procesamiento de grabaciones de campo cortas bajo un protocolo de campo aprobado.
- Inferencia de baja latencia: 74 ms por clip en cuantización int8.
- Salida de clasificación con métricas de precisión, recall y F1 por especie en validación.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No se documentan capacidades multilingües ni de visión.
- No se documentan modos especiales como thinking mode, audio generativo o transcripción.

## Casos de uso

- Monitorización acústica pasiva en bosques templados: el modelo clasifica clips cortos de grabaciones de campo para detectar la presencia de las doce especies objetivo, adecuado por su latencia de 74 ms y su macro F1 de 0,8808 en el split de validación.
- Inventarios de biodiversidad estacionales: integrado en estaciones de grabación autónomas, permite agregar detecciones por especie a lo largo de la temporada de monitorización, con revisión posterior por un observador entrenado.
- Filtrado previo de grandes volúmenes de audio: al ser un modelo compacto de 21,8 M de parámetros, puede ejecutarse sobre lotes masivos de grabaciones para descartar segmentos sin aves objetivo antes de un análisis más costoso.
- Alertas tempranas de presencia de especies concretas: en despliegues de borde con cuantización int8, el modelo puede emitir detecciones en tiempo casi real para especies de interés en programas de seguimiento.
- Investigación en ecoacústica: como clasificador de referencia con métricas por especie publicadas, sirve para comparar pipelines de preprocesado o protocolos de grabación en estudios académicos.
- Despliegue en hardware de bajo consumo: su tamaño reducido y la cuantización int8 permiten ejecutarlo en dispositivos sin GPU dedicada, útil en estaciones de campo remotas.
- Generación de datasets etiquetados: las detecciones revisadas por observadores pueden usarse para ampliar corpus anotados de las doce especies, siempre que se respete la agregación a celdas de cuadrícula por motivos éticos.

## Benchmarks y rendimiento

La model card proporciona métricas de validación por especie (precisión, recall y F1) sobre el split de validación, con un macro F1 global de 0,8808.

| Especie | Precisión | Recall | F1 |
|---|---|---|---|
| Barred Warbler | 0,885 | 0,885 | 0,885 |
| Common Chiffchaff | 0,873 | 0,865 | 0,869 |
| Eurasian Blackbird | 0,875 | 0,896 | 0,885 |
| European Robin | 0,872 | 0,892 | 0,882 |
| Great Tit | 0,868 | 0,886 | 0,877 |
| Marsh Warbler | 0,876 | 0,877 | 0,876 |
| Mistle Thrush | 0,899 | 0,875 | 0,887 |
| Northern Lapwing | 0,866 | 0,871 | 0,868 |
| Song Thrush | 0,890 | 0,890 | 0,890 |
| Spotted Flycatcher | 0,891 | 0,875 | 0,883 |
| Willow Warbler | 0,891 | 0,893 | 0,892 |
| Wood Pigeon | 0,865 | 0,885 | 0,875 |
| **Macro F1** | — | — | **0,8808** |

No se han publicado resultados de benchmarks comparativos con otros modelos (tipo BEANS, BirdCLEF o similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 21,8 M de parámetros y cuantización int8, el peso de los pesos ronda decenas de MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es sobradamente suficiente, y probablemente también CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el reducido número de parámetros.
- Opciones de despliegue: no se documentan explícitamente; al ser un modelo PyTorch con pesos safetensors, puede servirse con frameworks de inferencia estándar para audio (por ejemplo, TorchServe, ONNX Runtime o despliegues personalizados con PyTorch). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: 74 ms por clip en int8 según la model card; el throughput agregado no está documentado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No se han publicado comparaciones con otros clasificadores bioacústicos (BirdNET, Perch, modelos de BirdCLEF) en la model card ni en los datos disponibles.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinchNet (este modelo) | 21,8 M | no aplica (audio) | macro F1 0,8808 | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento se degrada con lluvia intensa, ruido de insectos y llamadas solapadas, según la propia model card.
- El split de validación cubre únicamente sitios de bosque templado, por lo que la generalización a otros hábitats o regiones biogeográficas no está validada.
- Las detecciones deben ser revisadas por un observador entrenado antes de usarse en informes regulatorios.
- El modelo está restringido a grabaciones recogidas bajo el protocolo de campo aprobado; su uso fuera de ese protocolo no está respaldado.
- Riesgo de alucinación en sentido de falsos positivos: no se documentan tasas de error fuera del conjunto de validación ni curvas de calibración.
- Consideraciones éticas: la monitorización acústica puede exponer localizaciones sensibles de nidificación; deben agregarse las detecciones a celdas de cuadrícula amplias antes de compartir salidas crudas.
- La licencia Apache 2.0 permite uso comercial, pero el autor restringe explícitamente el despliegue al protocolo aprobado y recomienda revisión humana.
- El repositorio figura con tamaño de 0.0 GB, lo que podría indicar que los pesos no están efectivamente alojados; conviene verificar la disponibilidad real de los artefactos antes de integrar el modelo.
- No se documentan sesgos por especie, desbalanceo del dataset ni idiomas (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/SOTAagi2030/finchnet-spring-release
- Informe técnico de Aurora Bioacoustics: citado en la model card, sin enlace disponible.
- Figuras referenciadas en la model card (`figures/model_overview.png`, `figures/site_map.png`): incluidas en el repositorio, sin URL directa proporcionada.
