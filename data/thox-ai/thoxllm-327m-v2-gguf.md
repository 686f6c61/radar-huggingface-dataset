# Thox-ai/ThoxLLM-327M-v2-GGUF

## Resumen

ThoxLLM-327M-v2-GGUF es la distribucion en formato GGUF de ThoxLLM-327M-v2, un modelo de lenguaje de 327 millones de parametros entrenado desde cero por Thox-ai (THOX.ai LLC). Se trata de un modelo base (no instruct) pensado para generacion de texto en dispositivos de borde ("edge") dentro del ecosistema propietario de la compania (ThoxOS, MeshStack). Esta publicacion concreta no aporta pesos nuevos: ofrece builds k-quant del modelo original para su uso con llama.cpp, Ollama y LM Studio.

La relevancia de esta ficha es acotada: el modelo es pequeno (324.162.560 parametros reales segun safetensors), esta entrenado solo en ingles y no cuenta con resultados de evaluacion publicados (la propia model card indica que no hay resultado GATE49 disponible). Su interes practico radica en el tamano reducido de los ficheros (entre 0,24 GB y 0,61 GB) y en que cabe en cualquier dispositivo con 4 GB de RAM, lo que lo hace apto para pruebas de inferencia local en hardware muy limitado.

No se dispone de informacion sobre arquitectura interna detallada, longitud de contexto, composicion del corpus de entrenamiento ni proceso de alineacion. La model card remite al repositorio principal del modelo base como "model card of record", pero los datos alli contenidos no forman parte de la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (inferido de la pipeline text-generation; no se detalla en la model card) |
| Parametros totales | 324.162.560 (327M nominales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q2_K, Q3_K_M, Q4_K_M, Q5_K_M (solo k-quants; Q4_0 y Q8_0 no disponibles porque el tamano intermedio no es divisible por 32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de identificarlo como modelo de lenguaje de 327M entrenado "from scratch" (sin modelo base externo) dentro de la linea de investigacion de modelos pequenos de THOX. No se especifican numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea alguna innovacion como atencion lineal o decodificacion especulativa. El unico detalle tecnico relevante es que el tamano intermedio no es divisible por 32, lo que impide generar cuantizaciones legacy Q4_0 y Q8_0 y limita los builds a la familia k-quant.

Tampoco se publican datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones de codigo o matematicas) ni sobre el proceso de alineacion. No hay mencion a RLHF, DPO ni SFT; de hecho, el modelo se distribuye explicitamente como base (no instruct) y la model card advierte que debe usarse con prompts de completado plano, no con formato de chat. No se ha publicado ningun resultado de evaluacion GATE49 para este modelo.

## Capacidades

- Generacion de texto por completado (modelo base, no instruct): no responde a instrucciones en formato conversacional sin adaptacion previa.
- Razonamiento y conocimiento factual limitados por el tamano (327M), con fiabilidad baja en tareas que requieren varios pasos.
- Capacidad multilingue practicamente inexistente: entrenado principalmente en ingles, con calidad inferior en otros idiomas segun la propia model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Ejecutable en llama.cpp, Ollama y LM Studio mediante los builds GGUF publicados.

## Casos de uso

- Pruebas de inferencia local en hardware minimo: con el build Q4_K_M (0,28 GB) se puede validar un pipeline de generacion en un equipo con 4 GB de RAM o en dispositivos de la familia THOX (ThoxAir, ThoxMini, ThoxClip, ThoxUltra), util para desarrollo y prototipado.
- Completado de texto acotado dentro de ThoxOS: el modelo encaja como generador de continuaciones cortas en flujos internos del ecosistema THOX, siempre detras de los guardrails de la plataforma.
- Baseline de investigacion en modelos pequenos: sirve como referencia "from scratch" de 327M para comparar tecnicas de entrenamiento o de cuantizacion en un rango de tamano poco cubierto por modelos abiertos.
- Evaluacion de cuantizaciones k-quant: al publicar F16, Q2_K, Q3_K_M, Q4_K_M y Q5_K_M del mismo modelo, permite medir la degradacion de calidad por nivel de cuantizacion en un modelo diminuto.
- Pruebas de integracion con Ollama y LM Studio: el repositorio incluye un Modelfile y el comando `ollama run hf.co/Thox-ai/ThoxLLM-327M-v2-GGUF:Q4_K_M`, lo que facilita incorporarlo a entornos de prueba locales.
- Generacion de texto en dispositivos con memoria muy restringida: el build Q2_K (0,24 GB) permite experimentar con generacion en el limite de memoria, aunque la model card lo califica como "experimento de tamano, no build de calidad".
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes ni tareas de alto riesgo: la model card excluye explicitamente el uso medico, legal, financiero o de seguridad critica sin revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica literalmente que no hay resultado GATE49 publicado para este modelo.

## Requisitos de hardware

- VRAM/RAM estimada: entre 0,24 GB (Q2_K) y 0,61 GB (F16) solo para los pesos; el consumo real anade el contexto y el overhead del runtime.
- Cabe en cualquier GPU de consumo: el build F16 (0,61 GB) entra en tarjetas con 2 GB o mas; los builds cuantizados son aun mas ligeros.
- Dispositivos THOX: todos los builds caben en ThoxAir (presupuesto de 2 GB para modelos), ThoxMini y ThoxClip (7 GB), ThoxUltra (10 GB) y en ThoxKey ejecutando en el host con 4 GB o mas de RAM.
- Despliegue: llama.cpp (`llama-cli`), Ollama y LM Studio; no se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. No se han publicado mediciones en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ThoxLLM-327M-v2-GGUF | 324M | no disponible | en | Apache-2.0 | GGUF (F16, Q2_K-Q5_K_M) | Base, from scratch, sin benchmarks publicados |
| Modelos comparables de ~300M | no disponible | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas concretas en la informacion proporcionada |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Modelo base de 327M: razonamiento y fiabilidad factual limitados; hay que verificar cualquier respuesta importante.
- No es un asistente alineado en seguridad salvo que se despliegue detras de los guardrails de THOX.
- Las cuantizaciones de baja precision degradan mas la calidad; Q2_K se describe como experimento de tamano, no como build de calidad.
- Sesgos y comportamiento reflejan un corpus mayoritariamente en ingles; la calidad en otros idiomas es inferior.
- Solo admite prompts de completado; no debe usarse con formato de chat sin un ajuste previo.
- Uso fuera de alcance: decisiones medicas, legales, financieras o de seguridad critica sin revision humana, y control no supervisado de dispositivos fisicos sin paso de confirmacion.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se distribuye "tal cual".
- El repositorio no incluye resultados de evaluacion, lo que impide estimar su calidad objetiva antes de desplegarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Thox-ai/ThoxLLM-327M-v2-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxLLM-327M-v2
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Sitio de THOX: https://www.thox.ai
