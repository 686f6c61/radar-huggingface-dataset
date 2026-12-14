# openeurollm/prelude-sft-ablation-minus-dolci-think-gguf

## Resumen

Prelude SFT Ablation Minus Dolci Think (GGUF) es una variante experimental del modelo Prelude, publicada por el proyecto OpenEuroLLM bajo licencia Apache 2.0. El nombre indica que se trata de un ablation study: un ajuste supervisado (SFT) del modelo base en el que se ha excluido el subconjunto de datos "Dolci" y, presumiblemente, el modo de razonamiento extendido (etiquetas think). Su interes es metodologico: permite aislar el efecto de esos componentes sobre el rendimiento final del modelo.

La model card publicada es practicamente vacia (solo la declaracion de licencia), por lo que la mayor parte de las especificaciones tecnicas, datos de entrenamiento, capacidades y benchmarks no estan disponibles. El repositorio incluye pesos en formato GGUF, lo que sugiere que esta pensado para inferencia en llama.cpp y entornos de consumo, aunque no se detallan las cuantizaciones concretas incluidas.

Por su naturaleza de ablation interna y la ausencia de documentacion, este modelo debe considerarse una pieza de investigacion mas que un modelo listo para produccion. Es relevante para quienes estudian el impacto de la mezcla de datos de SFT y de las estrategias de razonamiento en modelos europeos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato GGUF; cuantizaciones concretas no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base (transformer, MoE, hibrida, etc.) ni sobre el numero de parametros. El identificador indica que se trata de un modelo ajustado mediante SFT a partir de un modelo base denominado Prelude, y que en esta variante de ablation se ha omitido el conjunto de datos "Dolci" y posiblemente el modo de razonamiento con etiquetas think.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje ajustado con SFT, aunque no hay documentacion que la describa.
- Razonamiento extendido: el nombre del repositorio sugiere que esta variante excluye el modo de razonamiento con etiquetas think, pero no se confirma en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, etc.): no disponible.

## Casos de uso

- Estudio de ablaciones de SFT: el modelo permite comparar el efecto de eliminar el subconjunto de datos "Dolci" frente a la variante completa, manteniendo el resto del pipeline de ajuste constante.
- Analisis del modo de razonamiento: al excluir presumiblemente las etiquetas think, sirve para medir cuanto aporta el razonamiento extendido en tareas de logica o matematicas frente a una respuesta directa.
- Investigacion sobre modelos europeos abiertos: util como punto de referencia dentro del ecosistema OpenEuroLLM para quienes estudian el impacto de mezclas de datos en modelos de dominio europeo.
- Evaluacion de cuantizaciones GGUF: al estar distribuido en GGUF, puede emplearse para probar el comportamiento de distintas cuantizaciones en llama.cpp sobre hardware de consumo.
- Reproduccion de experimentos academicos: documentar y replicar resultados de ablation en entornos controlados con licencia permisiva Apache 2.0.
- Prototipado interno no critico: para pruebas exploratorias de generacion de texto en local donde no se requiera un modelo documentado ni soporte de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamano del modelo, que no se especifica).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el formato GGUF sugiere que puede ejecutarse en llama.cpp sobre GPU de consumo, pero no hay confirmacion ni cifras.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; vLLM y TGI no estan confirmados para este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han publicado datos de parametros, contexto ni rendimiento que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card solo contiene la licencia, sin especificaciones, datos de entrenamiento ni evaluaciones.
- Modelo de ablation: su proposito es experimental; no esta pensado como modelo final para produccion.
- Sesgos conocidos: no disponibles, pero al no documentarse la composicion del dataset no puede descartarse sesgo de dominio o de idioma.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni evaluaciones publicadas no puede acotarse.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al tratarse de un modelo sin documentacion conviene verificar el origen de los datos de entrenamiento antes de desplegarlo.
- Caveat para produccion: la ausencia de evaluaciones y de soporte documentado desaconseja su uso en entornos productivos sin una validacion propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-dolci-think-gguf
