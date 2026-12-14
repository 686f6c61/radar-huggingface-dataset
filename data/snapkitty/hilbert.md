# Snapkitty/hilbert

## Resumen

HILBERT es un modelo presentado por SnapKitty (SnapKitty Research & Proof Agent) como el componente de verificacion formal y razonamiento profundo dentro de la pila de enrutamiento TORUS/NULL/HILBERT. Segun su model card, esta especializado en matematicas, demostraciones formales en Lean 4, diseno de ISA y tareas de razonamiento complejo donde prima la profundidad sobre la velocidad. El modelo se invoca desde TORUS (basado en Gemma), que actua como orquestador y lo deriva los problemas dificiles.

El modelo se distribuye en formato GGUF y se ejecuta a traves de Ollama con el comando `ollama run jessicalw34/HILBERT`. Segun la model card, esta construido sobre `snapkitty-nemotron`, un ajuste fino de Nemotron para la pila soberana de SnapKitty, y los pesos GGUF referenciados corresponden al archivo `snapkitty-nemotron.Q4_K_M.gguf` alojado en el repositorio Snapkitty/snapkitty-nemotron.

La informacion publica disponible es muy limitada: no se especifican parametros, longitud de contexto, composicion del dataset de entrenamiento ni resultados de benchmarks. La relevancia del modelo reside en su propuesta de integracion de verificacion formal (Lean 4), una "puerta de alucinacion" (QUANTUMAP) y un sello de integridad (WORM seal) dentro de un stack de agentes, aunque estos componentes no estan documentados tecnicamente en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Nemotron segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unico formato referenciado) |
| Idiomas soportados | en (ingles) |
| Licencia | snapkitty-tri-license (AGPL-3.0 para uso open source; licencia comercial propietaria disponible) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion tecnica sobre la arquitectura interna del modelo. La model card indica unicamente que esta construido sobre `snapkitty-nemotron`, descrito como un ajuste fino de Nemotron para el stack de SnapKitty, sin especificar la familia base concreta, el numero de parametros ni la variante de Nemotron utilizada. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO u otras fases de alineamiento.

La unica innovacion declarada es de tipo operativo, no arquitectonica: la integracion en una pila de enrutamiento donde TORUS deriva tareas a HILBERT, seguida de una etapa QUANTUMAP descrita como "puerta de alucinacion" y un sello WORM. La model card menciona ademas una "cota de entropia H <= 0.20" aplicada a todas las salidas y una politica de cero terminos `sorry` en las demostraciones Lean 4, pero no se documenta el mecanismo tecnico que implementa estas restricciones.

## Capacidades

- Razonamiento matematico y demostraciones formales en Lean 4, con la restriccion declarada de no emitir terminos `sorry`.
- Verificacion formal de enunciados y pruebas.
- Diseno de ISA (instruction set architecture) y notacion matematica para teoria.
- Generacion de RTL en SystemVerilog para hardware.
- Razonamiento complejo de multiples pasos orientado a profundidad frente a velocidad.
- Integracion como subagente en una pila de enrutamiento (TORUS como orquestador).
- Idioma: ingles unicamente segun los metadatos del modelo.
- Soporte de tool calling, function calling y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Verificacion de pruebas matematicas en Lean 4: el modelo puede recibir un enunciado y generar una demostracion completa sin `sorry`, adecuado para pipelines de verificacion automatica de teoremas en proyectos de formalizacion.
- Auditoria de especificaciones formales: dado que trabaja con notacion matematica como "fuente de verdad", puede emplearse para contrastar especificaciones teoricas frente a implementaciones, por ejemplo en protocolos o algoritmos criticos.
- Generacion de RTL en SystemVerilog: la model card declara soporte para RTL de hardware, lo que permite usarlo como asistente en el diseno de modulos de hardware descritos formalmente.
- Diseno y documentacion de ISA: util para equipos que definen conjuntos de instrucciones y necesitan descripciones formales y consistentes de la semantica.
- Subagente de razonamiento en un sistema multiagente: al estar disenado para ser invocado por TORUS ante problemas dificiles, encaja como especialista en pipelines de agentes que separan orquestacion y razonamiento profundo.
- Filtro de rigor en produccion: su politica declarada de "si no esta demostrado, decirlo explicitamente" lo hace candidato para tareas donde la abstención es preferible a una respuesta inventada, siempre que se valide el comportamiento real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamano del modelo base, que no se especifica).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el unico artefacto referenciado es una cuantizacion Q4_K_M en GGUF, formato habitual para ejecucion en CPU y GPU de consumo mediante llama.cpp u Ollama.
- Opciones de despliegue: Ollama (`ollama run jessicalw34/HILBERT`) y llama.cpp por el formato GGUF. Compatibilidad con vLLM o TGI: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de parametros, contexto ni rendimiento que permitan una comparacion rigurosa con alternativas de la misma categoria. Como referencia cualitativa, la model card situa al modelo dentro de un stack propio junto a TORUS (orquestador basado en Gemma) y menciona Nemotron como base, pero sin cifras comparables.

## Limitaciones y advertencias

- Ausencia total de datos tecnicos verificables: no se publican parametros, contexto, dataset ni benchmarks, lo que impide evaluar su calidad real.
- El repositorio registra 0 descargas y 0 likes, y no tiene pipeline declarado; el artefacto GGUF enlazado reside en otro repositorio (`Snapkitty/snapkitty-nemotron`), no en el propio.
- Las afirmaciones de "cero alucinacion" y "cota de entropia H <= 0.20" no van acompanadas de mecanismo ni evaluacion documentada; deben tratarse como declaraciones del autor, no como garantias.
- Idioma limitado al ingles segun los metadatos; no hay evidencia de soporte multilingue.
- Licencia compleja: AGPL-3.0 para uso open source con obligaciones de comparticion de codigo y de uso en red; el uso comercial propietario requiere una licencia de pago de Snapkitty Collective LLC. Verificar el texto completo en LICENSE.tri antes de cualquier despliegue.
- La model card menciona "Patent Pending" y una fundacion propietaria; revisar implicaciones legales para uso derivado.
- Riesgo de alucinacion inherente a cualquier modelo de lenguaje no cuantificado; la "puerta" QUANTUMAP es un componente externo no documentado.
- Fecha de creacion del repositorio (2026) y estado de actualizacion deben verificarse antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Snapkitty/hilbert
- Repositorio fuente: https://github.com/SNAPKITTYWEST/hilbert
- Organizacion en GitHub: https://github.com/SNAPKITTYWEST
- Pesos GGUF (snapkitty-nemotron): https://huggingface.co/Snapkitty/snapkitty-nemotron
- Licencia: https://huggingface.co/Snapkitty/hilbert/blob/main/LICENSE.tri
- Contacto para licencia comercial: mailto:A.parr@belespritdaccord.uk
