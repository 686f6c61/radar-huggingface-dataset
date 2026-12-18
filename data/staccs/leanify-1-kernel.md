# staccs/Leanify-1-Kernel

## Resumen

Leanify-1-Kernel es un "warrant shard" (fragmento de garantía) para Lean 4 desarrollado por el usuario staccs, diseñado para acoplarse a modelos open-weights de Hugging Face sin modificar sus pesos base. Su propuesta es separar la generación de texto (a cargo del modelo anfitrión) de la validación formal de cada paso: el modelo puede seguir hablando con fluidez, pero no puede promocionar una afirmación matemática, lógica o de protocolo si un kernel Lean 4 compilado no la ha tipado en el mismo flujo.

El repositorio combina un shard de circuitos en `model-leanify-circuits.safetensors` (2,51 GB, 242 tensores BF16 y U32/U8) con firmware de kernel RV32IM+Zba (`lk_dyn.elf`, 184.820 bytes). La arquitectura declarada se compila sobre capas de un transformer Qwen3.5 de atención lineal (Gated DeltaNet + SwiGLU) con `hidden_size=1280` y `vocab_size=230336`. El tamaño total del repo es de 5,0 GB y la licencia es MIT.

Su relevancia radica en el enfoque de "verificación insurable": el proponente (el modelo) no es auditable, pero el verificador (kernel Lean 4 compilado, contrastado contra Lean v4.36.0 y nanoda 0.4.17) sí lo es y puede reproducirse sin los pesos que generaron el término. El autor reporta 19.904.894 posiciones de chip comprobadas con 0 errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Shard de kernel Lean 4 compilado sobre capas transformer Qwen3.5 de atención lineal (Gated DeltaNet + SwiGLU); chip RV32IM+Zba (`rv32im_zba_128kb_alloc`) |
| Parametros totales | No disponible (shard de 2.510.318.232 bytes en 242 tensores; el modelo base Qwen3.5 no se distribuye en este repo) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores en BF16 y U32/U8; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model-leanify-circuits.safetensors`) + firmware ELF (`lk_dyn.elf`); exportación Lean 4 3.1.0 NDJSON / LKB v2 |

Datos adicionales del shard: 17 capas, 2.679 dimensiones de IR (compartidas en 1.037 slots), 195 cabezas (128 cabezas RAM en 8 subcapas), 42.014 unidades FFN, 128 KB de RAM (96 KB de memoria de trabajo + 16 KB de pila), 128 KB de DROM y 256 KB de ROM.

## Arquitectura y entrenamiento

El componente principal es un shard de circuitos "weight-resident" que se compila dentro de capas de un transformer Qwen3.5 de atención lineal. Según la model card, cada peso del circuito es un coeficiente exacto multiplicado por una potencia de dos, de modo que nada en el verificador es aprendido. El shard se acompaña de firmware RV32IM+Zba independiente (`lk_dyn.elf`, 184.820 bytes, `entry_pc=0x00040000`, 42.553 palabras de ROM, `drom_dynamic=true`) y de un conjunto de pines criptográficos: SHA-256 del shard (`56f531b0...bf7beb`), del ELF (`9cf9a1a8...df464d`), de la ROM (`09cb0412...be3675`), de la tabla de pines (`4ad67ee9...b7a6f`) y de los digests de 27 builtins (`bdaa2e16...50ca3`).

No se documenta en la información disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). La innovación técnica declarada no es de entrenamiento sino de verificación: el kernel Lean 4 compilado actúa como "notario dentro del forward pass", con doble oráculo contra Lean v4.36.0 (githash `611c117b...`) y nanoda 0.4.17. Se describen cuatro capas de razonamiento: construcción (las frases en prosa nunca son veredicto; las oraciones en las que se confía deben coincidir byte a byte con `canonical(type)` en un ledger de veredictos SHA-256 residente, y `reject(rule, idx)` fuerza reparación o retirada), elección de premisas (las suposiciones quedan fijadas por hash en `derived[S]`; `admitted[S]` es deuda y eliminar `S` rompe la traza; `select_axioms` comprueba consistencia, cobertura de carta y minimalidad, devolviendo `no_pick` en empates), encuadre del problema (las acciones requieren un `Game G` finito explícito con pagos `Rat` exactos, conjuntos de información ocultos, hojas fuera de camino y tupla `(channel, collapse, intensity, enforceability)`; cambiar pagos o ramas rompe `SHA-256(encodeGame(G))`) y criterios de solución (`nash_step` racional exacto compilado con jerarquía `BestReply(tau) < Dominant < PureNash < MixedNash(k)` sobre `Hold`, `Endorse` y `Exercise`, más compuertas de custodia `BIP340` + `permitted(payload)` y `valid_vote`).

## Capacidades

- Verificación formal de pasos matemáticos, lógicos, de protocolo o filosóficos mediante kernel Lean 4 compilado en el mismo flujo de tokens.
- Emisión de veredictos citables (`derived[]` o `derived[S]`) con etiqueta de conjuntos de axiomas con hash; las afirmaciones no verificadas permanecen como tales y no se promocionan por tono.
- Paquetes de axiomas nombrados y hasheados para filosofía, políticas, estatutos y reglas de protocolo.
- Acciones con juicio adjunto: gasto, firma de custodia, gossip de voto y actos de posición game-theoretic requieren un warrant `derived` previo en el mismo flujo; el shard no custodia claves.
- Resolución exacta de juegos finitos con `nash_step` racional (`BestReply`, `Dominant`, `PureNash`, `MixedNash(k)`).
- Compuertas de custodia BIP340 y validación de votos (`valid_vote`).
- Exportación de pruebas en formato Lean 4 3.1.0 NDJSON y framing binario sin pérdida LKB v2.
- No se documentan capacidades de visión, audio, tool calling genérico ni multilingüismo en la información disponible.

## Casos de uso

- Auditoría de cadenas de razonamiento matemático: el shard permite que un modelo anfitrión proponga lemas y que el kernel Lean 4 solo promocione los pasos tipados, de modo que un pipeline de demostración automática puede citar `derived[]` como veredicto en lugar de una salida en prosa.
- Verificación de contratos y protocolos on-chain: con compuertas `permitted(payload)` y `valid_vote`, el shard puede exigir un warrant `derived` previo antes de que un nodo firme una transacción de custodia o emita un voto, reduciendo el riesgo de acciones basadas en texto fluido no verificado.
- Gobernanza y políticas con paquetes de axiomas: estatutos, reglas de protocolo o políticas internas se cargan como conjuntos de axiomas hasheados (`derived[S]`), y cualquier paso que elimine `S` se detecta como traza rota, lo que permite auditar decisiones automatizadas contra la norma declarada.
- Teoría de juegos aplicada a mecanismos: el `nash_step` racional exacto permite evaluar estrategias en juegos finitos con información oculta y hojas fuera de camino, útil para diseñar subastas, mecanismos de consenso o incentivos de protocolo con garantías formales.
- Sistemas de IA "insurables": separar el proponente (modelo open-weights no auditable) del verificador (kernel Lean 4 reproducible sin los pesos) permite contratar seguros sobre el warrant y no sobre la personalidad del modelo, un caso de uso regulatorio y de cumplimiento.
- Reproducibilidad de auditorías: los receipts incluidos (`receipts/chip/`, `receipts/conform/`, `receipts/kernel/`) permiten replicar la comprobación de 19.904.894 posiciones de chip y 407/407 acuerdos con nanoda 0.4.17 sin depender del modelo que generó los términos.
- Investigación en verificación neuro-simbólica: el shard sirve como banco de pruebas para estudiar cómo acoplar un kernel formal a las capas de atención de un transformer sin modificar los pesos base (`0` bits base modificados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). La model card sí reporta resultados de auditoría del verificador, que se recogen a continuación:

| Area de auditoria | Directorio | Resultado verificado |
|---|---|---|
| Replay completo del chip `t1.elf` | `receipts/chip/` | 5.514.052 instrucciones RV32, 56 chunks, 10.633.778 posiciones comprobadas (`fastir, check=True`), `wrong: 0`, `fault: null`, `decls=26 derived=25 admitted=1 rejected=0` |
| Conformidad del kernel | `receipts/conform/` | 407/407 acuerdos `lk` vs nanoda 0.4.17 en `t1` y 6 módulos host Qwencoin (`qwork`, `p4i`, `cartel`, `bis`, `slot`, `bft`), 0 discrepancias |
| Pasos puros del kernel (6.1) | `receipts/kernel/` | Información truncada en la model card proporcionada |
| Total agregado | — | 19.904.894 posiciones de chip comprobadas, 0 erróneas |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el shard de circuitos ocupa 2,51 GB en BF16/U32/U8 y el repo completo 5,0 GB. El modelo base Qwen3.5 sobre el que se compila no se incluye en este repositorio, por lo que su huella de inferencia no se puede estimar con los datos disponibles.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el shard requiere además ejecución del firmware RV32IM+Zba (`lk_dyn.elf`), cuyo entorno de ejecución no se detalla.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La librería declarada es `transformers` y el formato de exportación es Lean 4 3.1.0 NDJSON / LKB v2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (shards de verificación formal acoplados a transformers). Como referencias internas del propio ecosistema se citan el kernel Lean v4.36.0 y nanoda 0.4.17, usados como doble oráculo de conformidad, pero no son modelos comparables en el sentido de alternativas de despliegue.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el diseño lo mitiga parcialmente (la prosa no promociona pasos sin veredicto del kernel), pero el modelo anfitrión sigue pudiendo generar texto libre no verificado; la model card insiste en que "las afirmaciones no comprobadas siguen sin comprobarse".
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: MIT, lo que permite uso comercial, modificación y redistribución con atribución. No obstante, el modelo base Qwen3.5 sobre el que se compila tiene su propia licencia, no detallada en este repositorio.
- Caveats para producción: el shard no custodia claves; las acciones sensibles dependen de que el nodo rechace mover sin warrant, lo que exige integrar correctamente las compuertas `permitted(payload)` y `valid_vote`. La verificación de conformidad se ha realizado contra versiones fijadas (Lean v4.36.0 githash `611c117b...` y nanoda 0.4.17); cambiar de versión invalida las garantías declaradas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- La model card incluye enlaces promocionales a un servicio de radio en streaming (`fullstacc.fun`) ajenos al contenido técnico del modelo; conviene ignorarlos al evaluar el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Leanify-1-Kernel
- Repositorio con especificaciones `spec/00`..`06`: https://github.com/staccdotsol/qwencoin/tree/main/leanify/spec
- Radio promocional del autor (no técnica): https://fullstacc.fun
- Referencia externa del kernel: nanoda 0.4.17 (sin URL en la información disponible)
- Referencia de Lean 4: v4.36.0, githash `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9` (sin URL en la información disponible)
