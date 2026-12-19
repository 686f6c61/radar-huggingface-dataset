# wdashidsdfd/Fluid-ASPIRE

## Resumen

Fluid-ASPIRE es un framework de programación en espacio de pesos (weight-space programming) para modelos de operador neuronal aplicados a dinámica de fluidos y gestión térmica. Lo desarrolla el usuario wdashidsdfd y se publica en Hugging Face bajo licencia MIT. No es un modelo de lenguaje: es un conjunto de checkpoints, datasets y código de reproducción para resolver problemas de CFD (dinámica de fluidos computacional) y refrigeración líquida de chips mediante un backbone U-FNO (Fourier Neural Operator) complejo y cabezas de lectura basadas en DCT-II real con descomposición de Cholesky-Schur.

La propuesta técnica central es la "absorción" de nuevas tareas mediante edición cerrada de pesos (Schur-complement absorption), con cero parámetros nuevos y tiempos de cómputo declarados de 70–115 ms. El repositorio incluye siete conjuntos de datos de dominios industriales (alas 2D/3D, chips 2D/3D, turbulencia LES) y checkpoints entrenados exclusivamente con el split de entrenamiento. La versión v8 añade una auditoría declarada de "cero fuga" con conjuntos OOD de geometrías únicas y protocolos separados de edición de pesos (protocolo A) y generalización sin solver (protocolo B).

El tamaño del repositorio es de 8,7 GB, lo que refleja principalmente los datasets y checkpoints en formato PyTorch (`.pt`). No se proporcionan parámetros totales del backbone, longitud de contexto ni idiomas, al no tratarse de un modelo lingüístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-FNO (Fourier Neural Operator) complejo con cabeza de lectura DCT-II real y Cholesky-Schur; framework de weight-space programming |
| Parametros totales | No disponible (el autor declara "+0 Params" para el mecanismo de absorción, no para el backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de operador neuronal, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |
| Tamano del repositorio | 8,7 GB |
| Dominios | CFD aerodinamico (Aero-ASPIRE) y gestion termica de chips (Thermo-ASPIRE) |
| Tiempo de absorcion declarado | 70–115 ms |
| Hardware de referencia | RTX PRO 5000 72 GB |

## Arquitectura y entrenamiento

El backbone es un U-FNO con representación compleja en el dominio de Fourier, combinado con cabezas de lectura basadas en DCT-II real no periódica en 2D y 3D y una descomposición de Cholesky-Schur. El mecanismo de "absorción" permite incorporar una nueva tarea o geometría editando los pesos de la cabeza de lectura de forma cerrada (sin optimización iterativa), lo que el autor denomina "pure Schur-complement absorption". Se incluyen además tres checkpoints de Bilevel Meta-DCT.

El entrenamiento se realiza únicamente sobre el split `train` de cada dataset. La versión v8 introduce un protocolo de auditoría con conjuntos OOD de geometrías únicas (24/24 en `commercial_thermo_ood24_unique_ds.pt`) con comprobaciones MD5 para garantizar cero solapamiento entre `train`, `id_test`, `anc` y `heldout`. Se distinguen dos protocolos: el protocolo A evalúa la fidelidad de la edición de pesos y la ausencia de olvido catastrófico frente a un baseline de fine-tuning Adam sobre la misma cabeza de lectura; el protocolo B evalúa la generalización a geometrías no vistas sin solver en tiempo de test y sin selección de hiperparámetros sobre el conjunto de test.

## Capacidades

- Predicción de campos de velocidad (`u`), presión (`p`), temperatura (`T`), temperatura máxima (`Tmax`), coeficientes aerodinámicos (`CL`, `CD`) y caída de presión (`ΔP`) en dominios de CFD y refrigeración.
- Generalización a geometrías no vistas sin ejecutar un solver numérico en inferencia (protocolo B).
- Absorción continua de múltiples tareas en un único modelo mediante edición cerrada de pesos, con métrica de backward transfer (`BWT`) reportada.
- Soporte de escenarios Zero-GT (sin ground truth en anclas) y Few-Shot CFD (con anclas).
- Aplicación en 2D y 3D (alas, chips, turbulencia LES a Re=5000).
- No dispone de generación de texto, razonamiento lingüístico, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Diseño aerodinámico de alas 2D y 3D: el modelo predice campos de velocidad y presión sobre geometrías de perfil alar y alas con flap, permitiendo explorar variantes geométricas sin lanzar una simulación CFD completa por cada candidato.
- Refrigeración líquida de chips (2D y 3D): estimación de campos de temperatura, `Tmax` y caída de presión en canales serpentinos y geometrías híbridas, útil para cribar diseños de disipadores antes de validar con simulación de alta fidelidad.
- Turbulencia LES a Re=5000: predicción de campos instantáneos y coeficientes de arrastre en flujos turbulentos, con la advertencia declarada de que la fase de transitorios caóticos es difícil de extrapolar.
- Absorción incremental de nuevas familias de geometría: un equipo puede incorporar una nueva tarea (por ejemplo, un nuevo tipo de canal) editando la cabeza de lectura en 70–115 ms sin reentrenar el backbone, lo que reduce el coste de mantenimiento de un modelo multi-dominio.
- Sustitución de solver en bucles de optimización de diseño: al no requerir solver en inferencia (protocolo B), el modelo puede integrarse en optimización bayesiana o búsqueda de geometrías donde se evalúan cientos de candidatos.
- Benchmarking de métodos de weight-space programming: el repositorio incluye datasets, checkpoints y scripts de auditoría (`run_clean_audit_v8.py`) que sirven como banco de pruebas reproducible para comparar técnicas de edición de pesos frente a fine-tuning.
- Docencia e investigación en neural operators: los siete dominios y los protocolos A/B documentados permiten estudiar olvido catastrófico y generalización OOD en operadores neuronales con condiciones controladas de cero solapamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en protocolo B (generalización sin solver, 0 % de solapamiento MD5):

| Trayectoria | Base (`HeldOut`) | Fluid-ASPIRE | Mejora |
|---|---|---|---|
| `hl3d` 3D flap | u 7,00 % / p 24,36 % | u 2,63 % / p 7,94 % | u 2,66× / p 3,07× |
| `wing3d` 3D ala | u 4,28 % / p 12,25 % | u 3,32 % / p 7,49 % | p 1,64× |
| `chip2d_unique24` | u 20,63 % / Tmax 38,33 °C / ΔP 29,50 % | u 14,75 % / Tmax 30,27 °C / ΔP 20,92 % | — |
| `chip2d_orig_clean12` | u 13,84 % / Tmax 57,16 °C / ΔP 24,14 % | u 4,59 % / Tmax 22,56 °C / ΔP 5,10 % | u 3,02× / ΔP 4,73× |
| `airfoil_hl` | u 22,26 % / CL 49,70 % / CD 24,43 % | u 16,61 % / CL 20,38 % / CD 16,51 % | CL 2,44× |
| `airfoil_re500` | u 5,90 % / p 16,49 % / CD 4,04 % | u 5,37 % / p 15,89 % / CD 3,29 % | CD −18,4 % |
| `chip3d` | u 18,03 % / T 15,25 % / Tmax 6,67 °C | u 18,21 % / T 14,15 % / Tmax 6,28 °C | mejora en T, u plano |
| `turb5000` | u 10,99 % / p 30,19 % / CD 18,22 % | u 11,44 % / p 29,87 % / CD 15,91 % | CD −13 % |

Resultados declarados en protocolo A (absorción continua frente a Adam sobre la misma cabeza de lectura):

| Trayectoria | Adam | Fluid-ASPIRE | Ventaja OOD |
|---|---|---|---|
| `chip2d_unique24` | OOD u 22,29 % / ID u 24,96 % | OOD u 0,94 % / ID u 8,39 % / BWT +0,465 % | 23,8× |
| `airfoil_re500` | OOD u 13,59 % / ID u 13,22 % | OOD u 0,63 % / ID u 2,81 % / BWT +0,350 % | 21,6× |
| `airfoil_hl` | OOD u 23,47 % / ID u 22,50 % | OOD u 2,84 % / ID u 3,73 % | 8,3× |
| `turb5000` | OOD u 19,31 % / ID u 17,41 % | OOD u 0,80 % / ID u 4,78 % / BWT +0,064 % | 24,1×–62× |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- Hardware de referencia declarado por el autor: NVIDIA RTX PRO 5000 con 72 GB de VRAM.
- VRAM estimada para inferencia: no disponible de forma desglosada; el repositorio ocupa 8,7 GB en disco entre datasets y checkpoints, por lo que la inferencia probablemente requiere una fracción de esa memoria, pero el dato exacto no se publica.
- GPU recomendadas: RTX PRO 5000 72 GB (usada en los experimentos); no se documentan resultados en A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no confirmado; no hay datos de ejecución en GPUs de menos de 24 GB.
- Opciones de despliegue: inferencia en PyTorch nativo (dependencias: `torch`, `numpy`, `scipy`, `matplotlib`, `Pillow`, `huggingface_hub`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el autor declara 70–115 ms para el proceso de absorción de pesos; no se publican latencias de inferencia por muestra.

## Comparativa con modelos similares

No se dispone de una comparativa directa con otros frameworks de weight-space programming o neural operators en la información proporcionada. Como referencia de categoría, los modelos comparables serían operadores neuronales como FNO, U-Net o DeepONet aplicados a CFD, pero no hay datos de rendimiento de esos modelos en los mismos datasets dentro de la información disponible.

| Modelo | Tipo | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fluid-ASPIRE | U-FNO + Schur weight-space programming | No disponible | MIT | Hugging Face (repo 8,7 GB) |
| FNO / U-FNO estándar | Fourier Neural Operator | No disponible | variable | librerías académicas |
| DeepONet | Operator network | No disponible | variable | librerías académicas |

## Limitaciones y advertencias

- El modelo no es un LLM: no genera texto, no razona en lenguaje natural y no soporta tool calling ni agentes. Cualquier uso fuera de CFD o gestión térmica no está justificado.
- Los benchmarks son autoinformados por el autor; no consta replicación independiente.
- La auditoría "cero fuga" se basa en comprobaciones MD5 declaradas por el autor; conviene verificar los scripts de auditoría antes de confiar en las cifras en producción.
- En `chip3d` y `turb5000` el autor reconoce explícitamente límites: la velocidad no mejora en `chip3d` y la fase de transitorios caóticos en LES no se extrapola bien.
- El autor declara que en `chip2d_unique24` no hay transferencia positiva en LOFO entre grandes familias (por ejemplo, serpentina frente a híbrida).
- No se documentan sesgos, pero al ser un modelo físico entrenado con datasets sintéticos o de simulación, su validez fuera de la distribución de entrenamiento (geometrías, números de Reynolds, fluidos) no está garantizada.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre precisión en aplicaciones de ingeniería críticas; los resultados deben validarse con solver antes de decisiones de diseño.
- El repositorio no incluye model card en castellano ni documentación de parámetros del backbone, lo que dificulta estimar coste computacional de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/wdashidsdfd/Fluid-ASPIRE
- Paquete de reproducción incluido en el repo: `Fluid_ASPIRE_Repro_Package.zip`
- Script de auditoría v8: `schur_wsp/run_clean_audit_v8.py` (dentro del paquete de reproducción)
- Generador de dataset OOD único: `schur_wsp/generate_chip2d_unique_ood24.py`
- Informe técnico: `docs/fluid_aspire_technical_report.md` (dentro del paquete de reproducción)
