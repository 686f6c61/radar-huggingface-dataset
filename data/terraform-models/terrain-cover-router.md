# terraform-models/terrain-cover-router

## Resumen

Terrain-cover-router es un clasificador tabular ligero publicado por terraform-models bajo licencia Apache-2.0. A pesar de su nombre y de su etiquetado en Hugging Face, no es un modelo de lenguaje ni un transformer: se trata de un arbol de decision supervisado entrenado sobre 640 ejemplos generados sinteticamente con semilla fija 1729, cuyos parametros se serializan como JSON portable. El modelo clasifica caracteristicas espectrales y de terreno simuladas (NDVI, NDWI, pendiente, indice de construccion) en categorias amplias de cobertura superficial, como vegetacion.

Su relevancia es acotada y de caracter prototipico: sirve como ejemplo de pipeline de datos sinteticos y clasificacion tabular minima, con inferencia que solo requiere Python 3 y ninguna dependencia de terceros ni acceso a red. No es compatible con los pipelines automaticos de Transformers y no debe confundirse con un modelo fundacional.

La evaluacion reportada alcanza una precision de 0,99375 sobre 160 ejemplos de test retenidos del mismo dominio ilustrativo. El propio autor advierte que estas metricas no constituyen evidencia de generalizacion al mundo real, ya que los datos no son mediciones reales ni derivados de satelite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arbol de decision supervisado (parametros serializados en JSON, no es un transformer) |
| Parametros totales | no disponible (arbol de decision; no se publica numero de nodos ni hojas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 4 caracteristicas) |
| Tipos de cuantizacion | no aplica (parametros en JSON portable) |
| Idiomas soportados | en (etiquetas de salida en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON portable (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un arbol de decision supervisado, no una red neuronal. El modelo se ajusto sobre 640 ejemplos generados mediante muestreo aleatorio con semilla fija 1729 a partir de rangos de entrada definidos y reglas de dominio simplificadas. Las entradas documentadas son cuatro variables numericas: `ndvi`, `ndwi`, `slope_degrees` y `built_index`. La salida es una categoria de cobertura superficial (por ejemplo, `vegetation`).

No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni procesos de RLHF o DPO, ya que no aplican a este tipo de modelo. La innovacion tecnica destacable es la portabilidad: los parametros se serializan en JSON y la inferencia se ejecuta con Python 3 puro, sin red ni dependencias de terceros. El dataset de entrenamiento se referencia como `terraform-models/terrain-cover-router-data`.

## Capacidades

- Clasificacion tabular de cuatro caracteristicas numericas en categorias de cobertura superficial.
- Inferencia determinista y offline: solo requiere Python 3, sin dependencias ni acceso a red.
- Despliegue trivial por tamano y formato (JSON portable).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues mas alla de etiquetas en ingles.
- No dispone de modo thinking, vision, audio ni generacion de texto.

## Casos de uso

- Prototipado de pipelines de clasificacion tabular: sirve como referencia minima para validar el flujo de carga de datos, inferencia y evaluacion antes de escalar a modelos reales.
- Docencia y demostracion de datos sinteticos: ilustra como generar un dataset con semilla fija y entrenar un clasificador reproducible sin infraestructura.
- Pruebas de integracion en entornos restringidos: al no requerir red ni dependencias, encaja en sandboxes y sistemas air-gapped para tests de humo.
- Validacion de esquemas de entrada: permite comprobar el contrato de las cuatro variables (`ndvi`, `ndwi`, `slope_degrees`, `built_index`) en etapas tempranas de un pipeline geoespacial.
- Baseline de comparacion: ofrece una cota inferior de precision (0,99375 en dominio sintetico) frente a la que medir modelos entrenados con datos reales.
- Ejemplo de serializacion portable: demuestra el patron de empaquetar parametros en JSON para despliegues sin runtime de ML.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (test retenido) | 0,99375 |
| Ejemplos de test | 160 |
| Ejemplo de prediccion | vegetation |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un clasificador tabular.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia es CPU pura con Python 3.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier consumer GPU o CPU: el modelo es un JSON portable de tamano minimo.
- Opciones de despliegue: script Python propio (`from inference import Model`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un arbol de decision, la latencia por prediccion es del orden de microsegundos.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (clasificadores tabulares sinteticos publicados por el mismo autor o con el mismo proposito).

## Limitaciones y advertencias

- Los datos son sinteticos, generados por muestreo aleatorio con semilla y reglas simplificadas; no son mediciones reales ni derivados de satelite.
- Las metricas (accuracy 0,99375) no son evidencia de generalizacion al mundo real.
- Entradas fuera de los rangos o temas documentados pueden producir predicciones poco fiables.
- No debe usarse para decisiones consecuenciales sin validacion independiente.
- No es compatible con pipelines automaticos de Transformers.
- Etiquetas de salida unicamente en ingles.
- Sesgos conocidos: no documentados, pero inherentes a las reglas de dominio simplificadas usadas para generar los datos.
- Riesgo de alucinacion: no aplica (no genera texto), pero si de predicciones erroneas fuera de distribucion.
- Licencia Apache-2.0: permite uso comercial, pero el autor desaconseja explicitamente su uso en decisiones de impacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/terraform-models/terrain-cover-router
- Dataset de entrenamiento: https://huggingface.co/datasets/terraform-models/terrain-cover-router-data
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
