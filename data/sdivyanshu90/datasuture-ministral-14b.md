# sdivyanshu90/datasuture-ministral-14b

## Resumen

DataSuture Ministral 3 14B es un adaptador LoRA (PEFT) construido sobre el modelo base `mistralai/Ministral-3-14B-Instruct-2512-BF16`. Lo desarrolla el usuario sdivyanshu90 y su proposito es muy concreto: proponer reparaciones de DuckDB tras una migracion de codigo fuente, dejar intacta una consulta ya correcta o solicitar una regla de negocio que falte. No es un modelo de proposito general, sino un ajuste fino orientado a una tarea de ingenieria de datos.

El adaptador se entreno con contratos de negocio sinteticos que incluyen objetivos ejecutables y distintos formatos de SQL, usando BF16 sobre una unica GPU RTX PRO 6000. Solo se ajustaron los modulos LoRA del modelo de lenguaje, manteniendo congelado el resto del modelo base.

Es relevante para equipos que evaluan asistentes especializados en migraciones de datos y quieran integrar un modelo pequeno que sugiera parches SQL verificables. Su licencia Apache 2.0 y su formato PEFT facilitan la experimentacion, aunque el alcance medido se limita a datos sinteticos y a un subconjunto acotado de SQL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Ministral 3 14B Instruct) |
| Parametros totales | no disponible (el adaptador ocupa 0.5 GB; el base es de 14B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el base en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA que se acopla al modelo base Ministral 3 14B Instruct (revision `e4cc03482199411cf0051723b3303e2c6a93c8b6`). Durante el entrenamiento solo se actualizaron los modulos LoRA del modelo de lenguaje, en precision BF16 y sobre una unica GPU RTX PRO 6000. El repositorio no detalla el rango, el alpha ni las capas objetivo del adaptador.

El conjunto de entrenamiento, `sdivyanshu90/datasuture-mistral-data`, contiene contratos de negocio sinteticos con objetivos ejecutables y layouts SQL variados. Segun la model card, el entrenamiento se realizo con Halo 1.3.0. No se especifica el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de reparaciones de DuckDB a partir de una consulta y un contexto de migracion.
- Deteccion de consultas correctas: puede devolver la consulta sin cambios cuando no requiere reparacion.
- Solicitud de informacion faltante: pide una regla de negocio cuando el contexto no basta para proponer un parche.
- Generacion de SQL sobre un subconjunto acotado de la sintaxis, segun la evaluacion declarada por el autor.
- Integracion con el chat template del modelo base y generacion desde el limite del asistente.
- Soporte multimodal heredado del base: la carga se hace con `AutoModelForImageTextToText`, aunque el adaptador se entrena solo sobre el modulo de lenguaje.
- Tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Reparacion de consultas tras migraciones de esquema: el adaptador recibe la consulta original y el contexto del cambio y propone el SQL corregido para DuckDB, lo que acelera la revision manual de pipelines migrados.
- Validacion de parches en CI: se puede integrar como generador de propuestas que luego se ejecutan en un entorno restringido antes de aceptar el cambio, tal como recomienda el autor.
- Deteccion de consultas ya correctas: al poder devolver la consulta sin cambios, sirve para filtrar falsos positivos en herramientas de linting de SQL y reducir ruido en las revisiones.
- Asistente de reglas de negocio: cuando falta una definicion, el modelo pide la regla concreta en lugar de inventarla, lo que encaja en flujos de trabajo con revision humana obligatoria.
- Formacion y prototipado: util para equipos que quieran experimentar con adaptadores LoRA sobre Ministral 3 14B en tareas de ingenieria de datos sin reentrenar el modelo completo.
- Automatizacion de migraciones de analitica: para convertir consultas de un motor a DuckDB en entornos de laboratorio, con validacion posterior en un sandbox.
- Generacion de casos de prueba SQL: a partir de contratos sinteticos similares a los de entrenamiento, se pueden producir consultas de ejemplo para tests de regresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que las mediciones cubren datos sinteticos y un subconjunto acotado de SQL, sin cifras concretas.

## Requisitos de hardware

- El adaptador ocupa 0.5 GB; el modelo base Ministral 3 14B en BF16 requiere aproximadamente 28 GB de VRAM solo para los pesos.
- GPU recomendadas para el base en BF16: A100 40 GB, H100, L40S o RTX PRO 6000 (la usada en el entrenamiento).
- En GPU de consumo: el base en BF16 no cabe en tarjetas de 24 GB; con cuantizacion de 4 bits (por ejemplo, GGUF Q4) podria caber en una RTX 4090 o RTX 3090, aunque el adaptador PEFT se aplica sobre el base y la combinacion con cuantizacion no esta documentada.
- Opciones de despliegue: carga con `AutoModelForImageTextToText` y `PeftModel.from_pretrained`; para servir en produccion se puede exportar el adaptador fusionado y usar vLLM o TGI, aunque no hay guia oficial en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataSuture Ministral 14B (este) | 14B (base) + LoRA | no disponible | Reparacion de DuckDB | apache-2.0 | Hugging Face, 0 descargas |
| Ministral 3 14B Instruct (base) | 14B | no disponible | Instrucciones generales | no disponible en la informacion | Hugging Face |
| Adaptadores LoRA especializados en SQL | variable | no disponible | Text-to-SQL / reparacion | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador se entrena y evalua solo con datos sinteticos y un subconjunto acotado de SQL; su generalizacion a esquemas reales no esta demostrada.
- El autor recomienda evaluar el SQL propuesto en un entorno restringido antes de usarlo; no debe ejecutarse directamente en produccion.
- Riesgo de alucinacion en reglas de negocio y en nombres de columnas o tablas no presentes en el contexto.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion de la comunidad.
- No se documentan los hiperparametros del LoRA (rango, alpha, capas), lo que dificulta reproducir el entrenamiento.
- El contexto maximo del adaptador no se especifica; conviene asumir el del modelo base y verificar su valor exacto.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sdivyanshu90/datasuture-ministral-14b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/sdivyanshu90/datasuture-mistral-data
