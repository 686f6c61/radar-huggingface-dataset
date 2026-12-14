# shixuanleong/cv-vlm

## Resumen

PeakYourPoint es un modelo de vision-lenguaje especializado en la deteccion automatica de picos y onsets en imagenes de voltamperogramas ciclicos (CV). Se trata de un ajuste fino de Florence-2-base-ft de Microsoft, desarrollado por el usuario shixuanleong, que devuelve cajas delimitadoras etiquetadas como `peak` u `onset` para cada deteccion, que posteriormente se convierten en valores de potencial y corriente mediante post-procesado.

El modelo aborda un problema concreto de analisis electroquimico: la identificacion manual de picos y puntos de inicio en curvas de voltamperometria ciclica es lenta y propensa a errores, especialmente cuando se procesan grandes volumenes de datos experimentales. Con 270.957.657 parametros y un formato de pesos safetensors de 1,5 GB, el modelo se distribuye bajo licencia MIT y esta pensado para uso en investigacion sobre graficas CV individuales.

Es relevante ahora porque la automatizacion del analisis de datos electroquimicos acelera flujos de trabajo en laboratorios de materiales, baterias y sensores, y este modelo ofrece una solucion lista para usar mediante un paquete Python especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Florence-2-base-ft (vision-lenguaje, custom code) |
| Parametros totales | 270.957.657 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Florence-2-base-ft de Microsoft, una arquitectura de vision-lenguaje que combina un codificador visual con un decodificador de texto para tareas de image-text-to-text. Sobre esta base, el autor ha realizado un ajuste fino especifico para la tarea de deteccion de objetos (`<OD>`) aplicada a graficas de voltamperogramas ciclicos, donde el modelo debe localizar picos y onsets y etiquetarlos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset utilizado en el ajuste fino, ni si se emplearon tecnicas de RLHF o DPO. El modelo utiliza codigo personalizado (custom code), por lo que requiere `trust_remote_code=True` para su carga. La entrada esperada es una imagen de 500 x 500 pixeles de una grafica CV junto con el prompt de tarea `<OD>`, y la salida son cajas delimitadoras etiquetadas como `peak` o `onset`. La convencion de ejes asume potenciales mas positivos a la izquierda y corriente catodica (reduccion) positiva hacia arriba.

## Capacidades

- Deteccion de objetos en imagenes de voltamperogramas ciclicos: localiza picos (`peak`) y onsets (`onset`) y devuelve cajas delimitadoras.
- Generacion de texto estructurado en formato de deteccion de objetos (`<OD>`) a partir de imagenes.
- Procesamiento de imagenes de 500 x 500 pixeles con graficas CV.
- Capacidad de vision-lenguaje heredada de Florence-2-base-ft (image-text-to-text).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: deteccion de picos y onsets en curvas electroquimicas; no se mencionan modos de pensamiento, audio ni otras capacidades.

## Casos de uso

- Analisis automatizado de experimentos de voltamperometria ciclica: el modelo procesa imagenes de graficas CV generadas por el propio pipeline y devuelve las coordenadas de picos y onsets, que luego se convierten en valores de potencial y corriente, eliminando la revision manual de cada curva.
- Procesamiento por lotes de datos electroquimicos: integrado en el paquete `peakyourpoint`, permite ejecutar `run_vision_analysis` sobre un CSV con columnas `Voltage` y `Current` y un directorio de imagenes, generando anotaciones y resultados de forma desatendida.
- Control de calidad en laboratorios de baterias y sensores: el modelo puede usarse para verificar rapidamente detecciones de picos en curvas de caracterizacion electroquimica antes de analisis posteriores, comparando las cajas generadas con los datos crudos.
- Investigacion en ciencia de materiales: permite extraer caracteristicas cuantitativas (potencial de pico, corriente de pico, onset) de forma reproducible en estudios con muchos ciclos y muestras, facilitando la comparacion entre condiciones experimentales.
- Integracion en pipelines de analisis de datos cientificos: al devolver cajas delimitadoras etiquetadas, los resultados pueden alimentar etapas posteriores de post-procesado que mapeen pixeles a unidades fisicas de potencial y corriente.
- Prototipado rapido de herramientas de analisis electroquimico: el paquete Python y la licencia MIT permiten a desarrolladores e investigadores incorporar la deteccion de picos en sus propios flujos de trabajo sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 270.957.657 parametros en safetensors (1,5 GB de repo), la inferencia en precision completa requiere aproximadamente 1-2 GB de VRAM, y menos con cuantizacion, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo (menos de 300 millones de parametros), aunque no se especifican modelos concretos.
- Opciones de despliegue: carga mediante el paquete `peakyourpoint` (Python 3.11) con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PeakYourPoint (este modelo) | 270.957.657 | no disponible | Deteccion de picos y onsets en CV | MIT | Hugging Face |
| Florence-2-base-ft | no disponible en la informacion | no disponible | Vision-lenguaje general | MIT (segun license_link) | Hugging Face |
| Alternativas especializadas en CV | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables especializados en deteccion de picos en voltamperogramas ciclicos.

## Limitaciones y advertencias

- Uso previsto exclusivamente en investigacion sobre graficas CV individuales generadas por PeakYourPoint; el autor recomienda verificar las detecciones contra los datos crudos antes de usarlas.
- El modelo espera imagenes de 500 x 500 pixeles con una convencion de ejes concreta (potenciales mas positivos a la izquierda, corriente catodica positiva hacia arriba); imagenes con otra orientacion o formato pueden producir detecciones incorrectas.
- Requiere `trust_remote_code=True` para su carga, lo que implica ejecutar codigo personalizado del autor.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma.
- La licencia MIT permite uso comercial, pero el uso previsto declarado es de investigacion; conviene validar el rendimiento en el dominio concreto antes de produccion.
- No se han publicado benchmarks que respalden el rendimiento cuantitativo del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/shixuanleong/cv-vlm
- Modelo base: https://huggingface.co/microsoft/Florence-2-base-ft
- Repositorio del paquete: https://github.com/shixuanleong/peakyourpoint
- Licencia del modelo base: https://huggingface.co/microsoft/Florence-2-base-ft/resolve/main/LICENSE
