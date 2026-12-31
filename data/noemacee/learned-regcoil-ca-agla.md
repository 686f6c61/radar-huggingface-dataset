# noemacee/learned-regcoil-ca-agla

## Resumen

Learned REGCOIL (`CA-AGLA v4.5 Clean`) es un modelo de aprendizaje profundo desarrollado por el usuario noemacee que actúa como inicializador de bobinas (coilset initializer) para flujos de trabajo de stellarators en DESC y SIMSOPT. Resuelve el problema de la inicialización lenta y costosa del método clásico REGCOIL: en lugar de ejecutar la optimización clásica completa, predice una nube de superficie de bobinas en 3D que sirve como punto de partida para el optimizador posterior.

El modelo combina una etapa de flow matching (sistema 6-Heun Flow S1, 20,47 M de parámetros) con una etapa GRU de tres ecuaciones (S2, 1,75 M de parámetros), con 22,22 M de parámetros en total. Su relevancia actual reside en que reduce el coste de inicialización a decenas de milisegundos (65 ms en GPU en la configuración K=1) y logra un 66,7 % de aciertos en el benchmark Constraint-OOD-Bench v1.0 (K=16), frente al 0,0 % de REGCOIL clásico en K=1, con una licencia MIT permisiva y checkpoints sin pickle (`allow_pickle=False`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching (6-Heun Flow, etapa S1) + GRU de 3 ecuaciones (etapa S2) |
| Parametros totales | 22,22 M (20,47 M S1 + 1,75 M S2) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo fisico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | NPZ (checkpoints sin pickle, `allow_pickle=False`) con verificacion SHA256 |

## Arquitectura y entrenamiento

El modelo es un híbrido de dos etapas orientado a la generación de geometrías de bobinas: una etapa de flow matching con integrador Heun de 6 pasos (S1, 20,47 M de parámetros, sin destilación) y una etapa GRU de tres ecuaciones (S2, 1,75 M de parámetros). La versión `CA-AGLA v4.5 Clean` se entrenó al 100 % desde cero sobre un conjunto de datos purgado con simetría cuádruple y gauge Fourier 16, con 0 fugas sobre 822 formas de evaluación protegidas y 57 identificadores QUASR, restringida estrictamente a `ALLOWED_TRAIN_AUX_CONSTRAINTS` y con 8/8 puertas físicas y topológicas aprobadas en K=16.

La model card reporta variantes previas: `CA-AGLA v4` (destilada de 3 NFE, 1,75 M en S2), `CA-AGLA v4.5 Clean` (entrenamiento de 11k pasos), `ca-agla-v4-explorer` (5k pasos), `CA-AGLA v3.5` (4,31 M en S2) y `AGLA-Flow v2.5`, esta última optimizada para vacío rápido (~18 ms en GPU, 38-50 ms en CPU de un núcleo). El framework de ejecución es JAX.

## Capacidades

- Predicción de nubes de superficie de bobinas 3D para inicialización de optimización de stellarators.
- Integración directa con DESC (`init_from_desc`) y SIMSOPT como inicializador drop-in de REGCOIL.
- Generación de candidatos estocásticos mediante flow matching (múltiples muestras K por forma de equilibrio).
- Cumplimiento de restricciones físicas y topológicas (8/8 puertas a K=16) y manejo de restricciones de reactor no vistas (6 ejes en Constraint-OOD-Bench v1.0).
- Ejecución en GPU vía JAX/CUDA y en CPU de un solo núcleo (~38-50 ms en AGLA-Flow v2.5).
- Verificación de integridad de checkpoints mediante SHA256 sin deserialización de pickle.
- No se documentan capacidades de texto, código, visión, tool calling ni multilingües.

## Casos de uso

- Inicialización acelerada de optimizaciones REGCOIL en estudios de diseño de stellarators: el modelo genera una nube de bobinas en 65 ms (K=1) que sustituye a miles de iteraciones de REGCOIL clásico (1.563 ms) y reduce el coste de barridos paramétricos masivos.
- Diseño de bobinas bajo restricciones de reactor inusuales: el conjunto Constraint-OOD-Bench v1.0 cubre 6 ejes de restricción no vistos, con un 73,5 % de aciertos G-OOD a K=16, útil para explorar configuraciones fuera de distribución.
- Flujos de trabajo con DESC: la API `LearnedRegcoil.from_pretrained("ca-agla-v4.5").init_from_desc(eq, ncoils=5, reqs=...)` produce un coilset directamente desde un equilibrio DESC como el W7-X, integrable en pipelines de diseño.
- Pipelines CI/CD para validación de geometrías: la verificación SHA256 de checkpoints y la ausencia de pickle permiten automatizar tests de regresión de bobinas en entornos restringidos.
- Optimización de vacío rápido con `AGLA-Flow v2.5`: con ~18 ms en GPU y 38-50 ms en CPU de un núcleo, es adecuado para bucles de búsqueda en tiempo real o evaluación masiva de candidatos.
- Investigación en física de plasma: el modelo sirve como referencia reproducible (benchmarks congelados COOD v1.0, N=66) para comparar métodos de inicialización clásicos frente a aprendidos.
- Prototipado en hardware modesto: la inferencia en CPU de un solo núcleo permite probar el pipeline sin GPU dedicada.

## Benchmarks y rendimiento

| Modelo | COOD v1.0 K=1 (ms) | COOD v1.0 K=16 (G-OOD / ref-10) | ID-60 s40 | OOD-64 s40 (media) | Holdout-30 cov@0.50a | DESC-1000 |
|---|---:|---:|---:|---:|---:|---:|
| REGCOIL clásico | 0,0 % (1.563) | 0,0 % (0,0 % / 0 %) | 0,300 | 0,359 (0,772) | — | 0,290 |
| CG-GN clásico sin handicap (v4.5 S1, 3.456 BS) | — | 39,4 % (41,2 % / 30 %) | — | — | — | — |
| Arm B-Large limpio (20,47 M det_1pass, 5k) | 43,9 % (60,0) | 50,0 % (41,2 % / 40 %) | — | — | — | — |
| CA-AGLA v4 (destilado legado, 11k) | 54,5 % (62,0) | 62,1 % (64,7 % / 50 %) | 0,683 | 0,688 (0,949) | 0,366 | 0,719 |
| CA-AGLA v4.5 Clean (11k, 16-gauge-clean) | 65,2 % (65,0) | 66,7 % (73,5 % / 60 %) | 0,650 | 0,594 (0,968) | 0,459 | 0,721 |

Según la model card, `CA-AGLA v4.5 Clean` obtiene un 65,2 % de aciertos en COOD v1.0 K=1 con 65 ms de latencia, un 66,7 % en K=16 (73,5 % G-OOD, 60 % ref-10), un s40 de 0,650 en ID-60 a K=1 z_0=0 (49 ms; 0,633 en K=16 MAP), una media de 0,968 en OOD-64 y 0,721 en DESC-1000. La variante `AGLA-Flow v2.5` reporta ~18 ms en GPU y 38-50 ms en CPU de un núcleo, con un s40 de 0,703 en OOD-64.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint principal ocupa 84,8 MiB en disco y el total del repositorio 0,6 GB, con lo que la inferencia es viable en memoria muy reducida.
- GPU recomendadas: no disponible; se requiere GPU con soporte CUDA vía JAX (la model card inicializa CUDA antes de importar DESC).
- Cabe en GPU de consumo: no disponible; con 22,22 M de parámetros el modelo es de tamaño muy reducido y no hay indicios de que requiera hardware de datacenter.
- Opciones de despliegue: ejecución nativa en JAX/CUDA o CPU de un núcleo; integración vía `lib.learned_regcoil` con DESC y SIMSOPT. No se documentan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este modelo).
- Latencia: 65 ms en COOD K=1 (CA-AGLA v4.5 Clean, GPU), 49 ms en ID-60 K=1 z_0=0, ~18 ms en GPU y 38-50 ms en CPU de un núcleo para AGLA-Flow v2.5. Throughput no disponible.

## Comparativa con modelos similares

| Alternativa | Parámetros | Enfoque | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REGCOIL clásico | — | Optimizador físico directo | 0,0 % COOD K=1 (1.563 ms); s40 0,300 en ID-60 | no disponible | Librería estándar de stellarator |
| CG-GN clásico (v4.5 S1) | — | Gradiente conjugado Gauss-Newton (3.456 BS) | 39,4 % COOD K=16 (41,2 % G-OOD) | no disponible | Implementacion de referencia del autor |
| Arm B-Large (det_1pass, 5k) | 20,47 M | Determinista de un paso | 43,9 % COOD K=1 (60 ms); 50,0 % K=16 | no disponible | Ablation del mismo autor |
| CA-AGLA v4 | 22,22 M (1,75 M S2) | Flow matching destilado 3 NFE | 54,5 % COOD K=1 (62 ms); 62,1 % K=16; s40 0,683 ID-60 | MIT | Checkpoint legado en el mismo repo |
| AGLA-Flow v2.5 | no disponible | Flow matching para vacío | s40 0,703 OOD-64; ~18 ms GPU | MIT | Checkpoint en el mismo repo |

## Limitaciones y advertencias

- No se documentan sesgos, pero el rendimiento depende estrictamente de la distribución de equilibrio utilizada en entrenamiento (16-gauge Fourier y simetría cuádruple); las configuraciones fuera de esa familia pueden degradar la inicialización.
- Riesgo de inicializaciones que no satisfacen los gates físicos: aunque se reportan 8/8 puertas a K=16, a K=1 los porcentajes de acierto bajan al 65,2 % en COOD y al 49 ms en ID-60.
- En Holdout-30, `CA-AGLA v4.5 Clean` (0,459) queda por detrás de Arm D (0,479) y de M3 dirigido (0,541) a 0,50a, según la propia model card.
- No es un modelo de lenguaje: no tiene capacidades de texto, código ni multilingüismo; los campos de idioma, contexto y cuantización no son aplicables.
- El despliegue requiere el entorno JAX/DESC/SIMSOPT y la librería `lib.learned_regcoil` del作者的 repositorio; no existen integraciones estándar de inferencia de LLM.
- La licencia MIT permite uso comercial sin restricciones documentadas, pero no se detallan cláusulas adicionales sobre el conjunto de datos de entrenamiento.
- La verificación SHA256 de checkpoints es responsabilidad del usuario para garantizar la integridad del fichero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noemacee/learned-regcoil-ca-agla
- Repositorio de código, guía y informes técnicos auditados: https://github.com/noemacee/coilstellaration-bench-work
