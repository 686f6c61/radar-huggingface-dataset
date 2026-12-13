# Snapkitty/cartographer-agent

## Resumen

CARTO (Cartographer Agent) es un artefacto publicado en Hugging Face por el colectivo SnapKitty que se presenta como un "motor de derecho soberano" (*Sovereign Law Engine*). No se trata de un modelo de lenguaje con pesos entrenados en el sentido convencional: la model card describe un sistema por capas compuesto por un corpus legal de 66 entradas repartidas en 9 capitulos, un equipo de tres kernels (Prolog, COBOL y REXX), una "fabrica de razonamiento" basada en un FSM en Rust, y un modulo de escrituras de fideicomiso. El repositorio asociado esta en GitHub y el estado declarado por el autor es "hardened scaffold", es decir, un esqueleto con limites y registros definidos pero con integraciones externas aun sin implementar.

La relevancia de esta ficha es mas documental que tecnica: el artefacto no expone parametros, contexto, tokenizador ni ficheros de pesos, y su licencia "sovereign-source-license" no es una licencia de codigo abierto reconocida por la OSI. Cualquier evaluacion de su utilidad practica debe partir de esa base: se trata de un proyecto en fase temprana, con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados y sin pipeline de inferencia declarado.

Por tanto, esta ficha recoge exclusivamente lo que el autor afirma en la model card y marca como "no disponible" todo aquello que no se puede verificar. No se debe interpretar como un modelo listo para produccion ni como una alternativa a modelos fundacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (sistema por capas: corpus legal, kernels Prolog/COBOL/REXX, FSM en Rust, modulo de escrituras) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se declara como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | sovereign-source-license (categorizada como "other"; enlace a LICENSE en el repo) |
| Formato de pesos | No disponible (el repositorio contiene codigo y documentacion, no ficheros de pesos declarados) |

## Arquitectura y entrenamiento

La model card no describe una arquitectura de red neuronal. Describe un sistema de software organizado en cinco capas: (1) un corpus legal soberano de 66 entradas en 9 capitulos (Credit Repair Mastery, Sovereign Trust Architecture, ACH Dispute Protocol, FCRA/Metro 2/Zombie Debt, Sovereign Fiduciary + Agent Law, Bankruptcy Ch. 11/Ch. 13, Trust Account Scan, Moorish Trust Framework, IRS Audit CatCode Defense, mas 4 entradas de personas evocadas y equipo de kernels); (2) un equipo de tres kernels con distintos perfiles logicos sobre el mismo corpus (Prolog para legitimacion y clasificacion de entidades, COBOL para procedimiento y ledgers institucionales, REXX para automatizacion de docket y glue de workflow); (3) una "reasoning fabric" estilo Nemotron con un FSM en Rust que orquesta las fases attach -> audit -> summon -> spawn -> seal; (4) un modulo de generacion de escrituras de fideicomiso con compuerta de gobernanza; y (5) una ruta de salida sellada con WORM (segun el autor, aun simulada).

No se documenta numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO o ajuste fino supervisado. El autor no declara que exista un modelo base ni pesos derivados. El estado declarado es "hardened scaffold": los limites y registros son explicitos, la gobernanza de escrituras esta separada de la logica de summon/spawn, los bindings a motores externos siguen siendo esbozos y la persistencia WORM esta simulada.

## Capacidades

- Razonamiento legal estructurado sobre el corpus de 66 entradas, segun la descripcion del autor.
- Logica de tribunal constitucional en Prolog: `has_standing/2`, `dispute_grounds/3`, `return_code_rights/3`, `zombie_debt_flags/2`, `trust_classification/2`, `fiduciary_breach/3`, `sovereign_entity_type/2`.
- Procedimiento empresarial en COBOL: chunks corporativos, ledgers de reclamaciones, extractos de cuentas de fideicomiso, lotes de notificaciones, exportaciones institucionales de ancho fijo.
- Automatizacion en REXX: docket, integracion con host, enrutado de registros, glue de scripts de operador.
- Orquestacion de agentes mediante FSM (attach, audit, summon, spawn, seal) y "spawn" de meta-abogados.
- Generacion de escrituras de fideicomiso con compuerta de gobernanza.
- Integracion con motores externos mediante un registro (`runtime/engine-registry.json`).
- No se declara soporte de tool calling generico, vision, audio, ni capacidades multilingues.

## Casos de uso

- Prototipado de flujos de reclamacion de deuda zombie: el kernel Prolog aplicaria `zombie_debt_flags/2` sobre casos concretos para marcar deudas prescritas antes de escalar a un procedimiento COBOL de generacion de lotes de notificaciones.
- Automatizacion de docket y enrutado de documentos: el kernel REXX puede usarse como capa de glue para mover escritos entre sistemas host y registros, con el FSM controlando el orden de las fases.
- Generacion asistida de escrituras de fideicomiso: el modulo `trust-deed-generator.mjs` produce borradores y `governance-gate.mjs` decide si se permite la creacion corporativa o la escalada legal.
- Auditoria de clasificacion de entidades: `sovereign_entity_type/2` y `trust_classification/2` permiten etiquetar entidades en un pipeline de revision interna antes de la intervencion humana.
- Simulacion de equipos legales multi-agente: la "reasoning fabric" permite encadenar auditoria, sintesis y spawn de meta-abogados sobre un mismo corpus, util para investigacion sobre orquestacion de agentes.
- Integracion con el motor VAULT Fundability Engine: el autor declara un partner externo, de modo que CARTO podria actuar como capa de analisis legal dentro de un flujo de evaluacion de financiabilidad.
- Docencia y demostracion de sistemas multi-kernel: el repositorio separa modulos cherry-pickables (kernel team, reasoning fabric, trust deed) que sirven como ejemplo de arquitectura por capas con distintos lenguajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se declaran pesos ni modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se declara soporte para vLLM, llama.cpp, Ollama ni TGI. El despliegue descrito es un frontend estatico en GitHub Pages (`docs/index.html`) mas runtime Node/Rust (`runtime/nemotron-fsm.rs`, `runtime/summon-envelope.mjs`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (motores legales multi-kernel con licencia propia). Como referencia de categoria general, un modelo fundacional de proposito general requeriria pesos, tokenizador y benchmarks publicados, ninguno de los cuales declara CARTO.

| Criterio | CARTO | Modelo fundacional tipico (referencia) |
|---|---|---|
| Pesos publicados | No declarados | Si (safetensors/GGUF) |
| Contexto | No disponible | Declarado en model card |
| Benchmarks | Ninguno | MMLU, HumanEval, GSM8K, etc. |
| Licencia | sovereign-source-license (no OSI) | Apache 2.0, MIT, Llama, etc. |
| Despliegue estandar | No | vLLM, llama.cpp, TGI, Ollama |

## Limitaciones y advertencias

- No es un modelo de lenguaje con pesos: no se puede cargar en un runtime de inferencia estandar ni comparar en benchmarks convencionales.
- Estado declarado "hardened scaffold": bindings a motores externos esbozados, persistencia WORM simulada, integraciones sin completar.
- La licencia "sovereign-source-license" no es una licencia de codigo abierto reconocida; el uso comercial requiere revision juridica del fichero LICENSE del repositorio.
- El corpus legal de 66 entradas es muy reducido y de dominio especifico (credito, fideicomisos, quiebra, FCRA, marco Moorish); no cubre derecho general ni jurisdicciones fuera de las tratadas.
- Riesgo alto de alucinacion y de consejo legal incorrecto si se usa sin supervision de un profesional habilitado; el propio dominio (derecho) es de alto riesgo.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- No se declaran idiomas soportados; la documentacion esta en ingles.
- No hay evidencia publica de evaluacion independiente, auditoria de sesgos ni pruebas de robustez.
- El uso de marcos como "Moorish Trust Framework" y "sovereign" en el dominio legal es controvertido y ha sido asociado a interpretaciones no reconocidas por tribunales en varias jurisdicciones; verificar siempre con asesoria legal real.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/cartographer-agent
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/cartographer-agent
- Licencia: https://huggingface.co/Snapkitty/cartographer-agent/blob/main/LICENSE
- Demo en vivo: https://snapkittywest.github.io/cartographer-agent/
- Partner VAULT Fundability Engine: https://snapkittywest.github.io/vault-fundability-engine/
- Contacto: devops@collectivekitty.com
