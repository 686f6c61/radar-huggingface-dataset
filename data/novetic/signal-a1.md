# novetic/signal-a1

## Resumen

Novetic Signal A1 es un clasificador experimental de cantos de anuros (ranas y sapos) publicado por novetic en diciembre de 2026 bajo licencia CC BY 4.0. No es un modelo generativo de lenguaje, sino un clasificador supervisado que recibe vectores de 22 componentes MFCC (coeficientes cepstrales en la escala Mel) extraidos de grabaciones de anuros y predice la especie correspondiente.

El modelo se presenta como un "kernel classifier" entrenado sobre el conjunto de datos UCI Anuran Calls (MFCCs) de Colonna y colaboradores, con 2.226 ejemplos de evaluacion. Los resultados medidos son una exactitud del 72,4 % y un macro F1 de 0,545, lo que indica un rendimiento moderado y muy dependiente de la especie.

Su relevancia es acotada: se trata de un snapshot de investigacion inicial, sin pipeline declarado en el Hub, sin descargas ni likes, y con un tamano de repositorio de 0,0 GB. Es util como referencia metodologica para tareas de clasificacion acustica de biodiversidad, no como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador kernel (no es un transformer ni un modelo de lenguaje) |
| Parametros totales | 24.651 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija de vectores MFCC de 22 componentes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de clasificacion acustica, no linguistico) |
| Licencia | CC BY 4.0 para los pesos; Apache 2.0 para el codigo de Novetic |
| Formato de pesos | SafeTensors (incluye parametros de inferencia y SHA256SUMS; omite estado del optimizador) |

## Arquitectura y entrenamiento

El modelo es un clasificador basado en kernel que opera sobre vectores MFCC de 22 componentes. No se trata de una red neuronal profunda ni de un transformer: la model card lo describe explicitamente como "Acoustic features transformed into a kernel classifier". El numero de parametros registrado en el Hub (24.651) es coherente con un modelo tabular de este tipo.

El entrenamiento se realizo sobre el conjunto UCI Anuran Calls (MFCCs) de Colonna y colaboradores (DOI 10.24432/C5CC9H), con 2.226 ejemplos de evaluacion. No se documenta el numero de tokens (no aplica), la composicion exacta del dataset, ni si hubo tecnicas de ajuste como RLHF o DPO, que no tienen sentido en este tipo de clasificador. Tampoco se describe ninguna innovacion tecnica destacable mas alla de la transformacion de caracteristicas acusticas a un clasificador kernel.

## Capacidades

- Clasificacion de especies de anuros a partir de vectores MFCC de 22 componentes.
- Prediccion de clase unica por ejemplo (clasificacion multiclase).
- Inferencia local en CPU mediante el ejemplo incluido (Python 3.12, entorno virtual).
- Verificacion de integridad de pesos mediante SHA256SUMS.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no es un modelo linguistico).
- No acepta audio crudo: requiere extraccion de caracteristicas MFCC previa y compatible.

## Casos de uso

- Monitorizacion de biodiversidad acustica: el modelo puede clasificar grabaciones de campo previamente convertidas a vectores MFCC de 22 componentes, permitiendo inventariar especies de anuros en estudios de ecologia.
- Investigacion metodologica en clasificacion acustica: sirve como linea base reproducible (con exactitud del 72,4 % y macro F1 de 0,545) para comparar clasificadores kernel frente a enfoques neuronales en el dataset UCI Anuran Calls.
- Validacion de pipelines de extraccion de caracteristicas: al requerir MFCC compatibles, el modelo puede usarse para comprobar que la extraccion de caracteristicas de un sistema acustico produce vectores del formato esperado.
- Docencia y prototipado en aprendizaje automatico: el ejemplo incluido (Python 3.12, ejecucion en CPU) permite ilustrar un flujo completo de descarga, verificacion de integridad e inferencia local.
- Filtrado preliminar en estaciones de grabacion autonomia: en escenarios con recursos limitados, un clasificador de 24.651 parametros ejecutable en CPU puede actuar como primera etapa de cribado antes de modelos mas costosos.
- Analisis retrospectivo de datasets existentes: puede aplicarse a conjuntos de MFCC ya almacenados para obtener etiquetas preliminares y comparar con anotaciones manuales, dado que las metricas por clase estan documentadas en metrics.json.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| Exactitud (accuracy) | 72,4 % | 2.226 ejemplos |
| Macro F1 | 0,545 | 2.226 ejemplos |

La model card indica que las metricas por clase (recalls individuales) estan en metrics.json, pero no se han proporcionado en la informacion disponible. No hay comparativas publicadas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el ejemplo se ejecuta en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: ejecucion local con Python 3.12 y requirements.txt incluidos en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo pertenece a la categoria de clasificadores tabulares sobre caracteristicas MFCC del dataset UCI Anuran Calls; no se han encontrado alternativas documentadas en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento muy variable segun la especie; el macro F1 de 0,545 sugiere clases con recall bajo.
- Requiere una extraccion de caracteristicas MFCC compatible con la usada en el entrenamiento; no acepta audio crudo.
- No es un modelo de lenguaje: no tiene capacidades de generacion, razonamiento ni multilingues.
- Es un snapshot de investigacion experimental; la propia model card indica que se requiere测试 independiente adicional antes de su despliegue.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero obliga a conservar los avisos upstream (Colonna et al., UCI Anuran Calls); el codigo de Novetic es Apache 2.0.
- El repositorio no declara pipeline en el Hub, tiene 0 descargas y 0 likes, y un tamano de 0,0 GB, lo que sugiere un paquete muy ligero o incompleto.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en especies poco representadas.

## Enlaces

- Hugging Face: https://huggingface.co/novetic/signal-a1
- Dataset UCI Anuran Calls (MFCCs): https://doi.org/10.24432/C5CC9H
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
