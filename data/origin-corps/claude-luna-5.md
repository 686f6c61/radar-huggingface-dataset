# origin-corps/claude-luna-5

## Resumen

Claude Luna 5 es el objetivo declarado de lanzamiento empresarial e interno del programa Sunforge de Origin Corps, un proyecto de preentrenamiento nativo en baja precision (low-bit) en el que los pesos del modelo se entrenan directamente con anchos de ~1,75 y ~2,00 BPW, en lugar de cuantizar un modelo ya entrenado en FP. El repositorio `origin-corps/claude-luna-5` de Hugging Face existe desde el 5 de diciembre de 2026, pero la model card indica de forma explicita que se trata de un placeholder de planificacion: no hay pesos, checkpoints ni artefactos de inferencia publicados.

El alcance previsto, provisional y no implementado, apunta a un MoE disperso de unos 3T de parametros, con 48 capas y 64 expertos por capa, enrutamiento Top-1 a 4 (media Top-2), y un presupuesto de entrenamiento estimado entre 128T, 192T y 256T de tokens. El repositorio no contiene todavia benchmarks ni resultados de evaluacion, por lo que no es posible utilizarlo en produccion ni evaluar su rendimiento real.

La relevancia de esta ficha es documentar el estado real del proyecto: incluye una advertencia explicita de que "Claude Luna 5" es un nombre de proyecto de Origin Corps y no esta afiliado ni respaldado por Anthropic. Para equipos que evalúan modelos, la conclusion operativa es que no existe ningun artefacto descargable en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso (transformer); planificacion: 48 capas x 64 expertos, Top-1 a 4 (media Top-2) |
| Parametros totales | ~3T (objetivo declarado, no implementado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Preentrenamiento nativo en baja precision: ~1,75 BPW y ~2,00 BPW (objetivo declarado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (no se han publicado pesos ni checkpoints) |

## Arquitectura y entrenamiento

La arquitectura planificada es un modelo de mezcla de expertos (MoE) disperso, con 48 capas y 64 expertos por capa, y enrutamiento Top-1 a 4 con media Top-2. El elemento diferencial del programa Sunforge es que el entrenamiento se realiza nativamente en anchos de baja precision (~1,75 y ~2,00 BPW), de modo que los pesos son low-bit por construccion, mientras que los gradientes y el estado del optimizador pueden mantener mayor precision.

No se ha publicado informacion sobre composicion del dataset, tokens efectivamente procesados, tecnicas de alineacion (RLHF/DPO) ni innovaciones concretas de atencion o decodificacion. El presupuesto de tokens declarado (128T / 192T / 256T) es una cifra de planificacion provisional que podria cambiar antes de la implementacion. El ecosistema tecnico asociado que menciona el autor incluye Transformers-Fusion (motor de cuantizacion en C++20) y CodeFusion (entorno de lanzamiento para Windows), de los que no hay detalle tecnico en la informacion disponible.

## Capacidades

- No hay capacidades verificadas: el repositorio no contiene pesos ni artefactos de inferencia.
- Generacion de texto, razonamiento, codigo y matematicas: planificados implicitamente por el objetivo de modelo de lenguaje, pero no demostrables con la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de arquitecturas low-bit: util solo como referencia documental para investigar el enfoque de preentrenamiento nativo en ~1,75-2,00 BPW; no hay modelo con el que experimentar.
- Seguimiento de proyectos de cuantizacion nativa: el repositorio sirve para monitorizar cuando Origin Corps publique pesos y resultados de evaluacion.
- Analisis de planificacion de MoE a escala de 3T: la model card permite estudiar decisiones de diseno (48 capas, 64 expertos, Top-1 a 4) como caso de estudio previo a implementacion.
- Integracion en pipelines: no aplicable actualmente, al no existir checkpoints ni API.
- Atencion al cliente, generacion de codigo en produccion y agentes: no aplicables; no se puede desplegar un placeholder.
- Comparativa de costes de despliegue: las cifras de BPW permiten estimar, de forma teorica, requisitos de memoria para un modelo de 3T en ~2 BPW (del orden de cientos de GB), aunque no hay confirmacion practica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no hay pesos publicados. Como referencia teorica, 3T de parametros a ~2 BPW implicarian del orden de cientos de GB solo en pesos, mas overhead de estado de KV y activaciones; cifra no verificada.
- GPU recomendadas: no disponible. Para un modelo de esa escala en produccion se requeririan clusters multi-GPU de alta memoria (clase H100/H200 o similar), pero no hay especificacion oficial.
- Cabe en GPU de consumo: no disponible; el objetivo declarado de 3T y ~2 BPW hace improbable un despliegue en una sola GPU de consumo sin cuantizacion adicional no publicada.
- Opciones de despliegue: no disponible. El autor menciona motores propios (Transformers-Fusion, CodeFusion), pero no hay instrucciones ni soporte publicado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No hay datos de benchmarks ni pesos publicados que permitan una comparativa cuantitativa con modelos de la misma categoria. Por escala y enfoque (MoE de ~3T en baja precision) los unicos puntos de referencia genericos serian familias MoE de gran tamano de otros laboratorios, para los que no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es un placeholder: no contiene pesos, checkpoints ni artefactos de inferencia; no puede usarse en produccion.
- Todas las cifras de arquitectura y entrenamiento (~3T, 48 capas, 64 expertos, ~1,75-2,00 BPW, 128T/192T/256T tokens) son objetivos de planificacion no medidos y sujetos a cambios.
- No hay resultados de evaluacion ni benchmarks; cualquier expectativa de rendimiento es especulativa.
- El nombre "Claude Luna 5" no implica relacion con Anthropic: no esta afiliado ni respaldado por Anthropic, y no se usa marca registrada de Anthropic.
- Licencia MIT declarada en el repositorio; al no existir pesos, no hay material sujeto a licencia mas alla de la propia model card.
- No se declaran idiomas soportados, contexto, ni riesgos de sesgo o alucinacion porque no hay modelo entrenado; cualquier uso posterior requerira evaluar esos puntos con los artefactos definitivos.
- El pipeline y los tags (`sunforge`, `placeholder`) no describen un modelo funcional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/origin-corps/claude-luna-5
- Pagina de proyecto en Hugging Face: https://huggingface.co/origin-corps
- Modelos relacionados, papers, blogs o demos: no disponible.
