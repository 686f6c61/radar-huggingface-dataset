# SpookyK/intact-jepa-cqb-m4a5

## Resumen

`SpookyK/intact-jepa-cqb-m4a5` es un paquete de cabezas de control tactico en formato ONNX desarrollado por SpookyK (Kyler Bergman) para simulacion de combate en espacios cerrados (CQB, Close Quarters Battle) a nivel de escuadra. No es un modelo de lenguaje: es un sistema de planificacion contrafactual basado en JEPA (Joint Embedding Predictive Architecture) para modelos del mundo, entrenado con aprendizaje por refuerzo (AWR, Advantage-Weighted Regression) sobre un contrato de observacion de 124 dimensiones y un chunk de accion de 4 pasos.

El modelo resuelve el control en tiempo real de hasta 8 operadores de infanteria (roles Rifleman y Breacher) a 5 Hz, con una latencia de 2,42 ms por lote en CPU (Opset 15). La innovacion principal es el mecanismo de busqueda latente con K = 12 rollouts contrafactuales que, segun la model card, mejora la tasa de victoria en +13,5 puntos porcentuales frente a la misma red neuronal sin busqueda (test de McNemar emparejado, p = 0,009335 sobre n = 200 semillas).

Es relevante ahora porque demuestra que la planificacion con modelos del mundo puede ejecutarse en hardware de borde (edge-AI) con presupuestos de latencia de milisegundos, sin depender de LLM orquestadores como los usados en hitos anteriores del mismo proyecto (Milestone 3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint Embedding Predictive Architecture) con cabezas de politica multi-cabeza y critic de modelo del mundo; busqueda contrafactual K = 12 |
| Parametros totales | No disponible (el artefacto ONNX pesa 4.355.864 bytes; el numero de parametros no se declara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia de texto; la observacion es un vector de 124 dimensiones y el contexto de accion previa es de 20 dimensiones) |
| Tipos de cuantizacion | No disponible (pesos en float32 segun el contrato de entrada) |
| Idiomas soportados | Ingles (etiqueta `en`; el modelo no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (Opset 15) |

## Arquitectura y entrenamiento

El sistema se compone de tres artefactos ONNX derivados de un mismo linaje: `infantry_cqb_head.onnx` (Gen 3v2 Guarded Champion, con rollout contrafactual K = 12 activado y self-play de RL v2), `infantry_cqb_head_m4a5_reflex.onnx` (ablacion reflex con pesos identicos pero k = 0, sin busqueda) e `infantry_cqb_head_m4a4.onnx` (Gen 0, padre entrenado con Behavior Cloning mas DAgger antes de RL v2). La entrada es un vector `obs_t` de 124 dimensiones (106 dimensiones base egocentricas de trinchera, cobertura, 4 de amenaza y 3 de aliados, mas 18 dimensiones CQB que incluyen municion de reserva, estado y progreso de recarga, oclusion y vectores de humo, peligro y mecha de granada, pistas de trazadoras con ruido de +-12 grados y +-7 metros, ratios de municion de humo y granada, rol de breacher e intenciones de utilidad de blackboard), junto con `goal_obs_t` (124 dimensiones) y `prev_action_t` (20 dimensiones, contexto de ejecucion de los 4 pasos anteriores).

La salida consta de 9 tensores que cubren 12 candidatos por lote y 4 pasos: offsets de waypoint escalados a 4,0 metros, logits binarios de `snap_nearest_cover`, logits de postura (stand, crouch, prone), de disparo (hold, aimed, suppress), de objetivo (slots 0..3 o none), de recarga, de utilidad (none, throw_smoke, throw_frag), de ancla de utilidad (6 categorias) y una puntuacion `cand_scores` que combina el critic del modelo del mundo con el desplazamiento hacia el objetivo, tras aplicar mascaras de rol y municion de Opset 15. El entrenamiento combina Behavior Cloning y DAgger como arranque en caliente (Gen 0) seguido de RL v2 con self-play y AWR. La innovacion destacable es la busqueda latente de K = 12 rollouts contrafactuales que reordena los candidatos: en las semillas discordantes, el 8,06% de las transiciones anulan objetivos no fijados (21,9% fijados frente a 51,8% de linea base), principalmente con limites de flanqueo lateral (52,6%), humo de Breacher (16,5%) y granadas de Breacher (12,0%), lo que produce 2,85 veces mas presion enemiga a corto horizonte (+0,342 frente a +0,120).

## Capacidades

- Control tactico multiagente de hasta 8 unidades de infanteria en un solo pase de lote en CPU cada 200 ms (5 Hz).
- Planificacion contrafactual con K = 12 rollouts latentes y seleccion por argmax sobre `cand_scores` (modo Guarded) o candidato 0 (modo Reflex).
- Seleccion de waypoints con offsets de hasta 4,0 metros, postura (de pie, agachado, tumbado) y modo de disparo (espera, apuntado, supresion).
- Gestion de recursos: recarga, granadas de humo y fragmentacion, con anclas de utilidad para amenazas, cruce de humo y humo defensivo.
- Razonamiento bajo incertidumbre con pistas ruidosas de trazadoras (+-12 grados, +-7 metros) y oclusion por humo.
- Especializacion por rol: Rifleman (rol 0) y Breacher (rol 1), con mascaras de rol y municion.
- Integracion con Unity Sentis y despliegue en edge-AI mediante ONNX Runtime.
- No soporta lenguaje natural, vision ni tool calling: es un controlador de politica, no un modelo generativo.

## Casos de uso

- Simulacion de entrenamiento militar en Unity: el modelo controla escuadras de 8 operadores a 5 Hz dentro de Unity Sentis, permitiendo entrenar o evaluar doctrinas CQB sin un orquestador LLM y con latencia de 2,42 ms por lote.
- Control en tiempo real en hardware de borde: al ejecutarse en CPU con ONNX Runtime y presupuesto de 200 ms por ciclo, es adecuado para robots o agentes simulados con computo limitado donde no cabe un modelo grande.
- Evaluacion de politicas tacticas: el contrato `data_contract_m4_cqb.json` y el resumen sellado `m4a5_eval_summary.json` permiten reproducir comparativas con n = 200 semillas y tests de McNemar emparejados.
- Investigacion en modelos del mundo: la ablacion Guarded frente a Reflex con pesos identicos sirve para medir el valor marginal de la busqueda latente (K = 12) frente a la politica pura, con un salto medido de +13,5 pp.
- Generacion de datos sinteticos de combate: el modo Guarded produce trayectorias con mayor uso de humo (4,61% frente a 0,00% en Reflex) y presion enemiga, utiles para entrenar o validar politicas derivadas.
- Prototipado de IA tactica para videojuegos: la arquitectura de 12 candidatos por paso y 4 pasos por chunk encaja en NPCs de escuadra que deben cubrirse, flanquear y gestionar municion sin scripting manual.
- Analisis de preservacion de fuerza: la evaluacion especifica de Force Preservation (n = 40, 52,5% de victorias) permite estudiar el equilibrio entre agresividad y supervivencia en escenarios de baja intensidad.

## Benchmarks y rendimiento

Resultados sellados de la model card (semillas 9000..9199 y 9200..9239, 0 NaN, 0 bajas por fuego amigo):

| Brazo (semillas, n) | V-E-E (T0/T1, Fisher p) | Tasa de victoria (IC 95% Wilson) | p exacta | Dif. de bajas (+- EE) | Impactos (apuntados) vs. rival | Cobertura % | Sobrecarga % | CPU media / p95 (ms) |
|---|---|---|---|---|---|---|---|---|
| Gen 3v2 Guarded vs. Scripted (9000..9199, 200) | 122-77-1 (65/57, 0,3102) | 61,0% [54,1%, 67,5%] | 0,0017 | -0,50 +- 0,23 | 5.590 (9.976) vs. 5.320 | 53,69% | 4,61% | 2,416 / 3,023 |
| Gen 3v2 Reflex vs. Scripted (9000..9199, 200) | 95-105-0 (45/50, 0,5712) | 47,5% [40,7%, 54,4%] | 0,5246 | -0,66 +- 0,24 | 5.301 (9.469) vs. 5.637 | 55,85% | 0,00% | 2,418 / 3,049 |
| Gen 0 (m4a4) vs. Scripted (9000..9199, 200) | 105-95-0 (60/45, 0,0472) | 52,5% [45,6%, 59,3%] | 0,5246 | -0,16 +- 0,23 | 5.483 (9.606) vs. 5.530 | 54,50% | 8,09% | 2,280 / 2,874 |
| Gen 3v2 Guarded vs. Gen 0 H2H (9000..9199, 200) | 113-86-1 (57/56, 1,0000) | 56,5% [49,6%, 63,2%] | 0,0650 | -0,21 +- 0,25 | 5.593 (9.528) vs. 5.316 | 55,45% | 4,26% | 2,419 / 3,201 |
| Gen 3v2 Force Preservation (9200..9239, 40) | 21-19-0 (11/10, 1,0000) | 52,5% [37,5%, 67,1%] | 0,8746 | -0,07 +- 0,37 | 898 (1.043) vs. 794 | 48,25% | 4,52% | 2,397 / 2,962 |

Test de McNemar emparejado por semilla (Gen 3v2 Guarded frente a Gen 3v2 Reflex, n = 200 semillas identicas): 64 victorias solo de Guarded frente a 37 solo de Reflex, p exacta bilateral = 0,009335.

## Requisitos de hardware

- VRAM estimada: no disponible; los artefactos ONNX pesan 4,36 MB (Gen 3v2) y 4,25 MB (Gen 0), por lo que la huella de memoria es minima y cabe en cualquier GPU o incluso en CPU.
- GPU recomendadas: no se especifican; el despliegue de referencia usa `CPUExecutionProvider` de ONNX Runtime.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer, aunque no se publican mediciones en GPU.
- Opciones de despliegue: ONNX Runtime (CPU), Unity Sentis (integracion declarada en las etiquetas), y cualquier runtime compatible con ONNX Opset 15.
- Latencia y throughput: 2,416 ms de media y 3,023 ms p95 por lote de 8 unidades en CPU (Gen 3v2 Guarded); 2,418 / 3,049 ms en Reflex; 2,280 / 2,874 ms en Gen 0. Equivale a 5 Hz con amplio margen sobre el presupuesto de 200 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SpookyK/intact-jepa-cqb-m4a5 (Gen 3v2 Guarded) | JEPA + busqueda contrafactual K = 12 | No disponible (ONNX de 4,36 MB) | Vector de 124 dims, lote de 8 | 61,0% de victorias vs. Scripted (n = 200) | Apache 2.0 | Hugging Face, ONNX |
| SpookyK/intact-jepa-cqb-m4a5 (Gen 3v2 Reflex) | JEPA sin busqueda (k = 0) | Identicos al anterior | Identico | 47,5% de victorias vs. Scripted (n = 200) | Apache 2.0 | Incluido en el mismo repo |
| SpookyK/intact-jepa-cqb-m4a5 (Gen 0 / m4a4) | BC + DAgger, padre | No disponible (ONNX de 4,25 MB) | Identico | 52,5% de victorias vs. Scripted (n = 200) | Apache 2.0 | Incluido en el mismo repo |
| SpookyK/tactical-gemma4-e2b-m33 | Orquestador SLM (Milestone 3) | No disponible en esta ficha | No disponible | No disponible | No disponible | Hugging Face |
| SpookyK/tactical-qwen3b-m32 | Orquestador SLM (Milestone 3) | No disponible en esta ficha | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los orquestadores de Milestone 3 en la informacion proporcionada, por lo que la comparativa con ellos se limita a su rol funcional (orquestacion de alto nivel frente a control reflejo a 5 Hz).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos; el modelo esta especializado en un dominio muy acotado (CQB tactico con dos roles) y no generaliza fuera de ese contrato.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el critic del modelo del mundo puede puntuar mal candidatos en estados fuera de distribucion; la model card no reporta analisis de OOD.
- Limitaciones de contexto e idioma: la observacion es fija de 124 dimensiones y el contexto de accion de 20 dimensiones; no procesa texto ni otros idiomas distintos del ingles de sus etiquetas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y aviso de cambios; no se declaran restricciones adicionales.
- Caveats para produccion: el rendimiento se mide solo en CPU con `CPUExecutionProvider` y en el simulador del autor; el repo figura con 0 descargas y 0 likes, y el tamano declarado es 0,0 GB pese a que los artefactos suman varios megabytes. La tasa de victoria de 61,0% frente a Scripted tiene un IC del 95% de [54,1%, 67,5%], y la comparativa Guarded frente a Gen 0 H2H no alcanza significacion estadistica (p = 0,0650). La evaluacion de Force Preservation usa solo n = 40, con IC amplio [37,5%, 67,1%]. No hay datos de latencia en GPU ni de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/SpookyK/intact-jepa-cqb-m4a5
- Field Report (Post #3): https://kylerbergman.com/blog/intact-jepa-milestone-4a5
- Repositorio de reproducibilidad (tag m4a5-v1): https://github.com/Kyler-dev/intact-jepa-showcase
- Orquestador previo (Milestone 3): https://huggingface.co/SpookyK/tactical-gemma4-e2b-m33
- Orquestador previo (Milestone 3): https://huggingface.co/SpookyK/tactical-qwen3b-m32
