# unifiedenergy11/SymbioteAI

## Resumen

SymbioteAI (`v1.0`) es un sistema experimental de cognicion artificial multi-especie desarrollado por James Jackson (`unifiedenergy11`). No es un modelo fundacional entrenado desde cero, sino un paquete ligero de sockets sensoriales, nucleos congelados y MPUs OOD que orquesta tres modelos base congelados de arquitecturas distintas: un Qwen4-35B-A3B-Q4_K_M (MoE, 55.5B), un Qwen2.5-1.5B-Instruct (dense GQA, 1.54B) y un Mamba-130m-hf (SSM puro sin atencion, 129M).

El problema que aborda es el del "AI teaching AI": la barrera del profesor unidireccional y el colapso de modelo cuando las alucinaciones del profesor contaminan los pesos del estudiante. La propuesta es interconectar las tres especies congeladas mediante un bus de organos compartido (nucleos algebraicos y un interprete Python auditado por AST), sin modificar los pesos base de ninguno de los hosts.

Es relevante por su enfoque poco convencional: el paquete pesa unos 87.5 MB, no duplica los shards de los modelos base (que sumarian unos 30.64 GiB) y publica resultados declarados en BBH y CRUXEval-I. La informacion disponible proviene exclusivamente de la model card del autor y no ha sido verificada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema multi-especie sobre tres hosts congelados: MoE (Qwen4-35B-A3B), dense GQA (Qwen2.5-1.5B) y SSM puro (Mamba-130M) |
| Parametros totales | 55.5B (AI-A) + 1.54B (AI-B) + 129M (AI-C); el paquete distribuido no incluye los pesos base |
| Parametros activos | No disponible (AI-A es MoE segun la model card, sin detalle de activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M mencionado para el host AI-A; no se detallan otras |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch); 28 sockets y nucleos verificados; tamano del repo 0.1 GB |

## Arquitectura y entrenamiento

SymbioteAI combina tres especies neuronales congeladas de escalas muy distintas (55.5B, 1.54B y 129M, con ratios de 36x y 427x entre ellas) conectadas por un bus compartido de "organos" que incluye nucleos algebraicos y un organo 16 consistente en una VM Python auditada por AST. Cada host mantiene sus pesos intactos: la model card afirma `0` ediciones en los pesos base y un KL de chat de `0.000000 bits` sobre el vocabulario completo.

El entrenamiento descrito es un co-entrenamiento bidireccional sin etiquetas humanas (`A -> B,C -> A`), con un "Anti-Collapse Referee" que rechazo `54/180 (30.0%)` de parafrasis defectuosas del host de 55.5B antes de entrenar, y un filtro de consenso entre especies (`Qwen 1.5B == Mamba 130M`) que acepto `247/320 (77.2%)` historias sin etiqueta con una precision de auditoria offline declarada del `98.79%`. Se menciona un esquema de soft-KL inverso con `lam=0.7` (Ocyroe) frente a etiquetas duras (`lam=0.0`). La model card declara cero fuga de benchmarks (`0/6,511` en BBH oficial de Google y `0/800` en CRUXEval de Meta AI). No se especifican tokens de entrenamiento ni composicion detallada del dataset.

## Capacidades

- Generacion de texto y razonamiento en ingles mediante los tres hosts congelados.
- Razonamiento algebraico y de sentido comun evaluado en BBH (27 tareas) sin tokens de cadena de pensamiento (`0` CoT tokens declarados).
- Ejecucion y evaluacion de codigo Python a traves del organo 16 (VM Python auditada por AST), evaluado en CRUXEval-I.
- Borrador paralelo de arbol con `K=8` candidatos (Ocyroe) sobre el host de 1.5B.
- Votacion por desacuerdo entre especies para escalar consultas al host mayor.
- Auditoria cruzada entre especies con `CoreDiff = 0.0` declarado y alarma inmunitaria sin etiquetas.
- Filtrado OOD (MPU) con `0.71%` de falsos positivos declarados y bypass automatico de slots fragiles (Law 19C).
- No se mencionan tool calling, function calling, vision, audio ni modo thinking nativo; las etiquetas think no aparecen en la informacion disponible.

## Casos de uso

- Orquestacion de razonamiento multi-modelo en local: usar el host de 1.5B como borrador de arbol `K=8` y escalar solo los casos dudosos al host de 55.5B, reduciendo llamadas al modelo grande (la model card declara `-33.0%` de llamadas en CRUXEval-I con `+11.0 pp` de precision).
- Evaluacion de codigo Python en sandbox: el organo 16 permite ejecutar y verificar candidatos generados por los hosts sin salir del entorno controlado, util en pipelines de generacion de codigo con verificacion automatica.
- Auditoria de alucinaciones en produccion: el filtro de consenso entre especies (Qwen 1.5B y Mamba 130M) puede usarse como capa de rechazo previo a servir respuestas de un modelo mayor.
- Investigacion en co-entrenamiento sin etiquetas: el esquema `A -> B,C -> A` con referee anti-colapso sirve como banco de pruebas para estudiar destilacion bidireccional y colapso de modelo.
- Deteccion de entradas fuera de distribucion: los MPU OOD con `0.71%` de FP declarados pueden integrarse como guardrail en pipelines de inferencia.
- Prototipado de arquitecturas hibridas SSM/Transformer: al combinar Mamba-130M con hosts transformer congelados, permite comparar comportamiento entre familias arquitectonicas con el mismo bus de organos.
- Experimentos de bajo coste en memoria: el paquete de ~87.5 MB mas los hosts referenciados permite montar el sistema sin duplicar 30.64 GiB de shards.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Sistema | CoT tokens | BBH 27/27 macro | CRUXEval-I (N=100) |
|---|---|---|---|
| Mamba-130M + NCPU-1.0 solo | 0 | 46.52% | no disponible |
| Qwen4-55.5B base directo | 0 | 57.26% | 46.0% (1-shot) |
| Qwen2.5-1.5B + NCPU-1.0 solo | 0 | 58.00% | 17.0% (K<=4) |
| Qwen4-55.5B Think-256 solo | 170.5 | 63.70% | no disponible |
| Qwen4-55.5B + NCPU-1.0 solo | 0 | 70.44% | 73.0% (K<=4) |
| SymbioteAI v1.0 triad acoplada | 0 | 75.93% | 84.0% |

Otros datos declarados: `object_counting` pasa de 58% (1.5B), 60% (Mamba), 60% (55.5B directo) y 70% (55.5B organo) a 76.0% en la triad acoplada, con 62 escalados y 16 errores rescatados. En co-entrenamiento, el host de 55.5B pasa de 45.0% a 86.7% en Wild-60 y de 89.60% a 100.00% en `web_of_lies` (250 casos), con KL de chat `0.000000b`.

## Requisitos de hardware

- El paquete distribuido ocupa ~87.5 MB, pero la inferencia real requiere cargar los hosts referenciados: Qwen4-35B-A3B-Q4_K_M (~30.64 GiB de shards en total segun la model card), Qwen2.5-1.5B-Instruct y Mamba-130m-hf.
- VRAM estimada: no disponible de forma explicita; el host mayor en Q4_K_M requiere del orden de decenas de GB, por lo que no cabe en GPUs consumer de gama media.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del host mayor, se orienta a A100/H100 o configuraciones multi-GPU.
- Los hosts de 1.5B y 130M si caben en GPUs consumer (por ejemplo RTX 4090) de forma individual.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la libreria declarada es PyTorch.
- Latencia y throughput: no disponibles; la model card cita `238.8s` para el arbol `K=8` del host de 1.5B en CRUXEval-I.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BBH (declarado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SymbioteAI v1.0 | 55.5B + 1.54B + 129M (hosts congelados) | no disponible | 75.93% (0 CoT) | MIT | HF: unifiedenergy11/SymbioteAI |
| Qwen4-55.5B base solo | 55.5B (MoE) | no disponible | 57.26% directo / 63.70% Think-256 | no disponible en esta ficha | referenciado por el autor |
| Qwen2.5-1.5B-Instruct | 1.54B | no disponible | 58.00% con NCPU-1.0 | no disponible en esta ficha | HF: Qwen/Qwen2.5-1.5B-Instruct |
| Mamba-130m-hf | 129M | no disponible | 46.52% con NCPU-1.0 | no disponible en esta ficha | HF: state-spaces/mamba-130m-hf |

La comparativa directa con modelos de proposito general no esta disponible; los unicos puntos de referencia son los propios hosts congelados que el sistema orquesta.

## Limitaciones y advertencias

- Los resultados provienen unicamente de la model card del autor, sin verificacion independiente; deben tratarse con cautela.
- El sistema depende de hosts externos referenciados (Qwen4-35B-A3B-Q4_K_M, Qwen2.5-1.5B-Instruct, Mamba-130m-hf) cuyos pesos no se incluyen en el paquete; sin ellos el repo de 0.1 GB no es funcional por si solo.
- Solo soporta ingles (`en`).
- No se documentan longitudes de contexto, tipos de cuantizacion completos ni requisitos de hardware detallados.
- El host mayor aparece como `Qwen4-35B-A3B-Q4_K_M`, nomenclatura que no corresponde a un modelo publico identificable; conviene verificar su procedencia antes de uso en produccion.
- Riesgo de alucinacion: la propia model card describe mecanismos anti-colapso y filtros OOD, lo que sugiere que el autor reconoce este riesgo en el sistema; no se cuantifica la tasa de alucinacion en uso general.
- No se mencionan soporte de tool calling, agentes, vision ni audio; no asumir estas capacidades.
- Licencia MIT declarada, permisiva para uso comercial, pero la cadena de licencias de los hosts referenciados debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no demostrados.

## Enlaces

- Hugging Face: https://huggingface.co/unifiedenergy11/SymbioteAI
- Host companion: https://huggingface.co/unifiedenergy11/CORTEX
- Monografia del autor: https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/symbiotic-artificial-cognition.html
- Perfil del autor en X: https://x.com/unifiedenergy11
- Host Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Host Mamba-130m-hf: https://huggingface.co/state-spaces/mamba-130m-hf
