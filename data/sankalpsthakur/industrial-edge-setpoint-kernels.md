# sankalpsthakur/industrial-edge-setpoint-kernels

## Resumen

Industrial edge setpoint kernels es un repositorio de investigación publicado por Sankalp Thakur que agrupa predictores y controladores compactos para el control de consignas (setpoints) en plantas industriales simuladas. No es un modelo de lenguaje: se trata de un artefacto de reinforcement learning y control predictivo (MPC) orientado a dispositivos edge, con un predictor neuronal de 282 parámetros y un controlador con compensación de offset que se evalúa frente a controladores PI sintonizados y MPC clásico en tres plantas sintéticas: un colector de presión de dos bombas, el sistema de cuatro tanques de Johansson y un CSTR térmico.

El elemento diferencial es su enfoque en la reproducibilidad y en la honestidad de los resultados: el autor publica tanto los éxitos como los fallos, e incluye un predictor en C99 con inferencia de tamaño fijo que ocupa 12.484 bytes y tarda unos 0,61 ms en el percentil 95 en un host ARM de Apple. El repositorio incluye informes por estudio, protocolo experimental, contratos de despliegue edge y un visor interactivo en Hugging Face Spaces.

La relevancia práctica es acotada pero clara para quien trabaja en control industrial embebido: ofrece un punto de partida reproducible y auditable para comparar políticas aprendidas con control clásico, con todas las cifras y receipts de ejecución disponibles. La licencia MIT facilita su reutilización, aunque los resultados en simulación no deben extrapolarse a campo sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor con random Fourier features (RFF) y controlador con compensación de offset; incluye un predictor en C99 para edge |
| Parametros totales | 282 (modelo neuronal del CSTR); el predictor guardado ocupa 12.484 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; el estado de control es un vector de dimensión fija, p. ej. 7 elementos) |
| Tipos de cuantizacion | No aplica; el artefacto es un fichero NPZ de tamaño fijo y un binario C99 |
| Idiomas soportados | Inglés (documentación y código) |
| Licencia | MIT (Copyright (c) 2026 Sankalp Thakur); algunos ficheros mantienen licencias propias (MIT, BSD-3-Clause, Apache-2.0) según NOTICE |
| Formato de pesos | NPZ (NumPy) para el predictor; código C99 compilable para despliegue edge |

## Arquitectura y entrenamiento

El núcleo del artefacto es un predictor de dinámicas basado en random Fourier features (RFF), cargado mediante `RFFDynamics.load("models/rff.npz")`, combinado con un controlador de compensación de offset (`OffsetFreeController` con `alpha=0.30`). El modelo neuronal del CSTR térmico tiene 282 parámetros, lo que lo sitúa en la categoría de modelos ultracompactos aptos para microcontroladores y PLCs. La inferencia es de tamaño fijo, sin asignación dinámica, y el predictor C99 replica el comportamiento de Python con una discrepancia de 1,11×10⁻¹⁶ en 128 pruebas.

Los datos de entrenamiento son sintéticos, generados a partir de simuladores de las tres plantas. No hay información sobre número de tokens ni composición del dataset en el sentido de modelos de lenguaje; el entrenamiento es de dinámicas de sistemas de control. El autor indica explícitamente que los métodos son adaptaciones de artículos publicados, no reproducciones exactas, y que los resultados se verifican contra receipts de ejecución. Se incluyen estudios de identificación, aprendizaje online (que resultó inestable), observadores retardados portables y un adaptación offline de FKDPP que rindió por debajo del PI.

## Capacidades

- Predicción de dinámicas de planta para control de consignas en sistemas simulados.
- Control con compensación de offset frente a perturbaciones y cambios de demanda.
- Inferencia en C99 con tamaño fijo, apta para dispositivos edge y PLCs.
- Observador retardado portable con resultados idénticos en Mac y Linux.
- Monitor de consistencia presión/caudal (ficheros Forge, Apache-2.0).
- Evaluación reproducible mediante scripts de benchmark y verificación de C.
- Aprendizaje online de dinámicas (con inestabilidad documentada en el CSTR).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües propias de modelos de lenguaje.

## Casos de uso

- Control de presión en colectores de dos bombas: el controlador MPC con compensación de offset reduce el error ante cambios de demanda un 25,9 % frente a PI sintonizado (RMSE 0,0267 vs 0,0360), lo que lo hace útil para validar estrategias de control en simulación antes de desplegar en planta.
- Despliegue en dispositivos edge con restricciones de memoria: el predictor de 12.484 bytes y 0,61 ms en p95 permite integrarlo en controladores con recursos limitados sin renunciar a predicciones de dinámica.
- Sustitución o complemento de PI en lazos de presión: el estudio de presión/consistencia y el fallback de presión local ofrecen alternativas cuando el sensor de caudal no es fiable.
- Identificación de sistemas térmicos: el CSTR térmico con 282 parámetros sirve como banco de pruebas para comparar control lineal predictivo con aprendizaje neuronal online.
- Validación de observadores en sistemas de cuatro tanques: el estudio de Johansson y los observadores de solo presión permiten evaluar robustez ante pérdida de sensores.
- Reproducción de experimentos de control: los scripts `edge_control.benchmark` y `tools/verify_c.py` permiten regenerar resultados y verificar la paridad Python/C99 en pipelines de CI.
- Formación y docencia en control industrial: el visor interactivo y los informes por estudio facilitan explicar las diferencias entre PI, MPC y políticas aprendidas con datos concretos.

## Benchmarks y rendimiento

| Estudio | Resultado |
|---|---|
| Presión dos bombas (360 episodios) | MPC con compensación de offset: RMSE 0,0267 vs PI 0,0360 (−25,9 % en error ante cambio de demanda); PI mejor en seguimiento de desgaste de bomba (0,0207 vs 0,0306); sensor sesgado empeora ambos (0,0596 vs 0,0563) |
| Cuatro tanques (288 episodios) | Ambas políticas kernel pierden frente a PI y MPC en todas las condiciones; MPC mejora el seguimiento nominal un 2,49 % frente a PI pero retrocede con pérdida de bomba |
| Objetivo del paper (Eq. 19, 192 episodios) | Ambos controladores kernel pierden frente a PI en cinco de seis condiciones |
| CSTR térmico (192 ejecuciones) | Un controlador lineal predictivo iguala estrechamente al modelo neuronal de 282 parámetros; el aprendizaje neuronal online se vuelve inestable |
| Pronóstico con kernel (48 ejecuciones) | La referencia lineal supera al kernel adaptativo |
| Edge | Predictor de 12.484 bytes; 0,61 ms en p95 en host ARM de Apple; paridad C99/Python de 1,11×10⁻¹⁶ en 128 pruebas |

## Requisitos de hardware

- VRAM: no aplica; el artefacto es un fichero NPZ y un binario C99, sin requisitos de GPU.
- CPU: cualquier procesador capaz de ejecutar Python con NumPy o un binario C99; el host de referencia es un ARM de Apple.
- GPU recomendadas: no aplica; no se requiere aceleración gráfica.
- ¿Cabe en consumer GPU? Sí, pero es irrelevante: el despliegue objetivo es CPU/edge.
- Opciones de despliegue: Python con `edge_control` (instalación vía `pip install -e '.[test,report]'`), binario C99 para dispositivos embebidos, y el visor interactivo en Hugging Face Spaces.
- Latencia: 0,61 ms en p95 en ARM de Apple, excluyendo comunicación, escaneos de PLC y comprobaciones de admisión.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Industrial edge setpoint kernels | 282 (CSTR); predictor 12.484 bytes | No aplica | Pierde frente a PI en cuatro tanques y Eq. 19; gana en presión con MPC offset | MIT | Hugging Face |
| Controlador PI sintonizado (referencia) | No aplica | No aplica | Mejor seguimiento de desgaste de bomba en presión; gana en la mayoría de condiciones | No aplica | Implementación propia |
| MPC clásico (referencia) | No aplica | No aplica | Mejor seguimiento nominal en cuatro tanques (+2,49 % vs PI) pero retrocede con pérdida de bomba | No aplica | Implementación propia |
| Controlador lineal predictivo (CSTR) | No disponible | No aplica | Iguala al modelo neuronal de 282 parámetros | No aplica | Incluido en el repo |

## Limitaciones y advertencias

- Todos los resultados son en simulación; no hay evidencia de rendimiento en campo, tiempos de PLC ni seguridad funcional.
- El objetivo energético de velocidad al cubo es un proxy normalizado, no kWh reales.
- Las políticas kernel pierden frente a PI y MPC en la mayoría de condiciones de los estudios de cuatro tanques y Eq. 19; el autor lo documenta explícitamente.
- El aprendizaje neuronal online resultó inestable en el CSTR térmico.
- La adaptación offline de FKDPP rindió por debajo de PI.
- Los métodos son adaptaciones de artículos publicados, no reproducciones exactas.
- No se distribuyen PDFs de papers, simuladores propietarios, SDKs de fabricantes ni documentos de clientes.
- Es un artefacto de investigación independiente sin respaldo de fabricante.
- La licencia MIT permite uso comercial del código y artefactos propios, pero los ficheros con licencias BSD-3-Clause y Apache-2.0 conservan sus términos según NOTICE.
- No apto para modelos de lenguaje, tool calling, agentes, visión ni tareas multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/sankalpsthakur/industrial-edge-setpoint-kernels
- Visor interactivo: https://huggingface.co/spaces/sankalpsthakur/industrial-edge-setpoint-lab
- Informe completo: REPORT.md (en el repositorio)
- Protocolo experimental: docs/EXPERIMENT_PROTOCOL.md
- Informe de cuatro tanques: quadruple_tank/REPORT.md
- Informe del objetivo del paper: paper_control_study/REPORT.md
- Informe del CSTR térmico: thermal_dynamics/REPORT.md
- Informe de pronóstico con kernel: kernel_dictionary/REPORT.md
- Observador Johansson: johansson_observer_study/REPORT.md
- Observadores de solo presión: observer_reference_study/REPORT.md
- Control causal de bomba: causal_control_study/REPORT.md
- Regulación local de presión: local_pressure_regulation/REPORT.md
- Consistencia presión/caudal: sensor_consistency/REPORT.md
- Mediciones en runtime: runtime_measurements/REPORT.md
- Corrección de stream aleatorio del CSTR: cstr_isolation/REPORT.md
- Issue upstream: https://github.com/AISL-at-Imperial-College-London/ctrl-alt-recover/issues/1
- PR upstream: https://github.com/AISL-at-Imperial-College-London/ctrl-alt-recover/pull/2
- Especificación de admisión PLC: docs/PLC_ADMISSION.md
- Contrato de despliegue edge: architecture/public_edge_contract.md
- Revisión de métodos: research/research_memo.md
- Licencias de terceros: NOTICE
- Historial de desarrollo: HISTORY.md
