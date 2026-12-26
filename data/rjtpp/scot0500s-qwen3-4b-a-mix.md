# RJTPP/scot0500s-qwen3-4b-a-mix

## Resumen

RJTPP/scot0500s-qwen3-4b-a-mix es un adaptador LoRA (no un modelo completo) desarrollado por el usuario RJTPP sobre el checkpoint cuantizado en 4 bits unsloth/Qwen3-4B-unsloth-bnb-4bit, derivado de la familia Qwen3 de 4.000 millones de parametros. El adaptador implementa una variante de razonamiento denominada SA-CoT (self-declared effort tier, followed by reasoning at that tier): el modelo declara primero un nivel de esfuerzo autoasignado y despues razona conforme a ese nivel, una idea orientada a controlar el coste computacional del razonamiento en modelos pequenos.

El entrenamiento se realizo con QLoRA (rango 16, una epoca) sobre 6.437 filas procedentes de dos conjuntos de datos del propio autor: la division `sft` de RJTPP/adapt-v2-reclassify y RJTPP/sacot-omr-pool (tarea 013). Es relevante como experimento reproducible de condicionamiento del esfuerzo de razonamiento en modelos de 4B, aunque su publicacion es muy reciente (diciembre de 2026) y no cuenta aun con descargas, validaciones ni documentacion tecnica publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-4B (transformer decoder-only), entrenado con QLoRA r=16 |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 4.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B; no declarada) |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors PEFT sin cuantizar |
| Idiomas soportados | No disponible (no declarados) |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato PEFT/LoRA); repositorio de 0,1 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 montado sobre unsloth/Qwen3-4B-unsloth-bnb-4bit, un Qwen3 de 4B cuantizado a 4 bits mediante bitsandbytes. El entrenamiento sigue la "misma receta" que el resto de adaptadores `scot0500s`: QLoRA con r=16 y una epoca. No se documentan hiperparametros como tasa de aprendizaje, tamano de batch, longitud maxima de secuencia, funcion de perdida ni infraestructura de entrenamiento.

Los datos de entrenamiento suman 6.437 filas: filas deduplicadas de la tarea 008 con la plantilla de etiquetas think inyectada y analisis FP8 regenerados, donde las 2.415 filas Long se sustituyeron por trazas R1 mas cortas procedentes de nuevos problemas del pool. La tarea 013 del conjunto `sacot-omr-pool` tambien aporta datos. El objetivo declarado es la autodeclaracion de nivel de esfuerzo antes de razonar. No se menciona RLHF, DPO ni ninguna otra etapa de alineacion posterior al SFT.

## Capacidades

- Razonamiento con esfuerzo autodeclarado: genera una declaracion inicial de nivel de esfuerzo y razona en consecuencia, segun la metodologia SA-CoT descrita en la model card.
- Plantillas de razonamiento con etiquetas think heredadas del conjunto de datos (el autor menciona la inyeccion de la plantilla con etiquetas think).
- Hereda las capacidades del modelo base Qwen3-4B (generacion de texto, conocimiento general, codigo y matematicas basicas), aunque el adaptador no documenta evaluaciones especificas.
- Soporte de tool calling: no documentado para el adaptador (depende del modelo base y de la plantilla de chat empleada).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas.
- Vision y audio: no soportados.

## Casos de uso

- Investigacion sobre control del razonamiento: el adaptador permite estudiar si la autodeclaracion de nivel de esfuerzo reduce tokens de pensamiento sin degradar la precision, comparando el numero de tokens de razonamiento en cada nivel declarado frente a trazas R1 completas.
- Prototipado de asistentes con presupuesto de computo variable: en entornos donde el coste por consulta importa, se puede pedir al modelo un nivel de esfuerzo bajo para consultas sencillas y alto para problemas complejos, midiendo el impacto en latencia.
- Generacion de datos sinteticos de razonamiento: sirve para producir trazas etiquetadas por nivel de esfuerzo que alimenten un segundo ciclo de SFT o para construir conjuntos de evaluacion de calibracion del esfuerzo.
- Educacion y ayuda al estudio en local: al apoyarse en un modelo base de 4B cuantizado a 4 bits, puede ejecutarse en portatiles con GPU modesta para resolver problemas paso a paso mostrando primero la estrategia de esfuerzo elegida.
- Evaluacion comparativa de adaptadores (`scot0500s`): la misma receta aplicada sobre distintos conjuntos permite aislar el efecto de cada dataset (en este caso, task 008 y 013) sobre el comportamiento de razonamiento.
- Reproducibilidad de experimentos QLoRA: el repositorio de 0,1 GB y la receta uniforme lo hacen util como referencia para reproducir un flujo Unsloth -> PEFT sobre Qwen3-4B en 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa aproximadamente 0,1 GB en disco; el grueso del consumo depende del modelo base Qwen3-4B.
- Inferencia con el modelo base en 4 bits (bnb-4bit): VRAM estimada no disponible; como referencia general, un transformer de 4B en 4 bits suele situarse en el orden de 2,5-4 GB solo para pesos, a lo que se suman cache KV y overhead.
- Cabe en GPU de consumo: no hay datos de prueba publicados para este adaptador, pero Qwen3-4B en 4 bits es compatible por tamano con GPU de 8-12 GB (por ejemplo, RTX 3060 Ti, 3080, 4060 Ti o 4070); cifras concretas no verificadas para este repositorio.
- El entrenamiento se realizo con Unsloth y bitsandbytes 4-bit, segun los metadatos del modelo base.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base), vLLM y TGI con soporte LoRA (no verificadas para este adaptador), y fusion del adaptador en el modelo base para exportar a GGUF y usar con llama.cpp u Ollama (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RJTPP/scot0500s-qwen3-4b-a-mix (adaptador) | Base Qwen3-4B | No disponible | No publicado | No disponible | Hugging Face, 0 descargas, 0 likes |
| Qwen3-4B (modelo base oficial) | 4B | No disponible en esta ficha (heredado) | Publicado por Alibaba/Qwen (no incluido aqui) | No disponible en esta ficha | Oficial y ampliamente distribuido |
| unsloth/Qwen3-4B-unsloth-bnb-4bit | 4B en 4 bits | No disponible | Base cuantizado | No disponible en esta ficha | Repositorio de Unsloth |
| Otros adaptadores `RJTPP/scot0500s-*` | Base Qwen3-4B | No disponible | No publicado | No disponible | Mismo autor, misma receta |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar unsloth/Qwen3-4B-unsloth-bnb-4bit y aplicar el adaptador PEFT; no hay pesos fusionados.
- Documentacion tecnica minima: no se declaran licencia, idiomas, longitud de contexto, datos de evaluacion ni hiperparametros de entrenamiento, lo que impide auditar la calidad del adaptador.
- Riesgo de alucinacion y sesgos: heredados del modelo base y del proceso QLoRA; no hay evaluacion que los cuantifique.
- El dataset de entrenamiento proviene de fuentes sinteticas (analisis FP8 generados, trazas R1 seleccionadas), con posibles sesgos de seleccion y de "shortest traces".
- La autodeclaracion de esfuerzo SA-CoT puede ser ignorada o incoherente en algunos casos; no hay metricas publicadas de fidelidad entre nivel declarado y razonamiento emitido.
- Uso comercial: la licencia no esta declarada en el repositorio ni en los metadatos; hay que verificar la licencia de Qwen3-4B y la del propio adaptador antes de cualquier despliegue en produccion.
- Modelo recien creado (diciembre de 2026) con 0 descargas y 0 likes: sin validacion de la comunidad ni soporte documental.

## Enlaces

- Hugging Face: https://huggingface.co/RJTPP/scot0500s-qwen3-4b-a-mix
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- Dataset adapt-v2-reclassify: https://huggingface.co/datasets/RJTPP/adapt-v2-reclassify
- Dataset sacot-omr-pool: https://huggingface.co/datasets/RJTPP/sacot-omr-pool
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
