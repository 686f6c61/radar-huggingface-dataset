# pgodlews/neve-fruit-frost

## Resumen

Névé Agro · Fruit frost at two heights es un conjunto de modelos de predicción de heladas agrícolas publicado por Piotr Godlewski (usuario `pgodlews`) bajo el proyecto Névé Agro. A partir de lecturas vespertinas de estaciones meteorológicas, el modelo estima la temperatura mínima del aire de la mañana siguiente y las probabilidades de helada a dos alturas: 2 m (aire) y 5 cm (nivel bajo, relevante para cultivos). No es un modelo generativo de lenguaje: es un modelo neuronal tabular de regresión orientado a agroclimatología, empaquetado con la librería PyTorch y pesos en SafeTensors.

El repositorio expone tres variantes en ensamblado (cada una con cinco miembros): dos modelos alemanes pre-2020 (18 UTC y 21 UTC) y un modelo agrupado de cinco redes para las 21 UTC. La relevancia actual es limitada pero concreta: ofrece una alternativa neuronal a la regresión lineal clásica para predicción de heladas a escala de estación, con evaluación de transferencia a cinco redes europeas (Austria, Suiza, Inglaterra, Francia y Tirol del Sur).

El tamaño del repositorio es de 0,0 GB según los metadatos, sin número de parámetros publicado. La licencia de los pesos es CC BY 4.0 y la del código, MIT. El modelo está pensado para investigación retrospectiva y no para recomendaciones operativas de protección de cultivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble neuronal tabular (FruitFrostNet), 3 ensamblados de 5 miembros cada uno; inferencia en CPU con PyTorch |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; entrada tabular por estacion y fecha) |
| Tipos de cuantizacion | No disponible (pesos en SafeTensors, sin variantes GGUF ni cuantizadas documentadas) |
| Idiomas soportados | No disponibles (entradas numericas; documentacion en ingles) |
| Licencia | Pesos, escaladores y resultados agregados: CC BY 4.0; codigo y documentacion: MIT |
| Formato de pesos | SafeTensors (3 checkpoints, 5 miembros por ensamblado) |

## Arquitectura y entrenamiento

FruitFrostNet se compone de tres ensamblados de cinco miembros cada uno, con inferencia en CPU y soporte para Python 3.11 o superior. Los checkpoints son `fruit_frost_de_pre2020_18utc` (modelo alemán a 18 UTC), `fruit_frost_de_pre2020_21utc` (modelo alemán a 21 UTC) y `fruit_frost_5net_pooled_21utc` (modelo agrupado de cinco redes a 21 UTC). La entrada consiste en la altura de la estación `z` en metros, el día objetivo `spring` como desplazamiento desde el 1 de marzo (rango 32–91) y temperaturas en grados Celsius de la tarde anterior: `air15` y `air18` para el modelo de 18 UTC, o `air18` y `air21` para el de 21 UTC. Opcionalmente se aceptan sensores de humedad relativa en porcentaje y temperatura de nivel bajo.

Los modelos alemanes de 18 y 21 UTC se entrenaron con observaciones del DWD alemán de 2011–2017 para ajuste y 2018–2019 para validación. El modelo agrupado de 21 UTC añade observaciones de Austria, Inglaterra, Francia y Tirol del Sur hasta 2022, con una partición de validación aleatoria interna. Las estaciones alemanas aportan la mayor parte de la evidencia para el nivel de 5 cm. Los objetivos se muestrean por horas entre 01 y 06 UTC. No se documenta el uso de RLHF, DPO ni tecnicas de ajuste por preferencias, algo esperable en un modelo de regresion.

La salida produce `mu_air` y `mu_low` como estimaciones de minimo, con puntuaciones separadas para temperaturas por debajo de 0 °C y de −2 °C. El repositorio expone unicamente las funciones `frost` y `verify_weights` de la release compartida; la API completa de cuatro familias requiere el wheel de GitHub.

## Capacidades

- Prediccion de temperatura minima del aire para la mañana siguiente a dos alturas (2 m y 5 cm) a partir de lecturas vespertinas.
- Estimacion de probabilidades de helada con umbrales separados para 0 °C y −2 °C.
- Tres modos de inferencia: modelo alemán a 18 UTC, modelo alemán a 21 UTC y modelo agrupado de cinco redes a 21 UTC.
- Soporte opcional de sensores adicionales: humedad relativa (%) y temperatura de nivel bajo.
- Verificacion de integridad de pesos mediante `verify_weights` (hashes SHA-256 publicados).
- Inferencia offline una vez descargado el snapshot del repositorio.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni capacidades de agentes.

## Casos de uso

- Investigacion agroclimatica retrospectiva: analizar series historicas de heladas a 2 m y 5 cm a partir de datos de estaciones DWD y de las cinco redes europeas evaluadas, usando los ensamblados ya entrenados y los CSV de benchmarks publicados.
- Comparacion metodologica frente a regresion lineal: el repositorio incluye una comparacion con un modelo lineal emparejado en 92.270 mañanas de 277 estaciones, util para estudiar si el enfoque neuronal aporta mejoras reales en cada red.
- Estudios de transferencia entre redes: aplicar el modelo aleman de 21 UTC a estaciones de Austria, Suiza, Inglaterra, Francia y Tirol del Sur para medir degradacion del error de temperatura (MAE entre 1,362 y 1,624 °C segun red) antes de plantear despliegues locales.
- Estimacion de riesgo de helada en cultivos de frutales a nivel de nivel bajo (5 cm): la salida `mu_low` y las probabilidades por umbral permiten identificar mañanas candidatas a episodios de helada en floracion, dentro de un marco de investigacion.
- Validacion de sensores y cobertura: usar las entradas opcionales de humedad y temperatura baja para evaluar si la disponibilidad de sensores locales cambia la calidad de la prediccion antes de una evaluacion de campo.
- Integracion en pipelines de analisis en Python: la funcion `frost` acepta una lista de filas (diccionarios) y devuelve un DataFrame, lo que facilita procesar lotes de estaciones y fechas dentro de cuadernos o scripts de investigacion.
- Auditoria de reproducibilidad: los hashes de pesos (`sha256.json`) y las tablas agregadas (`station_transfer.csv`, `joint.csv`) permiten reproducir y verificar resultados sin reentrenar.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados corresponden a la transferencia del modelo aleman de 21 UTC a cinco redes, comparado con un modelo lineal emparejado que usa las mismas lecturas vespertinas. Se evaluan 92.270 mañanas en 277 estaciones; el ensamblado agrupado queda excluido de esta comparacion.

| Error absoluto medio (°C) | Lineal emparejado | Neuronal aleman |
|---|---:|---:|
| Austria | 1,405 | 1,362 |
| Suiza | 1,473 | 1,442 |
| Inglaterra | 1,656 | 1,624 |
| Francia | 1,608 | 1,581 |
| Tirol del Sur | 1,430 | 1,375 |

El autor documenta resultados negativos relevantes: en la comparacion de transferencia, un menor error de temperatura solo produjo mas detecciones anuales del top 5 % en Austria; en Inglaterra las detecciones bajaron de 261 a 253. La temperatura de nivel bajo fuera de Alemania tiene validacion limitada y la particion del modelo agrupado no demuestra rendimiento en sitios nuevos. No hay benchmarks de tipo MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- Inferencia en CPU: el autor indica explicitamente que los tres ensamblados funcionan en CPU; no se publica VRAM ni RAM estimada.
- GPU recomendadas: no disponibles; no se documenta uso de GPU ni requisitos de aceleracion.
- Cabe en GPU de consumo: no disponible como dato publicado, aunque el diseno CPU-first y el tamano de repositorio de 0,0 GB sugieren que no requiere GPU dedicada.
- Despliegue: descarga via `huggingface_hub` (`hf download`) con la revision `v0.2.0`, instalacion de `requirements.txt` y ejecucion con `demo.py` o mediante `from neve_agro import frost`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Entorno: Python 3.11 o superior y ejecucion offline tras la instalacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Névé Agro FruitFrostNet (este) | Ensemble neuronal tabular | No disponible | No aplica | MAE 1,362–1,624 °C en transferencia a 5 redes | CC BY 4.0 (pesos), MIT (codigo) | Hugging Face + GitHub v0.2.0 |
| Modelo lineal emparejado del propio benchmark | Regresion lineal | No disponible | No aplica | MAE 1,405–1,656 °C en las mismas 5 redes | No disponible | Incluido en los benchmarks del proyecto |
| Alternativas externas de prediccion de heladas | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada otros modelos publicados comparables en formato abierto para prediccion de heladas a dos alturas; la unica comparacion disponible es la del modelo lineal emparejado incluido en la propia evaluacion del autor.

## Limitaciones y advertencias

- Los modelos estan orientados a investigacion ambiental retrospectiva; el autor indica explicitamente que no constituyen recomendacion operativa de proteccion de cultivos.
- No miden daño en tejidos, temperatura del tejido, duracion de la helada ni perdida de cosecha.
- Los datos de reanalisis pueden llegar demasiado tarde para decisiones en tiempo real.
- La temperatura de nivel bajo (5 cm) fuera de Alemania tiene validacion limitada; las estaciones alemanas aportan la mayor parte de la evidencia.
- La particion interna del modelo agrupado no demuestra rendimiento en sitios nuevos.
- Mejor MAE no implica necesariamente mejores detecciones de episodios: en Inglaterra las detecciones del top 5 % cayeron de 261 a 253 pese a reducir el error.
- La evaluacion se hizo con codigo de puntuacion del propio proyecto, que el autor aclara que no constituye replicacion externa.
- El repositorio de Hugging Face solo expone `frost` y `verify_weights`; la API completa de cuatro familias requiere el wheel de GitHub.
- La release excluye las observaciones fuente y los mapas; es necesario respetar los creditos y terminos de los proveedores de datos.
- El desarrollo conto con asistencia de modelos (Gemini Neon High en Antigravity y OpenAI Codex), segun declara el autor.
- No se publican datos sobre sesgos, idiomas ni cobertura geografica fuera de las redes evaluadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pgodlews/neve-fruit-frost
- Codigo fuente en GitHub (v0.2.0): https://github.com/pgodlews/neve-agro/tree/v0.2.0
- Release y wheel de Python: https://github.com/pgodlews/neve-agro/releases/tag/v0.2.0
- Coleccion Névé Agro en Hugging Face: https://huggingface.co/collections/pgodlews/neve-agro-6b340e627aeb7c5d8bb126fa
- Creditos de fuentes de datos: https://huggingface.co/pgodlews/neve-fruit-frost/blob/v0.2.0/DATA_SOURCES.md
- Documentacion de entradas, unidades y fechas: https://huggingface.co/pgodlews/neve-fruit-frost/blob/v0.2.0/docs/INPUTS.md
- Hashes SHA-256 de pesos: https://huggingface.co/pgodlews/neve-fruit-frost/blob/v0.2.0/neve_agro/weights/sha256.json
- Metodos de evaluacion, controles y resultados negativos: https://github.com/pgodlews/neve-agro/blob/v0.2.0/benchmarks/README.md
- Tabla de transferencia entre estaciones: https://huggingface.co/pgodlews/neve-fruit-frost/blob/v0.2.0/benchmarks/station_transfer.csv
- Tabla de evaluacion conjunta: https://huggingface.co/pgodlews/neve-fruit-frost/blob/v0.2.0/benchmarks/joint.csv
- Grafico comparativo de MAE: https://huggingface.co/pgodlews/neve-fruit-frost/resolve/v0.2.0/assets/comparison.svg
- Licencia del codigo (MIT): https://huggingface.co/pgodlews/neve-fruit-frost/blob/v0.2.0/LICENSE
- Aviso de atribucion (NOTICE): https://huggingface.co/pgodlews/neve-fruit-frost/blob/v0.2.0/NOTICE
- Cita (CITATION.cff): https://huggingface.co/pgodlews/neve-fruit-frost/blob/v0.2.0/CITATION.cff
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
