# wty-yy/g1_rl_lab_data

## Resumen

`wty-yy/g1_rl_lab_data` no es un modelo de lenguaje, sino un repositorio de datos y artefactos de entrenamiento publicados por el usuario wty-yy para el proyecto `g1_rl_lab`. Contiene checkpoints de entrenamiento por refuerzo (formato `rsl_rl`), políticas exportadas en TorchScript listas para simulación a simulación y despliegue, configuraciones de entrenamiento, metadatos de git y registros de TensorBoard. El artefacto principal corresponde a la tarea `g1-mixed-moe-cts-amp`, asociada a locomoción cuadrúpeda robusta basada en mezcla de expertos (MoE), según la cita del paper incluida en la model card.

El repositorio ocupa 0,1 GB y se distribuye bajo licencia MIT. Su relevancia radica en que permite reproducir y desplegar políticas de control entrenadas con RL para un robot cuadrúpedo Unitree G1, incluyendo la política exportada en TorchScript (`exported/policy.pt`) y su configuración de observaciones y acciones (`exported/config.yaml`). No se trata, por tanto, de un modelo con arquitectura de transformer, ventana de contexto ni capacidades de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de RL para control de robot; el nombre de la tarea sugiere MoE, sin detalles en la información proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), TorchScript (`exported/policy.pt`), YAML de configuración, TensorBoard (`events.out.tfevents.*`) |

## Arquitectura y entrenamiento

La información disponible indica que el artefacto principal fue entrenado sobre la tarea `g1-mixed-moe-cts-amp` (rama `amp`, commit `071ddb2`, semilla `42`). El nombre de la tarea sugiere una política con mezcla de expertos (MoE) y técnicas de curriculum o dominio (`cts`, `amp`), pero no se proporcionan detalles sobre la arquitectura concreta de la red, el número de parámetros ni la composición del entorno de entrenamiento.

Se incluyen checkpoints completos de entrenamiento (`model_30000.pt` y `model_39999.pt`) en formato `rsl_rl`, la política exportada desde el checkpoint de 30k pasos (`exported/policy.pt`), las configuraciones de agente y entorno (`params/agent.yaml`, `env.yaml`, `env_cfg.py`), el diff de git al lanzar el entrenamiento (`git/g1_rl_lab.diff`) y los registros de TensorBoard. El trabajo está respaldado por el paper "Toward Reliable Sim-to-Real Predictability for MoE-based Robust Quadrupedal Locomotion" (RSS 2026).

## Capacidades

- Control de locomoción cuadrúpeda mediante política entrenada por refuerzo.
- Exportación a TorchScript para simulación a simulación y despliegue en robot real.
- Reproducción completa del entrenamiento gracias a los checkpoints, configuraciones y metadatos de git incluidos.
- Trazabilidad de métricas de entrenamiento mediante registros de TensorBoard.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Despliegue en robot cuadrúpedo real: usar `exported/policy.pt` junto con `exported/config.yaml` para cargar la política en el bucle de control del robot, aplicando las observaciones y acciones definidas en la configuración.
- Simulación a simulación (Sim2Sim): cargar la política TorchScript en un simulador físico para validar el comportamiento antes del despliegue en hardware.
- Reproducción de experimentos: reentrenar la tarea `g1-mixed-moe-cts-amp` a partir de `params/agent.yaml`, `env.yaml` y `env_cfg.py`, comparando los resultados con los checkpoints publicados.
- Análisis de curvas de entrenamiento: inspeccionar los eventos de TensorBoard para estudiar la convergencia de la política y ajustar hiperparámetros.
- Investigación en sim-to-real: utilizar los checkpoints de 30k y 40k pasos para estudiar la predictibilidad sim-to-real de políticas MoE en locomoción cuadrúpeda, en línea con el paper asociado.
- Integración en pipelines de evaluación: emplear la política exportada como referencia en bancos de pruebas de control para comparar con otras políticas de locomoción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,1 GB) sugiere que la política es ligera, pero no se especifican parámetros ni requisitos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: TorchScript (`exported/policy.pt`) para inferencia en simulación o en el robot; el entrenamiento utiliza `rsl_rl` según la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de políticas de RL para locomoción cuadrúpeda.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con métricas de NLP ni usarse para tareas de texto.
- El repositorio contiene artefactos de entrenamiento y despliegue, no una model card con detalles de arquitectura, datos o rendimiento.
- La política exportada corresponde al checkpoint de 30k pasos; el checkpoint final es de 40k, por lo que puede existir una diferencia de rendimiento entre ambos.
- El rendimiento en robot real depende de la calibración del entorno y de la configuración de observaciones; no se proporcionan métricas de sim-to-real.
- La licencia MIT permite uso comercial, pero el uso debe respetar las dependencias del proyecto `g1_rl_lab` y el paper asociado.
- No se especifican sesgos, riesgos de alucinación ni limitaciones de idioma porque no aplican a este tipo de artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/wty-yy/g1_rl_lab_data
- Repositorio principal: https://github.com/wty-yy/g1_rl_lab
- Carpeta del artefacto principal: https://huggingface.co/wty-yy/g1_rl_lab_data/tree/main/g1_mixed_moe_cts_amp/2026-11-05_16-35-26_mixed_v0.2.6.post2_scan05_20261105_162625
