# Tileward-Inc/Tileward-DeepSeek-V4-Pro-0813

## Resumen

Tileward-DeepSeek-V4-Pro-0813 es una version cuantizada del modelo DeepSeek-V4-Pro-0813 de DeepSeek, publicada por Tileward-Inc. Se trata de una compresion propietaria denominada TWX3 que reduce el peso en disco un 24 % (factor 1,3x) respecto al modelo original: pasa de 892,7 GB a 675,2 GB. El modelo base ya se distribuye mayoritariamente en 4 bits, por lo que la ganancia se obtiene sobre pesos ya comprimidos.

La relevancia de esta ficha es limitada: el repositorio de Hugging Face no publica los pesos. La model card indica explicitamente que los pesos estan disponibles bajo peticion, mediante una reunion con un ingeniero de Tileward. El repositorio actua, por tanto, como punto de entrada comercial y no como distribucion abierta, pese a la licencia MIT declarada.

Los datos disponibles se limitan a la model card: MMLU (5-shot) de 89,6 frente a 90,0 del original, y varias metricas comparativas ejecutadas en una sesion sobre ocho tarjetas graficas. No hay informacion sobre arquitectura, numero de parametros, longitud de contexto nominal ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4-Pro-0813; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona recuperacion de hechos ocultos hasta 1.040.000 tokens en la evaluacion del autor) |
| Tipos de cuantizacion | TWX3 (formato propietario de Tileward); el modelo base se distribuye mayoritariamente en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | no disponible (pesos no publicados en el repositorio) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base DeepSeek-V4-Pro-0813 en la documentacion proporcionada: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de parametros totales o activos. Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica documentada corresponde exclusivamente al proceso de compresion de Tileward, denominado TWX3. Segun la model card, el metodo reduce el tamano en disco un 24 % respecto al modelo publicado por DeepSeek, partiendo de pesos ya cuantizados mayoritariamente a 4 bits. El autor reporta una caida de 0,4 puntos en MMLU (5-shot) y una tasa de concordancia de siguiente palabra del 87,6 % respecto al original. No se detalla el algoritmo de cuantizacion, el esquema de escalas ni si se aplica calibracion.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation.
- Razonamiento y conocimiento general: MMLU (5-shot) de 89,6 segun el autor.
- Tool calling: la model card reporta 1.200 de 1.200 llamadas a herramientas correctas en la comparativa con el original.
- Recuperacion de informacion en contexto largo: el autor reporta 80 de 80 hechos ocultos recuperados hasta 1.040.000 tokens.
- Generacion de documentos con control de alucinacion: tasa de hechos inventados del 1,9 % frente al 1,8 % del original.
- Capacidades multilingues: no disponible.
- Vision, audio, modo de razonamiento explicito o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el modelo recupera hechos dispersos en contextos de hasta 1.040.000 tokens segun la evaluacion del autor, lo que permite procesar libros completos, expedientes o repositorios documentales sin troceado agresivo.
- Automatizacion de flujos con herramientas: con 1.200 de 1.200 llamadas correctas reportadas, es adecuado para agentes que invocan APIs y funciones encadenadas en varios pasos.
- Generacion de informes tecnicos con control de alucinacion: la tasa de hechos inventados del 1,9 % lo hace viable para resumenes y fichas donde la fidelidad factual es critica.
- Despliegue en infraestructura con memoria limitada: la reduccion de 892,7 GB a 675,2 GB y de 108,9 GiB a 83,5 GiB por tarjeta permite ejecutar el modelo en configuraciones de ocho GPU con menos memoria por dispositivo.
- Servicio de chat de contexto largo: la cache ampliada (6.942.711 tokens al 90 % de cada tarjeta frente a 5.707.924 del original) favorece sesiones multi-turno prolongadas con muchos usuarios concurrentes.
- Evaluacion comparativa de tecnicas de cuantizacion: util como referencia para investigadores que miden el impacto de la compresion sobre MMLU y sobre la concordancia de siguiente palabra.
- Integracion en pipelines internos de generacion de codigo o texto: al mantener el 87,6 % de concordancia con el original, sirve como sustituto de bajo coste en tareas donde no se requiere paridad exacta.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Metrica | DeepSeek-V4-Pro (original) | Tileward TWX3 |
|---|---|---|
| MMLU (5-shot), accuracy | 90,0 | 89,6 |
| Tamano en disco | 892,7 GB | 675,2 GB |
| Hechos inventados al redactar un documento (menor es mejor) | 1,8 % | 1,9 % |
| Llamadas a herramientas correctas (de 1.200) | 1.200 | 1.200 |
| Hechos ocultos recuperados hasta 1.040.000 tokens (de 80) | 80 | 80 |
| Concordancia de siguiente palabra con el original | – | 87,6 % |
| Memoria cargada por tarjeta | 108,9 GiB | 83,5 GiB |
| Tokens en cache al 90 % de cada tarjeta | 5.707.924 | 6.942.711 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 83,5 GiB por tarjeta en una configuracion de ocho GPU, segun la model card. El total en disco es de 675,2 GB.
- GPU recomendadas: la evaluacion del autor se ejecuto en ocho tarjetas; no se especifica el modelo concreto. Por memoria por tarjeta (83,5 GiB), el despliegue requiere GPU de gama profesional o de centro de datos con al menos 80-96 GB de VRAM por dispositivo.
- GPU de consumo: no cabe en tarjetas consumer (RTX 4090 con 24 GB) en la configuracion descrita.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y los pesos no se publican.
- Latencia y throughput: no disponible.
- Cache: 6.942.711 tokens al 90 % de la memoria de cada tarjeta, frente a 5.707.924 del modelo original.

## Comparativa con modelos similares

| Modelo | Tamano en disco | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4-Pro-0813 | 892,7 GB | 90,0 | MIT | Pesos publicados en Hugging Face |
| Tileward-DeepSeek-V4-Pro-0813 (TWX3) | 675,2 GB | 89,6 | MIT | Bajo peticion, pesos no publicados |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

La unica alternativa documentada en la informacion proporcionada es el propio modelo base, que ofrece 0,4 puntos mas de MMLU a cambio de un 24 % mas de almacenamiento y 25,4 GiB adicionales de memoria por tarjeta.

## Limitaciones y advertencias

- Los pesos no estan publicados: el repositorio solo ofrece acceso bajo peticion mediante reunion con un ingeniero de Tileward. No es un modelo desplegable directamente desde Hugging Face.
- La licencia MIT se hereda del modelo base, pero la disponibilidad efectiva de los pesos depende de un acuerdo comercial con Tileward.
- La cuantizacion TWX3 es propietaria y no se documenta el algoritmo, lo que impide auditar el proceso o reproducirlo.
- La concordancia de siguiente palabra con el original es del 87,6 %, lo que implica divergencias en la generacion respecto al modelo de referencia.
- Los resultados de MMLU y del resto de metricas estan marcados como no verificados (verified: false) y proceden del propio autor.
- La tasa de hechos inventados empeora ligeramente (1,9 % frente a 1,8 %), por lo que la compresion no es neutral en fidelidad factual.
- No hay informacion sobre sesgos, idiomas soportados, comportamiento fuera del ingles ni evaluaciones de seguridad.
- La fecha de creacion del repositorio (2026-11-16) y la ausencia de descargas y likes indican que no existe validacion independiente de la comunidad.
- No se especifica la arquitectura ni el numero de parametros, lo que dificulta estimar requisitos de hardware fuera de la configuracion reportada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-DeepSeek-V4-Pro-0813
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813
- Licencia del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813/blob/main/LICENSE
- Web de Tileward: https://tileward.com
- Investigacion sobre la compresion: https://tileward.com/research/a-smaller-deepseek-v4-pro/
- Biblioteca de modelos de Tileward: https://tileward.com/model-library/#model-deepseekv4protwx3
- Otras investigaciones de Tileward: https://tileward.com/research/
- Reserva de reunion con un ingeniero: https://calendar.app.google/hg2DzFTxKJgwFWm19
