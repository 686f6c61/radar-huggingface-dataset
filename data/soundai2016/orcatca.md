# soundai2016/orcatca

## Resumen

OrcaTCA es un paquete de 36 clasificadores de audio congelados, desarrollados por el usuario soundai2016, orientados a la deteccion de orcas (killer whales) en colecciones de grabaciones subacuaticas dentro del ambito de la bioacustica y el monitoreo acustico pasivo (PAM). El modelo opera sobre ventanas anotadas de 5 segundos con audio mono a 16 kHz y se publica en Hugging Face bajo la libreria de `audio-classification` con licencia Apache 2.0.

El problema que aborda es la deteccion automatica de vocalizaciones de orca en archivos de audio de gran volumen, tarea tipicamente resuelta mediante revision manual costosa. El repositorio incluye checkpoints entrenados (`best_models.tar.gz`), resultados congelados de entrenamiento, predicciones y registros de calibracion (`training-results.zip`), ademas de un `models.csv` con el objetivo, la semilla y el indice de checkpoint de cada uno de los 36 modelos.

Es relevante ahora porque demuestra un flujo reproducible de entrenamiento y evaluacion sobre colecciones reales de grabaciones, con metricas reportadas en grupos de validacion separados (Scripps y JASCO-ONC) y tasas de recall especificas, lo que permite auditar el rendimiento antes de desplegarlo en pipelines de monitoreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de audio; 36 checkpoints congelados) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 5 segundos, 16 kHz mono) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificacion de audio; idiomas no disponibles en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints en archivo comprimido `best_models.tar.gz` (formato interno no especificado) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura concreta de los clasificadores, mas alla de indicar que se trata de 36 modelos congelados y que operan sobre ventanas de 5 segundos de audio mono a 16 kHz. Tampoco especifica el numero de tokens de audio, la composicion del dataset ni si se empleo RLHF o DPO, datos no aplicables en un clasificador de audio.

El entrenamiento se documenta mediante resultados congelados: `models.csv` registra objetivo, semilla e indice de checkpoint, y `training-results.zip` contiene la configuracion congelada, predicciones y registros de calibracion. La ejecucion se identifica como `orcatca_20261209T043226Z_1d03f29c`, y el repositorio de codigo fuente aporta las instrucciones de reproduccion. La evaluacion se realizo sobre grupos de validacion separados, lo que indica un esquema de generalizacion fuera de dominio.

## Capacidades

- Clasificacion binaria o por ventana de vocalizaciones de orca en audio subacuatico de 5 segundos a 16 kHz mono.
- Generacion de alertas ("flags") por conjunto de grabaciones, con tasas de falsos positivos calibradas.
- Evaluacion reproducible mediante codigo fuente publicado.
- Modo de calibracion con reglas de umbral especificas (regla del 1% y regla del 5%).
- Capacidad multilingue: no aplica (audio).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.

## Casos de uso

- Monitoreo acustico pasivo en parques marinos y reservas: procesar archivos continuos de hidrofonos y generar alertas cuando se detecte actividad de orca con los umbrales calibrados del modelo.
- Procesamiento por lotes de archivos historicos: aplicar los clasificadores sobre colecciones archivadas (como el archivo de grabaciones enlazado) para priorizar la revision humana de segmentos candidatos.
- Control de calidad de anotaciones: ejecutar los 36 modelos como ensamblaje para marcar discrepancias entre checkpoints y detectar ventanas ambiguas.
- Investigacion en bioacustica: usar las predicciones y registros de calibracion como punto de partida para estudios de distribucion y estacionalidad de orcas.
- Integracion en pipelines de datos abiertos: alimentar bases de datos de monitoreo con detecciones de ventanas de 5 segundos y marcas temporales.
- Validacion de modelos personalizados: emplear la configuracion congelada y el codigo de reproduccion como linea base para comparar nuevos entrenamientos.

## Benchmarks y rendimiento

Resultados reportados en la model card (grupos de validacion separados):

| Grupo de validacion | Flags proyectados | Flags observados |
|---|---:|---:|
| Scripps | 0.69% | 8.07% |
| JASCO-ONC | 1.02% | 3.08% |

Recall de ventanas en Southern Resident: 43.2% con la regla del 1% y 77.4% con la regla del 5%.

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes de audio como AudioSet mAP).

## Requisitos de hardware

- Tamano del repositorio: 1.3 GB; VRAM estimada para inferencia no disponible.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; por tamano de repo, es plausible en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: no disponible; al ser clasificadores de audio, cabria usar inferencia generica de audio, pero no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de bioacustica o deteccion de orcas.

## Limitaciones y advertencias

- Brecha notable entre flags proyectados y observados en Scripps (0.69% frente a 8.07%), lo que sugiere problemas de calibracion o dominio en ese conjunto.
- Recall de ventanas para Southern Resident bajo con la regla del 1% (43.2%); solo alcanza 77.4% con la regla del 5%.
- Arquitectura, parametros y datos de entrenamiento no disponibles, lo que dificulta auditar el modelo.
- Ventana fija de 5 segundos: no modela contexto acustico largo.
- Modelo especifico de clasificacion de audio; no genera texto, codigo ni razonamiento.
- Licencia Apache 2.0: permite uso comercial, pero los pesos deben verificarse por el origen de los datos de entrenamiento (no documentado).
- Riesgo de sesgo hacia las poblaciones y grabaciones usadas en entrenamiento; generalizacion a otros oceanos no verificada.
- Cero descargas y un 'like' en Hugging Face: baja adopcion y validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/soundai2016/orcatca
- Codigo fuente y entrenamiento: https://github.com/soundai2016/orcatca
- Archivo de grabaciones: https://doi.org/10.25921/15ey-mh50
