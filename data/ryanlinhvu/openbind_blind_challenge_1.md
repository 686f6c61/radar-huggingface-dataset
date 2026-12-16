# ryanlinhvu/OpenBind_Blind_Challenge_1

## Resumen

OpenBind Blind Challenge 1 es un método de co-folding y selección de poses ligando-proteína presentado por el usuario ryanlinhvu para el reto a ciegas de OpenBind. No es un modelo de lenguaje, sino un pipeline de generación y arbitraje de poses tridimensionales para el complejo ZIKV NS2B-NS3 (214 residuos, cadenas A y B) a partir de 400 SMILES de ligando y la estructura apo PDB `29HN`. El método combina co-folding ortogonal con Protenix 2025, OpenBind-0 base y un checkpoint OpenBind-0 ajustado a Zika, gobernado por un router anti-regresión de cuatro regímenes, reparación estereoquímica 3D en CPU y arbitraje cristalográfico mediante 3D-MCS contra complejos holo emparejados.

El repositorio contiene el informe del método y el archivo de envío `openbind_candidate_P21_Precision32_20261216.zip`, con 368 de 400 poses bloqueadas respecto a la línea base `P25E` (134/200 BiSyRMSD < 1,5 Å y 200/200 PoseBusters en el leaderboard público interino) y 32 actualizaciones de alta confianza. La relevancia actual radica en su protocolo de validación: una puerta de calidad triple (conformación cerrada del sitio activo, reconstrucción de ligando en orden SMILES y estereoquímica 3D exacta) más PoseBusters y verificación de ida y vuelta PDB, con 400/400 poses aprobadas y 0 errores de estereoquímica.

El repositorio no publica pesos, arquitectura de red, parámetros ni datos de entrenamiento del modelo subyacente; la información disponible describe exclusivamente el método de inferencia, calibración y selección de poses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de co-folding multi-modelo (Protenix 2025, OpenBind-0 base, OpenBind-0 FT300) con router anti-regresión de cuatro regímenes; arquitectura interna de los modelos de co-folding no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada: 400 SMILES, FASTA de 214 residuos y PDB `29HN`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (el repositorio publica un ZIP de poses: `openbind_candidate_P21_Precision32_20261216.zip`) |

## Arquitectura y entrenamiento

El sistema no es una red neuronal única, sino un ensamblaje de tres generadores de poses: Protenix 2025 (`protenix_base_20250630`, v1.0.0), que aporta 25 poses por compuesto (5 semillas `s101-s105` x 5 muestras) y constituye la línea base `P25E`; OpenBind-0 en producción (`pred`, `pred_s43`, `pred_s44`), con 15 poses por compuesto (3 semillas x 5 muestras); y un checkpoint OpenBind-0 ajustado a Zika (paso 300, `pred_ft300`), con 5 poses por compuesto. Las entradas son las cadenas A (NS2B) y B (NS3) más el SMILES del ligando, con MSA estándar de ColabFold/model.

Sobre esa base actúan tres mecanismos: un router anti-regresión de cuatro regímenes que decide qué poses conservar; un módulo de reparación estereoquímica 3D en CPU (`PX_REP`) que fija los átomos pesados fuera del radio de grafo r = 1..3 del centro tetraédrico o enlace E/Z defectuoso, re-embebe localmente con `ETKDGv3` (`enforceChirality=True`) y relaja con `MMFF94` bajo repulsión de van der Waals de los átomos pesados de la proteína (`AddExtraPoint`, 0,85-0,94 x suma de R_vdW); y un arbitraje cristalográfico 3D-MCS contra complejos holo cerrados de ZIKV NS2B-NS3 depositados en RCSB PDB. La reparación corrigió 32 de 34 medoides Protenix defectuosos con un desplazamiento mediano de 0,332 Å (rango 0,112-0,969 Å).

La calibración del arbitraje se realizó con un protocolo leave-one-out estricto sobre 119 complejos holo únicos de ZIKV (alineamiento Kabsch de C-alfa en un radio de bolsillo de 14,0 Å, recorte iterativo a 2,5 Å, filtro `d_Ser135 <= 11,83 Å`, `fit_rmsd <= 1,50 Å` y deduplicación por InChIKey). Boltz-2 zero-shot, el injerto directo de plantillas holo-MCS y el cross-docking GNINA emparejado se evaluaron y se excluyeron del conjunto final como hallazgos negativos.

## Capacidades

- Generación de poses de ligando en el bolsillo de ZIKV NS2B-NS3 mediante co-folding multi-modelo con consenso ortogonal.
- Arbitraje condicional de núcleos cristalográficos: separa núcleos correctos de modos invertidos cuando existe un análogo estructural cerrado próximo, y falla cuando el precedente químico es débil (bimodalidad cuantificada en el benchmark LOO de 119 complejos).
- Reparación estereoquímica 3D in-place en CPU con `ETKDGv3` y `MMFF94`, con recuperación de 32/34 medoides defectuosos.
- Validación automática de triple puerta de calidad: conformación cerrada del sitio activo, reconstrucción del ligando en orden de átomos SMILES con `AssignBondOrdersFromTemplate`, y coincidencia exacta de quiralidad CIP y E/Z en 3D más volumen tetraédrico >= 0,80 Å³.
- Verificación con PoseBusters (suite `redock`, 27 comprobaciones) y round-trip PDB a 3 decimales con `MDAnalysis`, con 400/400 poses aprobadas y 0 errores del validador oficial.
- Re-puntuación con GNINA (`--score_only`, `CNNscore >= 0,70`) y docking con caja de 20x20x20 Å y `exhaustiveness=16` como herramientas de calibración, sin poses enviadas.
- No se declaran capacidades de generación de texto, visión, audio, tool calling ni agentes.

## Casos de uso

- Predicción de poses en retos de docking a ciegas: el pipeline genera 45 poses por compuesto (25 Protenix + 15 OpenBind-0 + 5 FT300) y selecciona las de mayor confianza con el router anti-regresión, lo que permite presentar un conjunto de 400 poses con validación automática completa.
- Cribado virtual de inhibidores de NS2B-NS3 de Zika: el arbitraje 3D-MCS contra 119 complejos holo públicos permite priorizar compuestos con precedente cristalográfico fuerte (banda de alta similitud: 76,9% de BiSyRMSD < 1,5 Å en LOO) y marcar los de precedente débil para revisión manual.
- Reparación de geometría en poses generadas por co-folding: el módulo `PX_REP` corrige centros tetraédricos y enlaces E/Z defectuosos sin re-ejecutar el modelo, con desplazamientos medianos de 0,332 Å, útil en pipelines donde el co-folding produce poses con estereoquímica inválida.
- Validación de calidad en producción de estructuras ligando-proteína: la puerta triple más PoseBusters y el round-trip PDB se pueden integrar como paso de control antes de publicar o enviar estructuras, con criterios reproducibles (400/400 aprobadas, 0 fallos).
- Calibración de métodos de selección de poses: el protocolo LOO sobre 119 complejos, excluyendo la entrada de consulta y cualquier plantilla con el mismo InChIKey, sirve como banco de pruebas para comparar routers y estrategias de arbitraje sin circularidad.
- Evaluación comparativa de modelos de co-folding: el repositorio documenta resultados negativos de Boltz-2 zero-shot, injerto holo-MCS y cross-docking GNINA, lo que permite reutilizar el diseño experimental para ablaciones de otros generadores de poses.
- Análisis de sensibilidad al precedente estructural: la tabla por bandas de similitud (Tanimoto y MCS) permite estimar a priori la fiabilidad esperada del arbitraje para un compuesto nuevo según su parecido con ligandos cristalizados.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| BiSyRMSD < 1,5 Å (línea base `P25E`) | 134/200 (67,0%) | Leaderboard público interino |
| PoseBusters (línea base `P25E`) | 200/200 | Leaderboard público interino |
| Poses bloqueadas en el envío final | 368/400 | `openbind_candidate_P21_Precision32_20261216.zip` |
| Actualizaciones de alta confianza | 32 | Sobre la línea base |
| Auditoría final del envío | 400/400 aprobadas, 0 fallos PoseBusters, 0 errores de estereoquímica, 0 errores del validador oficial | SHA-256 `c87b29dc5c353e83c81ac419f0e4c97aa0e48c63b3101e3b28a24630216e889a` |
| Reparación estereoquímica `PX_REP` | 32/34 medoides reparados; desplazamiento mediano 0,332 Å (rango 0,112-0,969 Å) | Sustituye poses de respaldo `A`/`C3`/`F5` (desplazamiento mediano 0,964 Å, máximo 2,778 Å) |
| LOO banda alta (Tanimoto >= 0,60 y MCS >= 0,75) | 76,9% (20/26) BiSyRMSD < 1,5 Å; 88,5% < 2,0 Å; mediana 0,887 Å | 26 complejos LOO; 114 compuestos del envío en esta banda |
| LOO banda media (Tanimoto >= 0,45 y MCS >= 0,75) | Datos parciales en la información disponible | El texto de la model card se corta en esta fila |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible para los modelos de co-folding; GNINA se ejecutó con `cuda12.8` y el módulo de reparación estereoquímica corre en CPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI); el flujo utiliza Protenix 2025 v1.0.0, OpenBind-0, RDKit (`ETKDGv3`, `MMFF94`, `rdFMCS`), GNINA v1.3.3, PoseBusters y MDAnalysis.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo / metodo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenBind Blind Challenge 1 (este metodo) | no disponible | no disponible | 134/200 BiSyRMSD < 1,5 Å y 200/200 PoseBusters en `P25E`; 400/400 aprobadas en auditoría final | cc-by-4.0 | Repositorio Hugging Face con informe y ZIP de poses |
| Boltz-2 | no disponible | no disponible | Evaluado zero-shot y excluido del routing final (hallazgo negativo) | no disponible | Pesos públicos citados en la model card |
| Protenix 2025 (`protenix_base_20250630`, v1.0.0) | no disponible | no disponible | Componente principal de la línea base `P25E` | no disponible | Usado como generador de poses |
| OpenBind-0 (producción y FT300) | no disponible | no disponible | Componente de consenso ortogonal y rescate quiral | no disponible | Usado como generador de poses |

## Limitaciones y advertencias

- El arbitraje cristalográfico es condicional: funciona cuando existe un análogo estructural cerrado próximo entre los complejos ZIKV NS2B-NS3 depositados y falla cuando el precedente químico es débil; la bimodalidad está cuantificada en el benchmark LOO.
- El repositorio no contiene pesos, arquitectura ni detalles de entrenamiento de los modelos de co-folding, por lo que no es posible reproducir la generación de poses solo con este repositorio.
- Los resultados de Boltz-2 zero-shot, injerto directo holo-MCS y cross-docking GNINA emparejado fueron negativos y se excluyeron del conjunto final; no deben interpretarse como alternativas validadas.
- La información de la model card está truncada en la tabla de calibración LOO (banda media), por lo que faltan datos de las bandas de similitud inferiores.
- El método está especializado en un único sistema (ZIKV NS2B-NS3, 214 residuos, PDB `29HN`); su generalización a otras dianas no está documentada.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero no se especifican restricciones adicionales sobre los modelos subyacentes utilizados.
- No se declaran sesgos, tasas de alucinación ni evaluación multilingüe porque el artefacto no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/ryanlinhvu/OpenBind_Blind_Challenge_1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
