# OraSim/ora_robotwin_codec

## Resumen

`OraSim/ora_robotwin_codec` es un codificador y descodificador de acciones (action codec) publicado por OraSim para su política robótica `OraSim/ora_robotwin`, integrada en el ecosistema LeRobot. Se trata de un autoencoder transformer de pequeño tamaño (25.256.008 parámetros) con cuantizador escalar finito (`ora_fsq`) que comprime 5 fotogramas consecutivos de los 14 objetivos articulares de RoboTwin 2.0 —seis articulaciones por brazo relativas al estado del paso, más la pinza— en 10 tokens de un vocabulario de 4.096 códigos.

Su relevancia radica en que las políticas de acción discreta (action-tokenization) necesitan un diccionario de tokens que represente de forma fiel y compacta el espacio de acciones; este codec fija ese vocabulario para el simulador RoboTwin 2.0 y permite reentrenar la política `ora` sobre el mismo. El propio checkpoint de la política ya contiene estos pesos, por lo que el codec solo es necesario para ajuste fino adicional o para replicar el pipeline de entrenamiento.

El modelo está orientado exclusivamente al dominio de manipulación robótica bimanual en simulación y no procesa texto ni imagen: su entrada y salida son vectores de acciones articulares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Autoencoder transformer con cuantizador escalar finito (FSQ), librería `lerobot` (tipo `ora_fsq`) |
| Parámetros totales | 25.256.008 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa bloques (chunks) de 5 fotogramas de acción |
| Tipos de cuantización | No disponible (pesos en safetensors de precisión nativa; tamaño de repo 0,1 GB) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; opera sobre vectores de acciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio LeRobot) |

## Arquitectura y entrenamiento

El codec es un autoencoder transformer con cuantización escalar finita (FSQ), implementado bajo la librería `lerobot` con el identificador de arquitectura `ora_fsq`. Codifica un bloque de 5 fotogramas de los 14 objetivos articulares del simulador RoboTwin 2.0 (seis articulaciones por brazo, expresadas de forma relativa al estado del paso, más la apertura de pinza) en 10 tokens discretos con un diccionario de 4.096 códigos. La cuantización FSQ evita el colapso de código típico del VQ-VAE y, según la model card, el codec emplea 769 de los 4.096 códigos disponibles.

El entrenamiento se realizó sobre las acciones del conjunto de datos `lerobot/robotwin_unified` mediante el comando `python -m ora_ft.train_codec --space joint14 --chunk 5 --tokens 10` del repositorio `OraSim` (GitHub: `yunbeiz/OraSim`). No se detallan en la información disponible el número de tokens o episodios vistos, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO (en un codec de acciones discretas estas técnicas no aplican de forma estándar). La innovación técnica destacable es la combinación de FSQ con bloques temporales de 5 fotogramas, lo que reduce la secuencia de tokens frente a codificaciones por fotograma y mantiene el error articular bajo.

## Capacidades

- Tokenización y detokenización de trayectorias de acciones articulares: convierte 5 fotogramas de 14 valores continuos en 10 tokens discretos de 4.096 códigos y viceversa.
- Cuantización escalar finita (FSQ) con 769 códigos efectivamente usados de 4.096.
- Codificación relativa al estado del robot: cada bloque de 5 fotogramas se expresa respecto al estado del paso actual.
- Precisión articular: error máximo por fotograma en movimiento de 3,3 mrad (p50), 12,1 mrad (p90) y 30,3 mrad (p99); error de pinza p99 de 0,021.
- Integración nativa con LeRobot: se carga con `--policy.action_codec=OraSim/ora_robotwin_codec` en `lerobot-train`.
- Soporte para el simulador RoboTwin 2.0 en tareas bimanuales de 14 articulaciones.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, visión, tool calling, agentes ni multilingüismo; es un componente especializado de un pipeline de robótica.

## Casos de uso

- Ajuste fino de la política `ora` en RoboTwin 2.0: cargar el codec como `action_codec` en `lerobot-train` para reentrenar la política sobre nuevos datos manteniendo el mismo espacio discreto de acciones. Es adecuado porque la política `ora` espera exactamente este vocabulario de tokens.
- Reproducción de experimentos de RoboTwin: reentrenar desde cero el pipeline completo (codec + política) con los hiperparámetros documentados (`--space joint14 --chunk 5 --tokens 10`) para validar resultados del paper o del repositorio.
- Evaluación de fidelidad de tokenización: medir el error articular p50/p90/p99 y el error de pinza al codificar y descodificar demostraciones, útil para decidir si 10 tokens por bloque de 5 fotogramas es suficiente para una tarea concreta.
- Compresión de datasets de demostraciones robóticas: almacenar las acciones de `lerobot/robotwin_unified` como secuencias de 10 tokens por bloque de 5 fotogramas en lugar de vectores continuos de 14 dimensiones, reduciendo el tamaño de los registros de entrenamiento.
- Generación de datos sintéticos de acciones: muestrear tokens del diccionario de 4.096 códigos y descodificarlos a trayectorias articulares válidas para aumentación de datos o inicialización de políticas.
- Integración en pipelines de evaluación comparativa: sustituir el codec de 5 tokens por bloque descrito en la model card (que obtiene 73/100 demostraciones exitosas frente a 87/100 con este codec) para medir el impacto de la resolución del vocabulario en el éxito de la política.
- Investigación en action tokenization: usar el codec como línea base de FSQ frente a VQ-VAE o tokenización continua en tareas bimanuales de 14 articulaciones.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Error articular máximo por fotograma en movimiento, p50 | 3,3 mrad |
| Error articular máximo por fotograma en movimiento, p90 | 12,1 mrad |
| Error articular máximo por fotograma en movimiento, p99 | 30,3 mrad |
| Error de pinza, p99 | 0,021 |
| Códigos usados | 769 de 4.096 |
| Tasa de éxito en RoboTwin (100 demostraciones, 10 tareas x 10) con objetivos codificados y descodificados | 87/100 |
| Tasa de éxito con objetivos originales (referencia) | 94/100 |
| Tasa de éxito con un codec de 5 tokens por bloque (referencia) | 73/100 |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K), dado que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión nativa (25,25 M de parámetros, aproximadamente 50-100 MB en float16/bfloat16 más activaciones mínimas); el tamaño del repositorio es de 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100, H100 ni RTX 4090. Funciona en CPU sin problema por su tamaño.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090, etc.) y en GPUs integradas.
- Opciones de despliegue: librería `lerobot` (ruta oficial), e integración con `lerobot-train` como `action_codec`. No se documentan soportes específicos de vLLM, llama.cpp, Ollama ni TGI porque el modelo no es un LLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (25 M de parámetros y bloques de 5 fotogramas) la inferencia es del orden de milisegundos en GPU y de decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Bloque / tokens | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `OraSim/ora_robotwin_codec` | Codec de acciones FSQ (transformer + cuantizador escalar finito) | 25,25 M | 5 fotogramas → 10 tokens, 4.096 códigos | Apache 2.0 | Hugging Face, LeRobot |
| Codec de 5 tokens por bloque (referencia en la model card) | Codec de acciones | No disponible | 5 fotogramas → 5 tokens | No disponible | No disponible (solo se cita en la model card) |
| `OraSim/ora_robotwin` (política completa) | Política robótica `ora` que contiene estos pesos | No disponible | Opera sobre los tokens de este codec | Apache 2.0 | Hugging Face, LeRobot |
| Codecs VQ-VAE / FSQ de políticas como π0-FAST, OpenVLA | Tokenizadores de acción | No disponible en la información | No disponible | Apache 2.0 / MIT según variante | Hugging Face |

No se dispone en la información proporcionada de comparaciones cuantitativas con otros codecs de acción (VQ-BeT, π0-FAST, OpenVLA). La única comparación empírica documentada es la del codec de 5 tokens por bloque (73/100) frente a este (87/100) y los objetivos originales (94/100).

## Limitaciones y advertencias

- El modelo es específico de RoboTwin 2.0 y de 14 articulaciones; no es transferible a otros robots con distinta geometría o número de articulaciones sin reentrenar.
- Los objetivos articulares se expresan relativos al estado del paso; aplicar el codec fuera de ese contexto de estado produce trayectorias incorrectas.
- La model card no documenta el tamaño del dataset, el número de épocas ni el procedimiento de entrenamiento con detalle, lo que dificulta la reproducibilidad exacta.
- Solo se usan 769 de los 4.096 códigos (18,8 %), lo que indica baja utilización del vocabulario y margen de mejora en la eficiencia de la cuantización.
- La tasa de éxito al reproducir demostraciones (87/100) es inferior a la referencia con objetivos originales (94/100), por lo que el codec introduce una degradación no despreciable.
- El repositorio tiene 2 descargas y 0 likes y fue creado el 22 de diciembre de 2026; es un artefacto reciente sin validación externa más allá de la model card.
- No hay datos de sesgos, alucinación ni multilingüismo porque el modelo no procesa lenguaje natural; los riesgos relevantes son de fidelidad de reconstrucción de la trayectoria.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales destacables, aunque conviene citar la atribución.
- Las métricas de error articular y de pinza no incluyen intervalos de confianza ni el número de episodios evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/OraSim/ora_robotwin_codec
- Política asociada: https://huggingface.co/OraSim/ora_robotwin
- Dataset: https://huggingface.co/datasets/lerobot/robotwin_unified
- Repositorio GitHub: https://github.com/yunbeiz/OraSim
