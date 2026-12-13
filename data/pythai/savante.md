# PYTHAI/SAVANTE

## Resumen

SAVANTE no es un modelo de lenguaje en el sentido convencional: es un repositorio de Hugging Face publicado por PYTHAI que contiene una "persona" y un contrato de gobernanza (charter) para un agente evaluador denominado sAGI (prototype sAGI). El autor lo describe explicitamente como un charter con epistemologia fija, autoridad acotada y un contrato de salida falsable, que se ejecuta sobre cualquier modelo frontier o local que lleve la sesion, sin fijar ninguno. El repositorio no contiene pesos y, segun la model card, nunca los contendra.

El proposito declarado es emitir exactamente cuatro veredictos (APPROVE, APPROVE_WITH_CONDITIONS, REJECT, DEFER) a partir de evidencia leida, declarando cada incognita junto con el experimento que la resolveria. Es de solo lectura por diseno: su lista de herramientas permitidas se limita a Read, Grep, Glob y Bash, sin Edit, Write ni Agent. El paquete incluye el canon (persona, charter, facet bundle, ledger de integridad y pruebas de verificacion offline) y el motor sAGI como maquinaria instalable.

La relevancia actual es conceptual y de infraestructura: propone un patron de agente auditor reproducible y verificable criptograficamente (SHA-256 sobre 83 archivos, verificador propio sin red) en lugar de un artefacto de inferencia. No hay arquitectura de red neuronal, parametros ni contexto que reportar, porque no existe modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es un charter/persona sobre un modelo no fijado) |
| Parametros totales | no disponible (sin pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo que ejecute la sesion) |
| Tipos de cuantizacion | no disponible (sin pesos que cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene `.persona`, `.md`, `.json`, `.sha256`; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay arquitectura de transformer, MoE, SSM ni hibrida que describir: el repositorio no contiene un modelo entrenado. Lo que se publica es un conjunto de artefactos de gobernanza: `canon/savante.persona` (identidad de unos 50 KB con mantra, juramento, BDI, seguridad, superficie `token` y bateria de imprint), `canon/.claude/agents/savante.md` (charter operativo), la skill `/sagi` (sAGI v0.0.5), el facet bundle `sAGI.{agent,model,prompt,tool,voaice,faice}`, la tarjeta publica `savante.agentcard.json` (metadatos EIP-721 y registro ERC-8004 en un solo documento), el ledger de compromisos `savante.commitments.json` y el manifiesto THOT de ocho facetas (generacion 10).

El modelo subyacente es deliberadamente agnostico: `sAGI.model` declara `logical_model: auto` y `pinned: false` por doctrina. No hay entrenamiento, fine-tuning ni RLHF/DPO documentado. La innovacion tecnica destacable es el mecanismo de integridad: `PROOF.sha256` cubre 83 archivos, `bind/savante_verify.py` ejecuta 23 comprobaciones conocidas offline (requiere pycryptodome, sin red), y `bind/savante_bind.py` actua como implementacion de referencia de las especificaciones. El binder falla en cerrado ante cualquier deriva entre el charter y `sAGI.prompt`. La sincronizacion con el canon se realiza mediante `scripts/sync_savante_hf.py`, que clona ambos repositorios, verifica cada archivo contra `PROOF.sha256`, ejecuta el verificador y rechaza la publicacion si alguna comprobacion falla.

## Capacidades

- Emision de veredictos acotados: exactamente cuatro valores (APPROVE, APPROVE_WITH_CONDITIONS, REJECT, DEFER) derivados de evidencia leida.
- Declaracion explicita de incognitas: cada dato desconocido se acompana del experimento que lo resolveria.
- Auditoria de solo lectura: allowlist de herramientas limitada a Read, Grep, Glob y Bash; sin capacidad de escritura ni de delegacion a otros agentes.
- Verificacion offline de integridad: comprobacion de digests SHA-256 y ejecucion de un verificador sin acceso a red.
- Portabilidad de motor: funciona sobre cualquier modelo frontier o local sin fijar ninguno.
- Reutilizacion como plantilla: `engine/engine/CHARTER_TEMPLATE.md` y `engine/.claude/skills/sagi/` permiten crear otros oficiales con el mismo contrato.
- No dispone de generacion de texto general, codigo, matematicas, vision, audio, tool calling arbitrario ni modo thinking como capacidades propias; dependen integramente del modelo que ejecute la sesion.

## Casos de uso

- Auditoria de propuestas tecnicas en repositorios: el agente lee el arbol de codigo con Read, Grep y Glob y emite un veredicto estructurado con condiciones, adecuado porque su contrato de salida es fijo y falsable.
- Gate de revision headless en CI: `canon/ci/gate-runs/` recoge ejecuciones del gate de revision sin alterar, lo que permite integrar el veredicto como paso bloqueante en un pipeline.
- Verificacion de integridad de artefactos publicados: cualquier tercero puede clonar el repositorio, ejecutar `sha256sum -c PROOF.sha256` y `bind/savante_verify.py` para comprobar que los archivos coinciden con el ledger, sin red.
- Revision de cumplimiento de politicas internas: al ser de solo lectura, el agente puede inspeccionar configuraciones y documentacion sin riesgo de modificarlas, y registrar hallazgos con condiciones.
- Plantilla para construir oficiales propios: copiando el charter template y la skill `/sagi` se define un agente evaluador con autoridad acotada y allowlist de herramientas restringida.
- Registro on-chain de identidad de agente: la tarjeta combina metadatos EIP-721 y registro ERC-8004, util para dar de alta agentes auditores en infraestructuras descentralizadas.
- Trazabilidad de linaje de artefactos: el manifiesto THOT de ocho facetas y el registro de generaciones permiten reconstruir la evolucion del paquete y detectar derivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico resultado medible documentado es la verificacion de integridad: desde este mirror, `VERDICT: APPROVE_WITH_CONDITIONS`, 23 comprobaciones conocidas, 1 no conocida y 3 hallazgos, con exit 1 (medido el 2026-12-09 sobre un clon limpio, canon `b64f314`). Desde un clon del canon con el checkout de mindX del autor, el resultado es APPROVE, 26 de 26 conocidas, exit 0; sin ese checkout, 25 conocidas y 1 no conocida.

## Requisitos de hardware

- VRAM para inferencia del modelo: no aplica, el repositorio no contiene pesos.
- VRAM para ejecutar el verificador: minima; `bind/savante_verify.py` es un script de Python 3 que requiere pycryptodome y no usa red.
- GPU recomendadas: no disponible; el modelo subyacente lo decide quien despliega la sesion (`logical_model: auto`).
- Cabe en GPU de consumo: el verificador si, en cualquier equipo con Python 3; el modelo no aplica.
- Opciones de despliegue: clonacion del repositorio y ejecucion de los scripts de verificacion; el motor sAGI se integra via la skill `/sagi` en el entorno de agente correspondiente. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Criterio | SAVANTE (PYTHAI) | Modelo de pesos abiertos tipico | Framework de agentes tipico |
|---|---|---|---|
| Naturaleza | Charter y persona sin pesos | Red neuronal con pesos | Orquestacion de LLM existente |
| Parametros | Sin pesos | Miles de millones | No aplica |
| Contexto | Depende del modelo anfitrion | Fijo por modelo | Depende del LLM |
| Verificacion de integridad | SHA-256 sobre 83 archivos y verificador offline | No estandarizada | Rara vez incluida |
| Licencia | MIT | Variable | Variable |
| Disponibilidad | Repositorio HF y canon en GitHub | Pesos en HF | Repositorios GitHub |

No se dispone de datos de rendimiento para comparar con alternativas concretas; la comparativa es estructural, no de calidad de inferencia.

## Limitaciones y advertencias

- No es un modelo: no genera texto, codigo ni respuestas por si mismo; toda capacidad depende del modelo anfitrion no fijado.
- El mirror puede quedar obsoleto: si difiere del canon, prevalece el canon, y esta copia se considera desactualizada hasta refrescarse.
- El mirror es un unico commit aplastado, por lo que el verificador no puede resolver el commit localizador del manifiesto (`4aee1b1`) ni releer el manifiesto de la generacion 9 para confirmar el linaje; lo declara en lugar de asumirlo.
- La comprobacion 5 (md5 de `savante.persona` contra su mirror en mindX) no puede realizarla ningun tercero porque el repositorio mindX es privado.
- Un veredicto APPROVE del verificador demuestra la vinculacion de archivos al ledger, no quien emitio ningun veredicto ni nada on-chain.
- El artefacto grafico se incorporo con `--image` y se registro por sha256, no se fijo.
- Riesgo de alucinacion y sesgos: no evaluables sin un modelo subyacente concreto; el charter mitiga la especulacion mediante la declaracion obligatoria de incognitas, pero no la elimina.
- Licencia MIT permite uso comercial, pero no se documentan garantias ni soporte.
- No hay idiomas declarados; el comportamiento linguistico dependera del modelo anfitrion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PYTHAI/SAVANTE
- Canon autoritativo: https://github.com/cryptoAGI/savante
- Motor sAGI: https://github.com/cryptoAGI/sagi
- Space publico: https://huggingface.co/spaces/PYTHAI/savante
- Space alternativo: https://huggingface.co/spaces/Gregory-L/Savante
- Repositorio mindX (privado): https://github.com/AgenticPlace/mindX
