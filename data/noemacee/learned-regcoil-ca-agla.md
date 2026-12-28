# noemacee/learned-regcoil-ca-agla

## Resumen

Learned REGCOIL (`CA-AGLA v3.5` y `AGLA-Flow v2.5`) es un modelo de aprendizaje automático para la inicialización de conjuntos de bobinas (coilset) en stellarators, desarrollado por el autor de Hugging Face `noemacee`. No es un modelo de lenguaje: es un modelo generativo de flujo (*flow matching*) nativo de geometría que resuelve el problema inverso de diseño de bobinas para reactores de fusión por confinamiento magnético, integrándose con los códigos de equilibrio y optimización DESC y SIMSOPT dentro del ecosistema Proxima Fusion.

El modelo actúa como un inicializador rápido que propone configuraciones de bobinas viables antes de pasar a optimización clásica, reduciendo drásticamente el coste computacional frente a REGCOIL clásico. Su relevancia actual reside en que combina *flow matching* sobre nubes de puntos de superficie con gradientes adjuntos guiados por restricciones, ofreciendo inicializaciones cero-shot que generalizan a ejes de restricción no vistos durante el entrenamiento.

Los checkpoints se distribuyen en formato `.npz` sin pickle (`allow_pickle=False`) con verificación de paridad FP32 (`0.0e+00`), e incluyen una suite de benchmarks congelada (`Constraint-OOD-Bench v1.0`, `N=66`). El repositorio pesa 0,3 GB y contiene dos variantes principales: `ca_agla_v35.npz` (154,1 MiB) y `agla_flow_v25.npz` (146,0 MiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching nativo de geometria (Surface-Cloud) con adjunto guiado por restricciones (CA-AGLA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en FP32, paridad verificada `0.0e+00`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.npz` sin pickle (`allow_pickle=False`) |

## Arquitectura y entrenamiento

El modelo emplea *flow matching* sobre nubes de puntos de superficie (*Surface-Cloud*) para generar conjuntos de bobinas de stellarator directamente desde la geometría del plasma. La variante `CA-AGLA v3.5` incorpora un mecanismo de adjunto guiado por restricciones (*Constraint-Agnostic Adjoint-Guided*), que permite manejar ejes de restricción no vistos durante el entrenamiento pasando los parámetros de restricción como variables trazadas por JAX (`con_params`). La modalidad `agla_flow_v25.npz` es un especialista de vacío rápido que opera en CPU de un solo núcleo en 44 ms.

El entrenamiento se apoya en el ecosistema JAX/DESC/SIMSOPT y utiliza gradientes adjuntos de Biot–Savart (VJP) para guiar el flujo. No se dispone de información sobre el número de tokens, composición del dataset ni si se empleó RLHF/DPO, dado que no es un modelo de lenguaje. El modelo exige simetría stellarator (`sym=True`), `1 <= nfp <= 12` y `2 <= ncoils <= 16`. La primera llamada por cada forma `(K, nc_pad, extra_con_fn)` dispara una compilación XLA de ~25–35 s, mitigable con `JAX_COMPILATION_CACHE_DIR`.

## Capacidades

- Generación cero-shot de conjuntos de bobinas viables para stellarators con restricciones físicas no vistas en entrenamiento.
- Inicialización para DESC (integración directa vía `init_from_desc`) y SIMSOPT.
- Especialista de vacío rápido (`agla_flow_v25.npz`) ejecutable en CPU de un solo núcleo (44 ms).
- Manejo de múltiples ejes de restricción: `cad`, `hts_em`, `rebco`, `planar`, `composed` y `finite_beta`.
- Generalización geométrica arbitraria `(M, N, nfp, nc)` demostrada en `Geometry-OOD v1.1`.
- Handoff a optimización clásica CG-GN con `+40` iteraciones para refinamiento posterior.
- Verificación física mediante 8 puertas físicas (`8/8 gates`) y análisis de Poincaré de 150 tránsitos (`fe_free = 0.0019–0.0117`).
- No dispone de capacidades de lenguaje, visión, audio, tool calling ni agentes.

## Casos de uso

- **Inicialización de bobinas para diseños W7-X y variantes**: usando `init_from_desc(eq, ncoils=5, reqs=(0.30, 0.70, 3.5, 0.015))` sobre el equilibrio `W7-X` de DESC se obtiene un coilset inicial en decenas de milisegundos en GPU, reduciendo el coste frente a REGCOIL clásico (`14,7×` en el handoff de `+40 CG-GN`).
- **Exploración de restricciones de materiales**: el modelo generaliza cero-shot a ejes como `rebco` (cintas superconductoras de alta temperatura) o `planar` (bobinas planas), útil para evaluar viabilidad de fabricación antes de comprometer recursos de optimización.
- **Diseño de stellarators con `finite_beta`**: la generalización a `finite_beta` (80,0% en OOD) permite inicializar configuraciones con presión de plasma no nula, necesarias para reactores de fusión realistas.
- **Cribado rápido de geometrías arbitrarias**: con `Geometry-OOD v1.1` el modelo cubre configuraciones `(M, N, nfp, nc)` fuera de distribución, permitiendo descartar geometrías inviables en segundos antes de lanzar optimizaciones costosas.
- **Pipeline de optimización híbrido**: combinando `CA-AGLA v3.5` (K=1 o K=16) con un posterior `+40 CG-GN`, se logra un 66,7% de éxito en `Constraint-OOD-Bench v1.0`, frente al 4,5% de REGCOIL clásico.
- **Integración en flujos SIMSOPT**: la inicialización `SIMSOPT iter_0 = 66,7%` (8/12) permite arrancar optimizaciones de SIMSOPT desde un punto mucho más cercano a la solución factible, acortando el número de iteraciones.
- **Validación física automatizada**: las 8 puertas físicas y los análisis de Poincaré de 150 tránsitos permiten filtrar candidatos antes de simulaciónes de transporte de partículas completas.

## Benchmarks y rendimiento

Resultados publicados en la model card (DESC `float64`, malla `80×80`, 0-Slack, 8/8 puertas físicas):

| Benchmark | Metrica | CA-AGLA v3.5 | Referencia |
|---|---|---|---|
| Constraint-OOD v1.0 (N=66, K=1) | Exito | 53,0% (35/66), score 0,921 | PHR-AL CG-GN K=16: 27,3% (1,94× menos) |
| Constraint-OOD v1.0 (N=66, K=16) | Exito | 56,1% (37/66), score 0,939 | — |
| Constraint-OOD + 40 CG-GN | Exito | 66,7% (44/66) | REGCOIL clasico: 4,5% (14,7×) |
| SIMSOPT iter_0 | Exito | 66,7% (8/12) | — |
| Geometry-OOD v1.1 ID-60 | s0 → s40 | 0,450 → 0,667 (mean 0,953) | — |
| Geometry-OOD v1.1 OOD-64 | s0 → s40 | 0,344 → 0,609 (1,70× REGCOIL) | agla_flow_v25: 0,703 en 44 ms CPU |
| DESC-1000 (6 killer shapes) | mean | 0,710 (2/6 PHYS, 6/6 linked) | DESC REGCOIL: 0,290 (2,45×) |

Por eje de restricción no vista (K=16): `cad 58,3%`, `hts_em 45,5%`, `rebco 58,3%`, `planar 58,3%`, `composed 50,0%`, `finite_beta 80,0%`. Tiempos: K=1 en 70,1 ms GPU (24 Biot–Savart VJP); K=16 en 559 ms GPU (384 Biot–Savart VJP).

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible explícitamente; checkpoints de ~154 MiB en FP32, por lo que la huella de pesos es baja (<1 GB) y el grueso del consumo proviene de XLA y buffers intermedios.
- **GPU recomendadas**: no se especifica un modelo concreto; el autor reporta tiempos en GPU (70,1 ms para K=1, 559 ms para K=16) sin detallar la tarjeta empleada.
- **CPU**: `agla_flow_v25.npz` en modo `agla` funciona en CPU de un solo núcleo en 44 ms (vacío especialista).
- **Compilación**: primera llamada por forma `(K, nc_pad, extra_con_fn)` requiere ~25–35 s de compilación XLA; configurar `JAX_COMPILATION_CACHE_DIR` para evitar recompilaciones.
- **Opciones de despliegue**: JAX (principal), integración con DESC y SIMSOPT vía `pip install -e ".[desc,hub]"` o `".[simsopt,hub]"`. El README menciona además solvers híbridos ONNX FP32 puro publicados en `CoilStellaration-Bench`.
- **Latencia y throughput**: 70,1 ms (K=1, GPU), 559 ms (K=16, GPU), 44 ms (CPU 1-core, vacío especialista).

## Comparativa con modelos similares

No existen modelos comparables de la misma categoría (inicialización de bobinas de stellarator mediante flow matching) publicados de forma amplia. La referencia clásica disponible en los benchmarks es REGCOIL y el optimizador PHR-AL CG-GN:

| Modelo / metodo | Enfoque | Constraint-OOD v1.0 | Coste computacional | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CA-AGLA v3.5 (K=1) | Flow matching + adjunto | 53,0% | 70,1 ms GPU, 24 BS VJP | MIT | Hugging Face + GitHub |
| CA-AGLA v3.5 (K=16) | Flow matching + adjunto | 56,1% | 559 ms GPU, 384 BS VJP | MIT | Hugging Face + GitHub |
| PHR-AL CG-GN (K=16) | Optimizacion clasica | 27,3% | 2.756 ms, 3.456 BS calls | no disponible | no disponible |
| REGCOIL clasico | Metodo clasico | 4,5% | mucho mayor | no disponible | codigo publico |
| AGLA-Flow v2.5 | Flow matching vacio | no disponible | 44 ms CPU 1-core | MIT | Hugging Face |

## Limitaciones y advertencias

- Requiere simetría stellarator (`sym=True`) y no cubre configuraciones asimétricas.
- Restricciones duras de rango: `1 <= nfp <= 12` y `2 <= ncoils <= 16`; fuera de este rango el comportamiento no está garantizado.
- La primera llamada por forma de entrada dispara compilación XLA de 25–35 s; sin `JAX_COMPILATION_CACHE_DIR` el coste se repite entre sesiones.
- Los checkpoints FP32 verifican paridad `0.0e+00`, pero no se distribuyen versiones cuantizadas oficiales.
- El rendimiento reportado es sobre benchmarks congelados del autor; no hay validación independiente publicada.
- `DESC-1000` solo alcanza `2/6` estrictamente físicos (`PHYS`) en las 6 formas denominadas "killer shapes", frente a `6/6` linked.
- Algunos ejes OOD quedan por debajo del 50% (por ejemplo, `hts_em 45,5%`), lo que limita su uso directo sin handoff a optimización clásica.
- Licencia MIT: sin restricciones de uso comercial declaradas, pero el usuario debe verificar el cumplimiento de las licencias de DESC, SIMSOPT y JAX de los que depende.
- No dispone de idiomas ni capacidades de lenguaje; no es adecuado para tareas NLP.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/noemacee/learned-regcoil-ca-agla
- Codigo fuente y benchmarks: https://github.com/noemacee/coilstellaration-bench-work
- Informe tecnico CA-AGLA v3.5: https://github.com/noemacee/coilstellaration-bench-work/blob/main/docs/CA_AGLA_V35_REPORT.md
- Informe Constraint-OOD: https://github.com/noemacee/coilstellaration-bench-work/blob/main/docs/CONSTRAINT_OOD_BENCH.md
