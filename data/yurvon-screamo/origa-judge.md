# yurvon-screamo/origa-judge

## Resumen

Origa-judge es un adaptador LoRA publicado por el usuario yurvon-screamo sobre el modelo base LiquidAI/d1-2B. Se distribuye como repositorio PEFT de aproximadamente 0,1 GB, lo que corresponde exclusivamente a los pesos del adaptador y no al modelo completo. El pipeline declarado es text-generation y la licencia indicada es BSL-1.1 (Business Source License 1.1), una licencia de codigo abierto con restricciones temporales de uso comercial que conviene revisar antes de cualquier despliegue en produccion.

La model card del autor es la plantilla generica de Hugging Face y no ha sido cumplimentada: no documenta el proceso de entrenamiento, los datos utilizados, los hiperparametros, la evaluacion ni los usos previstos. Toda la informacion tecnica disponible procede de los metadatos del repositorio y de las caracteristicas del modelo base LiquidAI/d1-2B. El nombre "judge" sugiere un ajuste orientado a tareas de evaluacion o arbitraje de respuestas, pero esta funcion no esta confirmada en la documentacion.

Por tanto, esta ficha debe leerse como una evaluacion de los metadatos disponibles y de las capacidades heredadas del modelo base, no como una descripcion verificada del comportamiento del adaptador. Cualquier uso en produccion exige una evaluacion empirica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base LiquidAI/d1-2B (arquitectura del base: no disponible en la informacion proporcionada) |
| Parametros totales | No disponible (el repositorio contiene solo el adaptador, ~0,1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base; no confirmada) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base admite las cuantizaciones habituales (no confirmado) |
| Idiomas soportados | Japones (ja), ingles (en), ruso (ru), coreano (ko), vietnamita (vi) |
| Licencia | BSL-1.1 (Business Source License 1.1) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | PEFT 0.21.2, transformers |
| Modelo base | LiquidAI/d1-2B |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 18 / 0 |
| Fecha de creacion | 2026-10-12 |
| Ultima actualizacion | 2026-11-03 |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA (Low-Rank Adaptation) en formato PEFT, entrenado sobre el modelo LiquidAI/d1-2B. No se dispone de informacion sobre el rango del adaptador, los modulos objetivo, la precision de entrenamiento ni el numero de pasos. La unica referencia tecnica del repositorio es la cita generica a Lacoste et al. (2019) sobre el calculo de emisiones, que aparece en la plantilla de la model card y no aporta informacion sobre el entrenamiento real.

No hay datos publicados sobre el conjunto de entrenamiento, su composicion, el numero de tokens, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se documenta ninguna innovacion tecnica propia del adaptador. Las capacidades del modelo resultante dependen en gran medida de las del base LiquidAI/d1-2B, cuyas especificaciones completas no estan incluidas en la informacion proporcionada.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation, por lo que el adaptador esta pensado para producir texto autoregresivo.
- Capacidad de arbitraje o evaluacion: el nombre "judge" sugiere un uso como evaluador de respuestas o juez en pipelines de comparacion, aunque no esta documentado ni verificado.
- Multilinguismo: cobertura declarada de japones, ingles, ruso, coreano y vietnamita; el castellano no figura entre los idiomas soportados.
- Herencia del modelo base: cualquier capacidad adicional (razonamiento, codigo, matematicas, tool calling, modo thinking, vision) depende de LiquidAI/d1-2B y no esta confirmada en la informacion disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Soporte de tool calling / function calling: no disponible.

## Casos de uso

- Evaluacion automatica de respuestas generadas: si el ajuste "judge" funciona como se intuye por el nombre, el adaptador podria puntuar o comparar salidas de otros modelos en pipelines de evaluacion; requiere validacion empirica previa.
- Filtrado de contenido en ingles y japones: el modelo puede emplearse para clasificar o descartar respuestas de baja calidad en esos idiomas, siempre que se verifique su comportamiento real.
- Prototipado rapido de asistentes conversacionales: al ser un adaptador ligero (~0,1 GB), permite experimentar sobre el base sin duplicar pesos completos.
- Investigacion sobre ajuste LoRA: util como caso de estudio de adaptadores de bajo rango sobre modelos pequenos.
- Despliegue en entornos con recursos limitados: al combinarse con el base d1-2B, el conjunto es manejable en hardware modesto, aunque el rendimiento real no esta documentado.
- Moderacion multilingue en japones, ruso, coreano o vietnamita: posible uso como clasificador auxiliar, sujeto a evaluacion previa y a las restricciones de la licencia BSL-1.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el modelo base d1-2B, por su tamano nominal de 2B parametros, requeriria del orden de 4-5 GB en FP16 y 1,5-2,5 GB en cuantizacion de 4 bits, aunque estas cifras no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: no disponible; por tamano del base, una RTX 3060 de 12 GB o superior seria suficiente en teoria, sin confirmacion.
- Cabe en GPU de consumo: probablemente si, dado el tamano del base, pero no confirmado.
- Opciones de despliegue: transformers con PEFT 0.21.2; vLLM, llama.cpp, Ollama y TGI no estan confirmados para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| origa-judge (este) | Adaptador LoRA sobre d1-2B | No disponible | BSL-1.1 | Hugging Face, 18 descargas |
| LiquidAI/d1-2B (base) | ~2B | No disponible | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para establecer una comparativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Model card sin cumplimentar: no hay documentacion sobre entrenamiento, datos, evaluacion ni usos previstos, lo que impide validar el comportamiento del adaptador.
- Licencia BSL-1.1: restringe el uso comercial durante un periodo determinado y exige revisar los terminos exactos antes de integrarlo en productos.
- Idiomas: no se declara soporte de castellano; el uso en espanol no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos generativos; sin evaluacion publicada no puede acotarse.
- Sesgos: no documentados; al desconocerse los datos de entrenamiento no es posible evaluar sesgos de genero, raza o ideologicos.
- Contexto: la longitud de contexto no esta confirmada y depende del modelo base.
- Madurez: 18 descargas y 0 likes indican un artefacto practicamente sin validacion por la comunidad.
- Produccion: no se recomienda su uso en entornos productivos sin una evaluacion empirica propia y sin aclarar la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yurvon-screamo/origa-judge
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Paper de referencia citado en la plantilla (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact
