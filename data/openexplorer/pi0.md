# OpenExplorer/Pi0

## Resumen

OpenExplorer/Pi0 es un modelo visiomotor-acción (VLA, vision-language-action) pensado para robótica y derivado de `lerobot/pi0_base`, el modelo base de Physical Intelligence para LeRobot. OpenExplorer publica un paquete listo para funcionar en las placas Horizon Matrix6P (J6P / `nash-p`), con los tres bloques funcionales compilados como grafos estáticos HBM para la BPU: un codificador visual SigLIP-So400m/14, un prefijo multimodal PaliGemma Gemma-2B y un experto de acción Gemma-300M con Flow Matching.

El modelo original tiene 3,501B de parámetros en el checkpoint y 2,711B activos en la inferencia. Lo relevante de esta versión no es tanto el modelo en sí como la cadena de cuantización y despliegue: cuantización estática W8A8 en visión y VLM, W4A8 en el experto, tres HBM que suman 2,36 GiB de memoria HBM y cero operaciones en CPU. En el dispositivo, la rejilla completa de 10 pasos de Euler termina en 96,22 ms, lo que equivale a 10,39 Hz y 519,6 pasos de acción por segundo. Es, por tanto, una referencia concreta de cómo llevar un VLA a un SoC de automoción o de iA embebida sin volver a formular el problema.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA híbrido: SigLIP-So400m/14 (27 capas) + PaliGemma Gemma-2B (18 capas) + Action Expert Gemma-300M (18 capas) con Flow Matching Euler de 10 pasos |
| Parámetros totales | 3,501B (checkpoint, incluye `lm_head` con pesos compartidos y no utilizados) |
| Parámetros activos | 2,711B en inferencia (visión 414,8M + VLM 1,982B + experto 314,7M) |
| Longitud de contexto | No disponible como ventana de texto; la secuencia del prefijo VLM es S = 816 (3 × 256 patch + 48 tokens) |
| Tipos de cuantización | W8A8 estático (visión y VLM) y W4A8 (experto, con AutoClip + GPTQ estreamentamente) |
| Idiomas soportados | zh, en |
| Licencia | `other` / `openexplorer-llm` (archivo LICENSE en el repositorio) |
| Formato de pesos | HBM propietario Horizon (BPU) para el despliegue; el repositorio base `lerobot/pi0_base` en safetensors |

## Arquitectura y entrenamiento

El modelo es un VLA de tres etapas. Primero, un torre de visión SigLIP-So400m/14 (27 capas, 224×224, 256 patch por vista) con proyector multimodal, que consume hasta tres cámaras (`B=2` efectivo, duplicando y saltando la tercera vista vacía). Segundo, un prefijo multimodal PaliGemma Gemma-2B de 18 capas que mantiene la secuencia completa S = 816 = 3 × 256 + 48 y produce 36 tensores de KV Cache persistentes. Tercero, un experto de acción Gemma-300M de 18 capas con MLP de acción, estado y tiempo, que ejecuta diez pasos de Flow Matching de Euler y devuelve un bloque de 50 × 32 acciones (7 DoF efectivos).

En el lado del entrenamiento, el repositorio es un `finetune` de `lerobot/pi0_base`, desarrollado por despierta y no ajustado fuera del dominio de robótica general. OpenExplorer describe 1.493 trayectorias de calibración para la cuantización, estrictamente disjuntas de las 200 trayectorias de validación usadas en aceptación. Los detalles de composición del dataset original, número de tokens previos ni si hubo RLHF o DPO no están disponibles en la información proporcionada.

Las innovaciones destacadas son de despliegue. Hay cuantización estática de activaciones al 100 %, SmoothQuant con α = 0,75 en las capas de Norm y `up→down` del Gemma, protección de operadores sensibles, alineación del sufijo a S = 64 para que el experto trabaje con bloques compatibles con el hardware, y reenvío de KV Cache sin copia entre VLM y experto, pasando de 1,11 ms a 0,00 ms. Todo el grafo corre en BPU, sin operaciones en CPU.

## Capacidades

- Generación de acciones robóticas de 7 DoF (posición, orientación y pinza) a partir de observaciones visuales y comandos de lenguaje.
- Control continuo con bloques de acción de 50 pasos (`chunk_size = 50`) ejecutados a 10,39 Hz en el dispositivo.
- Comprensión de instrucciones en chino e inglés.
- Entrada multi-cámara de hasta tres vistas en el prefijo VLM (la vista vacía se omite dinámicamente).
- Razonamiento visiolingüístico intermedio a través del prefijo PaliGemma; no hay un modo de "pensamiento" explícito ni una etiqueta de razonamiento documentada.
- Salida determinista: 5/5 igualdad bit a bit en 5 ejecuciones consecutivas sobre 200 muestras.
- No soporta, según los datos disponibles: llamada a herramientas, agentes de múltiples pasos, audio, visión general fuera del dominio robótico, ni diálogo libre.

## Casos de uso

- Manipulación de brazo robótico en placas integradas: el experto de flujo produce el bloque de acción en 38,09 ms (3,81 ms por paso) y el prefijo VLM se reutiliza entre pasos; la latencia de 96,22 ms permite bucles de control por debajo de 100 ms.
- Benchmark y aceptación de la cuantización W4A8/W8A8: las 200 trayectorias LIBERO adjuntas (40 tareas, 10.000 pasos) sirven para comparar la salida HBM con la referencia FP32 con MAE de 0,03651 y coseno de 0,9601, antes de sustituir el experto por pesos ajustados al dominio.
- Integración en daemon robótico de largo plazo: el repositorio incluye `bin/pi0_ucp_daemon` y `run_daemon.sh`; la carga fría de 9,30 s se paga una sola vez y el daemon no recarga pesos en cada inferencia.
- Sustitución de pesos ajustados al dominio: el flujo de calibración, compilación y despliegue de UCP se puede repetir con pesos de ajuste fine como `pi0_libero`; la base actual es `pi0_base`, con MAE frente a las demostraciones LIBERO de 0,34118 en FP32, y el modelo cuantizado solo añade +0,00138.
- Evaluación con validación cruzada con la instrucción en dos idiomas: los comandos en chino e inglés se pueden pasar por la misma tubería (VLM S = 816) y comparar la consistencia de coseno de la acción por idioma.
- Integración con la puerta de enlace OpenAI-compatible de referencia: el directorio `web/` permite probar la tubería a través de una interfaz conocida antes de conectar el robot real.
- Desarrollo de cámaras y patch de entrada: la alineación a S = 64 y el `B=2` efectivo documentan cómo escalar la longitud de secuencia del sufijo sin perder las 0 operaciones en CPU.

## Benchmarks y rendimiento

Las métricas disponibles son de dispositivo y de precisión numérica, no de benchmarks de lenguaje tipo MMLU o HumanEval.

| Métrica | OpenExplorer/Pi0 (Matrix6P) | Referencia |
|---|---:|---|
| Latencia de fin a fin (10 pasos de Euler) | 96,22 ms | 108,68 ms en el baseline W8A8 y 103,21 ms tras alinear S = 64 y hacer K/V sin copia |
| Frecuencia de cierre de bucle | 10,39 Hz | 9,20 Hz en el baseline |
| Rendimiento de acciones | 519,6 acciones/s | — |
| Latencia de 200 muestras libres | media 97,31 ms, p95 97,82 ms, máx. 99,55 ms (200/200 < 100 ms) | — |
| Visión (B = 2, 27 capas) | 12,63 ms | 12,68 ms en el baseline |
| Prefijo VLM (S = 816) | 44,52 ms | 44,58 ms en el baseline |
| Reenvío de K/V (36 tensores) | 0,00 ms (sin copia) | 0,30–1,11 ms |
| 10 × experto (S = 64, 18 capas) | 38,09 ms (3,81 ms por paso) | 49,38 ms en el baseline |
| Coseno de acción 7 DoF (media / mediana) | 0,9601 / 0,9830 | frente a FP32 |
| MAE de acción 7 DoF (50 pasos / paso 0) | 0,03651 / 0,03750 | frente a FP32 |
| RMSE / MSE de acción 7 DoF | 0,08281 / 0,006858 | frente a FP32 |
| Consistencia de signo de la pinza | 94,89 % (98,63 % en \|g\| ≥ 0,1) | frente a FP32 |
| MAE frente a LIBERO GT | 0,34256 (+0,00138) | FP32: 0,34118 |
| RMSE frente a LIBERO GT | 0,57262 (+0,00375) | FP32: 0,56886 |
| Valores NaN/Inf y determinismo | 0 NaN · 5/5 BIT_EXACT | 200/200 sin anomalías |

MAE por dimensión frente a FP32 (200 muestras × 50 pasos): dx 0,04900, dy 0,04991, dz 0,05872, drx 0,00465, dry 0,00601, drz 0,00616, pinza 0,08115.

La mejora total frente al baseline es de −12,46 ms (−11,5 %), de los cuales −5,47 ms vienen de la alineación y el reenvío sin copia, y el resto de la cuantización W4A8 del experto.

## Requisitos de hardware

- VRAM/HBM necesaria: 2,36 GiB en total (2.420,3 MiB) repartidos entre visión 423,7 MiB (W8A8), VLM 1.830,1 MiB (W8A8 con SmoothQuant) y experto 166,5 MiB (W4A8-S64).
- Plataforma objetivo: Horizon Matrix6P / J6P / `nash-p` con BPU (UCP 3.18.3, HBRT 4.15.2, hbdk4-compiler 4.15.2, horizon-plugin-pytorch 3.5.4).
- Configuración de memoria en el dispositivo: `HB_DNN_USER_DEFINED_L2M_SIZES=6:6:6:6`, tres grafos HBM aislados (0 operaciones en CPU).
- Carga en disco: el repositorio ocupa 4,1 GB; la carga fría de los tres HBM tarda aproximadamente 9,30 s.
- Uso en GPU de consumo: no evaluado en la información proporcionada; el despliegue publicado es específico para BPU y no hay cifras de GPU.
- Opciones de despliegue: ejecutables AArch64 precompilados (`bin/pi0_ucp_runner`, `bin/pi0_ucp_daemon`), scripts `run_ucp.sh` y `run_daemon.sh`, proyecto CMake C++17 cruzado en `runner/`, puerta de enlace de referencia en `web/`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 96,22 ms extremo a extremo, 10,39 Hz, 519,6 acciones/s, 0 operaciones en CPU, 12 envíos BPU por cierre de bucle de 10 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/secuencia | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| OpenExplorer/Pi0 | 3,501B totales / 2,711B activos | S = 816 en el prefijo VLM; bloque de 50 acciones | 96,22 ms / 10,39 Hz en Matrix6P; coseno 0,9601 frente a FP32 | `openexplorer-llm` | Hugging Face (0 descargas, 0 me gusta al publicarse) |
| lerobot/pi0_base | 3,501B | No disponible en la ficha | Referencia FP32; MAE frente a LIBERO GT 0,34118 | Licencia de LeRobot/PI (no especificada en la ficha) | Hugging Face, modelo base de este repositorio |
| pi0_libero (ajuste de LIBERO) | No disponible | No disponible | No disponible | No disponible | Mencionado como modelo alternativo en la documentación |
| Otras VLA de brazo (p. ej. OpenVLA) | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

La comparación se limita, por tanto, a la relación con el modelo base y con un ajuste de LIBERO citado en la documentación; no se han encontrado cifras comparativas frente a otras familias de VLA.

## Limitaciones y advertencias

- El modelo es `pi0_base`, un modelo base de robótica de propósito general sin ajuste en LIBERO; su MAE frente a las demostraciones de ese banco es 0,34118 en FP32 y no debe leerse como rendimiento en tareas reales.
- La aceptación pública se basa en 200 trayectorias de LIBERO (40 tareas) y en una placa concreta; no hay evidencia de generalización fuera de ese dominio ni a otros sistemas robóticos.
- La cuantización W4A8 del experto introduce un pequeño sesgo: el signo de la pinza coincide en el 94,89 % de los pasos y en el 98,63 % en la zona clara (|g| ≥ 0,1); en control fino con pinza hay que revisar ese porcentaje.
- Licencia `openexplorer-llm`: los términos no están detallados en la ficha; hay que leer el archivo LICENSE antes de cualquier uso comercial o de redistribución.
- El despliegue publicado está atado a la BPU Horizon Matrix6P y a tres grafos HBM; no hay soporte documentado para GPU genérica ni para motores estándar.
- Las secuencias están alineadas a S = 64 (51 posiciones efectivas) en el experto; ampliar el bloque de acción puede alterar las cifras de latencia y precisión aquí publicadas.
- La tasa de descargas y de me gusta es cero en el momento de la consulta; conviene comprobar la fecha de actualización del CSR y la versión de UCP antes de desplegar.
- Los textos de la documentación firmware de HBRT y UCP (3.18.3 / 4.15.2) se describen como las versiones probadas; no hay garantía de compatibilidad con versiones distintas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenExplorer/Pi0
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Artículo referenciado por el repositorio: https://arxiv.org/abs/2410.24164
- Licencia: archivo `LICENSE` dentro del repositorio de Hugging Face (nombre `openexplorer-llm`)
