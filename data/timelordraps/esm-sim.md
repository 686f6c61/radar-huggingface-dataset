# TimeLordRaps/esm-sim

## Resumen

ESM-Sim es un artefacto de investigación publicado por el usuario TimeLordRaps que extrae "paisajes de energía" ejecutables a partir de checkpoints congelados de ESMFold2.1 de Biohub, sin entrenamiento ni ajuste fino adicional. Cada potencial es una energía de pares `E(x) = Σ_ij −log p_ij(d_ij(x))` sobre coordenadas Cα `x`, extraída de la cabeza de distograma del modelo base. Una estructura proteica se interpreta como un mínimo de `E`, y una mutación como una perturbación de `E` cuya respuesta es el desplazamiento del mínimo.

El repositorio no contiene pesos de un modelo de lenguaje ni de un plegador en el sentido habitual: contiene ficheros `.npz` con logits de distograma (76×76×64 para ubiquitina 1UBQ), centros de bin calibrados, valores pLDDT por residuo y un `config.json` con procedencia y resumen de puntuaciones. El tamaño del repositorio es de 0,0 GB, coherente con artefactos numéricos pequeños en lugar de checkpoints completos.

Su relevancia radica en que propone un enfoque de "simulación en pesos" (in-weights simulation) para proteínas: en lugar de ejecutar el modelo completo en cada consulta, se precomputan potenciales de pares que pueden minimizarse en CPU con el paquete `esmfold2-simulator`, habilitando análisis de mutaciones y exploración de paisajes energéticos sin GPU. La versión v2 añade un modo "sampler-as-simulator" que usa el muestreador de difusión del checkpoint como núcleo de simulación, con certificación de cota inferior SDP de tipo fail-closed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal propio; artefacto de potenciales de pares extraídos de la cabeza de distograma de ESMFold2.1 (modelo base de plegamiento de proteínas) |
| Parametros totales | No disponible (el repositorio no contiene pesos del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; los potenciales son matrices de distograma por residuo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (dominio biológico, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | `.npz` (NumPy), `config.json`, PDF técnico |

## Arquitectura y entrenamiento

ESM-Sim no entrena ningún modelo. Extrae, mediante el script `extract_delta.py`, los logits de distograma de los checkpoints `biohub/ESMFold2.1-Fast-Cutoff2025` y `biohub/ESMFold2.1-Cutoff2025` (con corte de PDB a 30 de junio de 2025). El artefacto principal, `ubiquitin_potentials.npz`, contiene matrices de 76×76×64 para tres configuraciones: `logits_fast` (ESMFold2.1-Fast, secuencia única), `logits_large_single` (modelo grande, secuencia única) y `logits_large_msa` (modelo grande condicionado por MSA, profundidad 16). También incluye un delta `msa_delta` que permite aplicar la corrección MSA sobre los logits de Fast, 64 centros de bin calibrados afínmente (2,0–22,0 Å, con identificación empírica frente a 1UBQ de ≈[1,1, 22,8] Å) y valores pLDDT por residuo para cada brazo.

La innovación técnica principal es la formulación del potencial como energía de pares derivada del distograma, de modo que el plegamiento se convierte en minimización de energía y las mutaciones en perturbaciones del potencial. La versión v2 introduce un enfoque "sampler-as-simulator": el muestreador de difusión del checkpoint (`fold()`) actúa como núcleo de simulación con 12–16 pasos, y se acompaña de un certificado de cota inferior SDP de tipo fail-closed que clasifica cada resultado como `CERTIFIED` o `INDETERMINATE`. Los potenciales v2 adicionales incluyen `1CRN_potentials.npz` (46 aa), `10FS_potentials.npz` (172 aa) y `1BRS_complex_potential.npz` (complejo Barnase 110 aa + Barstar 89 aa, con `chain_breaks=[110]`).

## Capacidades

- Extracción y uso de potenciales de energía de pares sobre coordenadas Cα a partir de logits de distograma de ESMFold2.1.
- Minimización de energía en CPU mediante `PairwiseEnergy` y `minimize_fast` del paquete `esmfold2-simulator`, sin necesidad de GPU para los potenciales ya publicados.
- Simulación de mutaciones puntuales como perturbaciones del potencial (por ejemplo, `I44A` y `K48A` sobre ubiquitina con semilla emparejada).
- Modo v2 "sampler-as-simulator" que emplea el muestreador de difusión del checkpoint con 12–16 pasos y certificación fail-closed (`CERTIFIED` / `INDETERMINATE`).
- Soporte de cadenas múltiples en complejos (caso `1BRS`, Barnase + Barstar, con `chain_breaks`).
- Condicionamiento por MSA (profundidad 16) y corrección delta MSA sobre los logits de la variante Fast.
- No es un modelo de generación de texto, código, visión ni tool calling; sus capacidades son exclusivamente de modelado de estructura proteica y paisajes energéticos.

## Casos de uso

- Análisis de estabilidad de mutaciones puntuales: usando los potenciales publicados de ubiquitina y el minimizador en CPU, se puede evaluar el desplazamiento del mínimo energético y el RMSD local tras una mutación (por ejemplo, `I44A` con RMSD de 0,658 Å y desplazamiento en el sitio de 0,472 Å), útil en cribados de mutagenesis in silico sin GPU.
- Predicción de estructura de proteínas de cadena única en entornos sin GPU: los potenciales precomputados permiten recuperar pliegues (11/30 en el benchmark post-cutoff con TM ≥ 0,5) mediante minimización en CPU, adecuado para validación rápida en portátiles o servidores sin acelerador.
- Modelado de complejos proteína-proteína: el potencial de dos cadenas `1BRS_complex_potential.npz` con `chain_breaks` permite simular la interfaz Barnase–Barstar, alcanzando en v2 un TM de complejo de 0,9148 y un RMSD de 1,52 Å, aplicable a cribado de interfaces de unión.
- Exploración de paisajes energéticos y comparación de variantes del modelo base: los tres brazos (`logits_fast`, `logits_large_single`, `logits_large_msa`) y el delta MSA permiten estudiar cómo el condicionamiento por MSA corrige defectos de secuencia única (panel de crambin: TM de 0,15 a 0,65).
- Reproducibilidad y auditoría de métodos de plegamiento: al ser un artefacto abierto con `config.json` de procedencia y paper adjunto, sirve para replicar experimentos de extracción de potenciales y verificar cotas de certificación fail-closed en pipelines de investigación.
- Integración en flujos de diseño de proteínas que requieran un paso de evaluación energética barato: los potenciales de pares pueden actuar como filtro previo antes de invocar el modelo completo o el muestreador de difusión, reduciendo coste computacional en candidatos descartables.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes:

| Prueba | Resultado |
|---|---|
| Ubiquitina 1UBQ, correlación de matriz de distancias vs esperada | 0,956 |
| Ubiquitina 1UBQ, RMSD corregido por quiralidad vs cristal (Fast+Δ, α=1,0) | 1,82 Å |
| Benchmark post-cutoff (n=30, no contaminado) | 11/30 pliegues recuperados con TM ≥ 0,5 (dependiente de topología) |
| Panel crambin, rescate por MSA-Δ | TM 0,15 → 0,65 |
| 1UBQ, SDE v2 (16 pasos, RTX 4090 bf16) vs minimización de potencial | SDE TM 0,7916 / 1,93 Å vs Pot TM 0,6761 / dCorr 0,9899 |
| 10FS, rescate de fallo de búsqueda | TM 0,4383 → 0,8923 |
| 10AF, fallo de potencial no rescatado | TM 0,2343 → 0,2446 |
| 10CZ, SDE vs potencial | TM 0,8844 vs 0,8898 |
| 1CRN, límite de secuencia única sin MSA | SDE TM 0,1449, Pot TM 0,2287 |
| Complejo 1BRS (Barnase + Barstar) | pTM 0,9667, pLDDT 0,950; v2 SDE TM de complejo 0,9148, RMSD 1,52 Å, dCorr 0,9917, r intercadena Cα 0,9896; v1 potencial-min TM 0,3812, r 0,7999 |
| Perturbaciones emparejadas 1UBQ (seed=0) | `I44A`: RMSD 0,658 Å, sitio 0,472 Å, ΔpLDDT −0,0015; `K48A`: RMSD 0,774 Å, sitio 0,205 Å, ΔpLDDT +0,0027 |

## Requisitos de hardware

- VRAM para inferencia: no disponible como requisito fijo; los potenciales ya publicados se minimizan en CPU sin GPU.
- La extracción de potenciales desde los checkpoints de ESMFold2.1 (script `extract_delta.py`) sí requiere GPU, aunque la model card no detalla VRAM mínima.
- Los experimentos v2 "sampler-as-simulator" se reportan ejecutados en RTX 4090 en bf16 con 16 pasos.
- Despliegue: el paquete Python `esmfold2-simulator` (módulos `energy` y `geometry`) sobre NumPy; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles de forma explícita; el coste dominante en CPU es la minimización (`minimize_fast` con 800 pasos en el ejemplo de la model card) y en GPU los 12–16 pasos del muestreador de difusión.

## Comparativa con modelos similares

| Aspecto | ESM-Sim (este artefacto) | ESMFold2.1 (modelo base) | AlphaFold2 / AlphaFold3 |
|---|---|---|---|
| Naturaleza | Potenciales de pares extraídos (`.npz`) | Modelo de plegamiento completo | Modelos de plegamiento completos |
| Pesos incluidos en el repo | No (solo logits y config) | Sí (checkpoint completo) | Sí (según distribución) |
| Ejecución en CPU | Sí, para minimización de potenciales | No en la práctica | No en la práctica |
| Condicionamiento MSA | Sí, vía `logits_large_msa` y `msa_delta` | Sí | Sí |
| Licencia | Apache-2.0 | No disponible en la información proporcionada | No disponible en la información proporcionada |
| Uso principal | Simulación de paisajes energéticos y mutaciones | Predicción de estructura | Predicción de estructura y complejos |

No se dispone de datos comparativos de benchmarks frente a AlphaFold2/AlphaFold3 en la información proporcionada; la comparativa se limita a características estructurales y de licencia.

## Limitaciones y advertencias

- No es un modelo entrenado de forma independiente: la calidad depende íntegramente de los checkpoints de ESMFold2.1 de Biohub, y el autor declara no estar afiliado ni respaldado por Biohub.
- Los potenciales publicados cubren un conjunto reducido de objetivos (ubiquitina, crambin, 10FS, complejo 1BRS); no hay cobertura general de proteínas.
- En el benchmark post-cutoff solo se recuperan 11 de 30 pliegues con TM ≥ 0,5, y la recuperación depende de la topología.
- La corrección MSA-Δ rescata defectos de secuencia única (crambin: TM 0,15 → 0,65) pero no fallos a nivel de minimización (caso 10AF: 0,2343 → 0,2446).
- Los centros de bin del distograma no están expuestos por el checkpoint; la calibración es afín y empírica (≈[1,1, 22,8] Å frente a 1UBQ), lo que introduce una fuente de aproximación.
- La certificación fail-closed SDP puede devolver `INDETERMINATE` en casos no concluyentes, lo que limita la cobertura de resultados certificados.
- No hay información sobre sesgos, alucinación en sentido lingüístico ni soporte multilingüe porque el artefacto no es un modelo de lenguaje.
- La licencia Apache-2.0 permite uso comercial del artefacto, pero el uso de los checkpoints base de Biohub puede estar sujeto a sus propios términos, no detallados en la información disponible.
- El repositorio tiene 54 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación con validación externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/TimeLordRaps/esm-sim
- Repositorio GitHub del simulador: https://github.com/TimeLordRaps/esmfold2-simulator
- Paper técnico: `paper/esm_sim.pdf` dentro del repositorio GitHub
- Demo Space: https://huggingface.co/spaces/TimeLordRaps/esm-sim-demo
- Modelo base (Fast): https://huggingface.co/biohub/ESMFold2.1-Fast-Cutoff2025
- Modelo base (large): https://huggingface.co/biohub/ESMFold2.1-Cutoff2025
