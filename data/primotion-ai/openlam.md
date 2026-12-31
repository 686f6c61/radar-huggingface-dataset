# primotion-ai/OpenLAM

## Resumen

OpenLAM es un proyecto de representaciones de acción latente ("latent action model") para robótica desarrollado por primotion-ai y publicado en el repositorio de Hugging Face `primotion-ai/OpenLAM`. Su idea central es codificar el movimiento entre dos fotogramas como siete vectores de 1.024 valores por vista; esas representaciones se emplean como supervisión adicional (o auxiliar) para entrenar políticas robóticas a partir de demostraciones.

El repositorio no contiene un único modelo, sino un catálogo de políticas de control entrenadas por imitación para robots físicos (plataformas YAM, Piper y Wuji) y para entornos de simulación (LIBERO, RoboTwin, VLABench y DexJoCo-X). Las políticas físicas se basan en adaptadores π0.5 (con parámetros modificados de PaliGemma) para YAM y Piper, y en un adaptador OpenWAM de tres vistas para Wuji. Cada tarea dispone de una variante `baseline/` (política original sin acción latente) y una variante `lam/` (variante principal con OpenLAM).

Su relevancia radica en que OpenLAM propone una vía de supervisión intermedia entre el aprendizaje por imitación puro y el modelado generativo de vídeo: permite aprender representaciones de movimiento a partir de demostraciones y reutilizarlas en políticas downstream. El repositorio ocupa 1.632,5 GB, por lo que la evaluación y el despliegue exigen planificación de almacenamiento y de ancho de banda además de capacidad de cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de imitación basadas en adaptadores π0.5 (PaliGemma modificado) y OpenWAM (adaptador de tres vistas); representación de acción latente tipo OpenLAM (7 vectores de 1.024 valores por vista) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin indicación de cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible a nivel de repositorio; los componentes upstream quedan sujetos a Gemma Terms of Use, licencia de openpi y licencia de OpenWAM |
| Formato de pesos | safetensors, con `run.json`, configuración, estadísticas de normalización y `SHA256SUMS` por carpeta de política |

## Arquitectura y entrenamiento

OpenLAM define una representación de acción latente que, dada una pareja de fotogramas y una vista de cámara, genera siete vectores de 1.024 valores (7 × 1.024 por vista). Esta representación se calcula en el lado de la anotación mediante un modelo "teacher" indicado en la columna `teacher` del índice; el recuento de pasos de dicho teacher corresponde al preentrenamiento y la política downstream se ejecuta sin él. Las políticas en el repositorio aprenden de demostraciones, con o sin supervisión adicional de estas acciones latentes; la comparación se organiza en pares baseline/LAM.

Las políticas físicas usan el adaptador π0.5 para YAM y Piper y el adaptador OpenWAM de tres vistas para Wuji. En YAM y Piper las políticas principales con acción latente emplean proyecciones independientes por vista. Los datos disponibles indican los presupuestos de fine-tuning supervisado (SFT): 3.000 actualizaciones en YAM, 6.000 en Piper y 5.000 en Wuji, con 50 pasos predichos en YAM y Piper y 32 en Wuji. Existen además variantes de ablación y de escalado (`ablations/` y `scaling/`) por tarea, documentadas mediante los ficheros de IDs de experimento y de configuraciones de ablación. No se especifica el número de tokens, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Predicción de acciones de control robótico a partir de observaciones de cámara, con horizontes de 50 pasos (YAM, Piper) y 32 pasos (Wuji).
- Aprendizaje por imitación desde demostraciones, con la opción de usar supervisión adicional de acción latente calculada por un modelo teacher.
- Representación de movimiento entre fotogramas como 7 vectores de 1.024 valores por vista.
- Tareas de manipulación física específicas: inserción de tubo, inserción de enchufe, plegado de caja de papel, taponado y colocación de bolígrafo en soporte (YAM); apilado de bloques y clasificación de patos (Piper); colgado de taza, embolsado de taza de té con leche, inserción de enchufe y de tubo (Wuji).
- Evaluación en simulación en LIBERO, RoboTwin y VLABench con el adaptador OpenWAM, y en DexJoCo-X con el adaptador OpenWAM-DexHand.
- Variantes de escalado y ablación para comparar el efecto de la supervisión de acción latente frente a la línea base.
- No se proporciona información sobre capacidades de texto, visión general, tool calling, agentes o multilingüismo; el modelo es una política robótica, no un modelo de lenguaje de propósito general.

## Casos de uso

- Manipulación de inserción industrial (YAM): usar la variante `lam/` entrenada con 3.000 actualizaciones de SFT para insertar tubos o enchufes; la política predice 50 pasos de acción y puede validarse primero offline con la guía de predicción y replay antes de llevarla al robot real.
- Montaje de precisión con plegado (YAM): la tarea de plegado de caja de papel requiere secuencias de manipulación deformable; las variantes `ablations/` de la misma carpeta permiten elegir la configuración con mejor comportamiento en esa tarea concreta.
- Clasificación y apilado en línea de producción (Piper): las tareas de apilado de bloques y clasificación de patos, con 6.000 actualizaciones de SFT y horizonte de 50 pasos, encajan en celdas de picking donde se desea una política especializada por tarea.
- Servicio de bebidas y manipulación de objetos (Wuji): las tareas de colgar una taza y embolsar una taza de té con leche usan un adaptador de tres vistas con 32 pasos predichos, adecuado para tareas con más información visual y horizontes más cortos.
- Generación de etiquetas de acción latente para nuevas demostraciones: mediante el modelo teacher y la guía de exportación de pesos, un equipo puede preparar supervisión OpenLAM para entrenar sus propias políticas en un robot distinto.
- Investigación en aprendizaje por imitación: comparar pares baseline/LAM (por ejemplo, B0 y B2 en las tareas de inserción, o SC17 y SC18 en la tarea de bolígrafo) para medir la contribución de la acción latente con presupuestos de SFT controlados.
- Benchmarks reproducibles en simulación: evaluar políticas en LIBERO, RoboTwin y VLABench con OpenLAM-OpenWAM, o en DexJoCo-X con el adaptador DexHand para manipulación con mano diestra.
- Validación y auditoría de despliegue: verificar hashes con `SHA256SUMS`, la ordenación de cámaras y la configuración de `run.json` antes de ejecutar sobre hardware real, siguiendo la guía de ejecución offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe tareas, número de actualizaciones de SFT, pasos predichos y variantes de ablación y escalado, pero no incluye métricas numéricas de éxito ni tablas comparativas.

## Requisitos de hardware

- Tamaño del repositorio: 1.632,5 GB, por lo que se requiere almacenamiento del orden de varios terabytes para descargar el conjunto completo; conviene descargar solo la carpeta de la tarea y la revisión indicadas en el índice.
- VRAM estimada para inferencia: no disponible. No se publican recuentos de parámetros de las políticas ni del modelo teacher.
- GPU recomendadas: no disponibles. El repositorio no especifica requisitos mínimos ni GPU de referencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: las políticas se distribuyen como directorios con pesos safetensors, `run.json`, configuración y estadísticas de normalización; la documentación enlazada cubre descarga de políticas, predicción y replay offline y despliegue en robot real. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de integración: las demostraciones del robot, el estado del optimizador, los tokenizadores, los drivers de dispositivo y los ficheros de calibración se distribuyen por separado de los paquetes de política.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenLAM (primotion-ai) | Políticas de imitación con acción latente; adaptadores π0.5 y OpenWAM | no disponible | no disponible | no disponible a nivel de repositorio; componentes sujetos a Gemma Terms, openpi y OpenWAM | Hugging Face, 1.632,5 GB, índice de checkpoints |
| π0.5 (openpi) | Política robótica base usada como adaptador | no disponible | no disponible | licencia openpi referenciada en el repositorio | referenciada como componente upstream en OpenLAM |
| OpenWAM | Adaptador de tres vistas para simulación y robot | no disponible | no disponible | licencia OpenWAM referenciada en el repositorio | referenciada como componente upstream en OpenLAM |

No se dispone de datos de rendimiento ni de especificaciones numéricas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a tipo, licencia y disponibilidad. No disponible para métricas de benchmark.

## Limitaciones y advertencias

- La licencia a nivel de repositorio figura como no disponible en la información de Hugging Face; el uso comercial depende de los términos de los componentes upstream (Gemma Terms of Use, licencia de openpi y licencia de OpenWAM), que deben conservarse en copias redistribuidas.
- Las políticas incluyen parámetros modificados de PaliGemma, sujetos a los Gemma Terms of Use; hay que mantener el aviso y los términos aplicables.
- Cada carpeta contiene una sola política afinada para una tarea concreta; no hay una política generalista declarada.
- Es necesario verificar los hashes con `SHA256SUMS` y confirmar el orden de las cámaras antes de usar; el despliegue sin validación offline previa está desaconsejado por la propia documentación.
- Las demostraciones del robot, el estado del optimizador, los tokenizadores, los drivers y la calibración no forman parte de los paquetes de política y deben obtenerse aparte.
- La política downstream se ejecuta sin el modelo teacher; usar los pesos del teacher fuera de la preparación de etiquetas no está cubierto por la documentación.
- No se publican métricas de éxito, tasas de fallo, sesgos ni dominios de validez fuera de las tareas descritas.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero no hay información sobre el comportamiento de la política ante condiciones fuera de distribución (iluminación, oclusiones, objetos distintos).
- El tamaño de 1.632,5 GB del repositorio impone requisitos altos de almacenamiento y de descarga.
- Idiomas soportados: no disponible; no se trata de un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/primotion-ai/OpenLAM
- Proyecto: https://primotion-ai.github.io/OpenLAM/
- Código: https://github.com/primotion-ai/OpenLAM
- Índice de políticas: https://huggingface.co/primotion-ai/OpenLAM/blob/main/index.csv
- Descarga y ejecución de una política: https://github.com/primotion-ai/OpenLAM/blob/main/docs/REAL_ROBOT.md#13-download-a-policy
- Guía de ejecución offline y replay: https://github.com/primotion-ai/OpenLAM/blob/main/docs/EXECUTION.md
- Guía de exportación del teacher: https://github.com/primotion-ai/OpenLAM/blob/main/docs/WEIGHTS.md
- Experimentos YAM (escalado): https://github.com/primotion-ai/OpenLAM/blob/main/docs/robot/yam_scaling.csv
- Ablaciones YAM: https://github.com/primotion-ai/OpenLAM/blob/main/docs/robot/yam_ablation.csv
- Políticas π0.5 (YAM y Piper): https://huggingface.co/primotion-ai/OpenLAM/tree/main/OpenLAM-Pi05
- Políticas OpenWAM (Wuji y simulación): https://huggingface.co/primotion-ai/OpenLAM/tree/main/OpenLAM-OpenWAM
- Políticas OpenWAM-DexHand: https://huggingface.co/primotion-ai/OpenLAM/tree/main/OpenLAM-OpenWAM-DexHand
- Guía de evaluación en simulación: https://github.com/primotion-ai/OpenLAM/tree/main/wam-openlam
- Adaptador y evaluación DexJoCo-X: https://github.com/primotion-ai/OpenLAM/tree/main/dexhand-openlam/dexjocox
- Aviso de licencias: https://huggingface.co/primotion-ai/OpenLAM/blob/main/licenses/Notice.txt
- Gemma Terms: https://huggingface.co/primotion-ai/OpenLAM/blob/main/licenses/Gemma-Terms.txt
- Licencia openpi: https://huggingface.co/primotion-ai/OpenLAM/blob/main/licenses/openpi-LICENSE.txt
- Licencia OpenWAM: https://huggingface.co/primotion-ai/OpenLAM/blob/main/licenses/OpenWAM-LICENSE.txt
- Reconocimientos a terceros: https://github.com/primotion-ai/OpenLAM/blob/main/docs/THIRD_PARTY.md
- Términos de Gemma: https://ai.google.dev/gemma/terms
