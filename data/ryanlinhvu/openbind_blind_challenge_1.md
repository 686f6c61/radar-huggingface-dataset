# ryanlinhvu/OpenBind_Blind_Challenge_1

## Resumen

OpenBind Blind Challenge 1 es un método computacional para la predicción de poses de unión proteína-ligando en el complejo ZIKV NS2B-NS3, presentado como participación en el blind challenge de OpenBind. Lo desarrolla el usuario de Hugging Face ryanlinhvu y combina co-folding ortogonal con múltiples modelos (Protenix 2025, OpenBind-0 y un checkpoint de OpenBind-0 ajustado a Zika), un router anti-regresión de cuatro regímenes, reparación estereoquímica 3D in-place en CPU y arbitraje mediante cristalografía de núcleo común (matched-holo 3D-MCS).

El problema que resuelve es el de la selección y corrección de poses en un entorno ciego de 400 compuestos, donde métodos individuales presentan sesgos y modos invertidos. El envío final (`openbind_candidate_P21_Precision32_20261216.zip`) parte de una línea base validada (`P25E`, 134/200 con BiSyRMSD < 1.5 Å y 200/200 en PoseBusters en el leaderboard público interino) y aplica 32 actualizaciones de alta confianza, con 400/400 estructuras pasando todos los filtros de calidad.

No se trata de un modelo generativo genérico de texto ni de un LLM, sino de un pipeline de predicción estructural con pesos y checkpoints de modelos de co-folding. Los datos de arquitectura, tamaño y contexto propios del repositorio no están disponibles en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de co-folding multi-modelo (Protenix 2025, OpenBind-0 y OpenBind-0 FT) con router anti-regresión y reparación estereoquímica |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (el repositorio contiene informes y archivos de envío `.zip`, no pesos del modelo) |

## Arquitectura y entrenamiento

El método se basa en co-folding ortogonal: combina Protenix 2025 (`protenix_base_20250630`, v1.0.0) con OpenBind-0 (checkpoints `pred`, `pred_s43`, `pred_s44`) y un checkpoint de OpenBind-0 ajustado a Zika (step 300, `pred_ft300`). Protenix genera 25 poses por compuesto (5 semillas × 5 muestras) y sirve como línea base y para reparación estéreo in-place (`PX_REP`); OpenBind-0 aporta 15 poses (3 semillas × 5 muestras) y el checkpoint ajustado 5 poses (1 semilla × 5 muestras) para consenso y rescate quiral.

El entrenamiento del checkpoint ajustado a Zika corresponde al paso 300, pero no se detallan en la información proporcionada los datos exactos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO). La innovación técnica destacable es la reparación estereoquímica 3D in-place en CPU: un módulo de tres niveles fija los átomos pesados fuera del radio de grafo `r = 1..3` del centro tetraédrico defectuoso o del enlace *E/Z*, reincrusta localmente con `ETKDGv3` (`enforceChirality=True`) y relaja con `MMFF94` bajo repulsión de van der Waals explícita (`AddExtraPoint`, 0.85-0.94 × suma de radios de van der Waals). Esto reparó 32 de 34 medoides originales de Protenix con un desplazamiento mediano de 0.332 Å (rango 0.112-0.969 Å).

## Capacidades

- Predicción de poses ligando-proteína mediante co-folding ortogonal con múltiples semillas y muestras.
- Reparación estereoquímica 3D in-place en CPU con reconstrucción de quiralidad y geometría tetraédrica.
- Arbitraje condicional basado en cristales de referencia (matched-holo 3D-MCS) para separar núcleos correctos de modos invertidos.
- Filtrado y validación automática de poses con Triple Quality Gate (sitio activo, reconstrucción SMILES, estereoquímica 3D, PoseBusters y verificación PDB).
- Rescoring con GNINA (`--score_only`) y cruce de docking con plantilla holo-MCS.
- Evaluación de ablaciones con Boltz-2 zero-shot (excluido del conjunto final).
- Soporte de flujos LOO (leave-one-out) sobre 119 complejos públicos para calibración.
- No se documentan capacidades de generación de texto, tool calling, agentes, multilingüismo ni visión.

## Casos de uso

- Selección de poses en cribado virtual ciego: el router anti-regresión de cuatro regímenes permite conservar poses de línea base y aplicar solo actualizaciones de alta confianza, adecuado cuando se dispone de un baseline validado y se busca minimizar regresiones.
- Reparación de geometría estereoquímica en poses generadas por co-folding: el módulo `PX_REP` corrige centros tetraédricos colapsados o errores *E/Z* sin salir de CPU, útil en pipelines de producción sin GPU dedicada para esta etapa.
- Validación automática de calidad estructural: el Triple Quality Gate (PoseBusters `redock`, 27 comprobaciones, más verificación de round-trip PDB con MDAnalysis) sirve como filtro previo a cualquier envío o publicación de poses.
- Calibración con precedentes cristalográficos: el protocolo LOO sobre 119 complejos permite estimar la fiabilidad del arbitraje en función de la similitud química (bandas de Tanimoto y MCS) antes de confiar en una plantilla holo.
- Integración en pipelines de descubrimiento de fármacos para ZIKV NS2B-NS3: el método puede aplicarse a series de compuestos con SMILES y estructura apo (`29HN`) para priorizar poses de unión Ligand-Receptor.
- Ablaciones y control de calidad metodológico: el repositorio documenta resultados negativos (Boltz-2 zero-shot, injerto directo de plantillas holo-MCS, cross-docking GNINA), útil para equipos que evalúan qué componentes aportan valor real.
- Auditoría reproducible de envíos: el informe incluye hashes SHA-256 y verificación de que 400/400 estructuras cumplen el validador oficial, aplicable a flujos de revisión de envíos en competiciones o publicaciones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Línea base `P25E` (leaderboard público interino) | 134/200 (67.0%) BiSyRMSD < 1.5 Å; 200/200 PoseBusters |
| Envío final `openbind_candidate_P21_Precision32_20261216.zip` | 368/400 poses de línea base conservadas + 32 actualizaciones de alta confianza |
| Auditoría final | 400/400 pass, 0 fallos PoseBusters, 0 errores estéreo, 0 errores del validador oficial |
| Reparación `PX_REP` | 32/34 medoides reparados; desplazamiento mediano 0.332 Å (0.112-0.969 Å) |
| Banda alta LOO (Tanimoto >= 0.60 y MCS >= 0.75) | 26 complejos; 76.9% (20/26) BiSyRMSD < 1.5 Å; 88.5% < 2.0 Å; mediana 0.887 Å; 114 compuestos del envío |
| Banda media LOO (Tanimoto >= 0.45 y MCS >= ...) | Datos parciales en la información disponible; no se indica el porcentaje completo |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (la model card no detalla requisitos de GPU para los modelos de co-folding; sí indica que la reparación estereoquímica se ejecuta en CPU).
- GPU recomendadas: no disponible; GNINA se ejecutó con `cuda12.8` y configuración 3D-CNN, lo que implica GPU compatible con CUDA 12.8.
- Cabeza en consumer GPU: no disponible.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI no aplican a este pipeline; se mencionan RDKit `ETKDGv3`/`MMFF94`, GNINA v1.3.3 y MDAnalysis como componentes ejecutables).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Método | Tipo | Uso en el envío | Rendimiento LOO/documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenBind Blind Challenge 1 (pipeline) | Co-folding multi-modelo + arbitraje | Envío final | 400/400 pass; 368 poses base + 32 actualizaciones | cc-by-4.0 | Hugging Face (repositorio de informe y envío) |
| Protenix 2025 (`protenix_base_20250630`) | Co-folding | Línea base `P25E` | 134/200 BiSyRMSD < 1.5 Å; 200/200 PoseBusters | no disponible en la información | Componente utilizado |
| OpenBind-0 (`pred`, `pred_s43`, `pred_s44`) | Co-folding | Consenso ortogonal | no disponible en la información | no disponible en la información | Componente utilizado |
| OpenBind-0 FT (`pred_ft300`) | Co-folding ajustado a Zika | Consenso y rescate quiral | no disponible en la información | no disponible en la información | Componente utilizado |
| Boltz-2 | Co-folding | Evaluado y excluido | Resultado negativo (excluido) | no disponible en la información | Pesos públicos mencionados |
| GNINA v1.3.3 | Docking con 3D-CNN | Rescoring (`--score_only`) | Resultado negativo (0 poses enviadas) | no disponible en la información | Herramienta externa |

## Limitaciones y advertencias

- El arbitraje por cristal de núcleo es condicional: funciona de forma fiable cuando existe un análogo estructural cerrado cercano en complejos ZIKV NS2B-NS3 depositados, y falla cuando el precedente químico es débil (bimodalidad cuantificada en el benchmark LOO de 119 complejos).
- Los resultados de Boltz-2 zero-shot, injerto directo de plantillas holo-MCS y cross-docking GNINA fueron negativos y se excluyeron del conjunto final; no deben interpretarse como componentes validados del método.
- El envío final mantiene 368/400 poses de la línea base, por lo que la mejora depende de solo 32 actualizaciones; la cobertura de la banda media de similitud no está completamente documentada.
- La escala de evaluación se limita a 400 compuestos y a un único sistema (ZIKV NS2B-NS3, PDB `29HN`, 214 residuos en cadenas A y B); no hay evidencia de generalización a otros sistemas.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero no se documentan restricciones adicionales ni términos de uso de los componentes subyacentes (Protenix, OpenBind-0, Boltz-2) en la información disponible.
- No hay información sobre sesgos, riesgo de alucinación en sentido de generación de texto, ni sobre idiomas, al no ser un modelo de lenguaje.
- Los pesos del método no están disponibles en el repositorio; solo se describen el informe y el archivo de envío, lo que limita la reproducción directa.

## Enlaces

- Hugging Face: https://huggingface.co/ryanlinhvu/OpenBind_Blind_Challenge_1
- Informe de la model card y metodología: disponible en la misma URL del repositorio de Hugging Face.
- Paper, blog, repositorio de código o demo adicionales: no disponibles en la información proporcionada.
