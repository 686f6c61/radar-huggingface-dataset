# SlayerLab/SlayLiq-1.7B-checkpoints

## Resumen

SlayLiq 1.7B es un modelo de lenguaje base de tipo causal (causal-lm) entrenado desde inicializacion aleatoria por SlayerLab (Fabryka AI), bajo la autoria de Arkadiusz Słota. Utiliza la arquitectura y el tokenizador LFM3 publicados por Liquid AI, y se entrena sobre el corpus Fabryka AI. El modelo tiene 1.700 millones de parametros y se encuentra en fase de preentrenamiento activa, por lo que no es un modelo finalizado ni listo para uso en produccion.

El repositorio `SlayerLab/SlayLiq-1.7B-checkpoints` es un archivo de checkpoints intermedios (solo pesos, sin estado del optimizador) del modelo principal `SlayerLab/SlayLiq-1.7B`. En el momento de la consulta no se ha publicado ningun checkpoint en este repositorio, y no se ha declarado licencia para los pesos. El objetivo declarado es la investigacion: se trata de pesos intermedios de preentrenamiento, sin ajuste por instrucciones y sin resultados de evaluacion asociados.

La relevancia de esta ficha es principalmente documental: permite seguir el estado de un experimento de preentrenamiento reproducible sobre arquitectura LFM3, con un calendario de exportacion definido (cada 2.000 actualizaciones y al final de cada paquete de datos) y verificacion de checksums. No obstante, al no existir pesos publicados ni licencia, su utilidad practica inmediata es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (arquitectura publicada por Liquid AI), causal-lm |
| Parametros totales | 1,7 mil millones (1.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens en la primera fase de preentrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no se ha declarado licencia de pesos) |
| Formato de pesos | safetensors (model.safetensors), con config.json y SHA256SUMS |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura LFM3 de Liquid AI y su tokenizador, tomados de la release upstream fijada (pinned) y no redistribuidos en este repositorio. Se entrena desde inicializacion aleatoria (no es un fine-tuning de un modelo existente) sobre el corpus Fabryka AI. La primera fase de preentrenamiento usa una ventana de contexto de 4.096 tokens, con 262.080 tokens de entrenamiento por actualizacion segun el registro de Fabryka Track.

El regimen de exportacion planifica checkpoints cada 2.000 actualizaciones y al cierre de cada paquete de datos, con directorios nombrados `step-XXXXXX/` que indican el numero de actualizacion. Cada checkpoint contiene `model.safetensors` (solo pesos, sin estado del optimizador), `config.json` y `SHA256SUMS`, y se verifica contra sus checksums tras una descarga anonima. No se documentan en la informacion disponible detalles sobre composicion del dataset, numero total de tokens, ni uso de RLHF/DPO; al tratarse de preentrenamiento base, no se indica ninguna etapa de alineacion.

## Capacidades

- Generacion de texto autoregresiva como modelo causal base (capacidad propia de la arquitectura, no evaluada en la informacion disponible).
- No dispone de ajuste por instrucciones (no instruction-tuned), por lo que no se espera un comportamiento fiable de seguimiento de instrucciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Al no haberse publicado ningun checkpoint, no es posible verificar ninguna capacidad de forma empirica.

## Casos de uso

- Investigacion sobre preentrenamiento reproducible: el repositorio documenta el calendario de exportacion, el numero de actualizaciones y los checksums, lo que permite reproducir y auditar el proceso de entrenamiento de un modelo LFM3 desde cero.
- Estudio de la arquitectura LFM3 a escala 1.7B: una vez publicados los pesos, serviria para analizar el comportamiento de esta arquitectura con contexto de 4.096 tokens en tareas de modelado de lenguaje.
- Seguimiento de dinamica de entrenamiento: los checkpoints intermedios permiten estudiar la evolucion de la perdida y de las representaciones a lo largo de las actualizaciones, comparando snapshots sucesivos.
- Base para experimentos de fine-tuning academicos: al ser pesos base sin alineacion, podrian emplearse como punto de partida para ajuste supervisado en entornos de investigacion, siempre que se resuelva la licencia.
- Analisis de corpus: el modelo entrenado sobre el corpus Fabryka AI podria usarse para estudiar sesgos y cobertura linguistica de dicho corpus, comparando con modelos entrenados en otros datos.
- Verificacion de integridad de artefactos: el esquema de checksums (SHA256SUMS) sirve como ejemplo de practica de publicacion verificable de pesos en Hugging Face para otros equipos.
- En ningun caso es adecuado para atencion al cliente, generacion de codigo en produccion ni despliegue comercial, dado que no hay pesos publicados, no hay licencia y no esta ajustado por instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los pesos son intermedios de preentrenamiento y que no tienen resultados de evaluacion asociados salvo que se indique lo contrario.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada, ya que no hay pesos publicados. Como referencia orientativa para un modelo denso de 1,7B en fp16, el peso de los parametros ronda los 3,4 GB, y en cuantizacion de 4 bits alrededor de 1 GB, pero estos calculos no estan confirmados por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamano, un modelo de 1,7B seria en principio apto para GPU de consumo, pero no hay pesos ni configuracion publicados que lo verifiquen.
- Opciones de despliegue: no disponible (no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| SlayLiq 1.7B | 1,7B | 4.096 tokens (fase 1) | no disponible | Preentrenamiento en curso, sin checkpoints publicados |
| Modelos base de ~1-2B de la familia LFM de Liquid AI | no disponible en la informacion | no disponible | no disponible | Publicados por Liquid AI |
| Otros modelos base de ~1-2B de codigo abierto | no disponible en la informacion | no disponible | no disponible | Publicados |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas. Cualquier comparacion de rendimiento seria especulativa.

## Limitaciones y advertencias

- No hay ningun checkpoint publicado en el repositorio en el momento de la consulta; el modelo no es usable.
- No se ha declarado licencia de pesos, lo que impide cualquier uso comercial o redistribucion sin autorizacion explicita.
- Es un modelo base sin ajuste por instrucciones: no se espera que siga instrucciones ni que mantenga formato conversacional.
- No hay resultados de evaluacion, benchmarks ni analisis de sesgos publicados.
- La ventana de contexto documentada es de 4.096 tokens en la primera fase, muy inferior a la de modelos actuales de proposito general.
- Los idiomas soportados no estan declarados; no hay garantia de cobertura del castellano.
- Riesgo de alucinacion: inherente a cualquier modelo causal base, agravado por la ausencia de alineacion y de evaluacion.
- El calendario de exportacion es un plan, no una garantia: la propia model card advierte que un intervalo planificado no implica que exista una exportacion.
- El codigo del modelo y el tokenizador no se redistribuyen en este repositorio; dependen de la release upstream fijada, lo que anade una dependencia externa para poder ejecutar los pesos.

## Enlaces

- Repositorio de checkpoints: https://huggingface.co/SlayerLab/SlayLiq-1.7B-checkpoints
- Modelo principal: https://huggingface.co/SlayerLab/SlayLiq-1.7B
- Guia de entrenamiento: https://huggingface.co/SlayerLab/SlayLiq-1.7B/blob/main/TRAINING.md
- Seguimiento del entrenamiento (Fabryka Track): https://track.fabryka.ai/run/6987cf22-d57b-5566-8642-f2567f1c56ac
