# terigele/local-pii-redactor-0.5b

## Resumen

`terigele/local-pii-redactor-0.5b` es un modelo de lenguaje de 0,5 mil millones de parametros publicado por el usuario terigele en Hugging Face, bajo licencia Apache 2.0. Por su nombre y su tamano reducido, esta orientado a la redaccion o anonimizacion local de informacion personal identificable (PII), es decir, a detectar y enmascarar datos sensibles en texto antes de que salgan de un entorno controlado.

El modelo se presenta como una opcion ligera para ejecucion en local, lo que encaja con casos de uso en los que no es viable enviar documentos a servicios en la nube por requisitos de privacidad o cumplimiento normativo. Su tamano de 0,5B permite desplegarlo en hardware de consumo.

La informacion publicada es muy escasa: la model card solo contiene la licencia, sin descripcion tecnica, datos de entrenamiento, benchmarks ni ejemplos de uso. Cualquier evaluacion de sus capacidades reales requiere probarlo directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por el tamano, probablemente transformer decoder-only, sin confirmar) |
| Parametros totales | 0,5 mil millones (segun el nombre del modelo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El nombre del modelo sugiere una arquitectura transformer de tipo decoder-only con aproximadamente 0,5B de parametros, pero no hay confirmacion en la model card.

Tampoco se documenta si el modelo fue entrenado desde cero, destilado o ajustado a partir de una base existente, ni que tipo de tarea de salida produce (por ejemplo, etiquetado token a token, generacion de texto redactado o clasificacion de fragmentos). Toda esta informacion figura como no disponible.

## Capacidades

- Redaccion o enmascaramiento de PII: el nombre del modelo indica que su proposito es detectar y ocultar informacion personal identificable en texto, aunque no se documenta el formato de salida ni los tipos de PII cubiertos.
- Ejecucion local: por su tamano de 0,5B, es apto para inferencia en equipos sin GPU dedicada o con GPU de consumo.
- Generacion de texto: no confirmada de forma explicita; no se detalla si el modelo genera texto o solo etiqueta fragmentos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Anonimizacion previa a envio a APIs externas: el modelo puede ejecutarse en local para enmascarar nombres, direcciones o identificadores antes de reenviar texto a un servicio en la nube, reduciendo la exposicion de datos personales.
- Procesamiento de documentos internos en entornos regulados: en sectores como sanidad o banca, se usaria como paso previo a tareas de analisis o resumen sobre documentos que no pueden salir del perimetro de la organizacion.
- Redaccion de registros y logs: aplicado a trazas de aplicaciones que contienen datos de usuarios, para sustituir valores sensibles por marcadores antes del almacenamiento o la exportacion.
- Preprocesado de datasets para entrenamiento: filtrado o enmascarado de PII en corpus propios antes de compartirlos o publicarlos.
- Cumplimiento de RGPD en flujos de atencion al cliente: como componente de una pipeline que redacta transcripciones o correos antes de su archivado o analisis.
- Prototipado en portatiles: su tamano permite integrarlo en herramientas de escritorio o notebooks para experimentar con redaccion de PII sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 0,5B en FP16 se situaria en torno a 1-1,5 GB, y en cuantizacion de 4 bits por debajo de 1 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamano, cabria en cualquier GPU de consumo moderna.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: no documentadas por el autor; al ser un modelo de Hugging Face, podria cargarse con `transformers` y, si se dispone de pesos en GGUF, con llama.cpp u Ollama (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes del modelo (arquitectura, contexto, benchmarks) para establecer una comparativa rigurosa con alternativas de redaccion de PII. Como referencia de categoria, existen modelos de deteccion de PII basados en BERT y modelos generativos pequenos de 0,5B-1B, pero la ausencia de metricas publicadas impide comparar rendimiento.

| Modelo | Parametros | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| terigele/local-pii-redactor-0.5b | 0,5B (segun nombre) | no disponible | Apache 2.0 | no disponible |
| Alternativas de redaccion de PII | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no incluye descripcion tecnica, datos de entrenamiento ni evaluacion: no hay evidencia publicada de su eficacia en deteccion de PII.
- Riesgo de alucinacion y de falsos negativos: sin benchmarks, no se puede garantizar que detecte todos los tipos de PII relevantes; en un caso de cumplimiento normativo esto es critico.
- Idiomas soportados no declarados: no se puede asumir un buen rendimiento en castellano ni en otros idiomas.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, con obligacion de incluir el aviso de licencia y el archivo NOTICE si existe; no se documentan restricciones adicionales.
- Para produccion: al no haber documentacion ni pruebas publicadas, se recomienda validar el modelo con un conjunto propio de textos etiquetados antes de integrarlo en cualquier flujo real.

## Enlaces

- Hugging Face: https://huggingface.co/terigele/local-pii-redactor-0.5b
