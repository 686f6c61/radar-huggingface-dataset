# Xylolabs/Muse-Glimmer-1.5-30B-Strata

## Resumen

Muse-Glimmer-1.5-30B-Strata es una cuantizacion de 3 bits de los pesos originales de meta-models/Muse-Glimmer-1.5-30B (un modelo de 30.000 millones de parametros de generacion de texto) publicada por Xylolabs. La particularidad de esta version es su formato Strata, disenado especificamente para ejecutarse en cuatro chips Tenstorrent Blackhole mediante el runtime tt-strata y la herramienta tt-model. El repositorio ocupa 22,9 GB y los pesos calibrados ofrecen una divergencia KL media de 0,053 respecto a los pesos originales, con una tasa de coincidencia Top-1 del 91,1%.

El modelo resuelve un problema muy concreto: ejecutar un modelo de 30B en hardware no convencional (aceleradores Tenstorrent en configuracion TP4-EP4) sin depender de GPUs NVIDIA. La relevancia de la publicacion radica en la combinacion de cuantizacion calibrada a 3 bits (fitted sobre 224 fragmentos de 2.048 tokens fuera del conjunto de test) con un formato de pesos optimizado para las unidades Tensix de Blackhole.

El alcance declarado es restringido: solo texto, un unico usuario concurrente y un presupuesto total de 4.096 tokens que engloba prompt y respuesta. No es una version general-purpose del modelo base, sino un artefacto de despliegue concreto para TT-QuietBox 2 (P300x2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 30B; la model card no detalla la arquitectura interna) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens en total (prompt + respuesta) |
| Tipos de cuantizacion | 3 bits calibrada (formato Strata, GPTQ sobre cuantizacion de precision bfloat) |
| Idiomas soportados | no disponible (los benchmarks se midieron sobre prosa en ingles) |
| Licencia | Apache-2.0, con la politica de uso de Meta (USAGE_POLICY.md) |
| Formato de pesos | Strata (formato propio de Xylolabs para chips Tenstorrent); tamano de repositorio 22,9 GB |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de transformer, numero de capas, atencion, datos de entrenamiento o metodos de alineacion como RLHF o DPO). Lo que si se documenta es el proceso de cuantizacion: los codigos Strata se ajustaron sobre 224 piezas de 2.048 tokens que no forman parte del conjunto de test, y la evaluacion de la divergencia KL se realizo en 180 posiciones con 272 a 496 tokens de prefijo.

El flujo de despliegue utiliza tt-strata v0.1.6 y el runtime tt-model-manager de Tenstorrent, con paralelismo de tensor y de expertos en configuracion TP4-EP4 sobre cuatro chips Blackhole. La model card tambien menciona MTP (multi-token prediction) como opcion desactivada en las mediciones.

## Capacidades

- Generacion de texto en modo conversacional (pipeline `text-generation`, tag `conversational`).
- Inferencia en un solo usuario con presupuesto de 4.096 tokens compartidos entre prompt y respuesta.
- Cuantizacion calibrada conservando alta fidelidad respecto al modelo original (KL media 0,053; Top-1 91,1%).
- Despliegue mediante tt-model con servidor local en puerto configurable (`tt-model serve`) y comprobacion de salud integrada.
- Soporte de herramientas de agente para la puesta en marcha (el prompt de quickstart de la model card para agentes de codigo).
- No se documentan capacidades de tool calling, function calling, vision, audio, razonamiento multietapa ni modo de pensamiento.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar un modelo de 30B en cuatro chips Blackhole sin GPU NVIDIA, usando tt-model-manager y el paquete tt-model de Xylolabs. Es el escenario para el que se ha publicado el artefacto.
- Prototipos de investigacion en aceleradores alternativos: evaluar el rendimiento y la fidelidad de una cuantizacion de 3 bits en hardware Tensix antes de comprometerse con un pipeline de produccion.
- Banco de pruebas de eficiencia energetica: con 191,6 W totales y 11,75 J/token, es util para analisis de consumo en escenarios de un solo usuario.
- Asistentes de texto en entornos de un unico inquilino: aprovechando los 4.096 tokens de contexto total, sirve para tareas cortas de pregunta-respuesta o reescritura.
- Validacion de fidelidad de cuantizacion: comparar la salida frente al modelo base en WikiText, chat y conjunto held-out usando la tabla publicada de KL.
- Control de calidad en conversaciones cortas en ingles: los benchmarks de prosa en ingles muestran la mejor calidad relativa (KL 0,030 en chat).

## Benchmarks y rendimiento

Datos de la model card (medidos en los chips, KL mas baja es mejor; Top-1 es la tasa de coincidencia de token principal):

| Pesos | Tamano | KL WikiText | KL chat | KL held-out | KL media (rango 95%) | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Calibrados, 3 bits | 22,9 GB | 0,070 | 0,030 | 0,058 | 0,053 (0,027 a 0,087) | 91,1% |

Rendimiento medido en TT-QuietBox 2 (P300x2), un usuario, MTP desactivado, boost de CPU anfitrion desactivado, prosa en ingles, tt-strata v0.1.6:

| Prompt (tokens) | Respuesta (tokens) | TTFT | Velocidad de prompt | Generacion | Potencia | J/token | Memoria por chip |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 512 | 128 | 2,51 s | 203,7 tok/s | 16,31 tok/s | 191,6 W | 11,75 | 6,12 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: TT-QuietBox 2 (P300x2), cuatro chips Tenstorrent Blackhole en configuracion TP4-EP4.
- Memoria por chip: 6,12 GiB segun la medicion de la model card; tamano total de los pesos 22,9 GB.
- Consumo: 180 W por chip segun la nota de entorno, 191,6 W totales medidos en la ejecucion.
- No hay datos de ejecucion en GPU (A100, H100, RTX 4090 ni consumer GPU): el formato Strata esta orientado a Tensix y no se documenta compatibilidad con llama.cpp, vLLM (mas alla del tag de repositorio), Ollama ni TGI.
- Motor de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`) y la pila tt-strata v0.1.6.
- Latencia: TTFT de 2,51 s con prompt de 512 tokens; throughput de generacion 16,31 tok/s y de prompt 203,7 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad / notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Strata | 30B | 4.096 tokens totales | Strata, 3 bits | Apache-2.0 + politica de uso de Meta | Repo de 22,9 GB; TT-QuietBox 2 (4 Blackhole); 16,31 tok/s |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | pesos originales | no disponible en la informacion proporcionada | Modelo base del que procede la cuantizacion |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de otros fabricantes ni sobre variantes cuantizadas del mismo modelo base para hacer una comparacion numerica.

## Limitaciones y advertencias

- Alcance muy reducido: solo texto, un unico usuario y 4.096 tokens de contexto total (prompt mas respuesta), insuficiente para conversaciones largas o documentos extensos.
- Cuantizacion de 3 bits: la divergencia KL media es 0,053 con un rango del 95% de 0,027 a 0,087, lo que implica degradacion no nula respecto a los pesos originales, especialmente fuera del dominio de calibracion.
- Los benchmarks de calidad y velocidad se midieron en prosa en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- No hay datos sobre sesgos, alucinacion ni evaluaciones de seguridad del modelo cuantizado; la model card remite a la politica de uso de Meta.
- Compatibilidad limitada a hardware Tenstorrent Blackhole y a la pila software tt-model/tt-strata; no se documenta soporte en GPUs convencionales.
- Proyecto comunitario independiente, sin afiliacion ni patrocinio de Tenstorrent Inc., segun la propia model card.
- Repositorio muy reciente (creado el 2026-12-29) con 4 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion de terceros.
- Los tag de repositorio incluyen `vllm`, pero la model card solo documenta el flujo con tt-model; conviene verificar si el soporte de vLLM es real antes de planificar un despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Strata
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paquete de despliegue tt-model: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Strata-tt-model
- Repositorio de cuantizacion Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager de Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- BENCHMARKS.md (referenciado en la model card, ruta relativa del repositorio): no disponible como URL directa en la informacion proporcionada
