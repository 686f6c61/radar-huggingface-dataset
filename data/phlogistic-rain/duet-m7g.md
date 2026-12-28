# Phlogistic-Rain/Duet-m7G

## Resumen

Duet-m7G es un modelo bioinformatico desarrollado por Phlogistic-Rain para la prediccion de sitios de N7-metilguanosina (m7G) en ARN mensajero. La aproximacion combina dos codificadores de ADN basados en BERT (DNABERT 4-mer y 6-mer) con un codificador de ARN preentrenado y congelado (RNA-FM), fusionando las representaciones genomicas y de ARN para predecir modificaciones epigenetica-transcriptomicas. El modelo se entrenó con validacion cruzada en cinco particiones, cada una con sus propios pesos publicados.

El problema que resuelve es la deteccion computacional de la modificacion m7G, dificil de caracterizar experimentalmente a escala. Su relevancia radica en que ofrece un predictor interpretable con metricas reportadas sobre un test independiente de 2.194 secuencias (ACC 0,8997; MCC 0,8011). Los pesos distribuidos ocupan 0,3 GB y solo contienen los parametros entrenados en este trabajo; los encoders publicos deben cargarse desde sus fuentes originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: DNABERT (4-mer y 6-mer) + RNA-FM congelado, con capas de proyeccion, refinamiento, pooling y clasificacion |
| Parametros totales | No disponible (los pesos publicados son 5 archivos de 58 MB cada uno; no incluyen los encoders base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la model card indica inferencia bajo autocast en bfloat16 |
| Idiomas soportados | No aplica (modelo de secuencias biologicas; no disponible como modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (fold1.safetensors a fold5.safetensors) |

## Arquitectura y entrenamiento

Duet-m7G es una arquitectura de clasificacion binaria de sitios que fusiona dos encoders DNABERT preentrenados con representaciones de 4-mer y 6-mer con un encoder RNA-FM congelado. Los archivos publicados contienen unicamente la ultima capa de cada DNABERT, las capas de proyeccion, refinamiento, pooling y clasificacion; el resto de parametros se superponen desde las liberaciones publicas de DNABERT (Apache-2.0) y RNA-FM (MIT).

El entrenamiento usa validacion cruzada de 5 particiones: se publican cinco modelos (fold1 a fold5) y la inferencia los combina promediando logits. La model card no detalla el numero de tokens ni la composicion del dataset, remitiendo al dataset en Zenodo (DOI 10.5281/zenodo.22096235). Tampoco se reporta uso de RLHF o DPO, algo esperable en un modelo de clasificacion y no de generacion.

## Capacidades

- Prediccion binaria de sitios de N7-metilguanosina (m7G) en secuencias de ARN.
- Fusión de representaciones genomicas (DNABERT 4-mer y 6-mer) y de ARN (RNA-FM).
- Inferencia en memset mediante ensamblado de 5 modelos por promedio de logits.
- Ejecución sobre GPU con autocast en bfloat16.
- Capacidades de generacion de texto, tool calling, agentes o vision: no disponibles (modelo especializado de bioinformatica).

## Casos de uso

- **Anotacion de transcriptomas**: clasificar candidatos m7G en datasets de ARNm a partir de archivos FASTA, usando el script `predict.py` con la ensamblada de 5 pliegues.
- **Priorizacion experimental**: reducir el numero de secuencias a validar por tecnicas húmedas, ordenando candidatos por puntuacion del ensamblado.
- **Investigacion de mecanismos epigenetica-transcriptomicos**: analizar correlaciones entre sitios m7G predichos y regiones genomicas al integrar las representaciones de DNABERT.
- **Pipelines de validacion cruzada reproducibles**: usar los cinco modelos `fold*.safetensors` para evaluar estabilidad de predicciones entre particiones.
- **Integracion en flujos bioinformaticos**: cargar los pesos con `huggingface-cli download` y ejecutar inferencia por lotes sobre FASTA con batch size 16 para reproducir las metricas del articulo.
- **Estudios comparativos de modificaciones**: utilizar las salidas del modelo como baseline frente a predictores alternativos de m7G en ARNm.

## Benchmarks y rendimiento

Sobre el conjunto de test independiente (2.194 secuencias), con ensamblado por promedio de logits y batch size 16 en bfloat16:

| Metrica | Valor |
|---|---|
| ACC | 0,8997 |
| SE | 0,8678 |
| SP | 0,9316 |
| MCC | 0,8011 |

La model card no reporta el desglose por pliegue ni comparativas con otros predictores de m7G.

## Requisitos de hardware

- **VRAM estimada**: no disponible explicitamente; los 5 archivos suman 290 MB y requieren ademas los encoders DNABERT y RNA-FM completos, por lo que el consumo es mayor que el de los pesos publicados.
- **GPU recomendadas**: GPU con soporte de bfloat16; no se especifican modelos concretos.
- **Compatibilidad con GPU de consumo**: probablemente ejecutable en GPU de consumo modernas con bfloat16, aunque no se documenta oficialmente.
- **Opciones de despliegue**: script `predict.py` del repositorio de codigo; no se menciona vLLM, llama.cpp ni Ollama.
- **Latencia y throughput**: no disponibles; la model card advierte que los logits dependen ligeramente del tamano de lote.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye predictores comparables de m7G con especificaciones para confrontar.

## Limitaciones y advertencias

- Los pesos publicados no son autonomos: requieren DNABERT (Apache-2.0) y RNA-FM (MIT) cargados por separado; la licencia MIT del release no cubre necesariamente esos componentes.
- Los logits varian con el tamano de lote bajo bfloat16; el valor por defecto (16) es el que reproduce las metricas citadas.
- No se documentan sesgos de datos ni distribucion del conjunto de entrenamiento (remitido a Zenodo).
- No se reportan limitaciones de longitud de secuencia ni de idioma.
- Riesgo de alucinacion no aplica en sentido clasico, pero las predicciones son probabilidades binomiales y pueden producir falsos positivos/negativos; la SE (0,8678) y SP (0,9316) las cuantifican.
- Uso en produccion: validar rendimiento en dominios distintos al de entrenamiento antes de adoptarlo como unico criterio.

## Enlaces

- Hugging Face: https://huggingface.co/Phlogistic-Rain/Duet-m7G
- Codigo: https://github.com/Phlogistic-Rain/Duet-m7G
- Dataset: https://doi.org/10.5281/zenodo.22096235
- Paper: https://doi.org/10.1016/j.ijbiomac.2026.155691
- DNABERT: https://github.com/jerryji1993/DNABERT
- RNA-FM: https://github.com/ml4bio/RNA-FM
