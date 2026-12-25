# psychometrics-ai/seedling-124m-mamba-seed2012

## Resumen

`seedling-124m-mamba-seed2012` es un modelo de generacion de texto de 124 millones de parametros desarrollado por `psychometrics-ai` y publicado en Hugging Face bajo licencia MIT. Forma parte de la suite Seedling, un conjunto de modelos de pequeno tamano aparentemente orientado a experimentos de escalado y evaluacion psicometrica, a juzgar por el nombre del autor y la nomenclatura con semilla (`seed2012`).

El nombre indica que la arquitectura esta basada en Mamba, un modelo de espacio de estados (SSM) selectivo, aunque la model card no proporciona ningun detalle arquitectonico, de entrenamiento ni de rendimiento. El unico contenido del README es un aviso de que el entrenamiento esta en curso (training in progress) y que la model card se completara al terminar.

Actualmente el modelo no tiene descargas ni likes y su ficha no documenta capacidad alguna verificada. Es relevante solo como pieza potencial de una comparativa de modelos pequenos tipo SSM, pero a fecha de publicacion no hay informacion suficiente para evaluarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (inferida del nombre; no documentada en la model card) |
| Parametros totales | 124 millones (segun el nombre del repositorio) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Formatos de la libreria transformers (el repo ocupa 16.0 GB; el formato concreto no esta documentado) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Por el nombre del repositorio, el modelo emplea una arquitectura Mamba (state space model selectivo). No obstante, la model card no documenta la configuracion concreta (d_model, capas, tamaño de estado), el vocabulario, la longitud de contexto entrenada ni si existe algun componente adicional de atencion o capa de salida especifica.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens vistos, si se aplico RLHF, DPO o cualquier etapa de alineamiento, ni sobre innovaciones tecnicas como decodificacion especulativa o variantes de atencion lineal. El autor indica explicitamente que el entrenamiento sigue en curso ("Training in progress"), por lo que los pesos actuales pueden no ser la version final y la model card se completara al terminar.

## Capacidades

- Generacion de texto autoregresiva (pipeline declarado: `text-generation`).
- Soporte de idioma: ingles unicamente.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o modo de pensamiento: no disponibles en la informacion proporcionada.

No se documentan capacidades especiales ni etiquetas de razonamiento en la model card.

## Casos de uso

Con la informacion disponible no es posible recomendar casos de uso concretos con garantias: el modelo carece de model card completa, no tiene benchmarks ni descargas y el autor indica que el entrenamiento sigue en curso. Los unicos escenarios razonables serian exploratorios:

- Experimentacion academica con SSM pequenos: reproducir el entrenamiento desde la semilla `seed2012` para estudios de reproducibilidad o comparacion de arquitecturas Mamba a escala 124M.
- Baseline de evaluacion en tareas de generacion en ingles: usar el modelo como referencia de tamano minimo frente a modelos transformer de parametros similares.
- Integracion en `transformers` para pruebas de carga y migracion: al declarar `library_name: transformers`, puede servir para validar pipelines internos de carga de checkpoints Mamba en esa libreria.
- Prototipado de inferencia local en GPU consumer por su tamano reducido (124M), aunque sin datos de calidad ni licencia de terceros.

Cualquier aplicacion en produccion deberia posponerse hasta la publicacion de la model card final y de resultados de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Por tamano (124M parametros), en BF16/FP16 el peso bruto rondaria los 0.25-0.3 GB, y en int8/int4 seria aun menor, pero el autor no publica configuracion ni cuantizaciones.
- GPU recomendadas: no documentadas. Por escala cabe previsiblemente en cualquier GPU consumer moderna (RTX 3060 en adelante), incluso en CPU.
- Cabe en consumer GPU: si, segun el tamano de parametros indicado en el nombre; sin validacion oficial.
- Opciones de despliegue: `transformers` (libreria declarada) y, presumiblemente, vLLM/llama.cpp si existe soporte para el checkpoint Mamba, aunque no consta ningun formato GGUF publicado. El repo ocupa 16.0 GB, lo que en un modelo de 124M sugiere ficheros adicionales o pesos sin optimizar; los detalles no estan documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seedling-124m-mamba-seed2012 | 124M (segun nombre) | No disponible | Sin benchmarks publicados | MIT | Hugging Face, training in progress |
| Modelos comparables (Mamba 130M, GPT-2 124M, Pythia 160M) | No se aportan datos en la informacion disponible | No disponible | No disponible | No disponible | No disponible |

No disponible: la informacion proporcionada no incluye datos verificados de modelos comparables para este modelo concreto.

## Limitaciones y advertencias

- Modelo en entrenamiento ("Training in progress"): los pesos pueden cambiar o incluso reemplazarse; no es una release estable.
- Sin model card tecnica, sin benchmarks y sin evaluacion de sesgos o de riesgo de alucinacion publicada.
- Solo ingles (`en`); no hay evidencia de soporte multilingue.
- Licencia MIT: permite uso comercial, pero el autor no asegura calidad ni idoneidad; conviene revisar posibles condiciones del proyecto Seedling (no documentadas).
- Repositorio de 16.0 GB para un modelo de 124M: el almacenamiento desproporcionado es una senal de advertencia para pipelines de descarga y despliegue.
- Cero descargas y cero likes: sin validacion comunitaria del comportamiento del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2012
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
