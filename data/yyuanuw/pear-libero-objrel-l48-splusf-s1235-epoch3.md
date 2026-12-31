# yyuanuw/PEAR-LIBERO-objrel-L48-SplusF-s1235-epoch3

## Resumen

PEAR-LIBERO-objrel-L48-SplusF-s1235-epoch3 es un checkpoint de investigacion publicado en Hugging Face por el usuario `yyuanuw`. Se trata de una politica (policy) de robótica del proyecto PEAR, ajustada sobre la suite de tareas LIBERO (manipulacion robotica) mediante pérdidas de prediccion de observacion y rejection sampling. El nombre de la ejecucion (`objrelL48_s1235`) y la etiqueta `qwen3_5` indican que la politica usa un backbone derivado de la familia Qwen3.5, con alrededor de 27.400 millones de parametros totales segun los metadatos del Hub.

El modelo no es un LLM conversacional al uso, sino un checkpoint intermedio de un pipeline de investigacion orientado a decodificar acciones en entornos LIBERO-Plus y LIBERO-PRO (configuracion `ext3500_p3k`). Solo se publican los pesos (sin estado de optimizador), y el autor recomienda evaluarlo con su arnes PEAR a bajo esfuerzo de razonamiento. Su relevancia practica es acotada: sirve como material reproducible para investigacion en aprendizaje por refuerzo y modelado de observaciones en robotica, no como modelo listo para produccion.

La ficha contiene unicamente datos verificables de los metadatos del Hub y de la model card. Todo lo que no figura alli se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; metadatos indican backbone tipo `qwen3_5` (transformer) y etiquetas `safetensors`, `qwen3_5` |
| Parametros totales | 27.356.728.560 (~27,4B) segun metadatos del Hub |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 54,7 GB) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tarea / pipeline | Policy de robotica del proyecto PEAR; tareas LIBERO-Plus / LIBERO-PRO |
| Tamano del repositorio | 54,7 GB |
| Descargas / likes | 0 descargas / 0 likes |
| Fecha de creacion | 2026-12-31 |
| Fecha de actualizacion | 2026-12-31 |

## Arquitectura y entrenamiento

La model card identifica el checkpoint como `epoch3` de la ejecucion `objrelL48_s1235` del proyecto PEAR LIBERO. Los metadatos del Hub etiquetan el modelo con `qwen3_5`, lo que sugiere un backbone transformer de tipo Qwen3.5 al que se ha ajustado una cabeza o modulo de politica para tareas LIBERO. Los elementos que aparecen en el nombre y la descripcion indican:

- **Objectives (`objrel`)**: uso de objetivos relacionales (object-relation) propios del benchmark LIBERO, probablemente sobre objetos y sus relaciones espaciales.
- **Profundidad / tamano (`L48`)**: parametro interno del experimento; no se especifica su significado exacto.
- **Variante (`SplusF`)**: etiqueta interna de configuracion (no detallada).
- **Semilla (`s1235`)** y **epoca (`epoch3`)**: trazabilidad del experimento.
- **Metodo**: ajuste con perdidas de prediccion de observacion y rejection sampling segun la model card.
- **Uso previsto**: evaluacion con el arnes PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus / LIBERO-PRO en la configuracion `ext3500_p3k`.

No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion de los datos, la existencia de RLHF/DPO ni innovaciones tecnicas concretas (decodificacion especulativa, attention lineal, etc.). Lo unico publicado son los pesos del checkpoint, sin estado de optimizador.

## Capacidades

- Prediccion de acciones para tareas de manipulacion robotica al estilo de LIBERO-Plus y LIBERO-PRO (configuracion `ext3500_p3k` segun la model card).
- Generacion de salidas bajo un protocolo de evaluacion especifico del arnes PEAR a "low reasoning effort".
- Ajuste con perdidas de prediccion de observacion y rejection sampling orientadas a mejorar la politica.
- Al tratarse de un checkpoint de investigacion con backbone Qwen3.5, es plausible que herede capacidades generales de generacion, pero **no se detallan** en la informacion disponible.
- Soporte de tool calling, agentes, multi-step reasoning, vision, audio o thinking mode: no disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar el checkpoint `epoch3` y evaluarlo con el arnes PEAR sobre LIBERO-Plus / LIBERO-PRO (`ext3500_p3k`) para comparar con otros checkpoints de la misma ejecucion.
- Ablaciones de objetivos relacionales: usar `objrelL48_s1235` como referencia al testear variantes de perdidas de prediccion de observacion o rejection sampling sobre el mismo backbone.
- Analisis de politicas entrenadas con rejection sampling: examinar la tasa de exito por tarea en LIBERO para validar el efecto del muestreo por rechazo.
- Estudio de trayectorias y errores: emplear el checkpoint como politica base en entornos controlados de manipulacion para caracterizar modos de fallo (agarres, colisiones, secuencias largas).
- Base para ajuste posterior: partir de estos pesos (sin optimizador) para continuar el entrenamiento en otra epoca o con otra configuracion de dataset.
- Comparacion con politicas alternativas en el mismo arnes PEAR: servir como punto de partida para medir mejoras relativas frente a checkpoints previos de LIBERO.
- Integracion en pipelines internos de evaluacion: dado su tamano (~27,4B), encaja en flujos con GPU de gran memoria dedicados a evaluacion offline, no en servicio de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que debe evaluarse con el arnes PEAR sobre LIBERO-Plus / LIBERO-PRO (`ext3500_p3k`) a bajo esfuerzo de razonamiento, sin aportar tasas de exito ni metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: dependera del esquema de ejecucion de PEAR y de si se cuantizan los 27,4B; no disponible en la informacion proporcionada. Como referencia, pesos en BF16 de 27,4B rondarian los 54,7 GB, coincidiendo con el tamano del repo.
- GPU recomendadas: no disponible. Por tamano, encajar(a) en GPU de 80 GB (A100/H100) con BF16 y en configuraciones multi-GPU; no hay datos oficiales del autor.
- Compatibilidad con GPU de consumo: no disponible. En una RTX 4090 (24 GB) solo seria viable con cuantizacion agresiva (4 bits aprox. ~14-15 GB de pesos) o descarga a CPU, siempre que el arnes PEAR lo permita.
- Opciones de despliegue: no disponible; la model card indica explicitamente usar el arnes PEAR. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos comparativos en la informacion disponible (ni benchmarks del checkpoint ni referencias a otros modelos de la misma categoria). Por tanto, la comparativa se limita a modelos de la misma familia que puedan aparecer en el repo del autor y que **no se han verificado** en este documento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-objrel-L48-SplusF-s1235-epoch3 | ~27,4B | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| Otros checkpoints PEAR-LIBERO | No disponible | No disponible | No disponible | No disponible | No verificados |
| Politicas LIBERO de referencia | No disponible | No disponible | No disponible | No disponible | No verificadas |

## Limitaciones y advertencias

- Checkpoint de investigacion intermediate (`epoch3`): no se garantiza convergencia ni calidad final.
- Solo contiene pesos, sin estado de optimizador; no pensado para reanudar el entrenamiento exacto.
- La evaluacion oficial requiere el arnes PEAR y condiciones concretas ("low reasoning effort", `ext3500_p3k`); usarlo fuera de ese protocolo puede producir resultados no comparables.
- Licencia no especificada: no se permite asumir uso comercial. Verificar con el autor antes de cualquier despliegue.
- Idiomas y capacidades generales del backbone no documentados; no debe asumirse soporte multilingue ni de tool calling.
- Riesgo de alucinacion, sesgos y comportamiento fuera de distribucion: no evaluados en la informacion disponible.
- Tamano de repositorio elevado (54,7 GB): requisitos de almacenamiento y ancho de banda importantes al descargar.
- Sin descargas ni likes al momento de la ficha: proyecto muy reciente, sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-SplusF-s1235-epoch3
- Repositorio del proyecto PEAR: no disponible en la informacion proporcionada.
- Documentacion del arnes PEAR: no disponible en la informacion proporcionada.
- Paper o blog del autor: no disponible en la informacion proporcionada.
- Pagina del benchmark LIBERO-Plus / LIBERO-PRO: no disponible en la informacion proporcionada.
