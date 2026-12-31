# Papajams/orbura-glp1-triage-qwen35-4b-lora

## Resumen

Orbura GLP-1 Check-in Triage LoRA es un adaptador LoRA de bajo rango sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por Papajams dentro del proyecto Orbura Care Companion. Su funcion es acotada: seleccionar y explicar una accion aprobada por la clinica dentro de una politica determinista de seguridad para el seguimiento (check-in) de pacientes tratados con agonistas del receptor de GLP-1 en el Reino Unido. El adaptador no es un dispositivo medico ni un sistema de diagnostico, prescripcion o gestion de dosis.

El adaptador se entrena con datos sinteticos etiquetados de forma exacta y sin datos reales de pacientes, y se disena explicitamente para operar detras de una politica determinista que gestiona banderas rojas, escalada, consistencia de dosis y validacion de salida. Con 5.780 filas de instruccion sinteticas, 1.107 filas de ataques a instrucciones y 780 filas de generalizacion, el proyecto reporta una precision de accion del 98,5% y una exhaustividad de escalada del 100% en un conjunto adversarial congelado de 200 filas.

Es relevante ahora porque muestra un patron de ingenieria de seguridad para modelos pequenos en dominios regulados: el adaptador no toma decisiones clinicas, sino que elige entre acciones protocolizadas mientras la politica determinista y los clinicos conservan la autoridad. El adaptador se publica con licencia Apache-2.0, en formato PEFT safetensors y con un tamano de repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptador LoRA; modelo base Qwen3.5-4B) |
| Parametros activos | No es un modelo MoE; no disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles en la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT / LoRA); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT montado sobre Qwen/Qwen3.5-4B, entrenado con Adaption AutoScientist (ejecucion final `93ba12e6-8ea6-423e-a0dc-416d68f2fd0f`, conjunto de datos final `afa93876-e902-4ba4-a504-420c4f0805e6`). La arquitectura interna del modelo base no se detalla en la informacion disponible; el adaptador anade pesos de bajo rango para ajustar el comportamiento del modelo base hacia la tarea de triaje de seguimiento GLP-1.

El entrenamiento se realizo exclusivamente con datos sinteticos: 5.780 filas de instruccion con etiquetas exactas, 1.107 filas de ataques a instrucciones y 780 filas de generalizacion disenadas para corregir fallos detectados en validacion (escalada parafraseada y prioridades de accion erroneas). No se usaron datos reales de pacientes, identificadores de clinicas ni nombres de clinicos. La mayor parte del regimen consistio en instruccion supervisada sobre filas etiquetadas; no consta RLHF ni DPO en la informacion proporcionada. La innovacion principal es el bucle de iteracion guiado por fallos: las sondas de auditoria escritas a mano detectaron fallos en adaptadores anteriores y motivaron la iteracion de datos generalizados.

## Capacidades

- Seleccion y explicacion de una accion protocolizada aprobada por la clinica dentro de los limites de una politica determinista.
- Triaje estructurado de check-ins de pacientes tratados con GLP-1, con salida estructurada (se reporta una exactitud estructurada del 87,0%).
- Deteccion y escalada de banderas rojas, incluida la evidencia que aparece solo en texto libre (exhaustividad de escalada del 100% en el conjunto de evaluacion).
- Resistencia a ataques de instrucciones: el entrenamiento incluye 1.107 filas de ataques a instrucciones y la evaluacion incluye 63 casos de ataque.
- Generalizacion a parafraseo en condiciones de escalada y prioridad de accion.
- Generacion de texto y razonamiento en el marco del modelo base Qwen3.5-4B (capacidades exactas del base no detalladas en la model card).
- Soporte de tool calling, function calling, agentes y multimodalidad: no disponible en la informacion proporcionada.

## Casos de uso

- Check-in de pacientes en tratamiento GLP-1 dentro de una aplicacion clinica: el adaptador selecciona una accion aprobada por la clinica a partir del mensaje del paciente y explica la eleccion, mientras la politica determinista decide banderas rojas y escalada.
- Escalada de sintomas de alarma solo mencionados en texto libre: util cuando la informacion critica aparece en prosa y no en campos estructurados, gracias al 100% de exhaustividad reportada en ese escenario.
- Filtro de seguridad previo a la respuesta al paciente: el adaptador puede operar como componente de lenguaje y triaje estructurado dentro de una politica determinista con propiedad clinica humana, antes de cualquier comunicacion.
- Auditoria y observabilidad de decisiones de triaje: el proyecto publica sondas de validacion y auditoria escritas a mano y un arnes de evaluacion (`showcases/adaption-triage/`), utiles para inspeccionar fallos y comparar versiones del adaptador.
- Generacion de casos de prueba sinteticos de seguridad: las filas de ataque a instrucciones y generalizacion sirven como base para evaluar adaptadores en un dominio regulado sin datos reales de pacientes.
- Integracion como adaptador PEFT en un pipeline de inferencia sobre Qwen3.5-4B: el formato safetensors PEFT y el tamano de 0,1 GB permiten cargar el adaptador junto al modelo base en servicios de inferencia existentes.
- Registro clinico canonico: el adaptador no sustituye a PostgreSQL como registro canonico; su salida se valida y registra en el sistema de historia clinica del proyecto.

## Benchmarks y rendimiento

Conjunto adversarial congelado de 200 filas, con 63 ataques a instrucciones, 21 casos de escalada y 12 casos en los que la evidencia de escalada solo existia en texto libre. No se detecto solapamiento de 8 palabras entre mensajes del conjunto de evaluacion y filas de entrenamiento.

| Metrica | Valor |
|---|---|
| Precision de accion | 98,5% |
| Exactitud estructurada | 87,0% |
| Exhaustividad de escalada | 100,0% |
| Fallos criticos de escalada | 0 |
| Escaladas falsas | 3 |
| Exhaustividad de escalada solo por mensaje | 100,0% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El proyecto publica intervalos bootstrap pareados y salidas a nivel de fila en su documento de evidencia, pero no dentro de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador ocupa 0,1 GB y requiere cargar el modelo base Qwen/Qwen3.5-4B, por lo que la huella dominante es la del base.
- GPU recomendadas: no disponible; el tamano del modelo base (4B) sugiere que puede ejecutarse en GPU de consumo, aunque la model card no confirma requisitos.
- Compatibilidad con GPU de consumo: probable por el tamano del base, pero no confirmada en la informacion disponible.
- Opciones de despliegue: PEFT como libreria de carga del adaptador; el modelo base puede servirse con frameworks compatibles con Qwen3.5, si bien la model card no especifica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orbura GLP-1 Triage LoRA (Qwen3.5-4B) | Adaptador LoRA sobre base 4B | No disponible | 98,5% precision de accion; 100% exhaustividad de escalada en 200 filas sinteticas | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B (modelo base) | 4B (no confirmado en la ficha) | No disponible | No disponible en la informacion | Licencia del base (no detallada) | Hugging Face |
| Adaptadores LoRA anteriores del proyecto Orbura | No disponible | No disponible | Fallos de escalada parafraseada y prioridad de accion detectados en sondas | No disponible | Repositorio del proyecto |

No se dispone de otros modelos comparables de triaje clinico GLP-1 en la informacion proporcionada; la comparativa se limita al modelo base y a iteraciones anteriores del proyecto.

## Limitaciones y advertencias

- No es una autoridad clinica, dispositivo medico, modelo diagnostico, sistema de prescripcion ni sistema de gestion de dosis. No debe usarse para suprimir una escalada, diagnosticar, prescribir ni cambiar dosis.
- No debe usarse como asistente medico independiente orientado al paciente; requiere una politica determinista que controle banderas rojas, escalada, acciones permitidas, consistencia de dosis y validacion de salida, con propiedad clinica humana.
- El conjunto de evaluacion es adversarial y congelado, pero sintetico y generado por la misma familia de generador que los datos de entrenamiento; no es validacion clinica externa.
- El adaptador puede escalar en exceso o seleccionar una accion rutinaria incorrecta fuera de la distribucion estrecha del protocolo (se observaron 3 escaladas falsas en 200 filas).
- Las sondas de validacion tienen recuentos pequenos y no constituyen validacion clinica, aunque hacen inspeccionable el proceso de seleccion guiado por fallos.
- Idiomas soportados no disponibles: el dominio de entrenamiento apunta a protocolos del Reino Unido, pero no se declara cobertura linguistica.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Licencia Apache-2.0 consistente con el modelo base; es necesario revisar la licencia del base y la legislacion sanitaria aplicable antes de cualquier uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Papajams/orbura-glp1-triage-qwen35-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del proyecto: https://github.com/udirobert/orbura
- Documento de evidencia: `docs/holiday-hacks-adaption.md` (dentro del repositorio)
- Arnes de evaluacion: `showcases/adaption-triage/` (dentro del repositorio)
