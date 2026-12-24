# Tileward-Inc/Tileward-Kimi-K3.1-Pro-TWX2.5

## Resumen

Tileward-Kimi-K3.1-Pro-TWX2.5 es una compresion cuantizada del modelo Moonshot Kimi K3.1 Pro, desarrollada por Tileward. Se trata de una version reducida al 35 % (1,5x mas pequena) del modelo original, que ocupa 1.008,3 GB en disco frente a los 1.561,3 GB del original, y que ya se almacena en 4 bits. El modelo mantiene un rendimiento casi identico al original en MMLU (90,5 frente a 91,1) y en tareas de agente de programacion.

La relevancia de esta ficha radica en que demuestra una tecnica de compresion que reduce el peso en disco de un modelo MoE de gran escala sin perdida significativa de capacidad. Los pesos no estan publicados en Hugging Face: el acceso se realiza bajo peticion a Tileward. El modelo esta destinado a generacion de texto y agentes de codigo, con licencia heredada del modelo base (Kimi K3.1 Pro License).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), cuantizada (base: Kimi K3.1 Pro) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE, no se detalla) |
| Longitud de contexto | no disponible (la model card menciona una cache que en 8 tarjetas al 90 % aloja 6.086.715 tokens) |
| Tipos de cuantizacion | 4 bits (TWX2.5) |
| Idiomas soportados | ingles (segun el campo language de la model card) |
| Licencia | other (Kimi K3.1 Pro License) |
| Formato de pesos | no disponible (pesos no publicados; acceso bajo peticion) |

## Arquitectura y entrenamiento

El modelo es una version cuantizada del Moonshot Kimi K3.1 Pro, etiquetado como MoE. Tileward aplica su metodo de compresion TWX2.5, que reduce el peso en disco de 1.561,3 GB a 1.008,3 GB manteniendo 4 bits de precision. Segun la model card, el modelo cabe en 128,1 GiB por tarjeta en una sesion de ocho, frente a 192,5 GiB por tarjeta del original.

No se dispone de informacion sobre el proceso de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla de la propia compresion. Existe una variante previa, Tileward Kimi K3.1 Pro TWX3, de 1.178,4 GB y MMLU 90,5.

## Capacidades

- Generacion de texto con calidad cercana al original (MMLU 90,5).
- Razonamiento y resolucion de tareas de ingenieria de software: SWE-bench Verified, DeepSWE y Terminal-Bench 2.0.
- Uso de herramientas (tool calling): 1.198 de 1.200 llamadas correctas en la prueba de Tileward; en la comparativa de 600 llamadas, 600/600 en esfuerzo bajo y 600/598 en esfuerzo alto.
- Agentes multi-paso: tareas de terminal y resolucion de issues de software.
- Modo de pensamiento (thinking) segun la model card (menciona "low / high thinking effort").
- Multilingue: la model card solo declara ingles.

## Casos de uso

- Agentes de programacion autonomos: el modelo resuelve issues de repositorios reales (SWE-bench Verified: 381 de 500) con una perdida minima frente al original, y puede integrarse en pipelines de CI/CD para automatizar correcciones de codigo.
- Automatizacion de tareas de terminal: Terminal-Bench 2.0 con 62 de 78 tareas resueltas (incluso por encima del original en esa metrica), adecuado para agentes que operan en entornos shell.
- Uso de herramientas y function calling en produccion: con 99,8 % de llamadas correctas, es adecuado para asistentes que invocan APIs, bases de datos o servicios externos de forma fiable.
- Generacion y redaccion asistida de documentacion tecnica: el modelo mantiene un 0,1 % de tasas de hechos inventados en la prueba de Tileward, lo que reduce el riesgo de alucinacion en documentos factuales.
- Despliegue en infraestructura limitada: la reduccion a 1.008,3 GB y 128,1 GiB por tarjeta en 8 GPU permite ejecutar el modelo donde el original no cabria, con una cache de 6.086.715 tokens al 90 % de cada tarjeta.
- Investigacion en compresion de modelos: como referencia de cuantizacion de 4 bits en MoE con evaluacion directa frente al modelo sin comprimir.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | TWX2.5 | Original Kimi K3.1 Pro |
|---|---|---|
| MMLU (5-shot, 14.042 preguntas) | 90,5 % | 91,1 % |
| SWE-bench Verified (500 issues) | 76,2 % resueltos (381) | 76,6 % (383) |
| DeepSWE (113 tareas) | 77 % (87) | 78,8 % (89) |
| Terminal-Bench 2.0 (78 tareas) | 79,5 % (62) | 76,9 % (60) |
| Tool calls (1.200 llamadas) | 99,8 % (1.198) | 100 % (1.200) |
| Hechos inventados (menor es mejor) | 0,1 % | 0,0 % |
| Acuerdo de siguiente palabra | 88,4 % | — |

## Requisitos de hardware

- Peso en disco: 1.008,3 GB (4 bits).
- Memoria por tarjeta: 128,1 GiB en una configuracion de ocho GPU (frente a 192,5 GiB del original).
- No cabe en GPU consumer individuales por su tamano; requiere un nodo multi-GPU de clase A100/H100 o equivalente.
- Opciones de despliegue: no disponible (los pesos no estan publicados; acceso bajo peticion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi K3.1 Pro (original) | 1.561,3 GB | 91,1 | Kimi K3.1 Pro License | Hugging Face (moonshotai) |
| Tileward Kimi K3.1 Pro TWX3 | 1.178,4 GB | 90,5 | Kimi K3.1 Pro License | Bajo peticion |
| Tileward Kimi K3.1 Pro TWX2.5 | 1.008,3 GB | 90,5 | Kimi K3.1 Pro License | Bajo peticion |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no estan publicados en Hugging Face; el acceso requiere solicitud.
- La licencia es la Kimi K3.1 Pro License (other); revisar restricciones de uso comercial antes de desplegar.
- Solo se declara ingles; no hay soporte multilingue documentado.
- La verificacion de benchmarks es "unverified" segun el model-index.
- Perdida ligera de rendimiento frente al original en MMLU (-0,6), DeepSWE (-1,8) y tool calls (-2 llamadas de 1.200).
- Riesgo de alucinacion del 0,1 % en la prueba especifica de Tileward (el original era 0 %).
- No se detallan parametros totales ni activos, ni el formato de pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Kimi-K3.1-Pro-TWX2.5
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Investigacion: https://tileward.com/research/a-smaller-kimi-k3-1-pro/
- Biblioteca de modelos: https://tileward.com/model-library/#model-kimik31protwx25
- Investigacion completa de Tileward: https://tileward.com/research/
- Variante TWX3: https://huggingface.co/Tileward-Inc/Tileward-Kimi-K3.1-Pro-TWX3
