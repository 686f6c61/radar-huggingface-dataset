# socialprescribing/quantinuum-social-prescribing

## Resumen

`socialprescribing/quantinuum-social-prescribing` es un repositorio de artefactos de investigación en computación cuántica aplicada al ámbito del *social prescribing* del NHS británico, publicado por Arun Nadarasa (Mid and South Essex NHS Foundation Trust). No se trata de un modelo de lenguaje en el sentido convencional: es un paquete de doce publicaciones compiladas en PDF, treinta y dos ficheros JSON de procedencia sellados con SHA-256, y material auxiliar (lector interactivo, herramienta de asignación de equidad para PCN/ICB, grafo de conocimiento `QSPM-KG v1.2`). La librería declarada es `numpy`, sin pesos neuronales ni pipeline de inferencia asociado.

El contenido técnico gira en torno a clasificadores cuánticos variacionales (`variational_quantum_classifier`), kernels cuánticos y modelos de mundo (`world-models`) ejecutados sobre hardware IBM Quantum (Heron r2 de 156 qubits en tres criostatos) y Quantinuum (Helios-1E-lite de 16 qubits). Los experimentos documentados incluyen simulaciones de estructura electrónica sobre fragmentos de proteínas del PDB (3EW0, 3P1M, 4WNU) con métodos como `SqDMRG`, `CD-DQI`, `SqTTN` y `OTOC^(2)`, además de optimización combinatorial (`3-XORSAT/HUBO`) y protocolos de teleportación GHZ.

La relevancia del repositorio es fundamentalmente documental y de gobernanza: agrupa resultados experimentales con recibos criptográficos verificables, declara explícitamente cero registros identificables de pacientes y cero gasto en hardware cuántico (planes gratuitos de IBM y Quantinuum). No debe confundirse con un modelo desplegable para tareas de NLP o generación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; conjunto de circuitos cuánticos variacionales (VQC), kernels cuánticos y simulaciones tensoriales (`SqTTN`, `SqDMRG`, `MPS`) documentados en publicaciones |
| Parámetros totales | No disponible (no aplica) |
| Parámetros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantización | No disponible (no aplica) |
| Idiomas soportados | No disponible (documentación en inglés) |
| Licencia | MIT |
| Formato de pesos | No hay pesos; el repositorio contiene PDFs, JSON de procedencia y artefactos auxiliares (tamaño total 0,1 GB) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado con descenso de gradiente sobre corpus textual. Los artefactos describen circuitos cuánticos parametrizados ejecutados en hardware real: `156q` Heron r2 de IBM (jobs en `ibm_kingston`, `ibm_fez`, `ibm_marrakesh`), `H2-1LE` de Quantinuum vía `.wasm`, y el emulador `Helios-1E-lite` de 16 qubits con `HUGR`. Los métodos empleados incluyen `TLPT-UR-GHZ` (single-sync sponge), `BF-DCQO` con `tw=25`, `Tree SqTTN` de profundidad 3 sobre `PDB 3EW0` (fragmento `4Fe` de mitoNEET), `SqDMRG` sobre el fragmento `[2Fe-2S]` de `3P1M`, `CD-DQI` y `OTOC^(2)`.

El "entrenamiento" en el sentido habitual no está descrito. Los documentos reportan optimización variacional de parámetros de circuito y comparaciones frente a líneas base clásicas (`HiGHS`, `MPS-512`, `1D DMRG` con `M=4/8`, `GDB-SQD`, `CAMPS-OFD`, `16-Rep PT-MCMC`). Los recibos SHA-256 actúan como mecanismo de procedencia y reproducibilidad, no como checkpoint de modelo.

## Capacidades

- Ejecución documentada de clasificadores cuánticos variacionales sobre hardware IBM y Quantinuum.
- Simulación de estructura electrónica ab initio sobre fragmentos metálicos de proteínas (`[2Fe-2S]`, `4Fe`).
- Optimización combinatorial `3-XORSAT`/`HUBO` con variables de 52 términos cúbicos.
- Protocolos de teleportación GHZ y `fSWAP` con reinicio cero.
- Cálculo de kernels cuánticos y funciones de correlación `OTOC^(2)`.
- Herramienta de asignación de equidad `Core20PLUS5` para 1.296 PCN y 42 ICB del NHS (aplicación web, no modelo).
- No soporta *tool calling*, agentes conversacionales, generación de texto ni capacidades multilingües en el sentido de un LLM.

## Casos de uso

- Investigación en computación cuántica aplicada a salud: los PDFs sirven como referencia metodológica para reproducir experimentos de `SqDMRG` y `SqTTN` sobre fragmentos proteicos.
- Auditoría de reproducibilidad: los 32 ficheros JSON con SHA-256 permiten verificar la integridad de resultados experimentales en publicaciones.
- Estudio de gobernanza de IA sanitaria: el repositorio documenta explícitamente la ausencia de datos identificables de pacientes, útil como plantilla de *data provenance*.
- Planificación de recursos en el NHS: la herramienta web `Core20PLUS5` para PCN/ICB puede consultarse para asignación de equidad a nivel de atención primaria.
- Docencia en *quantum machine learning*: los cuadernos y publicaciones describen circuitos variacionales y comparaciones con líneas base clásicas, útiles como material didáctico.
- Benchmarking de hardware cuántico: los resultados de `156q` Heron r2 en tres criostatos permiten comparar rendimiento entre `ibm_kingston`, `ibm_fez` e `ibm_marrakesh` en condiciones de plan gratuito.
- Exploración de estructura electrónica: los valores reportados (`-9041.6785 Ha` en `3EW0`, `-5013.1050 Ha` en `3P1M`) pueden usarse como referencia para validar otras implementaciones de `SqDMRG` o `MPS`.

## Benchmarks y rendimiento

Los documentos reportan métricas internas, no benchmarks estándar de NLP. Se recogen aquí tal como aparecen en la información disponible:

| Métrica | Resultado reportado | Referencia comparativa |
|---|---|---|
| `64q` `PDB 3EW0` `4Fe` `Tree SqTTN` | `-9041.6785 Ha` | Mejora de `-573.02 mHa` sobre `1D SqDMRG` |
| `48q` `3P1M [2Fe-2S]` `SqDMRG` | `-5013.1050 Ha` | `100%` de victorias bootstrap frente a `48q MPS-512` (`-5013.0673 Ha`) |
| `52` variables `tw=25` `HUBO` | `96,15%` colapso LP `0.5`; `28,85 s` | `520,8×` más lento que `HiGHS` |
| `156q` `OTOC^(2)` | `0,1756` (`17,77σ`) | No disponible |
| `156q` `TLPT-UR-GHZ` | Reducción de profundidad `309.244 → 2.366` (`133×`) | Fiedler cut `4 → 19` |
| `72q` `fSWAP` (`tw=20`) | `0,4291`/`0,4298 → 21,55`/`22,07` | No disponible |
| Stage-0 `Modal` shards | `97,6%` victorias vs `CAMPS-OFD` | Stage-1 `100%` vs `16-Rep PT-MCMC` |

No se han publicado resultados de benchmarks en el sentido de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- No aplica inferencia de modelo neuronal; no hay requisitos de VRAM.
- Hardware cuántico utilizado: IBM Heron r2 de 156 qubits (planes gratuitos en `ibm_kingston`, `ibm_fez`, `ibm_marrakesh`), Quantinuum `H2-1LE` vía `.wasm`, emulador `Helios-1E-lite` de 16 qubits.
- Simulación clásica auxiliar: `20` shards en `Modal` (`eu-west`) para Stage-0, sin GPU especificada.
- Despliegue: el repositorio no incluye servidor de inferencia; la parte interactiva es un sitio GitHub Pages y un Hugging Face Space de 4 qubits.
- Latencia/throughput: los documentos citan `8,00 s` facturados / `2,67 s` de ejecución para `8.192` shots, y `24,00 s` para `51.200` shots, en plan gratuito.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `socialprescribing/quantinuum-social-prescribing` | Repositorio de artefactos cuánticos | No aplica | No aplica | MIT | Hugging Face |
| Modelos LLM open source (p. ej. familia Llama, Mistral, Qwen) | Transformer neuronal | Miles de millones | Miles de tokens | Variables | Hugging Face |
| Frameworks QML (Qiskit, PennyLane, Cirq) | Librerías de circuitos | No aplica | No aplica | Apache/MIT | GitHub, PyPI |

Comparativa directa no disponible: el repositorio no compite en la misma categoría que un LLM o un framework de QML; es un archivo de publicaciones y resultados experimentales.

## Limitaciones y advertencias

- No es un modelo desplegable: no hay pesos, tokenizador, pipeline ni API de inferencia.
- Los resultados cuánticos reportados dependen de hardware con ruido y de planes gratuitos sujetos a disponibilidad y cuotas.
- Las cifras de energía (`Ha`) y de optimización son específicas de los fragmentos y configuraciones descritas; no son extrapolables sin validación.
- El repositorio incluye afirmaciones de "ventaja cuántica" que requieren escrutinio independiente; varias comparaciones son frente a líneas base clásicas concretas, no frente al estado del arte general.
- La licencia MIT cubre el repositorio, pero el uso clínico de las herramientas NHS (`Core20PLUS5`) requiere validación regulatoria adicional no descrita.
- No hay información sobre sesgos, alucinación o multilingüismo porque no aplica a un modelo de lenguaje.
- Los identificadores arXiv citados (`2611.41696`, `2608.26081`, `2610.24077`, `2611.18440`) corresponden a fechas futuras respecto a la creación del repositorio (`2026-11-11`); conviene verificar su existencia antes de citarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/socialprescribing/quantinuum-social-prescribing
- Space interactivo de 4 qubits: https://huggingface.co/spaces/socialprescribing/quantinuum-social-prescribing
- Portal GitHub Pages (lector de 12 publicaciones, brief ejecutivo, herramienta PCN): https://arunnadarasa.github.io/quantum-social-prescribing/
- Repositorio GitHub de showcase: https://github.com/arunnadarasa/quantum-social-prescribing
- Brief ejecutivo de 1 página (PDF en el repo): `./Social_Prescribing_Quantum_Advantage_Executive_Brief_1Pager.pdf`
- Vista Samskrift del brief: https://samskrift.com/view/095e879d-1bfd-4311-9b1f-166bb0c8a180/c35329b6-a6a8-42f2-8c3e-24317c90f98c
- Referencias arXiv citadas en los tags: `arxiv:2611.41696`, `arxiv:2608.26081`, `arxiv:2610.24077`, `arxiv:2611.18440` (verificar disponibilidad)
