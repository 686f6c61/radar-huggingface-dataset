# theakhileshnanda/ektara-ecg

## Resumen

Ektara es un modelo de clasificación de electrocardiogramas (ECG) de diez segundos desarrollado por theakhileshnanda. Se trata de una red convolucional 1D compacta que acepta cualquiera de las 12 derivaciones estándar, incluidas configuraciones con derivaciones ausentes, y devuelve probabilidades calibradas sobre grupos diagnósticos o sobre las 71 afirmaciones de PTB-XL. El modelo se entrenó desde cero sobre el conjunto PTB-XL 1.0.3 (21.799 ECG de 18.869 pacientes).

Su relevancia radica en dos aspectos: por un lado, aborda explícitamente el escenario de derivaciones faltantes, habitual en dispositivos portátiles y registros parciales, manteniendo un rendimiento razonable incluso con una sola derivación (AUC macro de 0,836 en los cinco grupos diagnósticos); por otro, incluye calibración de probabilidades mediante una temperatura ajustada en la validación, algo poco frecuente en modelos de series temporales biomédicas. El autor distribuye dos variantes, `ektara-5` (cinco grupos diagnósticos) y `ektara-71` (las 71 afirmaciones de PTB-XL).

El modelo está etiquetado como material de investigación y no como dispositivo médico, con una licencia CC-BY-4.0 que permite uso comercial con atribución, aunque el autor restringe explícitamente su uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional 1D (CNN 1D) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija: 12 derivaciones x 1000 muestras, 10 s a 100 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales, sin componente de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`model.onnx`) y safetensors (`model.safetensors`, para PyTorch) |

## Arquitectura y entrenamiento

Ektara es una red convolucional 1D que procesa directamente la señal de ECG en milivoltios. La entrada tiene forma `(batch, 12, 1000)`, correspondiente a diez segundos muestreados a 100 Hz, junto con una máscara binaria `lead_present` de forma `(batch, 12)` que indica qué derivaciones están disponibles. Los valores de las derivaciones ausentes se ignoran, lo que permite al modelo operar con cualquier subconjunto de las 12 derivaciones estándar siempre que haya al menos una presente. El pipeline completo (entrada en milivoltios, salida con probabilidades calibradas) está empaquetado en el archivo ONNX.

El entrenamiento se realizó desde cero sobre PTB-XL 1.0.3, con 21.799 ECG de 18.869 pacientes registrados en Alemania entre 1989 y 1996. La partición usa los pliegues 1 a 8 para entrenamiento, el pliegue 9 para selección de hiperparámetros, calibración y umbrales, y el pliegue 10 como conjunto de test, sin solapamiento de pacientes entre pliegues. La calibración se implementa mediante una única temperatura ajustada en el pliegue 9, compartida por todos los conjuntos de derivaciones e incluida dentro del archivo ONNX. Los archivos publicados corresponden a la semilla 0; las métricas reportadas promedian tres entrenamientos.

## Capacidades

- Clasificación de ECG de diez segundos en cinco grupos diagnósticos (normal, signos de infarto, cambios ST/T, problemas de conducción, hipertrofia) o en las 71 afirmaciones de PTB-XL.
- Funcionamiento con cualquier subconjunto de las 12 derivaciones estándar, desde 1 hasta 12 derivaciones presentes, ignorando las ausentes mediante máscara.
- Salida de probabilidades calibradas mediante temperatura ajustada en validación.
- Umbrales de decisión (cut-offs) ajustados en el pliegue 9 para los conjuntos de 12, 6, 4, 3, 2 y 1 derivaciones.
- Exportación ONNX del pipeline completo y pesos en safetensors para PyTorch.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni procesamiento de lenguaje natural.

## Casos de uso

- Investigación y benchmarking en clasificación de ECG con derivaciones faltantes: el modelo permite evaluar sistemáticamente el impacto de reducir derivaciones (de 12 a 1) sobre métricas como AUC macro, average precision o error de calibración, con resultados publicados para cada configuración.
- Validación de pipelines de preprocesado de señal: al aceptar entrada en milivoltios a 100 Hz con una máscara explícita de derivaciones presentes, sirve como referencia para comprobar que el pipeline de adquisición y normalización produce entradas correctas.
- Estudios de calibración de modelos biomédicos: el modelo incluye una temperatura de calibración y publica curvas de fiabilidad, lo que permite comparar metodologías de calibración en series temporales clínicas.
- Evaluación de generalización entre centros: el autor reporta resultados sin reentrenamiento sobre los conjuntos Georgia (10.292 ECG) y Chapman-Shaoxing (10.247 ECG), lo que permite usar el modelo como caso de estudio de deriva de dominio y necesidad de recalibración local.
- Desarrollo de prototipos de investigación sobre dispositivos con menos derivaciones: el rendimiento con 1, 2 o 3 derivaciones (AUC macro de 0,836 a 0,922 en los cinco grupos) permite explorar escenarios de registro reducido dentro de un entorno de investigación, nunca clínico.
- Docencia y formación en aprendizaje profundo aplicado a señales biomédicas: el modelo es compacto, se distribuye en ONNX y safetensors, y el repositorio incluye código, tests y método completo, lo que facilita su uso como ejemplo reproducible en cursos y talleres.

## Benchmarks y rendimiento

Resultados en el pliegue 10 de test (2.158 ECG con etiqueta en los cinco grupos y 2.198 para las 71 afirmaciones). El azar corresponde a una AUC de 0,5; el average precision del azar sería 0,259 para los cinco grupos y 0,039 para las 71 afirmaciones.

**Cinco grupos diagnósticos**

| Derivaciones | AUC macro (rango 95 %) | Average precision | F1 | Error de calibración | Brier score |
| --- | ---: | ---: | ---: | ---: | ---: |
| 12 | 0,935 (0,927 a 0,941) | 0,837 | 0,756 | 0,020 | 0,078 |
| 6 | 0,901 (0,893 a 0,909) | 0,768 | 0,698 | 0,020 | 0,095 |
| 4 | 0,923 (0,915 a 0,929) | 0,807 | 0,729 | 0,021 | 0,084 |
| 3 | 0,922 (0,914 a 0,929) | 0,805 | 0,726 | 0,020 | 0,084 |
| 2 | 0,901 (0,892 a 0,908) | 0,766 | 0,700 | 0,022 | 0,095 |
| 1 | 0,836 (0,824 a 0,846) | 0,655 | 0,609 | 0,023 | 0,120 |

**AUC por etiqueta (cinco grupos)**

| Etiqueta | 12 derivaciones | 6 derivaciones | 4 derivaciones | 3 derivaciones | 2 derivaciones | 1 derivación |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Normal | 0,952 | 0,934 | 0,944 | 0,943 | 0,934 | 0,893 |
| Signos de infarto (MI) | 0,939 | 0,886 | 0,934 | 0,935 | 0,886 | 0,784 |
| Cambio ST/T | 0,940 | 0,922 | 0,932 | 0,931 | 0,921 | 0,877 |
| Problema de conducción | 0,933 | 0,901 | 0,926 | 0,926 | 0,901 | 0,821 |
| Hipertrofia | 0,910 | 0,864 | 0,877 | 0,875 | 0,863 | 0,804 |

**71 afirmaciones**

| Derivaciones | AUC macro (rango 95 %) | Average precision | F1 | Error de calibración | Brier score |
| --- | ---: | ---: | ---: | ---: | ---: |
| 12 | 0,925 (0,915 a 0,935) | 0,366 | 0,353 | 0,006 | 0,016 |
| 6 | 0,903 (0,891 a 0,913) | 0,316 | 0,305 | 0,006 | 0,018 |
| 4 | 0,918 (0,907 a 0,928) | 0,351 | 0,330 | 0,006 | 0,016 |
| 3 | 0,917 (0,906 a 0,928) | 0,354 | 0,337 | 0,006 | 0,016 |
| 2 | 0,902 (0,889 a 0,913) | 0,312 | 0,303 | 0,006 | 0,018 |
| 1 | 0,864 (0,849 a 0,876) | 0,245 | 0,247 | 0,006 | 0,020 |

**Generalización externa (ektara-71, sin reentrenamiento ni reajuste)**

| Modelo | PTB-XL pliegue 9 | Georgia | Chapman-Shaoxing |
| --- | ---: | ---: | ---: |
| Ektara, 12 derivaciones | 0,978 | 0,950 | 0,965 |
| Ektara, 2 derivaciones | 0,977 | 0,947 | 0,964 |
| Ektara, 1 derivación | 0,972 | 0,940 | 0,952 |
| Baseline, 12 derivaciones | 0,973 | 0,942 | 0,947 |

El error de calibración fue de 0,009 en PTB-XL, 0,106 en Georgia y 0,109 en Chapman-Shaoxing. La columna de PTB-XL corresponde al pliegue 9, usado también para decisiones de diseño, por lo que es ligeramente optimista.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo es una CNN 1D compacta y los archivos publicados ocupan menos de 1 GB (tamaño del repositorio: 0,0 GB reportado), por lo que es previsible que quepa en memoria de cualquier GPU consumidora, aunque no se han publicado cifras concretas.
- GPU recomendadas: no disponibles. No se especifican modelos de GPU en la información proporcionada.
- Compatibilidad con GPU consumidora: previsiblemente sí, dado el tamaño reducido del modelo, pero sin datos publicados que lo confirmen.
- Opciones de despliegue: ONNX Runtime (archivo `model.onnx` con el pipeline completo) y PyTorch (pesos en `model.safetensors`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La información disponible solo describe un baseline de 12 derivaciones, sin nombre ni especificaciones detalladas, evaluado en el pliegue 9 y en los conjuntos externos.

| Modelo | Derivaciones | PTB-XL pliegue 9 (AUC macro) | Georgia (AUC macro) | Chapman-Shaoxing (AUC macro) | Licencia |
| --- | --- | ---: | ---: | ---: | --- |
| Ektara | 12 | 0,978 | 0,950 | 0,965 | CC-BY-4.0 |
| Ektara | 2 | 0,977 | 0,947 | 0,964 | CC-BY-4.0 |
| Ektara | 1 | 0,972 | 0,940 | 0,952 | CC-BY-4.0 |
| Baseline | 12 | 0,973 | 0,942 | 0,947 | no disponible |

No se dispone de datos de parámetros, contexto ni licencia del modelo baseline. No hay información sobre otros modelos comparables.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el autor indica explícitamente que no es un dispositivo médico y que no debe usarse para diagnóstico, triaje ni tratamiento, ni con pacientes, niños, monitorización ambulatoria o registros de relojes.
- Una única fuente de datos alemana, registrada entre 1989 y 1996: no hay pacientes indios, por ejemplo, y los resultados variarán entre poblaciones, máquinas y hábitos de etiquetado.
- Etiquetas imperfectas: en una revisión informal de 20 errores extremos en el pliegue 9, aproximadamente la mitad parecían problemas de etiquetado; dicha revisión la realizó un asistente de IA, no un cardiólogo.
- Hallazgos sutiles frecuentemente omitidos: en el pliegue 9, solo el 26 % de las aurículas izquierdas dilatadas fueron detectadas, frente al 98-100 % de los bloqueos completos de rama.
- Descalibración fuera del dominio de entrenamiento: el error de calibración pasa de 0,009 en PTB-XL a 0,106 en Georgia y 0,109 en Chapman-Shaoxing. Es necesario verificar puntuaciones y umbrales en datos locales antes de confiar en ellos.
- Umbrales F1 ajustados solo para los conjuntos de 12, 6, 4, 3, 2 y 1 derivaciones; otros subconjuntos de derivaciones no tienen umbrales ajustados.
- La derivación I del conjunto de datos proviene de un equipo hospitalario y solo se aproxima a la señal de un reloj, por lo que no debe interpretarse como validación para dispositivos vestibles.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero las restricciones de uso clínico del autor deben respetarse.
- No se especifican parámetros totales, cuantizaciones disponibles, idiomas ni requisitos de hardware, lo que limita la planificación de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/theakhileshnanda/ektara-ecg
- Repositorio de código, tests y método completo: https://github.com/iakhileshnanda/ektara-ecg
