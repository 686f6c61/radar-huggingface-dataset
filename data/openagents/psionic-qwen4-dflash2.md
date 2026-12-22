# OpenAgents/psionic-qwen4-dflash2

## Resumen

Psionic Qwen 4 DFlash2 es un modelo borrador (drafter) de decodificacion especulativa desarrollado por OpenAgents, disenado para acelerar la inferencia del modelo objetivo Psionic Qwen 4 Abliterated (PQ4A), un modelo de 35B de parametros totales con arquitectura MoE (35B-A3B). No es un modelo generativo autonomo: es un componente auxiliar de 395.158.784 parametros que propone bloques de tokens candidatos que luego se verifican contra el LM head completo del modelo objetivo.

El drafter emplea una arquitectura de 5 capas con difusion de bloques en paralelo (block-diffusion), configurada con B=8 y K=7, y se ha destilado mediante Soft-KL de vocabulario completo (V=248.320) sobre 5.620 trazas de codigo on-policy disjuntas (TypeScript/Effect v4, Coax, C11, CUDA y git-diff unificado, aproximadamente 1,91M de tokens). Su relevancia radica en que ofrece aceleracion medible en cargas de codigo con paridad greedy exacta (0 deriva de tokens), lo que lo hace atractivo para pipelines de generacion de codigo en produccion donde la fidelidad del resultado es critica.

El modelo se publica bajo licencia Apache 2.0, en formato safetensors, con un tamano de repositorio de 0,8 GB, y esta pensado para integrarse en los proyectos Psionic Code y Psionic de OpenAgents.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion speculative drafter, 5 capas, configuracion B=8, K=7 |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (no es MoE; el modelo objetivo si lo es) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo objetivo usa Q4_K_M en las mediciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en difusion de bloques en paralelo, con 5 capas y 395.158.784 parametros. Genera bloques de tokens candidatos que se verifican de forma intercalada (`ctl -> cand -> ctl`) contra el LM head completo del modelo objetivo PQ4A, que tiene un vocabulario de 248.320 tokens. La verificacion se realiza con el vocabulario completo del modelo objetivo, lo que garantiza paridad greedy exacta (0 deriva de tokens en modo greedy).

El entrenamiento se llevo a cabo mediante destilacion con Soft-KL de vocabulario completo sobre 5.620 trazas de codigo on-policy disjuntas, que cubren TypeScript con Effect v4, Coax, C11, CUDA y git-diff unificado, sumando aproximadamente 1,91M de tokens. El modelo base declarado es RadixArk/Qwen4-35B-A3B-Dflash2, y el modelo objetivo sobre el que se destila es OpenAgents/psionic-qwen4-abliterated. La innovacion principal es la combinacion de difusion de bloques en paralelo con verificacion intercalada de control y candidato, que permite acelerar la generacion sin sacrificar la fidelidad del resultado.

## Capacidades

- Generacion de codigo asistida por decodificacion especulativa: acelera la produccion de tokens del modelo objetivo PQ4A en tareas de codigo.
- Soporte para TypeScript con Effect v4, Coax, C11, CUDA y parches git-diff unificados, segun las trazas de entrenamiento.
- Verificacion con paridad greedy exacta: cada bloque borrador se valida contra el LM head completo de 248.320 tokens del modelo objetivo.
- Aceleracion en cargas agenticas con etiquetas think y parches unificados.
- Aceleracion en llamadas a herramientas estrictas (strict tool call).
- No es un modelo autonomo: no genera texto por si solo sin el modelo objetivo PQ4A.

## Casos de uso

- Generacion de codigo TypeScript/Effect v4 en produccion: el drafter acelera la generacion de codigo del modelo objetivo PQ4A con una mejora medida del +58,08% en tok/s (de 238,55 a 377,16 tok/s) y paridad greedy exacta, adecuado para pipelines de generacion de codigo donde la fidelidad es critica.
- Refactorizacion de codigo C11 en sistemas: con una mejora del +8,96% en tok/s (de 392,44 a 427,59 tok/s), el drafter acelera tareas de refactorizacion de codigo de sistemas con el modelo objetivo.
- Edicion de codigo con Coax (#authority y #test): mejora del +10,05% en tok/s (de 269,22 a 296,28 tok/s), util para flujos de trabajo que combinan autoridad y pruebas en Coax.
- Agentes de codigo con razonamiento y parches unificados: mejora del +2,58% en tok/s (de 204,66 a 209,93 tok/s) en cargas agenticas con etiquetas think y parches git-diff, adecuado para agentes que razonan y aplican cambios.
- Llamadas a herramientas estrictas: mejora del +0,91% en tok/s (de 547,80 a 552,79 tok/s) en escenarios de strict tool call, para pipelines que requieren invocaciones de herramientas con formato estricto.
- Reduccion de latencia en produccion: la latencia P50 de turno completo se reduce un 21,72% (de 1.058,84 a 828,91 ms), lo que mejora la experiencia de usuario en aplicaciones interactivas de codigo.
- Integracion en Psionic Code y Psionic: el drafter esta disenado para integrarse en estos proyectos de OpenAgents como componente de aceleracion de inferencia.

## Benchmarks y rendimiento

Mediciones del autor en 6 oleadas serializadas `ctl_pre -> cand -> ctl_post` (108 turnos cronometrados tras descartar calentamientos, temperatura 0, `CUDA_DISABLE_PTX_JIT=1`) contra `ggml-org/Qwen4-35B-A3B-Q4_K_M` + `OpenAgents/psionic-qwen4-abliterated` (v35_L11_24) en NVIDIA RTX PRO 6000 Blackwell (sm_120):

| Carga de trabajo | Base RadixArk DFlash2 (ctl P50) | OpenAgents dflash2 (cand P50) | Mejora vs max(ctl) | Paridad greedy |
|---|---|---|---|---|
| TypeScript + Effect v4 (code_ts_effect) | 238,55 / 238,59 tok/s | 377,16 tok/s | +58,08% | 100% exacta |
| Coax #authority + #test (code_coax_auth) | 269,22 / 269,21 tok/s | 296,28 tok/s | +10,05% | 100% exacta |
| C11 Systems Code (code_c_refactor) | 392,44 / 392,44 tok/s | 427,59 tok/s | +8,96% | 100% exacta |
| Agentic think + Unified Diff (agentic_think_patch) | 204,66 / 204,66 tok/s | 209,93 tok/s | +2,58% | 100% exacta |
| Strict Multi-Tool Call (strict_tool_call) | 547,80 / 547,76 tok/s | 552,79 tok/s | +0,91% | 100% exacta |
| Mediana de casos (rep P50) | 256,20 / 256,18 tok/s | 336,74 tok/s | +31,44% | 100% exacta |
| Media de suite (rep P50) | 316,00 / 315,96 tok/s | 350,55 tok/s | +10,93% | 100% exacta |
| Latencia P50 de turno (e2e_ms) | 1.058,84 / 1.058,87 ms | 828,91 ms | -21,72% | no aplica |

## Requisitos de hardware

- VRAM para el drafter: el repositorio ocupa 0,8 GB en safetensors, por lo que el drafter cabe en cualquier GPU consumer moderna; el requisito dominante es el modelo objetivo PQ4A de 35B.
- GPU recomendadas: las mediciones se realizaron en NVIDIA RTX PRO 6000 Blackwell (sm_120); no se han publicado mediciones en otras GPU.
- Cabe en GPU consumer: el drafter si; el modelo objetivo de 35B en Q4_K_M requiere VRAM considerable y no se especifica en la informacion disponible.
- Opciones de despliegue: el drafter se integra en los proyectos Psionic Code y Psionic de OpenAgents; no se especifican otros motores de despliegue (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: segun las mediciones del autor, la latencia P50 de turno es de 828,91 ms y el throughput medio de suite es de 350,55 tok/s con el drafter, frente a 316,00 tok/s sin el.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenAgents/psionic-qwen4-dflash2 | 395.158.784 (drafter) | no disponible | Mediana de suite 336,74 tok/s; +31,44% vs base | apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | Base de comparacion (256,20 tok/s mediana de suite) | no disponible | Hugging Face |
| OpenAgents/psionic-qwen4-abliterated | 35B-A3B (modelo objetivo) | no disponible | Modelo objetivo verificado por el drafter | no disponible | Hugging Face |

La comparativa se limita a los modelos relacionados declarados en la model card; no se dispone de datos de otros drafters de decodificacion especulativa comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo PQ4A para generar texto; no puede usarse de forma independiente.
- Las mediciones de rendimiento son del autor y se limitan a una unica GPU (NVIDIA RTX PRO 6000 Blackwell) y a cargas de codigo especificas; no se han publicado resultados en otras GPU ni en otras tareas.
- La paridad greedy exacta se declara en modo greedy (temperatura 0); el comportamiento con muestreo no greedy no se detalla en la informacion disponible.
- El entrenamiento se centro en trazas de codigo (TypeScript/Effect v4, Coax, C11, CUDA, git-diff); no se especifica su comportamiento en otros dominios o idiomas naturales.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto del drafter.
- La licencia Apache 2.0 permite uso comercial, pero el modelo objetivo y el modelo base tienen licencias no especificadas en la informacion disponible, lo que debe verificarse antes de un despliegue en produccion.
- El modelo tiene 29 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/OpenAgents/psionic-qwen4-dflash2
- Modelo objetivo: https://huggingface.co/OpenAgents/psionic-qwen4-abliterated
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Psionic Code: https://github.com/OpenAgentsInc/openagents
- Repositorio Psionic: https://github.com/OpenAgentsInc/psionic
