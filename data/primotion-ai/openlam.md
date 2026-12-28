# primotion-ai/OpenLAM

## Resumen

OpenLAM es un conjunto de políticas robóticas publicadas por primotion-ai que combina un codificador de acciones latentes ("latent action model") con políticas de manipulación entrenadas mediante demostraciones. El codificador representa el movimiento entre dos fotogramas como siete vectores de 1.024 valores por vista, y las políticas de robot aprenden de demostraciones pudiendo usar o no esas acciones latentes como supervisión adicional. El repositorio reúne checkpoints para robots físicos (YAM, Piper y Wuji) y para entornos de simulación (LIBERO, RoboTwin, VLABench y DexJoCo-X).

La propuesta es relevante porque convierte la supervisión de acciones latentes en una capa reutilizable entre plataformas robóticas y adaptadores distintos: las políticas de YAM y Piper se construyen sobre el adaptador π0.5, mientras que Wuji y buena parte de la simulación usan el adaptador OpenWAM de tres vistas. Cada tarea dispone de una variante `baseline/` sin LAM y una variante `lam/` con el método principal, además de ablaciones y experimentos de escalado en las tareas de YAM.

El repositorio es de gran tamaño (616,7 GB) y no declara parámetros totales, longitud de contexto ni licencia propia; la información pública se centra en la organización de los checkpoints, los protocolos de entrenamiento supervisado (SFT) con 3.000 a 6.000 actualizaciones y los pasos de predicción por política (50 para π0.5 y 32 para OpenWAM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica de visión-lenguaje-acción basada en adaptadores: π0.5 (modifica parámetros de PaliGemma) y OpenWAM de tres vistas; codificador de acciones latentes con siete vectores de 1.024 valores por vista |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el repositorio; incluye términos de terceros: Gemma Terms of Use, openpi y OpenWAM |
| Formato de pesos | safetensors, acompañados de `run.json`, configuración, estadísticas de normalización y `SHA256SUMS` |

## Arquitectura y entrenamiento

OpenLAM se organiza en dos capas. La primera es un modelo de acción latente que codifica el movimiento entre dos fotogramas como siete vectores de 1.024 valores por vista; ese espacio latente puede usarse como supervisión adicional durante el entrenamiento de las políticas. La segunda son las políticas de manipulación: las de YAM y Piper usan el adaptador π0.5, con proyecciones independientes por vista en los modelos principales de acción latente, mientras que Wuji y los benchmarks de simulación usan el adaptador OpenWAM de tres vistas. Las políticas downstream se ejecutan sin el modelo "teacher" que etiquetó las demostraciones.

El entrenamiento es de tipo SFT sobre demostraciones de robot, con volúmenes que varían por plataforma: 3.000 actualizaciones en YAM, 6.000 en Piper y 5.000 en Wuji. No se especifican el número de tokens, la composición del dataset ni el uso de RLHF o DPO. Cada tarea incluye pares comparables `baseline/` frente a `lam/` (por ejemplo, B0 y B2 en las tareas de inserción, y SC17/SC18 en la tarea del bolígrafo), lo que permite aislar la contribución de las acciones latentes. Los experimentos de escalado y ablación de YAM se documentan en ficheros CSV del repositorio de código.

## Capacidades

- Generación de políticas de manipulación robótica a partir de demostraciones, con 50 pasos de predicción en π0.5 y 32 en OpenWAM.
- Codificación de movimiento entre fotogramas en un espacio latente de siete vectores de 1.024 valores por vista.
- Ejecución en varias plataformas físicas: YAM (insertar tubo, insertar enchufe, plegar caja de papel, tapar bolígrafo y colocarlo en soporte), Piper (apilar bloques, colocar bolígrafos en soporte, clasificar patos) y Wuji (colgar taza, embolsar taza de té con leche, insertar enchufe, insertar tubo).
- Evaluación en simulación en LIBERO, RoboTwin y VLABench, y en DexJoCo-X con la variante DexHand.
- Flujo de trabajo con índice de políticas (`index.csv`) que registra directorio, revisión, configuración del modelo y suma de verificación de cada checkpoint.
- Guía de predicción offline y reproducción para validar políticas antes del despliegue.
- No se documentan capacidades de generación de texto general, tool calling, razonamiento multi-paso, multilingüismo, visión general, audio ni modo "thinking".

## Casos de uso

- Automatización de tareas de inserción en línea de montaje: las políticas `lam/` de las tareas de inserción de tubo y enchufe en YAM y Wuji están entrenadas específicamente para esas tareas con 3.000 a 5.000 actualizaciones SFT, por lo que pueden desplegarse como controladores de manipulación de precisión tras validar la cámara y las hashes.
- Clasificación y colocación de piezas pequeñas: la tarea de ordenar patos y colocar bolígrafos en soporte de Piper (6.000 actualizaciones) sirve para entornos de logística de piezas donde el robot debe identificar y recolocar objetos.
- Manipulación de objetos deformables y cotidianos: las tareas de plegar una caja de papel (YAM) y embolsar una taza de té con leche (Wuji) cubren escenarios de embalaje y servicio en los que la acción latente ayuda a modelar el movimiento entre fotogramas.
- Estudio comparativo de supervisión latente: los pares `baseline/` frente a `lam/` y las ablaciones de YAM permiten medir el efecto de LAM con el mismo dataset y la misma plataforma, útil para investigación en aprendizaje por imitación.
- Evaluación de políticas antes de pasar a hardware: la guía de predicción offline y reproducción (`docs/EXECUTION.md`) permite comprobar aciertos y errores de la política sobre grabaciones sin arriesgar el robot físico.
- Benchmarking de modelos fundacionales de robot en simulación: los adaptadores OpenWAM para LIBERO, RoboTwin, VLABench y DexJoCo-X permiten comparar políticas con manos diestras y de dos dedos en entornos estandarizados.
- Reutilización del codificador de acciones latentes para preetiquetar demostraciones nuevas: la guía de exportación del "teacher" (`docs/WEIGHTS.md`) documenta cómo preparar etiquetas para entrenar políticas downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (616,7 GB) incluye múltiples checkpoints, variantes de ablación y escalado, y activos de simulación, por lo que no equivale al peso de una sola política.
- GPUs recomendadas: no disponible; no se especifican modelos de GPU ni requisitos de memoria en la documentación publicada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: descarga directa desde Hugging Face con el índice `index.csv` y ejecución mediante las guías `docs/REAL_ROBOT.md` y `docs/EXECUTION.md` del repositorio de código; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Se conocen los pasos de predicción por política (50 en π0.5 y 32 en OpenWAM), pero no los tiempos de ejecución.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenLAM | Política robótica con acciones latentes (π0.5 y OpenWAM) | no disponible | no disponible | no disponible en el repo; términos de terceros (Gemma, openpi, OpenWAM) | Hugging Face y GitHub |
| π0.5 (openpi) | Política visión-lenguaje-acción | no disponible en la información | no disponible | licencia openpi | Usado como adaptador base por OpenLAM |
| OpenWAM | Adaptador de política de tres vistas | no disponible en la información | no disponible | licencia OpenWAM | Usado como adaptador base por OpenLAM |

No se dispone de datos de rendimiento de ninguno de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No hay licencia propia declarada para el repositorio: el uso comercial depende de los términos de terceros (Gemma Terms of Use, openpi y OpenWAM), que deben conservarse en redistribuciones junto con el fichero `Notice.txt`.
- Las políticas están entrenadas para tareas concretas y plataformas concretas (YAM, Piper, Wuji); no se documenta generalización a otras tareas ni a otros robots.
- Cada política es un directorio independiente con su propia revisión y suma de verificación; mezclar ficheros de revisiones distintas invalida la reproducibilidad.
- Es obligatorio confirmar el orden de cámaras y validar las predicciones offline antes de desplegar en un robot físico.
- Las demostraciones de robot, el estado del optimizador, los tokenizadores, los drivers y los ficheros de calibración se distribuyen por separado de los paquetes de política, por lo que el despliegue no es autocontenido.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma o contexto; al tratarse de políticas de control motor, el riesgo principal es de ejecución física incorrecta, no de generación de texto.
- No se dispone de datos de parámetros, contexto ni cuantizaciones, lo que impide estimar requisitos de memoria o latencia a partir de la información pública.

## Enlaces

- Hugging Face: https://huggingface.co/primotion-ai/OpenLAM
- Proyecto: https://primotion-ai.github.io/OpenLAM/
- Código: https://github.com/primotion-ai/OpenLAM
- Índice de políticas: https://huggingface.co/primotion-ai/OpenLAM/blob/main/index.csv
- Guía de descarga y ejecución en robot real: https://github.com/primotion-ai/OpenLAM/blob/main/docs/REAL_ROBOT.md#download-a-policy
- Políticas π0.5 (YAM y Piper): https://huggingface.co/primotion-ai/OpenLAM/tree/main/OpenLAM-Pi05
- Políticas OpenWAM (Wuji y simulación): https://huggingface.co/primotion-ai/OpenLAM/tree/main/OpenLAM-OpenWAM
- OpenLAM-OpenWAM-DexHand: https://huggingface.co/primotion-ai/OpenLAM/tree/main/OpenLAM-OpenWAM-DexHand
- Experimentos de escalado YAM: https://github.com/primotion-ai/OpenLAM/blob/main/docs/robot/yam_scaling.csv
- Ajustes de ablación YAM: https://github.com/primotion-ai/OpenLAM/blob/main/docs/robot/yam_ablation.csv
- Guía de ejecución offline: https://github.com/primotion-ai/OpenLAM/blob/main/docs/EXECUTION.md
- Guía de exportación del teacher: https://github.com/primotion-ai/OpenLAM/blob/main/docs/WEIGHTS.md
- Guía de evaluación en simulación: https://github.com/primotion-ai/OpenLAM/tree/main/wam-openlam
- Adaptador y evaluación DexHand: https://github.com/primotion-ai/OpenLAM/tree/main/dexhand-openlam/dexjocox
- Aviso legal: https://huggingface.co/primotion-ai/OpenLAM/blob/main/licenses/Notice.txt
- Términos de Gemma: https://huggingface.co/primotion-ai/OpenLAM/blob/main/licenses/Gemma-Terms.txt
- Licencia openpi: https://huggingface.co/primotion-ai/OpenLAM/blob/main/licenses/openpi-LICENSE.txt
- Licencia OpenWAM: https://huggingface.co/primotion-ai/OpenLAM/blob/main/licenses/OpenWAM-LICENSE.txt
- Reconocimientos de terceros: https://github.com/primotion-ai/OpenLAM/blob/main/docs/THIRD_PARTY.md
- Términos de Gemma (Google): ai.google.dev/gemma/terms
