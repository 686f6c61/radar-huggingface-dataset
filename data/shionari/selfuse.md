# shionari/selfuse

## Resumen

`shionari/selfuse` es un repositorio alojado en Hugging Face por el usuario shionari. Su model card es la plantilla por defecto de Hugging Face sin cumplimentar: todos los campos de descripcion, desarrollador, tipo de modelo, idiomas, licencia, datos de entrenamiento y evaluacion aparecen como "More Information Needed". No hay, por tanto, informacion publicada sobre arquitectura, parametros, contexto ni proceso de entrenamiento.

El unico dato objetivo disponible es el tamano del repositorio, 101,7 GB, coherente con pesos de un modelo de gran tamano (o con un conjunto de checkpoints y ficheros auxiliares), pero insuficiente para determinar la arquitectura o el numero de parametros. El modelo acumula 6 descargas y 0 likes, y su ultima actualizacion es del 10 de diciembre de 2026.

Por su naturaleza (repositorio de uso personal, sin documentacion ni licencia declarada), no debe considerarse un modelo listo para evaluacion o produccion. Esta ficha recoge la informacion disponible y marca explicitamente como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio ocupa 101,7 GB; no se detalla el formato) |

## Arquitectura y entrenamiento

No disponible. La model card no especifica la arquitectura (transformer, MoE, SSM u otra), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan hiperparametros, precision de entrenamiento ni infraestructura de computo.

El unico indicio tecnico es el tamano del repositorio (101,7 GB). A modo de referencia orientativa, un modelo denso en bf16 de unos 50 000 millones de parametros ocuparia aproximadamente esa cifra, pero esta estimacion es especulativa y no debe tomarse como dato del modelo.

## Capacidades

- No se documenta ninguna capacidad en la model card.
- No hay evidencia publicada de soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.
- No se declaran capacidades multilingues.
- No se proporciona codigo de ejemplo de uso ("How to Get Started" esta vacio).

## Casos de uso

No es posible recomendar casos de uso concretos sin informacion sobre arquitectura, contexto, licencia y calidad del modelo. A modo de advertencia general:

- Evaluacion interna: solo tendria sentido si el autor o un tercero inspeccionan los pesos y documentan su comportamiento.
- Experimentacion de laboratorio: uso acotado a pruebas controladas, asumiendo ausencia total de garantias.
- Cualquier uso en produccion, atencion al cliente, generacion de codigo o procesamiento de datos sensibles queda desaconsejado por falta de licencia y de documentacion.
- Uso comercial: inviable sin una licencia explicita que lo permita.
- Distribucion o integracion en productos: no recomendable al no existir informacion sobre procedencia de los datos de entrenamiento.
- Investigacion comparativa: solo como referencia anecdotal, no como baseline reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende de parametros y cuantizacion, ambos desconocidos).
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no determinable; el tamano del repositorio (101,7 GB) sugiere que, en su formato actual, no cabria en GPUs de consumo de 24 GB sin cuantizacion agresiva.
- Opciones de despliegue: no documentadas (no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Al desconocerse parametros, contexto, licencia y rendimiento, no es posible establecer una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es la plantilla por defecto sin rellenar.
- Licencia no declarada: no hay permiso explicito de uso, lo que impide legalmente su explotacion comercial en la mayoria de jurisdicciones.
- Procedencia de datos desconocida: no se puede evaluar sesgo, contaminacion de benchmarks ni cumplimiento normativo.
- Riesgo de alucinacion y sesgos: no evaluables sin informacion de entrenamiento ni pruebas publicadas.
- Idiomas y contexto: sin datos, no se puede garantizar soporte de castellano ni de conversaciones de contexto largo.
- Repositorio de uso personal: el nombre "selfuse" y la ausencia de metadatos sugieren un uso privado del autor, no un artefacto destinado a terceros.
- Adopcion practicamente nula (6 descargas, 0 likes): sin comunidad que valide su funcionamiento.
- No apto para produccion sin una auditoria tecnica y legal previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shionari/selfuse
- Plantilla de model card de Hugging Face: https://github.com/huggingface/huggingface_hub/blob/main/src/huggingface_hub/templates/modelcard_template.md
- Especificacion de model cards: https://github.com/huggingface/hub-docs/blob/main/modelcard.md
- Calculadora de impacto ambiental (referenciada en la plantilla): https://mlco2.github.io/impact
- Articulo citado en los tags del repositorio (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
