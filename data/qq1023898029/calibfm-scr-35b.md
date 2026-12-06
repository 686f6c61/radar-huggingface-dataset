# Qq1023898029/CalibFM-SCR-35B

## Resumen

CalibFM-SCR-35B es un adaptador LoRA publicado por el usuario Qq1023898029 sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) de 35B parametros totales. El modelo esta especializado en calibracion de sistemas SCR (Selective Catalytic Reduction) para ingenieria automotriz, concretamente en el postratamiento de emisiones en motores diesel. Combina el conocimiento general del modelo base con un ajuste fino orientado a un dominio tecnico muy especifico.

La ficha del repositorio indica el uso de tecnicas de RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization), junto con referencias a PINO (Physics-Informed Neural Operators) y a herramientas de modelado como Simulink y ETAS INCA. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base. El modelo esta publicado bajo licencia Apache 2.0, aunque el acceso es restringido y requiere aceptar condiciones en Hugging Face.

El interes de este modelo radica en su caracter de ejemplo de especializacion vertical: un adaptador de bajo rango sobre un MoE grande, orientado a un nicho industrial concreto (calibracion de aftertreatment diesel), con tecnicas de RL verificable aplicadas a un dominio fisico. No obstante, la ausencia de documentacion publica, benchmarks y descargas hace que deba evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con adaptador LoRA |
| Parametros totales | 35B (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (el modelo base es MoE A3B, pero no se detalla el ratio exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (adaptador LoRA; formato concreto no especificado) |

## Arquitectura y entrenamiento

El modelo se construye como un adaptador LoRA sobre Qwen/Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts. Los tags del repositorio indican el uso de RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization) durante el ajuste, tecnicas de RL que emplean recompensas verificables, habituales en dominios donde existe una funcion objetivo comprobable, como la calibracion de un sistema fisico. Tambien aparecen referencias a PINO (Physics-Informed Neural Operators), lo que sugiere que el entrenamiento incorpora restricciones o modelos fisicos del sistema SCR.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni el detalle del pipeline de RLHF/DPO. La mencion a Simulink y ETAS INCA apunta a que los datos de entrenamiento o las tareas de evaluacion se generaron en entornos de simulacion y calibracion automotriz reales. No hay documentacion tecnica publica que permita verificar estos extremos.

## Capacidades

- Generacion de texto y razonamiento tecnico en el dominio de calibracion SCR y postratamiento diesel.
- Procesamiento multimodal image-text-to-text, heredado del pipeline declarado y del modelo base.
- Soporte de tool calling y function calling (heredado de la familia Qwen, no confirmado explicitamente en la ficha).
- Razonamiento multi-paso orientado a tareas de ingenieria y calibracion.
- Capacidades multilingues limitadas a chino e ingles segun los tags del repositorio.
- Posible integracion con flujos de simulacion (Simulink) y herramientas de calibracion (ETAS INCA), segun las referencias del repositorio.
- No se documentan modos de pensamiento explicito, audio ni otras capacidades especiales.

## Casos de uso

- Calibracion de sistemas SCR en motores diesel: el adaptador puede asistir en la seleccion de parametros de dosificacion de urea y estrategias de control, apoyandose en el conocimiento del dominio inyectado durante el ajuste.
- Asistencia en laboratorio de emisiones: uso como copiloto para interpretar resultados de ensayos y proponer ajustes de calibracion en ciclos de homologacion.
- Generacion de scripts de automatizacion para ETAS INCA: el modelo puede redactar y revisar scripts de calibracion y medicion en entornos de banco de pruebas.
- Analisis de modelos Simulink: interpretacion de diagramas y bloques de control de aftertreatment para detectar inconsistencias o proponer mejoras.
- Formacion tecnica interna: respuestas a consultas de ingenieros sobre estrategias de reduccion de NOx y gestion de temperatura del catalizador.
- Documentacion tecnica: redaccion de informes de calibracion y procedimientos de ensayo a partir de datos y resultados experimentales.
- Prototipado de agentes de ingenieria: integracion en pipelines con tool calling para consultar bases de datos de calibracion y ejecutar simulaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; para el modelo base de 35B en precision completa se requieren del orden de 70 GB o mas, y en cuantizaciones de 4 bits aproximadamente 20-25 GB, aunque estos valores son estimaciones generales y no estan confirmados para este modelo.
- GPU recomendadas: no disponible; por tamano del modelo base, serian necesarias GPU de clase A100/H100 para precision completa, o RTX 4090 con cuantizacion para el modelo base.
- Cabe en GPU de consumo: probablemente solo con cuantizacion agresiva del modelo base; no confirmado.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen adaptadores publicos comparables especializados en calibracion SCR sobre la familia Qwen4, ni se dispone de datos de rendimiento para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica publica: no hay model card detallada, benchmarks ni ejemplos de uso verificables.
- Cero descargas y cero likes en el momento de la consulta, lo que impide validar su calidad mediante uso comunitario.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su adopcion y reproducibilidad.
- Riesgo elevado de alucinacion en recomendaciones de calibracion: un error en parametros de dosificacion de urea o control termico puede tener consecuencias tecnicas y de cumplimiento normativo.
- Idiomas limitados a chino e ingles; no se declara soporte de castellano.
- La licencia Apache 2.0 del repositorio no exime de verificar las condiciones del modelo base Qwen4-35B-A3B, que puede tener terminos adicionales.
- No apto para produccion sin una evaluacion independiente en banco de pruebas y validacion contra datos reales de emisiones.
- La especializacion en un nicho tan concreto reduce su utilidad fuera del dominio de aftertreatment diesel.

## Enlaces

- Hugging Face: https://huggingface.co/Qq1023898029/CalibFM-SCR-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
