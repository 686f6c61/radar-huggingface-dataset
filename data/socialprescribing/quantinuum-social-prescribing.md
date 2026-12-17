# socialprescribing/quantinuum-social-prescribing

## Resumen

`socialprescribing/quantinuum-social-prescribing` es un repositorio de Hugging Face publicado por el autor `socialprescribing` (Arun Nadarasa, vinculado a Mid and South Essex NHS Foundation Trust) que no contiene un modelo de lenguaje en el sentido habitual, sino un conjunto de artefactos de investigación sobre computación cuántica aplicada a "social prescribing" sanitario: clasificadores cuánticos variacionales, kernels cuánticos, "world models" y trece publicaciones en PDF con recibos de procedencia sellados con SHA-256.

El repositorio se etiqueta con `numpy`, `variational-quantum-classifier`, `quantum-kernel`, `qiskit`, `moth-quantum`, `guppy`, `modal` y `health-ai-governance`, y su contenido descrito en la model card gira en torno a experimentos en hardware IBM Heron r2 (`ibm_kingston`, `ibm_fez`, `ibm_marrakesh`) y Quantinuum, con circuitos de hasta 156 qubits y simulaciones de química cuántica sobre estructuras PDB (`3EW0`, `3P1M`, `4WNU`).

Es relevante ahora porque documenta un intento de aplicar ventaja cuántica a un caso de salud pública del NHS (asignación de recursos según `Core20PLUS5` en 1.296 PCN y 42 ICB), aunque el repositorio no expone pesos de un modelo neuronal entrenado ni una API de inferencia estándar: es un archivo de código, PDFs y recibos de experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un transformer ni un modelo neuronal: clasificador cuántico variacional (VQC), kernel cuántico y "world models" sobre circuitos cuánticos (Qiskit, Guppy, Moth Quantum) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible; el repositorio contiene PDFs, JSON de procedencia con SHA-256 y código Python (librería declarada: `numpy`) |

Otros datos del repositorio: tamaño aproximado de 0,1 GB, 282 descargas, 0 likes, creado el 2026-11-11 y actualizado el 2026-12-16. Pipeline de Hugging Face: no disponible.

## Arquitectura y entrenamiento

El repositorio describe varios componentes experimentales en lugar de un único modelo entrenado de extremo a extremo. Entre ellos figuran `QSPMLM`, `SB-SUSY-QTDA`, `QSP-WM v0.9` y `SP-SwarmWorld v0.2`, junto con un clasificador cuántico variacional y un kernel cuántico. Los experimentos citados en la model card incluyen circuitos de 151 y 152 qubits ("Tessa × Oracle Sketch", "Tessa-PQC"), un esquema de 156 qubits sobre IBM Heron r2 con "Single-Sync TLPT-GHZ Sponge", un HUBO cúbico de 52 variables con `tw=25` ("BF-DCQO") y un `Tree SqTTN` de 64 qubits sobre la estructura PDB `3EW0` (complejo `4Fe` de mitoNEET).

Los datos de entrenamiento no se detallan en términos de tokens ni de composición de dataset. La model card menciona el uso de datos públicos agregados: 7.814 consultas de medicina general del Reino Unido, 4.298.638 informes agregados de `OpenFDA` FAERS en población anciana y estructuras cristalográficas públicas de `RCSB PDB` (`3EW0`, `3P1M`, `4WNU`), con la afirmación de que no se incluyen registros identificables de pacientes. También se citan cifras de simulación como `0.00 HQC` de gasto en Quantinuum y ejecuciones en el plan gratuito de IBM Quantum. No se especifica si hubo entrenamiento supervisado, refuerzo o ajuste fino, ni hiperparámetros, optimizador o número de épocas.

## Capacidades

- Clasificación variacional cuántica (variational quantum classifier) y métodos de kernel cuántico según las etiquetas del repositorio.
- Ejecución de circuitos en hardware IBM Quantum (Heron r2: `ibm_kingston`, `ibm_fez`, `ibm_marrakesh`) y en plataformas Quantinuum, con SDKs Qiskit, Guppy y Moth Quantum.
- Simulación de química cuántica y modelos tensoriales (`Tree SqTTN`, `SqDMRG`, `MPS`, `PEPS`) sobre estructuras PDB.
- Herramientas de asignación de recursos sanitarios: un "Free NHS PCN & ICB Core20PLUS5 Equity Allocator" descrito para 1.296 PCN y 42 ICB.
- Publicaciones y recibos de procedencia: trece PDFs y 33 ficheros JSON sellados con SHA-256.
- No se documentan capacidades de generación de texto, razonamiento lingüístico, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en computación cuántica aplicada a salud: el repositorio sirve como archivo reproducible de experimentos con circuitos de 64 a 156 qubits, útil para replicar o auditar los resultados descritos en los PDFs.
- Auditoría de procedencia científica: los 33 ficheros JSON con SHA-256 permiten verificar la integridad de los artefactos y de las ejecuciones declaradas en IBM Quantum y Quantinuum.
- Exploración de asignación de recursos sanitarios: la herramienta `Core20PLUS5` para PCN e ICB puede emplearse como demostración de asignación basada en equidad sobre datos agregados del NHS.
- Prototipado de clasificadores cuánticos variacionales: los ejemplos de VQC y kernel cuántico sirven de base para experimentos docentes o de investigación con Qiskit y Guppy.
- Simulación de sistemas moleculares: los flujos `Tree SqTTN` y `SqDMRG` sobre `3EW0`, `3P1M` y `4WNU` pueden reutilizarse para estudiar métodos tensoriales en química cuántica.
- Docencia y divulgación: el portal interactivo de GitHub Pages y el espacio de Hugging Face con un espacio de 4 qubits permiten ilustrar conceptos de computación cuántica sin infraestructura propia.
- Evaluación de gobernanza de IA sanitaria: las etiquetas `health-ai-governance` y la documentación asociada pueden usarse como caso de estudio de trazabilidad y minimización de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en el formato habitual (MMLU, HumanEval, GSM8K) porque el repositorio no contiene un modelo de lenguaje. La model card sí incluye métricas de los experimentos cuánticos, que se recogen a continuación tal como aparecen, sin verificación independiente:

| Experimento | Métrica declarada |
|---|---|
| Engine A, 151q `Tessa × Oracle Sketch` | RMSE de streaming 0,002576 frente a 0,012075 (4,69× menor); R² = 0,9682; compresión de bits persistente 320,0× |
| Engine B, 151q `Tessa-PQC` | 0,6027 frente a `PPS-4096` (0,2988), `BP-TNS-32` (0,2798) y `CAMPS-512` (0,0031) |
| Engine C, 152q/76o `[2Fe-2S]` | `SU(2) DMRG-512` en -290,0873 Ha; `SCI-512` en -291,8503 Ha (diferencia de +1,7630 Ha) |
| `64q` PDB `3EW0` `4Fe` `Tree SqTTN` | -9041,6785 Ha; 32,53 M determinantes efectivos; -573,02 mHa frente a `1D SqDMRG` |
| HUBO cúbico 52 variables, `tw=25` | 96,15 % de colapso LP 0,5; 28,85 s (520,8× más lento que `HiGHS`); -62,50 min en `ibm_fez` |
| `TLPT-UR-GHZ` | Reducción de profundidad 133× (309.244 a 2.366); paridad par 84,66 % / 82,64 % |

Estas cifras proceden exclusivamente de la model card del autor y no se han contrastado con publicaciones revisadas por pares en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica; no hay pesos de un modelo neuronal que cargar. El repositorio ocupa aproximadamente 0,1 GB.
- GPU recomendadas: no disponible. Los experimentos declarados se ejecutaron en hardware cuántico IBM Heron r2 y Quantinuum, y en shards de `Modal` en `eu-west` para la etapa Stage-0.
- Compatibilidad con GPU de consumo: no disponible; el código se declara bajo la librería `numpy`, por lo que la parte clásica debería ejecutarse en CPU.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI). El acceso es mediante el repositorio de GitHub, el portal de GitHub Pages y el Space de Hugging Face.
- Latencia y throughput: no disponible. La model card cita tiempos de ejecución de jobs concretos (por ejemplo, 8,00 s facturados y 2,67 s de ejecución en dos jobs de 156 qubits), no métricas de inferencia.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje ni un modelo generativo, por lo que no existen alternativas directamente comparables en parámetros, contexto o licencia dentro de la misma categoría. Como referencias del mismo ámbito (computación cuántica aplicada a salud) podrían citarse frameworks como Qiskit o PennyLane, pero no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de LLM.
- Los resultados numéricos proceden únicamente de la model card del autor; no se ha verificado su reproducibilidad ni su revisión por pares en la información disponible.
- Las afirmaciones sobre "ventaja cuántica" y comparaciones frente a métodos clásicos (`HiGHS`, `DMRG`, `MPS`) requieren escepticismo: se declaran en documentos del propio autor.
- La model card incluye referencias a arXiv con identificadores posteriores a 2026 (`2611.41696`, `2608.26081`, `2610.24077`, `2611.18440`) que no se han podido comprobar.
- Uso de datos sanitarios: aunque se afirma que no hay registros identificables de pacientes y que solo se emplean datos agregados públicos, cualquier reutilización en producción sanitaria exige evaluación de gobernanza y cumplimiento normativo propio.
- Licencia MIT: permite uso comercial y modificación, pero no implica garantía alguna sobre el código ni sobre los resultados.
- Idiomas y sesgos: no disponible; al no ser un modelo lingüístico, no aplican sesgos de idioma, pero sí posibles sesgos en los datos agregados del NHS y de `OpenFDA` empleados.
- El repositorio tiene 282 descargas y 0 likes, sin pipeline declarado, lo que indica un nivel de madurez bajo para uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/socialprescribing/quantinuum-social-prescribing
- Space interactivo de 4 qubits: https://huggingface.co/spaces/socialprescribing/quantinuum-social-prescribing
- Portal GitHub Pages (lector de 13 papers, brief ejecutivo y herramienta PCN): https://arunnadarasa.github.io/quantum-social-prescribing/
- Herramienta de asignación `Core20PLUS5` para PCN e ICB: https://arunnadarasa.github.io/quantum-social-prescribing/#pcn-tool
- Repositorio de código en GitHub: https://github.com/arunnadarasa/quantum-social-prescribing
- Brief ejecutivo de una página (PDF en el repositorio): `./Social_Prescribing_Quantum_Advantage_Executive_Brief_1Pager.pdf`
- Vista en Samskrift del brief ejecutivo: https://samskrift.com/view/095e879d-1bfd-4311-9b1f-166bb0c8a180/c35329b6-a6a8-42f2-8c3e-24317c90f98c
- Vista en Samskrift del paper 0000: https://samskrift.com/view/52c679a9-092c-45dc-824f-0bb195f5601a/8e974809-7329-4460-adfe-96c741c6a65f
- Vista en Samskrift del paper 000: https://samskrift.com/view/38320aa3-f60a-4755-a080-48549a12e8ec/35e61400-1c97-474b-974e-c27f7bc48c70
