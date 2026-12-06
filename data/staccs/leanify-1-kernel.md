# staccs/Leanify-1-Kernel

## Resumen

Leanify-1-Kernel es un artefacto experimental publicado por el usuario staccs en Hugging Face que se presenta como un "warrant shard" (fragmento de garantía) de un kernel Lean 4 compilado e incrustado junto a un modelo Qwen3.5 de atención lineal. No es un modelo de lenguaje entrenado de forma convencional, sino un conjunto de pesos que codifican circuitos de verificación formal (240 tensores `leanify.chip.*` en BF16 y 2 tensores de firmware `leanify.fw.*` en U32/U8) empaquetados en un fichero safetensors de 2,51 GB. La propuesta del autor es que el modelo subyacente pueda generar texto libremente, pero que ninguna afirmación matemática, lógica o de protocolo se promocione como "derivada" salvo que un kernel Lean 4 compilado la haya tipado en el mismo flujo.

El interés técnico reside en la separación explícita entre proponente y verificador: el modelo propone, el shard dispone. El verificador es un kernel Lean 4 compilado (fijado a Lean v4.36.0 y contrastado contra nanoda 0.4.17) que corre sobre firmware RV32IM+Zba independiente, con pesos que son coeficientes exactos multiplicados por potencias de dos, sin componentes aprendidos en el checker. El repositorio incluye diez áreas de recibos auditados con más de 19,9 millones de posiciones de chip verificadas y cero discrepancias declaradas.

Es relevante ahora por su enfoque hacia la verificabilidad criptográfica de las salidas de un LLM: en lugar de confiar en el tono o la fluidez, se exige una traza (`derived[]` o `derived[S]`) respaldada por una prueba formal reproducible sin los pesos que generaron el término. El modelo base declarado es Qwen3.5 con `hidden_size=1280` y `vocab_size=230336`, aunque no se especifican parámetros totales ni contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Shard de kernel Lean 4 incrustado en capas transformer Qwen3.5 de atención lineal (Gated DeltaNet + SwiGLU); circuito RV32IM+Zba |
| Parametros totales | no disponible (el shard ocupa 2.510.318.232 bytes en 242 tensores; el modelo base Qwen3.5 no declara recuento) |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (tensores `leanify.chip.*`), U32/U8 (tensores `leanify.fw.*`); no se declaran GGUF ni otras |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model-leanify-circuits.safetensors`) + firmware ELF RV32 (`lk_dyn.elf`) + export Lean 4 NDJSON 3.1.0 / LKB v2 |

## Arquitectura y entrenamiento

El shard se compone de 17 capas de circuito con 2.679 dimensiones IR (compartidas en 1.037 slots), 195 cabezas (128 cabezas RAM en 8 subcapas) y 42.014 unidades FFN, sobre una memoria de 128 KB de RAM (96 KB de trabajo más 16 KB de pila), 128 KB de DROM y 256 KB de ROM. El firmware `lk_dyn.elf` ocupa 184.820 bytes con `entry_pc=0x00040000` y 42.553 palabras de ROM (170.212 bytes). Los circuitos se incrustan en las capas del transformer Qwen3.5 sin modificar los bits base (`0` base bits modified, según el autor).

No hay información sobre entrenamiento en el sentido habitual: no se declaran tokens de preentrenamiento, composición de dataset, RLHF ni DPO. El autor afirma explícitamente que "nada en el checker es aprendido": cada peso del circuito es un coeficiente exacto multiplicado por una potencia de dos. La innovación declarada es la doble oráculo contra Lean v4.36.0 (githash `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) y nanoda 0.4.17, con export en formato Lean 4 3.1.0 NDJSON y framing binario LKB v2. Se incluyen hashes SHA-256 del shard (`56f531b0...bf7beb`), del ELF de firmware (`9cf9a1a8...df464d`), de la ROM (`09cb0412...be3675`), de la tabla de pines y de los 27 builtins.

## Capacidades

- Verificación formal de pasos matemáticos, lógicos, de protocolo y filosóficos mediante kernel Lean 4 compilado.
- Emisión de garantías citables (`derived[]` o `derived[S]`) que actúan como veredicto del kernel, no como texto fluido.
- Paquetes de axiomas nombrados y hasheados (filosofía, políticas, estatutos, reglas de protocolo) que se conservan en la etiqueta `derived[S]`.
- Acciones con juicio adjunto: gasto, firma de custodia, gossip de voto y actos de posición en teoría de juegos requieren una garantía `derived` previa en el mismo flujo.
- Verificación de firmas BIP340 Schnorr en firmware (442/442 vectores declarados).
- Comprobación de conservación de lamports y tarifas Agave en slices de Solana.
- Conformidad con nanoda 0.4.17 en módulos host Qwencoin (`qwork`, `p4i`, `cartel`, `bis`, `slot`, `bft`).
- Reproducibilidad sin los pesos que generaron el término: el verificador es independiente del proponente.
- No se declaran capacidades de visión, audio, tool calling genérico ni modo thinking en la información disponible.

## Casos de uso

- Verificación de demostraciones matemáticas en producción: el shard permite que un modelo Qwen3.5 proponga un paso y que el kernel Lean 4 lo tipe antes de promocionarlo, de modo que solo se publican teoremas con traza `derived` reproducible.
- Auditoría de políticas y estatutos: las reglas entran como conjuntos de axiomas hasheados y cada derivación conserva la etiqueta `S`, lo que permite citar la norma aplicada y detectar trazas rotas si se elimina `S` en tokens posteriores.
- Custodia de claves y firma de transacciones: el nodo rechaza mover fondos sin una garantía `derived` previa en el mismo flujo; el shard no guarda claves, solo verifica la habilitación.
- Consenso y gossip de votos: la validez de un voto (`valid_vote`, 11/11 declarados) se comprueba contra el kernel antes de propagarlo, reduciendo votos malformados en la red.
- Verificación de contratos y transacciones en Solana: los slices puros cubren sBPF, tarifas Agave y conservación de lamports con 25.480 vectores de 4 vías declarados sin errores.
- Teoría de juegos y equilibrio de Nash: el paquete de 6 módulos incluye la prueba `check_iff_equilibrium` y 756 vectores `nash_step`, útil para validar posiciones estratégicas en agentes.
- Replay de Mathlib4: con 8.713 módulos y 721.845 declaraciones únicas (export de 17,09 GB), permite re-verificar teoremas muestreados (220/220 declarados) y rechazar mutaciones (20/20) y declaraciones ausentes (5/5).

## Benchmarks y rendimiento

| Área | Resultado declarado |
|---|---|
| Replay completo de chip `t1.elf` | 5.514.052 instrucciones RV32, 56 chunks, 10.633.778 posiciones comprobadas, `wrong: 0`, `decls=26 derived=25 admitted=1 rejected=0` |
| Conformidad de kernel | 407/407 acuerdos `lk` vs nanoda 0.4.17 en `t1` y 6 módulos host, 0 discrepancias |
| Pasos puros de kernel (6.1) | `canonical(type)` 13.999/13.999 C == Python; `search`+`tactic` 23/23; `elab` 18/18; 6/6 replays de chip con 603.167 posiciones, `wrong: 0` |
| Replay Mathlib4 (6.2) | 220/220 teoremas muestreados, 20/20 mutaciones y 5/5 ausentes rechazadas, 711.121 posiciones, `wrong: 0` |
| Slices Solana (6.3) | 25.480 vectores de 4 vías, 63/63 conformidad nanoda, 111.381 posiciones, `wrong: 0` |
| Custodia y consenso (6.4) | BIP340 442/442, `permitted(payload)` 13/13, `valid_vote` 11/11, 7.712.763 posiciones, `wrong: 0` |
| Juegos y canales (6.5) | 51/51 conformidad nanoda, 756/756 vectores `nash_step`, 2/2 replays de chip |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el shard safetensors ocupa 2,51 GB en BF16; el modelo base Qwen3.5 no declara tamaño, por lo que la VRAM total no está disponible.
- GPU recomendadas: no disponible en la información; el firmware RV32IM+Zba es independiente y puede ejecutarse en emulador o hardware embebido.
- Cabe en GPU de consumo: el shard de 2,51 GB sí cabría en GPUs con 8 GB o más, pero el modelo base completo no está cuantificado.
- Opciones de despliegue: `transformers` (librería declarada), con firmware `lk_dyn.elf` ejecutable en RV32IM+Zba; no se declaran vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Verificación formal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Leanify-1-Kernel | no disponible (shard 2,51 GB) | no disponible | Kernel Lean 4 + nanoda + RV32 | MIT | Hugging Face |
| Qwen3.5 (base declarado) | no disponible | no disponible | No | según Qwen | Hugging Face |
| Modelos con verificación Lean (p. ej. integraciones LeanDojo) | variable | variable | Parcial, dependiente de tooling externo | variable | Repositorios de investigación |

No se dispone de datos de rendimiento comparables en la información proporcionada; la comparativa se limita a la presencia o ausencia de verificación formal integrada.

## Limitaciones y advertencias

- El repositorio declara 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay validación independiente fuera de los recibos del propio autor.
- El autor afirma que el proponente (modelo Qwen3.5) "no es asegurable": la garantía cubre el warrant, no la personalidad ni la calidad del texto generado.
- Los resultados de auditoría (19,9 millones de posiciones, `wrong: 0`) proceden de recibos incluidos en el propio repositorio; no se indica revisión por terceros.
- No se declaran idiomas soportados, longitud de contexto ni parámetros totales, lo que impide evaluar su idoneidad multilingüe o para contextos largos.
- Riesgo de alucinación del modelo proponente: el texto libre no verificado permanece sin promocionar, pero puede inducir a error si el consumidor no comprueba la etiqueta `derived`.
- La licencia MIT permite uso comercial, pero el firmware y los circuitos dependen de versiones fijadas de Lean (v4.36.0) y nanoda (0.4.17); cambios de versión pueden romper la reproducibilidad.
- El shard no guarda claves; la seguridad de custodia depende de que el nodo respete la comprobación de garantía previa.
- No hay información sobre sesgos, datos de entrenamiento ni evaluación estándar de calidad lingüística.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Leanify-1-Kernel
- Lean 4 (referencia fijada v4.36.0): https://github.com/leanprover/lean4
- nanoda 0.4.17 (kernel externo de referencia): no disponible enlace directo en la información
- Mathlib4: https://github.com/leanprover-community/mathlib4
- BIP340 Schnorr: https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki
- Solana / Agave: https://github.com/anza-xyz/agave
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
