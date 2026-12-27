# yunussgultekiin/ptbxl-ecg

## Resumen

PTB-XL ECG es un paquete de investigación publicado en Hugging Face por el usuario `yunussgultekiin` que agrupa el entrenamiento y la evaluación de diez arquitecturas de deep learning para clasificación multi-etiqueta de electrocardiogramas de 12 derivaciones sobre el dataset PTB-XL. El objetivo es predecir cinco superclases diagnósticas (`NORM`, `MI`, `STTC`, `CD`, `HYP`) a partir de señales de 10 segundos (12 × 1000 muestras a 100 Hz) junto con edad y sexo del paciente.

El proyecto se organiza en tres fases: normalización de datos, comparación de diez backbones de cinco familias distintas bajo un protocolo determinista compartido, y un estudio de cinco métodos de aumento de datos sobre el backbone `cnn1d`. El mejor resultado reportado es `cnn1d__crop`, con un AUROC macro de test de 0,9412 (IC 0,9371–0,9456) sobre 15 ejecuciones completas.

Es relevante porque aplica un protocolo de evaluación inusualmente estricto para ECG: partición a nivel de paciente con estratificación iterativa sobre 20 objetivos y cero grupos con fugas, selección de umbral fuera de pliegue, intervalos de confianza y registro de modelos con MLflow. El modelo tiene licencia MIT y el tamaño del repositorio es de 0,4 GB, pero está marcado explícitamente como uso exclusivo de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No especificada de forma única: se evalúan diez backbones de cinco familias (incluye al menos `cnn1d`); arquitectura base del modelo publicado no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de serie temporal de 12 × 1000 muestras, 10 s a 100 Hz) |
| Tipos de cuantizacion | no disponible (tensores `float32`) |
| Idiomas soportados | no disponible (no aplica: modelo sobre señales) |
| Licencia | MIT |
| Formato de pesos | Repositorio PyTorch (`library_name: pytorch`); formato de fichero concreto no disponible |

## Arquitectura y entrenamiento

El proyecto compara diez arquitecturas de deep learning que pertenecen a cinco familias distintas de modelado sobre señales, todas entrenadas con el mismo protocolo determinista y seguimiento completo con MLflow. La model card no detalla la arquitectura interna de cada backbone, aunque identifica `cnn1d` como la base empleada en el estudio de aumento de datos. Cada uno de los 15 pipelines completos (diez arquitecturas más cinco aumentos sobre `cnn1d`) se ejecuta en cinco pliegues de desarrollo, con selección de umbral fuera de pliegue, entrenamiento de modelo final, evaluación en test e intervalos de confianza.

Datos de entrenamiento: cohorte derivada de PTB-XL 1.0.3 con 21.254 registros de 18.499 pacientes de los 21.799 originales (se excluyen 411 sin superclase diagnóstica, 133 menores de 18 años y 1 con lead plano). Reparto: 20 % test (4.250 registros, 3.699 pacientes) y cinco pliegues de desarrollo de ~16 % (3.400–3.402 registros cada uno). La partición usa estratificación iterativa sobre 20 objetivos simultáneos (5 superclases, 9 grupos de dispositivo, incertidumbre de etiqueta, 4 grupos de edad y sexo) y mantiene todos los registros de un paciente en una sola partición, con cero grupos con fugas. La etiqueta de superclase se activa con umbral de verosimilitud 0; el 30,2 % de los registros tienen al menos una etiqueta incierta (verosimilitud < 100). No se mencionan datos de RLHF ni DPO (no aplica a clasificación). Se compara un protocolo de filtrado paso alto y paso banda en preprocessing, pero las señales finales se almacenan sin filtrar.

Como innovación metodológica destaca la auditoría de integridad (ausencia de valores no finitos, búsqueda de pares casi duplicados con correlación > 0,99) y el módulo de IA explicable con saliency, Integrated Gradients y Grad-CAM, evaluados con un test de randomización de pesos y un deletion test.

## Capacidades

- Clasificación multi-etiqueta de 12 derivaciones ECG en cinco superclases diagnósticas: `NORM` (normal), `MI` (infarto de miocardio), `STTC` (cambios ST/T), `CD` (trastorno de conducción) y `HYP` (hipertrofia).
- Procesamiento de señales de series temporales 12 × 1000 a 100 Hz, en milivoltios y `float32`.
- Incorporación de metadatos del paciente (edad y sexo) como entrada junto a la señal.
- Estudio de cinco métodos de aumento de datos evaluados con bootstrap pareado a nivel de paciente.
- Herramientas de IA explicable: saliency, Integrated Gradients y Grad-CAM, con comprobación de randomización de pesos y deletion test.
- No se reporta soporte de tool calling, agentes, razonamiento multi-paso, multilingüe, visión, audio ni modo thinking.

## Casos de uso

- Investigación académica sobre clasificación de ECG: el paquete ofrece un protocolo reproducible y determinista con partición sin fugas a nivel de paciente y seguimiento con MLflow, adecuado para comparar arquitecturas en condiciones controladas.
- Estudio comparativo de backbones: diez arquitecturas de cinco familias bajo el mismo pipeline permiten medir el efecto del diseño del backbone de forma aislada, sin variaciones en el preprocessing ni en la partición.
- Evaluación de métodos de aumento de datos: los cinco aumentos comparados sobre `cnn1d` con tests de bootstrap pareado sirven como banco de pruebas para diseñar estrategias de augmentación en señales clínicas de 12 derivaciones.
- Validación de técnicas de IA explicable: las saliency maps, Integrated Gradients y Grad-CAM con randomización de pesos y deletion test aportan un marco para auditar si el modelo atiende a regiones de la señal clínicamente relevantes.
- Detección de etiquetas inciertas y calidad de datos: el proyecto modela explícitamente la incertidumbre de las etiquetas (30,2 % de registros con alguna etiqueta por debajo de 100 de verosimilitud) y usa un subconjunto `certain` de evaluación, útil para estudiar el impacto de la calidad de etiquetado.
- Reproducción de literatura de ECG: al usar PTB-XL 1.0.3, el benchmark más extendido en aprendizaje profundo sobre ECG, los resultados son directamente comparables con trabajos publicados.
- Preparación de pipelines de datos clínicos: la auditoría de integridad (detección de leads planos, búsqueda de duplicados, comprobación de valores no finitos) y las banderas de calidad de señal (ruido estático 15,0 %, deriva de línea base 7,4 %, latidos extra 8,8 %, ruido en ráfaga 2,7 %, problemas de electrodo 0,1 %, marcapasos 0,1 %) sirven de plantilla para pipelines de depuración de datasets ECG.

## Benchmarks y rendimiento

| Modelo / ejecución | Métrica | Valor |
|---|---|---|
| `cnn1d__crop` (mejor de 15 ejecuciones) | Macro AUROC en test | 0,9412 (IC 0,9371–0,9456) |

No se han publicado resultados de benchmarks adicionales en la información disponible. La model card no reporta valores de F1, precisión o sensibilidad por superclase, ni resultados individuales por arquitectura.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,4 GB, lo que sugiere pesos de tamaño moderado, pero no se especifica el número de parámetros ni la VRAM necesaria en inferencia.
- GPU recomendadas: no disponible; la model card no indica requisitos de GPU.
- Encaje en GPU de consumo: no disponible. No hay datos para confirmar si cabe en RTX 4090 o inferiores.
- Opciones de despliegue: el paquete se distribuye como proyecto PyTorch con scripts `./run.sh` para preparación, arquitecturas y augmentación, y registro de modelos vía MLflow. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no orientados a clasificación de señales).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables en la documentación disponible. El proyecto compara internamente diez backbones de cinco familias bajo un mismo protocolo, pero los resultados por arquitectura no se detallan en la model card.

Enlaces de papers, blogs, repositorios y demos: no se han encontrado en la búsqueda web más allá de los enlaces del propio repositorio y del dataset PTB-XL citados en la model card.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PTB-XL ECG (este modelo) | no disponible | no aplica (12 × 1000 muestras) | Macro AUROC 0,9412 en test (`cnn1d__crop`) | MIT | Hugging Face (`yunussgultekiin/ptbxl-ecg`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivo de investigación: la model card declara explícitamente que no es un dispositivo médico, que no ha sido validada clínicamente y que no debe usarse para diagnóstico ni para decisiones de tratamiento. No es apta para uso clínico en producción.
- Sesgos del dataset: la cohorte se filtra a pacientes de 18 años o más (se excluyen 133 registros menores de edad) y las edades anonimizadas como 300 se tapan a 90. La mediana de edad es de 62 años, por lo que el rendimiento fuera de ese rango demográfico no está validado.
- Calidad de etiquetas: el 30,2 % de los registros tiene al menos una etiqueta incierta (verosimilitud < 100), solo el 74,3 % está validado por una persona y 37 registros combinan `NORM` con `MI`, `STTC` o `HYP`. La superclase se activa con umbral de verosimilitud 0, lo que puede introducir ruido.
- Riesgo de sobreajuste a PTB-XL: los datos provienen de una única fuente (PTB-XL 1.0.3, CC BY 4.0) y de un número limitado de dispositivos y sitios. No hay evidencia de generalización a otros hospitales, dispositivos o poblaciones.
- Señales sin filtrar: las señales almacenadas son los registros originales a 100 Hz sin filtrado, lo que expone al modelo a ruido estático (15,0 %), deriva de línea base (7,4 %) y otros artefactos que se conservan solo como banderas.
- Resolución temporal limitada: se descartan las señales de 500 Hz en favor de 100 Hz (12 × 1000 muestras), lo que reduce la resolución frente a la disponible en el dataset original.
- Riesgo de alucinación: no aplica en el sentido generativo habitual, pero un modelo de clasificación puede producir falsos positivos y falsos negativos con alta confianza; los umbrales se seleccionaron fuera de pliegue y no se detalla su comportamiento por subgrupo.
- Sin idiomas ni texto: el modelo no procesa lenguaje natural, por lo que no se aplican limitaciones idiomáticas.
- Restricción de licencia: la licencia MIT del repositorio es permisiva, pero el dataset subyacente PTB-XL está bajo CC BY 4.0 y exige atribución. La prohibición de uso clínico proviene de la model card, no de la licencia.
- No se detalla el formato de pesos ni el procedimiento de inferencia en la model card, lo que complica su integración directa en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunussgultekiin/ptbxl-ecg
- Licencia: https://huggingface.co/yunussgultekiin/ptbxl-ecg/blob/main/LICENSE
- Dataset PTB-XL en PhysioNet: https://physionet.org/content/ptb-xl/1.0.3/
- DOI de PTB-XL 1.0.3: https://doi.org/10.13026/kfzx-aw45
