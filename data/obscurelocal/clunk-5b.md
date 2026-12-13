# ObscureLocal/Clunk-5b

## Resumen

Clunk-5b es un modelo de lenguaje experimental con arquitectura de mezcla de expertos (MoE) desarrollado por el usuario ObscureLocal. Segun la model card, fue preentrenado desde cero integramente en una unica estacion de trabajo NVIDIA DGX Spark, lo que lo convierte, segun su autor, en el mayor modelo publico por numero total de parametros entrenado en ese hardware a fecha de diciembre de 2026. El objetivo declarado no es competir en rendimiento con modelos de produccion, sino explorar los limites practicos del preentrenamiento local bajo restricciones severas de computo y memoria.

La arquitectura combina 512 expertos con activacion de 2 por operacion de enrutamiento (ratio de activacion del 0,39 por ciento) y un mecanismo de secuencias basado en Gated DeltaNet con 12 capas. El entrenamiento utilizo 375 GB del dataset FineWeb en precision mixta (router en FP32, embeddings en BF16, pesos en NVFP4) con descenso de gradiente estocastico sin optimizador separado, consumiendo 710,3 horas de GB10 y un pico de memoria de 72,73 GiB.

Es relevante como caso de estudio de eficiencia: demuestra que es posible preentrenar un MoE de miles de millones de parametros en hardware de escritorio profesional, aunque con un presupuesto de computo muy limitado que condiciona sus capacidades reales. Los pesos reales en safetensors suman 2.885.938.357 parametros, por debajo de los 5 mil millones que anuncia la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con Gated DeltaNet, 12 capas DeltaNet |
| Parametros totales | 2.885.938.357 (safetensors); la model card declara 5 mil millones |
| Parametros activos | 2 expertos de 512 por operacion de enrutamiento (ratio del 0,39 por ciento) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos entrenados en NVFP4; tag de 8-bit en el repositorio; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | CC0-1.0 (dominio publico) |
| Formato de pesos | safetensors con codigo personalizado (custom_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con 512 expertos y enrutamiento disperso que activa 2 expertos por operacion, lo que resulta en un ratio de activacion del 0,39 por ciento. El modelado de secuencias se apoya en Gated DeltaNet (referencia arXiv 2412.06464), un mecanismo de atencion lineal con compuertas del que se incluyen 12 capas. Esta combinacion busca reducir el coste computacional tanto en el enrutamiento como en el procesamiento de secuencias largas.

El entrenamiento se realizo en una sola NVIDIA DGX Spark con 375 GB de FineWeb como unico corpus. La precision fue mixta: router en FP32, embeddings en BF16 y pesos en NVFP4. Las actualizaciones de parametros usaron SGD sin optimizador separado (sin AdamW ni similares), una eleccion coherente con la restriccion de memoria. El consumo total fue de 710,3 horas de GB10 con un pico de 72,73 GiB. No se documentan fases de RLHF, DPO ni ajuste fino supervisado, ni el numero de tokens procesados.

## Capacidades

- Generacion de texto autoregresiva basica, derivada del preentrenamiento sobre FineWeb.
- Razonamiento y conocimiento general limitados por el escaso presupuesto de entrenamiento (710,3 horas en un solo dispositivo).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles; el corpus FineWeb es predominantemente en ingles.
- No se documentan modos especiales (thinking, vision, audio).
- El repositorio requiere codigo personalizado (custom_code) para cargar la arquitectura.

## Casos de uso

- Investigacion sobre eficiencia de preentrenamiento: sirve como referencia reproducible para estudiar que rendimiento se obtiene con 710,3 horas de GB10 y 72,73 GiB de pico de memoria en un MoE de 512 expertos.
- Estudio de arquitecturas Gated DeltaNet: permite analizar el comportamiento de 12 capas DeltaNet combinadas con enrutamiento disperso en un modelo abierto y con licencia CC0.
- Experimentos de cuantizacion NVFP4: al estar entrenado en NVFP4, es un banco de pruebas para evaluar tecnicas de cuantizacion de bajo bit en inferencia.
- Docencia y formacion: su licencia de dominio publico y su tamano de repositorio (2,9 GB) facilitan su uso en cursos sobre arquitecturas MoE y atencion lineal.
- Pruebas de infraestructura de despliegue: util para validar pipelines con vLLM o llama.cpp frente a arquitecturas no estandar que requieren custom_code.
- Reproduccion de experimentos academicos: punto de partida para comparar SGD sin optimizador frente a AdamW en regimenes de memoria restringida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,89 mil millones de parametros reales, en FP16 rondaria 5,8 GB; en 8 bits, unos 2,9 GB; en 4 bits, aproximadamente 1,5 GB. La model card no ofrece cifras de inferencia.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM deberia poder alojar los pesos en cuantizacion de 8 o 4 bits; para FP16 se recomiendan 8-12 GB.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4070 y superiores, siempre que el codigo personalizado sea compatible con el runtime elegido.
- Opciones de despliegue: el tag custom_code implica que la carga requiere el codigo del repositorio; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada y depende de que se implemente el soporte para Gated DeltaNet y el enrutamiento MoE.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Clunk-5b | 2,89 mil millones (declara 5 mil millones) | no disponible | CC0-1.0 | MoE con 512 expertos y Gated DeltaNet, entrenado en un DGX Spark |
| Modelos MoE de referencia de 5-7 mil millones | no disponible | no disponible | varía | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo experimental: el autor declara explicitamente que el objetivo es la eficiencia computacional, no el rendimiento linguistico competitivo.
- Presupuesto de entrenamiento muy reducido (710,3 horas en un unico dispositivo), lo que limita conocimiento, razonamiento y calidad de generacion.
- Discrepancia entre los 5 mil millones declarados y los 2.885.938.357 parametros reales en safetensors.
- Corpus unicamente en FineWeb, predominantemente en ingles; el soporte multilingue no esta documentado.
- Longitud de contexto no documentada, lo que impide garantizar ventanas largas en produccion.
- Requiere codigo personalizado para cargar la arquitectura; la integracion con frameworks de inferencia estandar no esta verificada.
- Riesgo elevado de alucinacion y de respuestas incoherentes por el limitado preentrenamiento.
- Licencia CC0-1.0: permite uso comercial sin restricciones, pero no hay garantias de ningun tipo.
- No se documentan sesgos especificos, aunque los heredados de FineWeb son probables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ObscureLocal/Clunk-5b
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Paper de Gated DeltaNet: https://arxiv.org/abs/2412.06464
- NVIDIA DGX Spark: https://www.nvidia.com/en-us/products/workstations/dgx-spark/
