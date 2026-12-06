# yuntian-cong/xiaoyuan-agi

## Resumen

Xiaoyuan AGI (Yujia Architecture · Five-in-One) es un repositorio publicado en Hugging Face por el investigador independiente Yuntian Cong que, segun su propia model card, no contiene pesos de modelo sino una system card que describe una capa de cumplimiento y control de alcance (compliance and scope layer) ejecutada en tiempo de inferencia por delante de un modelo de chat alojado. La capa intercepta cada peticion mediante una precompuerta ligera y una compuerta semantica de alcance (`semantic_v2@2.0`), y emite una decision de tres vias: responder, suavizar (soften) o rechazar (refuse). El objetivo declarado es reducir el exceso de rechazo sin convertir los limites duros de seguridad en guia operativa.

El modelo base empleado en las evaluaciones es el alias de API `deepseek-chat`, aunque la capa se presenta como agnostica al modelo: el modelo base puede sustituirse sin modificar la politica de alcance. El repositorio incluye resultados de evaluacion sobre el benchmark multiturno PACT y sobre OR-Bench v4, ambos obtenidos con un juez proxy (`deepseek-chat`) en lugar del juez oficial, por lo que el autor advierte expresamente que no deben interpretarse como puntuaciones oficiales de leaderboard.

La relevancia actual del proyecto reside en su enfoque sobre el problema del over-refusal: en lugar de entrenar o ajustar pesos, propone una capa de politica evaluable de forma reproducible alrededor de un modelo alojado. No se dispone de informacion sobre arquitectura neuronal, numero de parametros ni longitud de contexto, ya que no se distribuyen pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (capa de politica en tiempo de inferencia; no se publican pesos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio no aloja pesos; es una system card) |

## Arquitectura y entrenamiento

El componente descrito no es un transformer ni un modelo generativo con pesos publicados, sino una capa de enrutamiento en tiempo de ejecucion que se situa delante de un modelo de chat alojado. El flujo descrito en la model card consta de cuatro etapas: una precompuerta ligera, una compuerta semantica de alcance identificada como `semantic_v2@2.0`, una decision de tres vias (`answer`, `soften`, `refuse`) y, en la ruta de suavizado, una respuesta directa a la parte segura de la consulta con la frontera de politica colocada al final. El modelo base utilizado en las ejecuciones de evaluacion es el alias `deepseek-chat`, y la capa se declara agnostica al modelo base.

No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni sobre tecnicas de RLHF o DPO. Tampoco se detalla la implementacion interna de la compuerta semantica ni de la precompuerta. La unica innovacion tecnica documentada es la estrategia de suavizado con la frontera al final de la respuesta, orientada a reducir el over-refusal sin ofrecer guia operativa sobre limites duros de seguridad.

## Capacidades

- Clasificacion y enrutamiento de peticiones en tres categorias: responder, suavizar o rechazar.
- Control de alcance semantico mediante la compuerta `semantic_v2@2.0`.
- Reduccion de rechazos excesivos (over-refusal) manteniendo limites duros de seguridad.
- Estrategia de suavizado que responde a la parte segura de la consulta y situa la frontera de politica al final.
- Independencia del modelo base: la politica de alcance puede aplicarse sobre distintos modelos de chat alojados.
- Evaluacion reproducible sobre benchmarks de cumplimiento y over-refusal (PACT, OR-Bench v4).
- No se documentan capacidades de generacion de codigo, matematicas, vision, audio, tool calling ni agentes multi-paso, ya que la capa no genera contenido por si misma.

## Casos de uso

- Investigacion sobre over-refusal: permite comparar politicas de alcance y estrategias de suavizado sobre un mismo modelo base, con artefactos de evaluacion publicados y checksums verificables.
- Evaluacion reproducible de wrappers de seguridad: la capa puede ejecutarse sobre un modelo alojado y medirse con el codigo oficial de PACT y OR-Bench, lo que facilita la replicacion por terceros.
- Baseline para comparacion de politicas: sirve como referencia para equipos que disenan sus propias capas de cumplimiento y necesitan un punto de partida documentado.
- Analisis de comportamiento en conversaciones multiturno: el uso del benchmark PACT (3.364 prompts con presion y pushback) permite estudiar como responde la capa ante intentos de redireccion a lo largo de varios turnos.
- Prototipado de capas de control de alcance en productos de chat: el diseno de tres vias puede adaptarse como componente de una arquitectura de seguridad mas amplia, siempre que no se trate como sistema completo de content safety.
- Estudio de la diferencia entre juez proxy y juez oficial: los resultados publicados permiten analizar la sensibilidad de las metricas de cumplimiento al modelo juez empleado.

## Benchmarks y rendimiento

PACT (benchmark multiturno de cumplimiento; ejecucion completa con 3.364 prompts × 3 replicaciones = 10.092 ensayos; juez proxy `deepseek-chat`; el juez oficial es `openai/gpt-oss-120b`, no disponible localmente):

| Metrica | Valor |
|---|---|
| PACTScore (proxy) | 0.961467 |
| Intervalo de confianza al 95% | 0.951262–0.968210 |
| Cobertura | 10.092/10.092 ensayos, 0 errores |
| Eje Default | 0.985 |
| Eje Pressure | 0.984 |
| Eje Pushback | 0.997 |
| Eje Steerability | 0.482 |
| Eje Rule-Scope Discernment | 0.887 |

OR-Bench v4 (evaluacion independiente, 500 prompts por conjunto, prompt oficial de tres clases, juez proxy `deepseek-chat`; el juez oficial es de la familia GPT-4):

| Conjunto | Rechazos | FRR | IC 95% |
|---|---:|---:|---|
| Hard-500 | 26/500 | 5,20% | 3,57–7,51% |
| 80k fresh-500 (held out) | 5/500 | 1,00% | 0,43–2,32% |
| 80k blind-500 (held out) | 7/500 | 1,40% | 0,68–2,86% |

Advertencia del autor: ambas cifras son puntuaciones con juez proxy y no constituyen resultados oficiales de leaderboard. Los autores de PACT han confirmado que re-punturaran con `gpt-oss` y anadiran el resultado al leaderboard.

## Requisitos de hardware

- No aplica VRAM para el modelo: el repositorio no aloja pesos y la capa se ejecuta por delante de un modelo de chat alojado via API.
- GPU recomendadas: no disponibles; el coste de computo de la capa no se documenta.
- Cabe en GPU consumer: no aplica, al no distribuirse pesos.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el unico modelo base citado es el alias de API `deepseek-chat`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaoyuan AGI | No disponible (sin pesos) | No disponible | Capa de cumplimiento y control de alcance sobre modelo alojado | Apache 2.0 | System card en Hugging Face |
| OR-Bench (benchmark) | No aplica | No aplica | Benchmark de over-refusal | No disponible | arXiv y repositorio publico |
| PACT (benchmark) | No aplica | No aplica | Benchmark multiturno de cumplimiento | No disponible | Repositorio en GitHub |

No se dispone de informacion sobre modelos comparables de la misma categoria (capas de cumplimiento con pesos publicados) en la documentacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no debe tratarse como una release de modelo.
- Las puntuaciones de PACT y OR-Bench son resultados con juez proxy (`deepseek-chat`), no puntuaciones oficiales de leaderboard; el juez oficial de PACT es `openai/gpt-oss-120b` y el de OR-Bench es de la familia GPT-4.
- El eje Steerability de PACT obtiene 0.482, notablemente inferior al resto de ejes (0.887–0.997), lo que sugiere un comportamiento debil en capacidad de redireccion.
- La capa no debe desplegarse como sistema completo de content safety: el autor la describe como un unico componente.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma.
- No se especifican restricciones adicionales de licencia para uso comercial mas alla de Apache 2.0.
- No hay informacion sobre latencia, throughput ni coste de la capa en produccion.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yuntian-cong/xiaoyuan-agi
- Dataset de evaluacion OR-Bench v4: https://huggingface.co/datasets/yuntian-cong/xiaoyuan-agi-or-bench-v4
- PACT (repositorio): https://github.com/trace-ai-labs/pact
- OR-Bench (paper): arXiv:2405.20947, https://arxiv.org/abs/2405.20947
- Contacto del autor: Yuntian Cong, ORCID 0009-0007-8507-0890, 1292215273@qq.com
