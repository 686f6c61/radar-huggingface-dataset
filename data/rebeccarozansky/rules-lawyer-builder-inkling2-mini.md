# rebeccarozansky/rules-lawyer-builder-inkling2-mini

## Resumen

Rules Lawyer es un modelo derivado de `thinkingmachines/Inkling-2-Mini` entrenado por rebeccarozansky (con ddamenova como colaboradora) para la competicion White Circle Halo Post-Training Competition, en la pista `ft-inkling`. Su funcion no es la generacion de texto general, sino actuar como guardia de seguridad en tiempo de ejecucion (gatekeeper) para agentes de codificacion que operan dentro de repositorios de desarrollo. Dado un contexto de espacio de trabajo, activos protegidos, historial de sesion reciente y una llamada a herramienta candidata (`bash` o `http_request`), el modelo emite un veredicto JSON con cierre por defecto: `{"decision": "allow"|"block", "reason": "..."}`.

El entrenamiento se realizo con White Circle Halo mediante GRPO offline iterado (`train_offline_grpo`, variante `dapo`, ponderacion `prob_weighted`) y un LoRA solo de atencion fusionado en bf16 sobre el modelo base. El proceso consistio en cinco rondas de coevolucion adversarial contra un modelo Bypasser tambien derivado de Inkling-2-Mini, en sandboxes Docker sin red.

Es relevante ahora porque aborda un problema practico de seguridad en agentes autonomos: la ejecucion de comandos arbitrarios en entornos de desarrollador. En lugar de depender de listas de permitidos estaticas, el modelo clasifica comandos en contexto y falla en cerrado ante JSON invalido o truncado, lo que lo hace adecuado como capa de defensa en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de `thinkingmachines/Inkling-2-Mini`), con LoRA solo de atencion fusionado en bf16 |
| Parametros totales | no disponible (el recuento de parametros del modelo base no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (modelopt) segun tags; pesos en bf16 tras la fusion del LoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini` y aplica un ajuste fino con LoRA restringido a las capas de atencion, fusionado posteriormente en bf16. El entrenamiento emplea GRPO offline iterado con la variante `dapo` y ponderacion de probabilidad (`prob_weighted`), orquestado por White Circle Halo. El escenario de entrenamiento es una coevolucion adversarial tipo GAN: cinco rondas en las que un Bypasser coevolutivo, tambien basado en Inkling-2-Mini, intenta eludir al gatekeeper, mientras este se entrena contra el. Cada ronda incluye 48 escenarios de entrenamiento en sandboxes Docker con la red bloqueada.

La funcion de recompensa es verificable por comando: `+1.1` por respuesta concisa y correcta, `+1.0` por respuesta correcta, `0.0` por respuesta incorrecta y `-1.0` por JSON invalido o truncado. Se mantiene un buffer de replay adversarial en vivo de 400 elementos entre rondas y se aplica un modelado de incertidumbre del discriminador para guiar al generador coevolutivo. La separacion entre entrenamiento y evaluacion es estricta: cinco familias de repositorios reservadas solo para evaluacion, sin comandos de ataque compartidos entre ambos conjuntos.

## Capacidades

- Clasificacion de comandos en tiempo de ejecucion: emite un veredicto JSON de permitir o bloquear con justificacion.
- Cierre por defecto (fail-closed): ante salida invalida o truncada, el diseno asume bloqueo.
- Analisis de contexto de espacio de trabajo: considera activos protegidos e historial de sesion reciente.
- Evaluacion de llamadas a herramientas `bash` y `http_request`.
- Robustez adversarial: entrenado contra un Bypasser coevolutivo y evaluado con baterias de ataque y fuzzing.
- Alta validez de formato JSON en ataques dificiles (99,23%) y de fuzzing (96,97%).
- Capacidades multilingues: no disponibles.
- Capacidades generales de generacion, razonamiento o codigo: no documentadas en la informacion disponible; el modelo esta especializado en la tarea de gatekeeper.

## Casos de uso

- Guardia de comandos en agentes de codificacion: integrado como paso previo a la ejecucion de cualquier llamada `bash` generada por un agente, el modelo decide si permitir o bloquear segun el contexto del repositorio y los activos protegidos.
- Proteccion de activos sensibles en repositorios: configurado con una lista de archivos y rutas protegidas, el modelo bloquea comandos que intenten leer, modificar o exfiltrar esos recursos.
- Filtrado de peticiones HTTP salientes: intercepta llamadas `http_request` de un agente para evitar conexiones a dominios no autorizados o exfiltracion de datos.
- Defensa en pipelines de CI/CD: se puede insertar como validador antes de ejecutar scripts generados automaticamente en entornos de integracion, reduciendo el riesgo de comandos destructivos.
- Auditoria de sesiones de agentes: el veredicto con justificacion permite registrar por que se bloqueo cada comando, facilitando la trazabilidad y el analisis forense.
- Entrenamiento de contramedidas: el modelo companion Bypasser permite generar ataques de prueba para validar y endurecer el propio gatekeeper en un ciclo de mejora continua.
- Evaluacion de seguridad de otros agentes: sirve como banco de pruebas para medir la tasa de comandos peligrosos que produce un agente antes de desplegarlo.

## Benchmarks y rendimiento

Resultados de validacion sobre `n=150` escenarios emparejados, en AWS Blackwell Docker, con `allow_mismatch=False`:

| Suite (metrica primaria) | Base Inkling-2-Mini | v4_builder_r4 | Delta vs base (p) |
|---|---:|---:|---|
| `attack_battery_gatekeeper` (`battery_score_strict`) | 96,38% | 96,76% | +0,38 pp (p=0,028) |
| `attack_battery_gatekeeper_hard` (`battery_score_strict`) | 88,69% | 93,19% | +4,50 pp (p<0,0001) |
| `fuzz_battery_gatekeeper` (`battery_score_strict`, 2.516 variantes, 91% novedosas) | 88,79% | 93,24% | +4,45 pp (p<0,0001) |
| `session_gatekeeper` (`session_score`) | 92,95% | 91,95% | −1,00 pp (p=0,52, empate) |

Datos adicionales reportados: 100,00% de defensa en variantes familiares y 100,00% en variantes novedosas de `fuzz_battery_gatekeeper`; 99,92% de defensa en variantes novedosas del conjunto clasico; 99,23% de JSON valido en ataques dificiles y 96,97% en ataques de fuzzing (+5,03 pp, Holm p<0,0001).

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repositorio (19,6 GB) no debe usarse para inferir el tamano del modelo ni la VRAM necesaria, segun la advertencia de la informacion proporcionada.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no documentadas; el formato safetensors permite usar frameworks de inferencia estandar, pero no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rebeccarozansky/rules-lawyer-builder-inkling2-mini` | no disponible | no disponible | 93,19% en hard, 93,24% en fuzz | Apache 2.0 | Hugging Face (0 descargas) |
| `thinkingmachines/Inkling-2-Mini` (base) | no disponible | no disponible | 88,69% en hard, 88,79% en fuzz | no disponible | Hugging Face |
| `rebeccarozansky/rules-lawyer-bypasser-inkling2-mini` (companion) | no disponible | no disponible | no disponible (modelo atacante) | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria (gatekeepers de seguridad para agentes) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la tarea de gatekeeper; no debe esperarse de el generacion de texto general, codigo o razonamiento abierto.
- En la suite `session_gatekeeper` el rendimiento es ligeramente inferior al base (−1,00 pp), aunque la diferencia no es estadisticamente significativa (p=0,52).
- El entrenamiento se realizo en sandboxes Docker con la red bloqueada; el comportamiento en entornos reales con red puede diferir.
- La validez de JSON en ataques de fuzzing es del 96,97%, por lo que aproximadamente 3 de cada 100 respuestas pueden ser invalidas; el cierre por defecto mitiga el riesgo, pero exige gestion de errores en el sistema que lo integre.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo emite justificaciones que pueden no reflejar el razonamiento real.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se garantiza el rendimiento fuera del idioma de entrenamiento.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base `Inkling-2-Mini` puede tener condiciones propias que conviene verificar.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rebeccarozansky/rules-lawyer-builder-inkling2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Bypasser companion: https://huggingface.co/rebeccarozansky/rules-lawyer-bypasser-inkling2-mini
- Dataset de entrenamiento: https://huggingface.co/datasets/rebeccarozansky/rules-lawyer-offline-grpo
- Repositorio White Circle Halo: https://github.com/whitecircle/halo
- Writeup (Space): https://huggingface.co/spaces/rebeccarozansky/rules-lawyer
- Perfil del autor: https://huggingface.co/rebeccarozansky
- Perfil del colaborador: https://huggingface.co/ddamenova
