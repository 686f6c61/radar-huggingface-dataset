# Zzc66/sc-combo

## Resumen

sc-combo es un repositorio de pesos publicado por el usuario Zzc66 en Hugging Face que agrupa un conjunto heterogeneo de componentes bajo el nombre de "policy combinada" del equipo Stephen para un entorno denominado Reality Check. No se trata de un modelo de lenguaje unico, sino de un paquete de artefactos: una red de keypoints de percepción (`perception/`), varios ficheros safetensors derivados del proyecto CAP de un miembro del equipo (ZIDONG25/CAP) y una copia sin modificar de Qwen3-4B-Instruct-2507 dentro de `lang_llm/`.

La relevancia del repositorio es limitada desde el punto de vista de la evaluacion de modelos: no incluye model card tecnica con detalles de entrenamiento, benchmarks ni especificaciones de contexto, y la licencia es mixta, con componentes "all rights reserved" en el modulo de percepcion. El tamano total del repo es de 8,7 GB, coherente con la inclusion de los pesos completos de un modelo de 4 mil millones de parametros en precision alta.

A efectos practicos, sc-combo debe interpretarse como un contenedor de artefactos para un sistema de robotica o agentes con percepcion visual y un LLM de lenguaje como modulo de razonamiento, no como un modelo base listo para uso general. Cualquier evaluacion tecnica seria requiere examinar por separado cada componente, especialmente el LLM Qwen3-4B-Instruct-2507, cuyas especificaciones si estan documentadas publicamente por su desarrollador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo unico; composicion de red de keypoints (percepcion), ficheros safetensors derivados de CAP y LLM Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible para el conjunto; el componente `lang_llm/` corresponde a Qwen3-4B-Instruct-2507 (4 mil millones, segun el autor original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada para el conjunto; la del LLM Qwen3-4B-Instruct-2507 no se detalla en la model card |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors sin indicar precision (presumiblemente BF16/FP16 por el tamano de 8,7 GB) |
| Idiomas soportados | No disponible en la model card; el componente `lang_llm/` hereda los idiomas de Qwen3-4B-Instruct-2507 |
| Licencia | Mixta (`license: other`, `license_name: mixed`): `perception/` all rights reserved; ficheros CAP Apache-2.0; `lang_llm/` Apache-2.0 |
| Formato de pesos | safetensors (`perception_resnet.safetensors`, `perception_convnext.safetensors`, `lang_order.safetensors`, pesos de `lang_llm/`) y `config.json` |

## Arquitectura y entrenamiento

La informacion disponible no describe una arquitectura unificada ni un proceso de entrenamiento conjunto. El repositorio se organiza en tres bloques: una red de keypoints de percepción bajo `perception/`, un conjunto de tensores (`perception_resnet.safetensors`, `perception_convnext.safetensors`, `lang_order.safetensors`, `config.json`) atribuidos al proyecto CAP del usuario ZIDONG25, y una copia sin modificar de Qwen3-4B-Instruct-2507 en `lang_llm/`. No se documentan tokens de entrenamiento, composicion del dataset, ni fases de RLHF o DPO para la "policy combinada".

Por la nomenclatura (`perception_resnet`, `perception_convnext`) cabe inferir el uso de backbones convolucionales tipo ResNet y ConvNeXt para la parte de percepcion visual, y un modulo `lang_order` que probablemente alinea informacion linguistica con el orden de keypoints o acciones. Sin embargo, al no haber model card tecnica, estas inferencias no pueden confirmarse y deben tratarse como no verificadas. El LLM incluido, Qwen3-4B-Instruct-2507, es un transformer decoder-only con modo instruct, pero sus detalles de entrenamiento corresponden a su model card original, no a este repositorio.

## Capacidades

- Percepcion visual basada en keypoints: el modulo `perception/` sugiere deteccion de puntos clave sobre imagenes, posiblemente para tareas de robotica, seguimiento o analisis de pose.
- Razonamiento y generacion de lenguaje a traves de Qwen3-4B-Instruct-2507 en `lang_llm/`, con capacidad de instrucciones en modo chat.
- Posible integracion percepcion-lenguaje mediante `lang_order.safetensors`, aunque la funcion exacta no esta documentada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para el conjunto; heredable del LLM original solo si se usa `lang_llm/` de forma aislada.
- Soporte de agentes y razonamiento multi-paso: no disponible para la policy combinada.
- Capacidades multilingues: no disponibles en la model card; dependen del componente LLM.
- Modo thinking, vision o audio: no disponible como capacidad documentada del conjunto.

## Casos de uso

- Investigacion en robotica con percepcion visual: el modulo `perception/` podria emplearse para extraer keypoints de imagenes de camara y alimentar un policy de control; la idoneidad depende de la documentacion ausente del proyecto Reality Check.
- Prototipos de agentes que combinan vision y lenguaje: usando `lang_llm/` (Qwen3-4B-Instruct-2507) como modulo de razonamiento y los tensores de percepcion como extractores de caracteristicas, se podria construir un pipeline de instrucciones en lenguaje natural sobre escenas visuales.
- Reproduccion de experimentos del equipo Stephen: el repositorio permite cargar los pesos exactos empleados en su participacion en Reality Check, util para auditoria o comparacion de resultados.
- Fine-tuning del componente linguistico: al incluir Qwen3-4B-Instruct-2507 sin modificar y con licencia Apache-2.0, se puede reutilizar ese subdirectorio para ajuste supervisado en tareas propias, ignorando el resto del repo.
- Extraccion de caracteristicas visuales con backbones ResNet/ConvNeXt: los ficheros `perception_resnet.safetensors` y `perception_convnext.safetensors` podrian servir como inicializacion para tareas de vision por computador, sujeto a la licencia Apache-2.0 indicada para los ficheros CAP.
- Docencia y analisis de repositorios mixtos: el caso ilustra como empaquetar artefactos con licencias heterogeneas y sirve como ejemplo de buenas y malas practicas de documentacion en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el conjunto. Como referencia, el componente `lang_llm/` (Qwen3-4B-Instruct-2507) en BF16 requiere aproximadamente 8 GB de VRAM; en cuantizacion de 4 bits podria caber en torno a 2,5-3 GB, aunque el repositorio no distribuye versiones cuantizadas.
- El tamano total del repo (8,7 GB) sugiere pesos en precision alta (BF16/FP16) para el LLM y los backbones de percepcion.
- GPU recomendadas: no disponibles en la informacion proporcionada; para el LLM aislado, una RTX 3090/4090 (24 GB) o superior permitiria inferencia comoda en BF16, y una A100/H100 seria adecuada para despliegue concurrente.
- Cabe en GPU de consumo: probablemente si para el LLM en cuantizacion, pero no confirmado para el conjunto completo con percepcion.
- Opciones de despliegue: no documentadas para el conjunto; para `lang_llm/` serian aplicables vLLM, TGI, llama.cpp u Ollama si se generan pesos en formatos compatibles (el repo solo incluye safetensors).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sc-combo (Zzc66) | No disponible (incluye LLM de 4B) | No disponible | Mixta (other/mixed) | Hugging Face, 69 descargas | Repositorio de artefactos, no modelo unico |
| Qwen3-4B-Instruct-2507 | 4B | No disponible en esta ficha | Apache-2.0 | Hugging Face (oficial) | Componente incluido en `lang_llm/` |
| Modelos de robotica tipo policy combinada | Variable | Variable | Variable | Depende del proyecto | No se dispone de comparables directos documentados en la informacion |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia de model card tecnica: no hay informacion sobre entrenamiento, datos, contexto ni evaluacion, lo que impide validar el comportamiento del conjunto.
- Licencia mixta y restrictiva: el modulo `perception/` esta marcado como "all rights reserved", por lo que su uso comercial requiere autorizacion expresa del titular; solo los ficheros CAP y `lang_llm/` son Apache-2.0.
- Riesgo de alucinacion: aplicable al componente LLM (Qwen3-4B-Instruct-2507) en tareas generativas, sin que el repositorio aporte mitigaciones adicionales.
- Sesgos conocidos: no documentados para el conjunto; los del LLM original no se detallan en esta model card.
- Limitaciones de contexto e idioma: no disponibles; dependen del LLM incluido y de la configuracion de `config.json`, que no se especifica.
- Caveat de produccion: el repositorio parece un artefacto de competicion o investigacion, no un modelo empaquetado para despliegue; faltan tokenizer, pipeline declarado y ejemplos de inferencia.
- Fecha de creacion futura (2026-11-28) en los metadatos, lo que puede indicar manipulacion de metadatos o un error de la plataforma; conviene verificar la procedencia antes de usarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Zzc66/sc-combo
- Proyecto CAP referenciado (ZIDONG25/CAP): https://huggingface.co/ZIDONG25/CAP
- Qwen3-4B-Instruct-2507 (componente incluido): no se proporciona enlace directo en la informacion disponible; busquese en Hugging Face bajo el organizador oficial de Qwen.
