# Snapkitty/apple-ii-universal-machine

## Resumen

El repositorio `Snapkitty/apple-ii-universal-machine` no es un modelo de lenguaje: es un proyecto de software publicado en Hugging Face que contiene un entorno de emulacion y compilacion para Apple II, escrito principalmente en JavaScript y ensamblador 6502. La model card lo describe como un "monorepo invertido" que actua como runtime en el navegador, con capas como Woz Vault (memoria de auditoria con SHA-256 sobre localStorage), Trust Deed (reglas de gobernanza), un evaluador Lisp, una VM con Prolog, Brainfuck y bytecode, y un agente Ollama local.

El autor, Snapkitty, atribuye la generacion del codigo a Mimo 2.5 en una sesion de 2,5 horas que produjo 153 archivos y 9.480 lineas, segun la propia model card. No se declara ningun peso neuronal, tokenizador, configuracion de transformer ni dataset de entrenamiento. El repositorio se distribuye bajo la Sovereign Source License, una licencia personalizada distinta de las licencias estandar de codigo abierto.

Por tanto, esta ficha documenta un artefacto de software y no un modelo fundacional. Los campos de especificaciones propias de un modelo (parametros, contexto, cuantizacion) no son aplicables y se marcan como no disponibles. La relevancia actual del artefacto es marginal para la evaluacion de modelos, pero puede interesar como ejemplo de generacion de codigo asistida por IA y de emulacion retro en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplicable: proyecto de software (emulador/compilador), no red neuronal |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No aplicable |
| Longitud de contexto | No disponible (no es un modelo) |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | No disponible; el codigo y la documentacion estan en ingles |
| Licencia | Sovereign Source License (licencia personalizada, `license: other`) |
| Formato de pesos | No disponible; el repositorio contiene codigo fuente JavaScript y ensamblador 6502 |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento asociado al repositorio. La model card describe una arquitectura de aplicacion web nativa de navegador sin backend: el repositorio actua como manifiesto de runtime, GitHub Pages como ROM, Woz Vault como memoria persistente mediante localStorage con auditoria SHA-256, y las "capsulas" como programas. Incluye un evaluador Lisp, una VM con soporte de Prolog, Brainfuck, bytecode y macros, y un agente que invoca un modelo local via Ollama.

El autor afirma que el codigo fue generado por Mimo 2.5 en 2,5 horas con 153 archivos y 9.480 lineas, y que el IDE fallo durante la sesion. No se documentan datos de entrenamiento, tokens, composicion de dataset ni tecnicas de alineacion como RLHF o DPO, porque el artefacto no es un modelo entrenado. La unica innovacion tecnica descrita es organizativa: el patron de "monorepo invertido" y el flujo de trabajo denominado SnapKitty Method, con diez pasos que van de la constitucion al arranque en frio reproducible.

## Capacidades

- Emulacion y compilacion orientada a Apple II, con soporte declarado de ensamblador 6502.
- Evaluador Lisp completo ejecutandose en el navegador.
- VM con interpretes de Prolog y Brainfuck, bytecode y macros.
- Memoria de auditoria persistente (Woz Vault) con hashes SHA-256 en localStorage.
- Sistema de gobernanza previa a la ejecucion (Trust Deed) con ocho reglas de covenant.
- Integracion con un modelo local mediante Ollama, descrito como "agente local en una caja".
- Diseno de personas sinteticas ("digital twin") mediante un editor de persona.
- Conmutador de modos entre Apple, Linux, Windows, HolyC, VM y agente.
- Ejecucion integramente en navegador, sin backend ni APIs de pago.
- No se declaran capacidades de generacion de texto, vision, audio ni tool calling propias de un LLM.

## Casos de uso

- Emulacion retro educativa: el proyecto permite ejecutar y experimentar con un entorno tipo Apple II directamente en el navegador, util para docencia de arquitecturas de 8 bits sin instalar software.
- Prototipado de interpretes: el evaluador Lisp y la VM con Prolog y Brainfuck sirven como banco de pruebas para experimentar con lenguajes y bytecode en JavaScript.
- Auditoria de artefactos generados por IA: el Woz Vault con hashes SHA-256 permite registrar y verificar la integridad de los archivos generados durante una sesion, un caso practico para trazabilidad de codigo asistido.
- Gobernanza de agentes: el Trust Deed impone reglas antes de ejecutar codigo, lo que puede adaptarse como capa de validacion en pipelines de agentes que generan y ejecutan codigo.
- Demostracion de agentes locales: la integracion con Ollama permite montar una demo de agente que opera sin APIs de pago, adecuada para entornos con requisitos de privacidad.
- Publicacion de demos sin backend: el patron de GitHub Pages como ROM y repositorio como runtime es replicable para desplegar aplicaciones estaticas con estado persistente en el cliente.
- Archivo y reproducibilidad: el arranque en frio documentado y el "repo staple" como prueba pueden servir de plantilla para reproducir experimentos de generacion de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto no es un modelo evaluable con MMLU, HumanEval, GSM8K ni metricas equivalentes, y la model card no incluye mediciones de latencia, throughput ni calidad.

## Requisitos de hardware

- No requiere GPU: la ejecucion es nativa de navegador (JavaScript y WebAssembly).
- Requiere un navegador moderno con soporte de WebAssembly y localStorage.
- El agente Ollama opcional requiere ejecutar un modelo local aparte; el modelo concreto y sus requisitos de VRAM no se especifican en la informacion disponible.
- No aplican opciones de despliegue como vLLM, llama.cpp o TGI para el repositorio en si; el despliegue previsto es GitHub Pages.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en la misma categoria porque el artefacto no es un modelo de lenguaje. Como referencias de software podrian citarse emuladores de Apple II en JavaScript, pero la informacion proporcionada no incluye ninguno con el que comparar parametros, contexto ni rendimiento.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no dispone de pesos, tokenizador ni ventana de contexto.
- La licencia Sovereign Source License es personalizada y no equivale a una licencia de codigo abierto aprobada por la OSI; es necesario revisar el texto completo antes de cualquier uso comercial.
- La model card contiene afirmaciones no verificables (generacion en 2,5 horas, IDE caido, "WORM SEALED") y elementos decorativos, sin datos tecnicos medibles.
- El proyecto depende de localStorage para la memoria, lo que limita la persistencia y la portabilidad entre navegadores y dispositivos.
- La integracion con Ollama implica ejecutar un modelo local cuya identidad, licencia y requisitos no se documentan.
- Riesgo de alucinacion: no aplica al repositorio, pero el codigo generado por IA que contiene no ha sido validado con pruebas publicadas en la informacion disponible.
- Ausencia de tests, benchmarks y documentacion de seguridad en la informacion proporcionada; no se recomienda su uso en produccion sin auditoria previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/apple-ii-universal-machine
- Codigo fuente en GitHub: https://github.com/SNAPKITTYWEST/apple-ii-universal-machine
- Demo en vivo: https://snapkittywest.github.io/apple-ii-universal-machine/
- Licencia: https://huggingface.co/Snapkitty/apple-ii-universal-machine/blob/main/LICENSE
