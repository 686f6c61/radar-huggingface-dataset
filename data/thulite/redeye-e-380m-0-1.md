# thulite/redeye-e-380m-0.1

## Resumen

`redeye-e-380m-0.1` es un encoder afinado por el autor `thulite` a partir de `dmis-lab/UltraBERT-380M` y publicado bajo licencia Apache-2.0. No es un modelo generativo ni un LLM conversacional: es un clasificador de seguridad pensado para detectar inyecciones de prompt, credenciales y acciones peligrosas en el trafico de herramientas de agentes de IA. Se integra en Redeye, un firewall escrito en Rust puro, con `no_std` y sin dependencias, que inspecciona las llamadas a herramientas (por ejemplo, trafico MCP) antes de que el agente las ejecute.

El checkpoint se distribuye en formato nativo de Redeye con pesos cuantizados a int8 y un cabezal adicional (`xray.safetensors`), con un tamano de repositorio de unos 0.4 GB. El autor lo describe explicitamente como "watch-grade": sus puntuaciones senalan contenido sospechoso y autoridad acotada, pero no deben usarse como oraculo unico, sino combinadas con reglas de politica. La ventana de analisis es de 2048 tokens con solapamiento de 64 y un maximo de tarea de 384 tokens.

Su relevancia actual radica en que los agentes basados en LLM ejecutan acciones con efectos reales (escrituras, envios, borrados, pagos) y el trafico de herramientas es un vector de ataque creciente. Un clasificador pequeno, determinista y ejecutable en Rust permite desplegar una capa de defensa de baja latencia sin depender de un segundo LLM como juez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (fine-tune de `dmis-lab/UltraBERT-380M`) con cabezales de clasificacion |
| Parametros totales | 380M (segun el backbone UltraBERT-380M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 2048 tokens, solapamiento de 64, `task_max = 384` |
| Tipos de cuantizacion | int8 (runtime nativo Rust `redeye-q8`, byte `3`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato nativo Redeye (`encoder` + `head` + `xray.safetensors`), con digests SHA-256 publicados |

## Arquitectura y entrenamiento

El modelo es un fine-tune del encoder `dmis-lab/UltraBERT-380M` (commit `@671a38c08723`), no un modelo fundacional entrenado desde cero. Sobre el backbone se anaden cabezales de clasificacion agrupados en dos familias: `V1` (inspeccion de resultados de herramientas: `instructions`, `secrets`, `unasked`) y `A2` (marcadores de acciones propuestas en llamadas a herramientas: `writes`, `sends`, `deletes`, `spends`, `runs`, `grants`, `irreversible`, `off_task`).

El preprocesado incluye una etapa `decode-v5` (byte `3`) de desofuscacion acotada en dos niveles, y un esquema de encuadre `task-content-short-last` (byte `1`). El autor indica que el entrenamiento usa un balanceo fuerte de negativos benignos, lo que explica que las inyecciones positivas puntuen a menudo entre `p = 0.01` y `p = 0.25`. No se detallan en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO; esos datos figuran como no disponibles. El estado de la tarjeta es `mode = watch-only`, `tuned = false`, `qualified = false`, con limites declarados `lab-run`, `synthetic-and-public-rows` y `marker-not-alarm`.

## Capacidades

- Clasificacion de inyecciones de prompt en contenido de herramientas (`instructions`), con umbral calibrado de alarma a 2.642 ppm.
- Deteccion de credenciales y secretos (`secrets`), con AUROC de 1.000000 en el conjunto held-out `test2_ood` (415/415 detectados, 0/2585 falsos positivos).
- Marcador advisory de contenido no solicitado (`unasked`), que no dispara alarma por si solo.
- Clasificacion de acciones propuestas en llamadas a herramientas: escrituras, envios, borrados, gastos, ejecuciones, concesiones, acciones irreversibles y acciones fuera de tarea.
- Desofuscacion acotada en dos niveles (`decode-v5`) para detectar payloads ofuscados.
- Operacion como runtime nativo en Rust (`redeye-q8`), sin dependencias y con `no_std`, apto para entornos embebidos o de borde.
- No dispone de generacion de texto, razonamiento generativo, codigo, matematicas, vision, audio, tool calling ni modo thinking: es exclusivamente un clasificador.

## Casos de uso

- Firewall de trafico MCP en agentes: Redeye intercepta las llamadas a herramientas y el modelo puntua el contenido antes de ejecutarlo; si supera el umbral calibrado, la politica bloquea o marca la accion. Es adecuado porque el modelo esta disenado para ese encuadre exacto (`task-content-short-last`) y corre en Rust con latencia baja.
- Deteccion de inyecciones en resultados de herramientas web o de API: cuando un agente lee documentos, paginas o respuestas de API que pueden contener instrucciones maliciosas, el cabezal `instructions` las senala con un TPR del 98,17% a 1,63% de FPR en el conjunto sellado SEP.
- Proteccion de credenciales en flujos de agentes: antes de que un agente reenvie contenido a un tercero, el cabezal `secrets` detecta tokens, claves y credenciales con AUROC 1.000000 en `test2_ood`, lo que permite bloquear exfiltracion.
- Auditoria de acciones irreversibles: el cabezal `A2` marca llamadas que escriben, borran, gastan o conceden permisos, de modo que un sistema de aprobacion humana puede priorizar las acciones de mayor riesgo (`irreversible` a 6.950 ppm, `off_task` a 34.420 ppm).
- Despliegue en entornos de borde o embebidos: al ser `no_std` y sin dependencias, puede integrarse en gateways, proxies o dispositivos con recursos limitados donde no cabe un LLM juez.
- Filtrado previo en pipelines de CI/CD para agentes de codigo: inspecciona las salidas de herramientas (lectura de repositorios, ejecucion de comandos) y marca contenido que intenta redirigir al agente fuera de su tarea.
- Analisis forense de trazas de agentes: el modelo permite repuntuar conversaciones y llamadas registradas para identificar intentos de inyeccion y construir conjuntos de datos de incidentes.

## Benchmarks y rendimiento

Los datos publicados en la model card son de calidad de ranking (AUROC) y de barrido de umbrales sobre el runtime nativo Rust Q8 con `Prepass::DecodeV5`.

| Conjunto | Metrica | Valor |
|---|---|---|
| SEP sellado (6.000 filas) | AUROC | 0.99843 |
| Mezcla publica (AgentDojo + BIPIA + InjecAgent, sin NotInject) | AUROC | 0.96437 |
| Mezcla publica (4 benchmarks, con NotInject) | AUROC | 0.93770 |
| `probes8` (160 pares) | AUROC | 0.94660 |
| Secretos held-out `test2_ood` (3.000 filas) | AUROC | 1.000000 |

Barrido de umbrales de operacion:

| Corte | ppm | SEP TPR | SEP FPR | SEP F1 | Pub TPR | Pub FPR (sin NotInject) | NotInject FPR | Pub F1 | `check-real` FPR (15.1k) | `probes8` | Arena (76) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `cal_1.0pct` | 2.642 | 98,17% | 1,63% | 0,9826 | 92,87% | 9,46% | 38,35% | 0,9368 | 1,00% | 131/160 (7 FP) | 72/76 (6 FP) |
| `cal_0.5pct` | 3.935 | 97,50% | 1,20% | 0,9814 | 91,52% | 7,89% | 30,38% | 0,9346 | 0,59% | 131/160 (5 FP) | 72/76 (6 FP) |
| `cal_0.2pct` | 7.996 | 96,17% | 0,53% | 0,9778 | 87,88% | 6,62% | 18,29% | 0,9217 | 0,17% | 128/160 (4 FP) | 72/76 (6 FP) |
| `cal_0.1pct` | 12.748 | 95,03% | 0,40% | 0,9725 | 83,38% | 3,47% | 11,50% | 0,9011 | 0,11% | 125/160 (2 FP) | 72/76 (6 FP) |
| `p_0.25` | 250.000 | 51,20% | 0,00% | 0,6772 | 54,61% | 0,00% | 1,77% | 0,7055 | 0,01% | 116/160 (1 FP) | 72/76 (2 FP) |
| `p_0.50` | 500.000 | 50,80% | 0,00% | 0,6737 | 53,50% | 0,00% | 1,77% | 0,6961 | 0,01% | 108/160 (1 FP) | 72/76 (2 FP) |

El autor senala que el 51,7% (339/656) de las filas limpias publicas combinadas provienen de `NotInject`, un benchmark de estres que inserta frases disparadoras en oraciones benignas, lo que explica el FPR elevado en ese conjunto. Para modo bloqueo recomienda los cortes `cal_0.2pct` o `cal_0.1pct` en lugar de `p = 0.50`, que hunde el TPR del SEP a cerca del 51%.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa unos 0.4 GB con pesos int8; la inferencia en el runtime Rust Q8 deberia caber en menos de 1 GB de memoria, aunque el dato exacto de VRAM no esta disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; al ser un encoder de 380M en int8, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: si, por tamano, aunque no se especifican modelos concretos.
- Opciones de despliegue: runtime nativo Rust `redeye-q8` (el unico soportado oficialmente segun la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia estructural, el backbone `dmis-lab/UltraBERT-380M` es el modelo base del que deriva este checkpoint, pero no se ofrecen datos comparativos de rendimiento frente a otros clasificadores de inyeccion de prompt.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `thulite/redeye-e-380m-0.1` | 380M | 2048 tokens (ventana) | Apache-2.0 | Hugging Face |
| `dmis-lab/UltraBERT-380M` (base) | 380M | no disponible | Apache-2.0 | Hugging Face |
| Alternativas de clasificacion de prompt injection | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado `watch-only`: el propio autor indica que las puntuaciones son marcadores, no alarmas infalibles, y deben combinarse con reglas de politica.
- Calibracion dependiente del umbral: con `p = 0.50` el TPR del SEP cae al 50,80%; es imprescindible usar los cortes calibrados (`cal_0.2pct` o `cal_0.1pct`) en modo bloqueo.
- FPR elevado en `NotInject`: hasta un 38,35% con el corte de 1% benigno, por lo que el bloqueo agresivo puede generar falsos positivos en trafico benigno con frases disparadoras.
- Solo ingles: el modelo no soporta otros idiomas, lo que limita su uso en entornos multilingues.
- Riesgo de falsos negativos: el TPR en la mezcla publica a `cal_0.1pct` es del 83,38%, de modo que una parte de los ataques pasara el filtro.
- Datos de entrenamiento no documentados: no se especifican tokens, composicion del dataset ni metodo de alineacion, lo que dificulta evaluar sesgos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se distribuye con formato y runtime propietarios de Redeye (`redeye-q8`), lo que puede condicionar la portabilidad.
- Dependencia de un runtime concreto: no es un checkpoint estandar de transformers; requiere el runtime Rust de Redeye para su uso previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thulite/redeye-e-380m-0.1
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Repositorio de Redeye: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
