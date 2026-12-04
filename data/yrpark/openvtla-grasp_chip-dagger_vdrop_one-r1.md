# yrpark/openvtla-grasp_chip-dagger_vdrop_one-r1

## Resumen

`openvtla_grasp_chip_dagger_vdrop_one` (r1) es un ajuste fino por DAgger del modelo `yrpark/openvtla-grasp_chip`, un policy de robotica basado en la familia OpenViTac y en la arquitectura pi0.5 de openpi. Lo desarrolla el usuario de Hugging Face yrpark sobre el framework `tactile_base`, y su proposito es aprender una politica de agarre (grasp) de una ficha o chip en simulacion, combinando vision y senales tactiles (sensores GelSight). El modelo parte del checkpoint de 19.999 pasos del modelo base y se entrena durante 5.000 pasos adicionales con una mezcla 50:50 de demostraciones originales y datos DAgger.

La innovacion principal es el "contact-gated camera dropout": durante el entrenamiento, cuando la pinza esta en contacto con el objeto, se elimina una camara entera de la entrada con probabilidad 0,5, de modo que la politica debe ser capaz de decidir la accion apoyandose tambien en la senal tactil. En inferencia se usan todas las camaras. El modelo tiene un tamano de repositorio de 6,4 GB y usa LoRA sobre los backbones Gemma de 2B y 300M.

Es relevante como ejemplo de entrenamiento de politicas viso-tactiles con DAgger y de tecnicas de robustez sensorial (dropout de modalidad) aplicadas a manipulacion robotica. No obstante, se trata de un checkpoint de investigacion en fase temprana: la evaluacion en simulador esta pendiente y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi) con backbone Gemma 2B + Gemma 300M y encoder tactil; ajuste LoRA |
| Parametros totales | no disponible (repo de 6,4 GB; incluye pesos y assets) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no de texto) |
| Licencia | other (ver caveats) |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi, con dos backbones Gemma (2B y 300M) adaptados mediante LoRA (`gemma_2b_lora` y `gemma_300m_lora`). El entrenamiento usa flow matching como funcion de perdida (behavior cloning), con un horizonte de accion de 50 pasos y 18 tokens tactiles obtenidos mediante `cls_pool2`. El punto de partida es el paso 19.999 del modelo `openvtla-grasp_chip`, cuyas estadisticas de normalizacion se conservan.

Los datos combinan demostraciones de `openvitac/grasp_chip_gelsight` y datos DAgger de `openvitac/grasp_chip_dagger_gelsight`, con 59 episodios y 26.336 fotogramas muestreados 50:50. Se entrenaron 5.000 pasos con batch 64, semilla 42, learning rate 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, en una NVIDIA B200. La perdida final de entrenamiento fue de 0,0006 (ultimos 5 pasos registrados, hasta el paso 4950). La innovacion destacable es el contact-gated camera dropout: en fotogramas con contacto (pinza no abierta, dedo a menos de 0,035 m y detector de contacto `grasp_chip.npz` activo) se elimina una camara entera (base_0_rgb o left_wrist_0_rgb, nunca ambas) con p=0,5, forzando a la politica a usar la senal tactil.

## Capacidades

- Generacion de acciones de manipulacion robotica (grasp de una ficha/chip) a partir de observaciones visuales y tactiles.
- Fusion multimodal vision + tacto (sensores GelSight) mediante tokens tactiles dedicados.
- Robustez a la perdida de una camara en condiciones de contacto, gracias al dropout de modalidad durante el entrenamiento.
- Politica de control con horizonte de accion de 50 pasos.
- Ajuste fino eficiente con LoRA sobre backbones Gemma.
- No soporta generacion de texto, codigo ni matematicas: es un modelo de accion, no un LLM conversacional.
- No se documenta soporte de tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Investigacion en manipulacion viso-tactil: servir como checkpoint de referencia para reproducir el pipeline DAgger sobre `tactile_base` y comparar variantes de dropout de camara.
- Agarre de objetos pequenos en simulacion: el modelo esta especializado en el escenario `grasp_chip` con sensores GelSight, adecuado para experimentos de precision en pinza.
- Estudio de robustez sensorial: evaluar como afecta la eliminacion de una camara en inferencia a la tasa de exito del agarre, usando el modelo como caso de entrenamiento con dropout.
- Base para nuevos ajustes finos: al conservar las estadisticas de normalizacion del modelo original, sirve como punto de partida para DAgger adicional o para otros objetos del mismo entorno.
- Despliegue en pipelines de evaluacion openpi: se sirve con `serve_policy.py` y puede integrarse en bucles de evaluacion en simulador.
- Docencia y divulgacion: ejemplo concreto de flow matching, LoRA y DAgger aplicados a robotica, con log de entrenamiento completo incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente ("Simulator evaluation: pending"). El unico dato de rendimiento es la perdida final de entrenamiento (0,0006), que no constituye una metrica de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 6,4 GB e incluye pesos LoRA sobre Gemma 2B y 300M, por lo que el checkpoint completo requiere al menos esa magnitud de memoria, sin cifra oficial.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA B200; para inferencia no se especifica GPU minima.
- Cabe en GPU de consumo: no confirmado; no se documenta.
- Opciones de despliegue: servidor openpi mediante `uv run scripts/serve_policy.py policy:checkpoint` con la configuracion `openvtla_grasp_chip_dagger_vdrop_one` y el directorio del checkpoint `4999`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_grasp_chip_dagger_vdrop_one (r1) | no disponible (LoRA sobre Gemma 2B + 300M) | no disponible (horizonte 50) | evaluacion pendiente | other | Hugging Face |
| yrpark/openvtla-grasp_chip (modelo base) | no disponible | no disponible | no disponible | other | Hugging Face |
| Otros policies openpi/pi0.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion en fase temprana: la evaluacion en simulador esta pendiente y no hay resultados publicados.
- Especifico de una tarea y un entorno: entrenado para el escenario `grasp_chip` en simulacion con sensores GelSight; no generaliza fuera de ese dominio sin nuevo ajuste.
- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales.
- Riesgo de sobreajuste a las condiciones de entrenamiento (una sola semilla, 59 episodios); la robustez ante cambios de iluminacion, objetos o sensores no esta verificada.
- La licencia es "other": no se detallan los terminos de uso comercial; es necesario revisar las condiciones del autor antes de cualquier uso en produccion.
- El checkpoint no incluye `train_state/`, solo `params/` y `assets/`; no es reanudable para entrenamiento tal cual.
- El dropout de camara solo se aplica en entrenamiento; en inferencia se usan todas las camaras, por lo que el comportamiento con camaras ausentes en produccion no esta garantizado.
- No se documentan sesgos, idiomas ni alucinaciones por tratarse de un modelo de accion, pero tampoco se aporta informacion sobre seguridad o fallos en el agarre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-grasp_chip-dagger_vdrop_one-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-grasp_chip
- Repositorio de codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` en el repositorio tactile_base
- Dataset de demostraciones: `openvitac/grasp_chip_gelsight` (Hugging Face)
- Dataset DAgger: `openvitac/grasp_chip_dagger_gelsight` (Hugging Face)
- Log de entrenamiento: `train_log.txt` incluido en el repositorio del modelo
