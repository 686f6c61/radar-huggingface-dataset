# syedaakifzain/quaz-quantum-eeg-classifier

## Resumen

QUAZ (Quantum EEG Seizure Classifier) es un clasificador experimental híbrido cuántico-clásico desarrollado por el usuario syedaakifzain para la detección de crisis epilépticas a partir de señales EEG. El modelo combina un pipeline clásico de preprocesado (normalización, reducción de dimensionalidad mediante PCA y reescalado angular) con un circuito cuántico variacional implementado en Qiskit, ejecutado sobre el simulador Qiskit Aer. Se distribuye como artefacto de clasificación tabular con la librería Qiskit y pesos en formato joblib.

El modelo parte de 621 características extraídas de ventanas EEG de 2 segundos (23 canales × 27 características por canal) del CHB-MIT Scalp EEG Database, las reduce a 4 componentes principales y las codifica en un circuito de 4 qubits mediante un ZZFeatureMap con ansatz RealAmplitudes de 8 parámetros entrenables. La salida es una clasificación binaria (crisis / no crisis) derivada de las probabilidades de medición.

Su relevancia es fundamentalmente investigadora: explora si los circuitos cuánticos variacionales aportan alguna ventaja sobre enfoques clásicos en clasificación de señales biomédicas con dimensionalidad reducida. Los resultados publicados en la propia model card son próximos al azar (50,43 % de accuracy sobre 470 ventanas), lo que sitúa al modelo como una prueba de concepto educativa y no como una herramienta con utilidad clínica o predictiva demostrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador híbrido cuántico-clásico: StandardScaler + PCA (4 componentes) + MinMaxScaler + VQC (ZZFeatureMap + RealAmplitudes) |
| Parámetros totales | 8 parámetros cuánticos entrenables (más componentes clásicos de preprocesado; no aplica recuento de parámetros en el sentido de un transformer) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (clasificación tabular sobre ventanas de 2 s; entrada fija de 621 características) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (etiqueta de idioma del repositorio; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | joblib (artefacto serializado con componentes de preprocesado y parámetros cuánticos) |

## Arquitectura y entrenamiento

El pipeline es secuencial: extracción de 621 características EEG por ventana de 2 segundos (256 Hz, 23 canales, 27 características por canal), estandarización con StandardScaler, reducción de dimensionalidad con PCA a 4 componentes, reescalado angular con MinMaxScaler al rango [-π, π] y codificación en un circuito cuántico de 4 qubits. El circuito combina un ZZFeatureMap (4 dimensiones de característica, 1 repetición, entrelazamiento lineal) que introduce interacciones por pares entre características, y un ansatz RealAmplitudes (4 qubits, 1 repetición, entrelazamiento lineal, 8 parámetros entrenables) que define el clasificador variacional. La ejecución se realiza sobre Qiskit Aer con SamplerV2 y 256 shots por inferencia, y los conteos de bitstring se convierten en dos probabilidades de clase mediante un mapeo de paridad.

El entrenamiento se realizó con 960 muestras balanceadas (480 de crisis y 480 de no crisis, 20 por clase y paciente) procedentes de 24 pacientes del CHB-MIT, con semilla aleatoria 42 y un máximo de 120 iteraciones del optimizador. No se documenta en la información disponible el uso de RLHF, DPO ni datos adicionales más allá del conjunto CHB-MIT. La innovación técnica principal es la propia combinación de reducción PCA a 4 dimensiones con codificación cuántica angular y un VQC compacto, planteada como alternativa ligera a las CNN habituales en clasificación EEG.

## Capacidades

- Clasificación binaria tabular de ventanas EEG en dos clases: crisis y no crisis.
- Preprocesado integrado de características EEG (estandarización y reducción PCA) listo para inferencia sin reentrenamiento.
- Codificación de características clásicas en estado cuántico mediante ZZFeatureMap con interacciones por pares.
- Clasificador variacional cuántico con 8 parámetros entrenables y estimación de probabilidades por medición (256 shots).
- Ejecución sobre simulador (Qiskit Aer); no se documenta ejecución en hardware cuántico real.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, visión, audio ni capacidades multilingües: es un clasificador tabular, no un modelo generativo.

## Casos de uso

- Investigación en quantum machine learning: servir como base reproducible para experimentar con feature maps (ZZFeatureMap frente a alternativas como PauliFeatureMap) y ansätze (RealAmplitudes frente a TwoLocal) en clasificación biomédica.
- Docencia y divulgación: ejemplo didáctico completo de pipeline híbrido cuántico-clásico con Qiskit, desde el preprocesado clásico hasta la medición y el mapeo de paridad a clases.
- Estudio de reducción de dimensionalidad previa a la codificación cuántica: analizar cómo afecta el número de componentes PCA (4 en esta versión) al rendimiento del circuito y al coste de simulación.
- Comparación de paradigmas: contrastar el VQC con clasificadores clásicos (regresión logística, SVM, random forest) sobre las mismas 621 características para cuantificar si el componente cuántico aporta ventaja alguna.
- Reproducción de experimentos: la semilla fija (42), la configuración de shots (256) y el conjunto de datos público CHB-MIT permiten replicar el entrenamiento y la evaluación de forma controlada.
- Exploración de arquitecturas cuánticas compactas: evaluar el equilibrio entre número de qubits, profundidad del circuito y rendimiento en problemas de clasificación con pocas muestras (960 en entrenamiento).

## Benchmarks y rendimiento

Resultados publicados en la model card para la versión 2.1.0 sobre 470 ventanas retenidas (235 de crisis y 235 de no crisis, 24 pacientes, excluyendo las 960 de entrenamiento):

| Métrica | Resultado |
|---|---|
| Accuracy | 50,43 % |
| Muestras de evaluación | 470 |
| Pacientes representados | 24 |
| Ventanas de crisis | 235 |
| Ventanas de no crisis | 235 |

La model card no documenta en la información disponible el resto de métricas (precisión, recall, F1, AUC) ni comparaciones con modelos de referencia. El accuracy del 50,43 % es prácticamente equivalente a una clasificación aleatoria en un problema binario balanceado.

## Requisitos de hardware

- Inferencia sobre simulador cuántico (Qiskit Aer): el circuito de 4 qubits con 256 shots es muy ligero; puede ejecutarse en CPU convencional sin GPU.
- VRAM estimada: no aplica en sentido estricto; el cuello de botella es CPU y memoria RAM del simulador, no memoria de GPU.
- GPU recomendadas: no disponibles ni necesarias para esta configuración; Qiskit Aer puede aprovechar GPU en configuraciones específicas, pero no se documenta en la información proporcionada.
- Cabe en cualquier equipo de consumo: el modelo es un artefacto joblib de tamaño despreciable (repositorio de 0,0 GB) y el circuito simulado es de 4 qubits.
- Opciones de despliegue: scripts Python con Qiskit y Qiskit Aer; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del número de shots (256) y del simulador empleado.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de la misma categoría (clasificadores cuánticos variacionales para EEG) con especificaciones publicadas que permitan una comparación rigurosa. Como referencia cualitativa, los enfoques clásicos habituales sobre CHB-MIT (CNN sobre señales crudas o clasificadores sobre características extraídas) suelen reportar métricas muy superiores al azar, mientras que este VQC se sitúa en el 50,43 % de accuracy; sin embargo, no se aportan en la información disponible cifras concretas de esos modelos alternativos ni sus configuraciones, por lo que la comparación cuantitativa se marca como no disponible.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QUAZ v2.1.0 | VQC híbrido (4 qubits) | 8 parámetros cuánticos | No aplica | MIT | Hugging Face |
| Alternativas clásicas sobre CHB-MIT | CNN / ML clásico | No disponible | No aplica | Variable | No disponible en esta información |

## Limitaciones y advertencias

- Rendimiento próximo al azar: el accuracy publicado del 50,43 % sobre 470 ventanas indica que el modelo no discrimina crisis de no crisis de forma útil; no debe interpretarse como un detector funcional.
- No validado clínicamente: la propia model card advierte explícitamente que el modelo es experimental y no debe usarse para diagnóstico, decisiones de tratamiento ni monitorización clínica de crisis.
- Sesgos de datos: entrenado únicamente con el CHB-MIT (24 pacientes pediátricos), por lo que la generalización a otras poblaciones, edades, equipos de EEG o protocolos de adquisición no está evaluada.
- Dependencia del preprocesado: el pipeline asume exactamente 621 características en el orden y la escala esperados; cualquier variación en la extracción de características invalida las predicciones.
- Reducción agresiva de dimensionalidad: PCA a 4 componentes puede descartar información relevante de la señal EEG, lo que probablemente contribuye al bajo rendimiento observado.
- Simulación, no hardware cuántico: los resultados corresponden a Qiskit Aer con 256 shots; el comportamiento en hardware real (con ruido y errores de compuerta) no está documentado.
- Sin métricas completas: no se publican precisión, recall, F1 ni AUC en la información disponible, lo que impide evaluar el equilibrio entre falsos positivos y falsos negativos, crítico en detección de crisis.
- Licencia MIT: permite uso comercial y modificación, pero dado el estado experimental y la ausencia de validación clínica, cualquier uso en producción sanitaria sería inapropiado y potencialmente peligroso.
- Idiomas: el modelo no procesa lenguaje natural; la etiqueta "en" se refiere a la documentación, no a una capacidad multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syedaakifzain/quaz-quantum-eeg-classifier
- CHB-MIT Scalp EEG Database (PhysioNet): https://physionet.org/content/chbmit/1.0.0/
- Qiskit (framework cuántico): https://qiskit.org/
- Qiskit Aer (simulador): https://qiskit.org/ecosystem/aer/
- Documentación de ZZFeatureMap: https://qiskit.org/documentation/stubs/qiskit.circuit.library.ZZFeatureMap.html
- Documentación de RealAmplitudes: https://qiskit.org/documentation/stubs/qiskit.circuit.library.RealAmplitudes.html
