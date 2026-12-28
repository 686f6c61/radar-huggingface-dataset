# nokkela-ai/Neutrino-2-Draft

## Resumen

Neutrino-2-Draft es una cabeza de decodificacion especulativa (speculative decoding head) de 131 MB disenada para acelerar la inferencia de FermionResearch/Neutrino-2. No es un modelo generativo autonomo, sino un componente auxiliar que propone varios tokens candidatos por paso y deja que el modelo objetivo los verifique, manteniendo la salida identica en decodificacion voraz y por muestreo.

El desarrollo corre a cargo de FermionResearch; esta ficha corresponde a un fork independiente publicado por Nokkela.AI (nokkela-ai/Neutrino-2-Draft) el 28 de diciembre de 2026, con el mismo contenido de pesos y la misma licencia. Su relevancia practica es inmediata para despliegues en Apple Silicon: en un MacBook Air M5 de 16 GB sin ventilador el modelo base pasa de 50,3 tok/s a 102,1 tok/s sostenidos, con picos de hasta 150 tok/s, y mantiene el consumo de memoria en 6,3 a 6,5 GB incluso con 131K tokens de contexto.

Segun la model card, el repositorio ocupa 0,4 GB e incluye tres ficheros de pesos: dos variantes para Apple silicon (fermion-research 0.3.23+ y 0.3.22 o anterior) y una para GPUs NVIDIA (fermion-research 0.3.25+). El paquete `fermion-research` descarga y verifica la cabeza de forma automatica en la primera ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de decodificacion especulativa para verificar contra Neutrino-2 (arquitectura interna del cabezal no disponible) |
| Parametros totales | No disponible (tamano de fichero de 131 MB; parametros exactos no publicados) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | Actua hasta 32.768 tokens; por encima de ese umbral se desactiva y la sesion continua con Neutrino-2 (hasta 131K) |
| Tipos de cuantizacion | No disponible (pesos propietarios en formato `.weights`) |
| Idiomas soportados | No disponible |
| Licencia | Fermion Community License 1.1 (`fermion-community-license-1.1`) |
| Formato de pesos | `.weights` propietario: `neutrino-2-draft-mac-v4.weights`, `neutrino-2-draft-mac.weights`, `neutrino-2-draft-server.weights` |

## Arquitectura y entrenamiento

La cabeza se integra como mecanismo de propuesta en un bucle de decodificacion especulativa: genera borradores de hasta `M=16` tokens que Neutrino-2 verifica antes de aceptarlos. Segun la model card, la verificacion es sin perdida (lossless) para todas las longitudes de borrador (`M=1..16`), de modo que la salida no cambia bajo decodificacion voraz ni por muestreo frente a ejecutar Neutrino-2 sin la cabeza. La aceptacion media reportada es de 3,27 tokens por paso en ejecuciones reales.

No se publican detalles del entrenamiento de la cabeza (datos, tokens, composicion, uso de RLHF/DPO), ni del backbone de Neutrino-2 al que referencia. La unica innovacion tecnica documentada es operativa: por encima de 32.768 tokens de contexto la cabeza se aparta para no penalizar la memoria, lo que permite sostener sesiones de 131K tokens en 6,3 a 6,5 GB de RAM. Hay variantes especificas por plataforma: Apple silicon (dos compilaciones segun la version de `fermion-research`) y NVIDIA GPUs, esta ultima limitada a una conversacion simultanea.

## Capacidades

- Aceleracion de la generacion de texto de Neutrino-2 mediante decodificacion especulativa con verificacion del modelo objetivo.
- Salida equivalente a la del modelo base sin la cabeza, tanto en decodificacion voraz como por muestreo.
- Gestion automatica del umbral de contexto: se aparta por encima de 32.768 tokens para preservar el presupuesto de memoria.
- Compatible con sesiones de contexto largo (hasta 131K tokens en Neutrino-2) sin incremento apreciable de RAM.
- Soporte para salida estructurada, matematicas y decoding con Fermion-KV a 32K en los benchmarks publicados de la model card.
- Soporte de plataforma dual: Apple silicon (M-series) y NVIDIA GPUs (modo servidor, una conversacion cada vez).
- No se documentan capacidades de vision, audio, tool calling ni agentes; dependen exclusivamente de lo que ofrezca Neutrino-2.
- No se documentan capacidades multilingues en la model card.

## Casos de uso

- Aceleracion local en portatiles Apple Silicon: en un MacBook Air M5 de 16 GB el modelo base pasa de 50,3 a 102,1 tok/s, lo que hace viable generar respuestas largas en interactivo sin necesidad de GPU dedicada.
- Generacion de salida estructurada en produccion: la model card mide 102,1 tok/s en tareas de structured output, escenario habitual en extraccion de datos y validacion de JSON donde la latencia por factura importa.
- Inferencia matematica interactiva: con 80,5 tok/s en tareas de matematicas, permite bucles de razonamiento largos sin el corte perceptible de 50 tok/s.
- Sesiones de contexto extenso con presupuesto de memoria fijo: al apartarse la cabeza por encima de 32.768 tokens, un pipeline que mezcla preguntas cortas y resumenes largos mantiene 6,3-6,5 GB de RAM con ventanas de 131K.
- Despliegue servidor en GPU NVIDIA: la variante `neutrino-2-draft-server.weights` esta pensada para `fermion-research` 0.3.25+ en modo de una conversacion a la vez, util en servicios internos con baja concurrencia.
- Evaluacion y benchmarking reproducible: la integracion en el CLI `fermion chat` con la opcion `--no-spec` permite comparar salida y rendimiento con y sin cabeza sobre el mismo prompt, lo que sirve para auditorias de latencia regresiva en CI.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre MacBook Air M5 (16 GB, sin ventilador) con Neutrino-2:

| Tarea en MacBook Air M5 | Con la cabeza (tok/s) |
|---|---:|
| Salida estructurada | 102,1 |
| Salida estructurada, Fermion-KV a 32K | 98,9 |
| Matematicas | 80,5 |
| Sin la cabeza (Neutrino-2 solo) | 50,3 |

Datos adicionales: picos de hasta 150 tok/s, aceptacion media de 3,27 tokens por paso y verificacion sin perdida en `M=1..16`. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: la cabeza ocupa 131 MB adicionales; con Neutrino-2 y 131K tokens la sesion se mantiene en 6,3 a 6,5 GB de RAM.
- Apple silicon: variante `neutrino-2-draft-mac-v4.weights` para `fermion-research` 0.3.23 o posterior y `neutrino-2-draft-mac.weights` para 0.3.22 o anterior; validado en MacBook Air M5 de 16 GB sin ventilador.
- GPU NVIDIA: variante `neutrino-2-draft-server.weights` para `fermion-research` 0.3.25 o posterior, con una conversacion simultanea.
- Cabe en hardware consumer: si, incluido un MacBook Air M5 de 16 GB; no se especifican modelos de GPU consumer NVIDIA soportados.
- Despliegue: CLI `fermion chat neutrino-2` (cabeza activa) y `--no-spec` para desactivarla; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 102,1 tok/s en salida estructurada, 80,5 tok/s en matematicas y 98,9 tok/s con Fermion-KV a 32K sobre M5; no se publican datos de throughput por lote ni de latencia en GPU NVIDIA.

## Comparativa con modelos similares

| Modelo / mecanismo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Neutrino-2-Draft (esta ficha) | 131 MB de pesos | Actua hasta 32.768 tokens | 102,1 tok/s en M5 frente a 50,3 tok/s sin cabeza | Fermion Community License 1.1 | Hugging Face, package `fermion-research` |
| Neutrino-2 (modelo base) | No disponible | Hasta 131K | 50,3 tok/s en M5 sin cabeza | No disponible en esta ficha | Hugging Face (FermionResearch) |
| Cabezas especulativas de otros proveedores | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de otras cabezas de decodificacion especulativa en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin Neutrino-2 no genera texto util; cualquier despliegue debe emparejarlo con la version compatible de `fermion-research` (`0.3.23+` en Apple silicon, `0.3.25+` en servidor NVIDIA).
- Desactivacion automatica a partir de 32.768 tokens de contexto: en sesiones largas se pierde la aceleracion, aunque se conserva la ventana completa de 131K y el presupuesto de memoria.
- La variante de servidor NVIDIA admite una unica conversacion a la vez, lo que limita su uso en servicios concurrentes.
- Licencia restrictiva: gratuita para investigacion, educacion y uso personal, y para organizaciones con menos de 1M USD de ingresos y menos de 1M USD de financiacion levantada; por encima de esos umbrales se requiere licencia comercial.
- No se documentan sesgos, idiomas soportados ni evaluaciones de seguridad en la model card; riesgos de alucinacion inheritidos de Neutrino-2 y no cuantificados.
- Al ser un fork de Nokkela.AI, hay que verificar la procedencia y las actualizaciones respecto al repositorio original de FermionResearch antes de desplegarlo en produccion.
- No hay informacion sobre cuantizaciones alternativas ni herramientas de inferencia fuera del ecosistema `fermion`, lo que reduce la portabilidad.

## Enlaces

- Hugging Face (fork): https://huggingface.co/nokkela-ai/Neutrino-2-Draft
- Repositorio original de la cabeza: https://huggingface.co/FermionResearch/Neutrino-2-Draft
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2
- Licencia comercial y despliegue: https://www.fermionresearch.com/deploy
- Banner del fork: https://raw.githubusercontent.com/NokkelaAI/nokkela-huggingface-fork-banner/main/nokkela-fork-banner.svg
