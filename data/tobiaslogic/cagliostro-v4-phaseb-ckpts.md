# TobiasLogic/cagliostro-v4-phaseB-ckpts

## Resumen

Cagliostro-v4-phaseB-ckpts es un repositorio de checkpoints de investigacion publicado por el usuario TobiasLogic en Hugging Face, etiquetado como "small-language-model" y "research-checkpoints". El repositorio contiene puntos de control intermedios de la fase B del entrenamiento de la version 4 de la familia Cagliostro, con un tamano total de 129,8 GB, lo que sugiere la presencia de multiples checkpoints serializados en precision completa o semi-precision a lo largo del entrenamiento. Se distribuye bajo licencia Apache 2.0 con acceso restringido (gated), de modo que cualquier descarga requiere aceptar las condiciones del autor en la plataforma.

El interes de este repositorio es principalmente de investigacion: al tratarse de checkpoints intermedios y no de un modelo final afinado, permite estudiar la dinamica de entrenamiento, la evolucion de las capacidades durante la fase B y reproducir experimentos sobre el proceso de optimizacion. No se dispone de model card descriptiva, pipeline declarado ni informacion sobre arquitectura, datos de entrenamiento o evaluaciones, por lo que la ficha recoge unicamente los metadatos verificables del repositorio y marca como "no disponible" todo aquello que no ha sido publicado.

La relevancia actual del repositorio es limitada para uso en produccion: no hay benchmarks, no hay idiomas declarados y el acceso esta restringido. Su valor es como material de estudio para quienes siguen el desarrollo de la familia Cagliostro o quieren inspeccionar checkpoints intermedios de un entrenamiento de gran escala (129,8 GB en el repositorio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de checkpoints; 129,8 GB en total) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en los metadatos del repositorio. La etiqueta "small-language-model" sugiere un modelo de lenguaje de parametros reducidos, pero no se especifica si emplea un transformer denso, una arquitectura MoE, un modelo hibrido o un SSM. Tampoco se indica el numero de parametros, la longitud de contexto ni el vocabulario.

El nombre del repositorio ("phaseB-ckpts") indica que contiene checkpoints de la fase B de un proceso de entrenamiento por fases de la version 4 de Cagliostro. No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. El tamano del repositorio (129,8 GB) es coherente con multiples checkpoints almacenados en precision completa o bfloat16, pero no permite inferir el tamano del modelo sin conocer cuantos checkpoints contiene.

## Capacidades

- No se han publicado capacidades declaradas en la informacion disponible.
- No hay datos sobre generacion de texto, razonamiento, codigo, matematicas o vision.
- No hay informacion sobre soporte de tool calling o function calling.
- No hay informacion sobre capacidades de agentes o razonamiento multi-paso.
- No hay idiomas declarados en los metadatos del repositorio.
- No hay informacion sobre modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion sobre dinamica de entrenamiento: los checkpoints intermedios de la fase B permiten analizar la evolucion de las metricas de perdida y de las capacidades a lo largo del entrenamiento, comparando estados sucesivos del modelo.
- Reproducibilidad de experimentos: al conservar estados intermedios, un equipo de investigacion puede reanudar el entrenamiento desde distintos puntos o reproducir condiciones experimentales concretas de la fase B.
- Analisis de estabilidad del entrenamiento: la inspeccion de checkpoints consecutivos permite detectar divergencias, picos de gradiente o degradaciones de capacidad antes de que el modelo final se publique.
- Estudio de tecnicas de fusion de modelos: los checkpoints intermedios pueden emplearse como material para experimentos de model merging o interpolacion de pesos entre estados de entrenamiento.
- Evaluacion comparativa interna: un equipo que desarrolle la familia Cagliostro puede usar estos checkpoints para medir el efecto de cambios en hiperparametros o en datos entre fases.
- Docencia y formacion: como material didactico para ilustrar como se estructura un repositorio de checkpoints de un entrenamiento por fases y que metadatos deben acompanarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, ya que se desconoce el numero de parametros del modelo. El repositorio completo ocupa 129,8 GB en disco, pero ese tamano corresponde a la suma de varios checkpoints, no a los pesos de un unico modelo cargado en memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se declara pipeline ni formato de pesos compatible con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se ha publicado informacion suficiente sobre parametros, contexto, rendimiento ni formato para establecer una comparativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia de model card: no hay descripcion de arquitectura, datos de entrenamiento ni evaluaciones, lo que impide valorar su calidad o su idoneidad para tareas concretas.
- Acceso restringido (gated): la descarga requiere aceptar las condiciones del autor en Hugging Face, lo que anade una dependencia externa para cualquier uso.
- Checkpoints intermedios: al tratarse de estados de la fase B y no de un modelo final, es previsible que no incorporen el ajuste final ni la alineacion completa; no deben tratarse como modelos listos para produccion.
- Riesgo de alucinacion: no evaluado ni documentado.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto o idioma: no disponibles; no se declaran idiomas soportados.
- Licencia: Apache 2.0 permite uso comercial y modificacion con atribucion, pero se recomienda revisar las condiciones adicionales del acceso restringido en la plataforma.
- Uso en produccion: no recomendado sin una evaluacion propia previa, dado que no existen benchmarks ni documentacion tecnica publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TobiasLogic/cagliostro-v4-phaseB-ckpts
