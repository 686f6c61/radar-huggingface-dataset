# shanjiaz/Qwen3.8-27B-speculator.dflash2-agentic-medium

## Resumen

Qwen3.8-27B-speculator.dflash2-agentic-medium es un modelo borrador (draft model) para decodificacion especulativa, no un modelo de lenguaje autonomo. Lo publica el usuario shanjiaz en Hugging Face y deriva del checkpoint RedHatAI/Qwen3.8-27B-speculator.dflash2, que a su vez actua como borrador del modelo objetivo Qwen/Qwen3.8-27B. Su funcion es proponer tokens candidatos que el modelo grande verifica en paralelo, reduciendo el coste por token generado sin alterar la distribucion de salida del modelo objetivo.

El modelo se ha afinado durante una epoca sobre un conjunto de datos agenticos de 128.193 filas de turnos de asistente, con 2.510 filas reservadas para validacion. La innovacion principal es el uso del metodo DFlash2 con 5 capas de borrador, 7 tokens especulativos por paso y anclajes de 512 posiciones, entrenado con una combinacion de entropia cruzada y D-PACE (alpha 0.5). El resultado es una mejora medida de la longitud de aceptacion: +0.55% en Speedbench cualitativo y +2.47% en Terminal-Bench 2.1 respecto al borrador original de RedHatAI.

Con 1.976.834.560 parametros reales en safetensors y un repositorio de 4.0 GB, el artefacto es ligero en comparacion con el modelo objetivo de 27B que acelera. Su relevancia practica esta en despliegues de agentes y tareas de terminal, donde la latencia de decodificacion es critica y el borrador mejora la tasa de aceptacion en flujos de multiples pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa (DFlash2) sobre transformer Qwen3; 5 capas de borrador |
| Parametros totales | 1.976.834.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrenamiento de 16.384 tokens por rango) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DFlash2 para decodificacion especulativa: un borrador de 5 capas que predice 7 tokens por paso de verificacion, con un tamano de bloque de 8 y 512 anclajes. Se inicializa desde los pesos fijados del checkpoint RedHatAI/Qwen3.8-27B-speculator.dflash2 con optimizador y planificador nuevos, y se entrena durante una epoca (13.930 pasos de optimizador) con una tasa de aprendizaje principal de 3e-6 y 1.5e-5 para matrices Muon, planificador coseno con 4% de calentamiento y weight decay 0.

El entrenamiento usa 128.193 filas de turnos de asistente supervisados y 2.510 de validacion, con division disjunta por trayectoria. La funcion de perdida combina entropia cruzada con D-PACE (alpha 0.5) y politica de selector estricta. Los estados ocultos se calculan en linea en bfloat16 y las capas auxiliares del modelo objetivo son [5, 19, 33, 47, 61]. La ventana de secuencia de entrenamiento es de 16.384 tokens por rango y la semilla es 42. Este checkpoint no incluye las 1.000 trazas xhigh nuevas, que se usaron en una adaptacion posterior separada.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos que el modelo objetivo Qwen/Qwen3.8-27B verifica, acelerando la generacion sin modificar la distribucion de salida.
- Aceleracion de cargas agenticas: afinado especificamente sobre trazas de agentes y tareas de terminal, con mejora de aceptacion en Terminal-Bench 2.1.
- Integracion con vLLM: se configura mediante `--speculative-config` con el metodo `dflash` y 7 tokens especulativos.
- No es un modelo autonomo: no genera texto por si mismo ni dispone de tokenizador propio; requiere el tokenizador y el modelo objetivo.
- Soporte de tool calling y agentes: heredado del modelo objetivo, no del borrador; el borrador solo acelera la generacion del objetivo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: no disponibles (no se documentan modos de pensamiento, vision ni audio para el borrador).

## Casos de uso

- Servicio de agentes en produccion: el borrador se acopla a Qwen/Qwen3.8-27B en vLLM para reducir la latencia de decodificacion en flujos de multiples pasos, donde cada turno requiere varias llamadas a herramientas y la aceptacion de tokens especulativos es determinante.
- Automatizacion de tareas de terminal: con una longitud de aceptacion de 3,47 en Terminal-Bench 2.1 (frente a 3,39 del borrador original), es adecuado para agentes que ejecutan comandos y razonan sobre salidas de shell en pipelines de CI/CD.
- Asistentes de codigo interactivos: al acelerar la generacion del modelo objetivo, mejora el tiempo hasta el primer token percibido en editores y entornos de desarrollo integrados.
- Evaluacion de calidad de borradores: util como referencia para comparar tasas de aceptacion entre checkpoints DFlash2 en cargas agenticas y cualitativas.
- Despliegue en infraestructura con vLLM: se integra en builds compatibles de vLLM y Speculators, con configuracion declarativa y sin cambios en el codigo del servidor.
- Investigacion en decodificacion especulativa: sirve como punto de partida reproducible (semilla 42, pesos con SHA256 documentado) para estudiar el efecto del afinado agentico en la aceptacion.

## Benchmarks y rendimiento

| Carga de trabajo | Borrador original (longitud de aceptacion) | Este borrador | Cambio relativo |
|---|---:|---:|---:|
| Speedbench cualitativo oficial, 11 categorias, 880 conversaciones / 1.138 turnos | 3,023996 | 3,040725 | +0,55% |
| Terminal-Bench 2.1, 89 tareas, una epoca | 3,387298 | 3,470975 | +2,47% |

La longitud de aceptacion se define como `1 + tokens de borrador aceptados / pasos de verificacion`. Son contadores agrupados, no promedios por categoria. En tareas agenticas, tras la auditoria de acceso a referencia, los pases fueron 61/89 para el borrador original y 68/89 para este; con el ajuste conservador de acceso a fuentes, 60/89 y 67/89. No se reclama ninguna mejora de velocidad o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.976.834.560 parametros en bfloat16 el borrador ocupa aproximadamente 4 GB, a lo que se suma la memoria del modelo objetivo de 27B.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo objetivo Qwen3.8-27B requiere GPU de clase servidor (A100, H100) para despliegue en produccion.
- Cabe en GPU de consumo: el borrador por si solo si, pero el sistema completo depende del modelo objetivo de 27B.
- Opciones de despliegue: vLLM con `--speculative-config '{"method":"dflash","model":"shanjiaz/Qwen3.8-27B-speculator.dflash2-agentic-medium","num_speculative_tokens":7}'`; builds evaluados de Speculators `ee31519074ab5cbe2d1ace38377b445ac68e531c` y vLLM `7b7af30196ad3f12eadaa008fb3bf589ba02d520`.
- Latencia y throughput: no se reclaman resultados de velocidad o throughput; solo se miden longitudes de aceptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| shanjiaz/Qwen3.8-27B-speculator.dflash2-agentic-medium | 1.976.834.560 | no disponible | apache-2.0 | Hugging Face, 35 descargas | Afinado agentico, +2,47% aceptacion en Terminal-Bench 2.1 |
| RedHatAI/Qwen3.8-27B-speculator.dflash2 | no disponible | no disponible | apache-2.0 | Hugging Face | Borrador original de referencia, base de este checkpoint |
| Qwen/Qwen3.8-27B | 27B (aproximado) | no disponible | no disponible | Hugging Face | Modelo objetivo, no es un borrador |

## Limitaciones y advertencias

- No es un modelo autonomo: no debe usarse sin el modelo objetivo Qwen/Qwen3.8-27B ni con un tokenizador distinto.
- Compatibilidad limitada: solo se ha verificado con los builds concretos de Speculators y vLLM indicados; no se establece compatibilidad con otras versiones.
- Beneficio modesto: la mejora de aceptacion es de +0,55% en Speedbench y +2,47% en Terminal-Bench 2.1, sin resultados de velocidad o throughput declarados.
- Datos de entrenamiento no incluidos: las 1.000 trazas xhigh nuevas no forman parte de este checkpoint; existe una adaptacion posterior separada.
- Riesgo de alucinacion: heredado del modelo objetivo; el borrador no corrige ni filtra la salida, solo propone candidatos que el objetivo verifica.
- Sesgos e idiomas: no se documentan sesgos conocidos ni lista de idiomas soportados.
- Restricciones de licencia: apache-2.0 segun el checkpoint padre; verificar los terminos del modelo objetivo Qwen3.8-27B para uso comercial en produccion.
- Evaluacion estocastica: las puntuaciones de tareas agenticas son diagnosticos de servicio estocasticos y deben interpretarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/shanjiaz/Qwen3.8-27B-speculator.dflash2-agentic-medium
- Modelo base: https://huggingface.co/RedHatAI/Qwen3.8-27B-speculator.dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
- Resumen de evaluacion por categoria (Speedbench): evaluation/speedbench_per_category.csv
- Aceptacion agentica por posicion: evaluation/agentic_per_position.csv
- Protocolo y resumen de evaluacion: evaluation/summary.json
- Resumen de auditoria agentica: evaluation/agentic_audit_summary.json
- Registro de exportacion: provenance/export.json
