# salmanmohebi/tqdnes

## Resumen

TQDNEs (checkpoints v0.1.0) es un conjunto de nueve checkpoints de inferencia publicados por el autor salmanmohebi en Hugging Face, correspondientes al articulo del modelo TQDNEs. No es un modelo de lenguaje, sino un modelo generativo de formas de onda sismicas (ground-motion waveform generation) basado en un modelo de difusion con rectified flow y un VAE de espectrogramas congelado y compartido. El repositorio incluye siete configuraciones de modelo reportadas en el articulo, un control geometrico de pasos emparejados (matched-step geometry control) y el VAE de espectrogramas comun.

El modelo resuelve la generacion de registros de movimiento del suelo en multiples estaciones (multi-station), un problema de sismologia computacional relevante para simulacion de escenarios, analisis de peligrosidad sismica y aumento de datos. El repositorio ocupa 10,9 GB y se distribuye bajo licencia Apache-2.0, aunque las formas de onda de entrenamiento de NIED K-NET/KiK-net, sujetas a restricciones, no se incluyen.

La relevancia actual radica en que se publican pesos de inferencia verificables (con hashes SHA-256 en `manifest.json`) y archivados de forma permanente en Zenodo, lo que permite reproducir el articulo sin depender de los datos restringidos del proveedor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion con rectified flow y VAE de espectrogramas congelado (no disponible el detalle de capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica / no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico; genera formas de onda) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoints PyTorch (libreria `pytorch`), sin indicar safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura combina un modelo de difusion basado en rectified flow para generar formas de onda sismicas y un VAE de espectrogramas congelado y compartido entre configuraciones. El diseno es multi-estacion, es decir, genera registros coherentes en varias estaciones simultaneamente. El repositorio contiene nueve checkpoints: siete configuraciones de modelo reportadas en el articulo, un control geometrico de pasos emparejados y el VAE de espectrogramas compartido.

No se dispone de informacion sobre el numero de parametros, el volumen de tokens o muestras de entrenamiento, la composicion del dataset ni sobre el uso de tecnicas de ajuste como RLHF o DPO (no aplicables a un modelo generativo de senales). Los datos de entrenamiento son formas de onda de NIED K-NET/KiK-net, restringidas y no incluidas en el repositorio. Los estados de optimizador, scheduler, loop y callbacks usados solo en entrenamiento han sido eliminados de los checkpoints.

## Capacidades

- Generacion de formas de onda de movimiento del suelo (ground-motion) mediante difusion con rectified flow.
- Generacion multi-estacion: produce registros coherentes en varias estaciones.
- Generacion condicionada por espectrogramas mediante el VAE compartido.
- Control geometrico de pasos emparejados incluido como checkpoint de comparacion.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No dispone de soporte de tool calling, function calling ni agentes.
- Capacidades multilingues: no aplica.

## Casos de uso

- Simulacion de escenarios sismicos: generar formas de onda sinteticas multi-estacion para un escenario dado y estudiar la respuesta del suelo sin depender de registros reales.
- Aumento de datos para sismologia: ampliar conjuntos de registros reales con formas de onda sinteticas para entrenar modelos de deteccion de eventos o de inversion.
- Analisis de peligrosidad sismica: producir registros sinteticos en emplazamientos sin estaciones cercanas para estimar la demanda sismica.
- Validacion de metodos de procesamiento de senal: usar las formas de onda generadas como entrada controlada para probar algoritmos de picking, localizacion o inversion.
- Investigacion reproducible: verificar los resultados del articulo TQDNEs con los checkpoints y hashes publicados, sin necesidad de los datos restringidos de NIED.
- Estudio de coherencia espacial: evaluar la correlacion entre estaciones en registros sinteticos multi-estacion para diseno de redes de sensores.
- Comparacion de configuraciones: utilizar el control geometrico de pasos emparejados para aislar el efecto de la geometria del flujo frente a las siete configuraciones reportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 10,9 GB, por lo que cargar todos los checkpoints a la vez requiere al menos esa capacidad en disco y una fraccion en memoria segun la configuracion cargada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia PyTorch mediante el paquete `tqdnes` y el repositorio de codigo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TQDNEs v0.1.0 | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face y Zenodo |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse con registros de NIED K-NET/KiK-net, el modelo puede reflejar las condiciones de esas redes y regiones.
- Riesgo de alucinacion: las formas de onda generadas son sinteticas y no deben interpretarse como registros reales; no se han publicado metricas de fidelidad en la informacion disponible.
- Limitaciones de contexto o idioma: no aplica (modelo no linguistico).
- Restricciones de licencia: los checkpoints son Apache-2.0, pero las grabaciones de entrenamiento de NIED K-NET/KiK-net siguen sujetas a los terminos del proveedor y no se incluyen.
- Los estados de entrenamiento (optimizador, scheduler, loop, callbacks) han sido eliminados, por lo que los checkpoints son solo de inferencia y no permiten reanudar el entrenamiento.
- El repositorio no incluye el pipeline ni la documentacion de uso; estos se mantienen en el repositorio de GitHub externo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/salmanmohebi/tqdnes
- Codigo y documentacion: https://github.com/highfem/tqdnes
- Archivo permanente de los checkpoints (Zenodo): https://doi.org/10.5281/zenodo.25188128
- Archivo permanente del codigo (Zenodo): https://doi.org/10.5281/zenodo.25188288
