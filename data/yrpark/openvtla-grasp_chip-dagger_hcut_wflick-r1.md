# yrpark/openvtla-grasp_chip-dagger_hcut_wflick-r1

## Resumen

openvtla_grasp_chip_dagger_hcut_wflick (r1) es un ajuste fino mediante DAgger del modelo yrpark/openvtla-grasp_chip, un modelo de politica visomotora y tactil para manipulacion robotica construido sobre la familia openpi (pi0.5) y el framework OpenViTac. Lo desarrolla el usuario yrpark y esta orientado especificamente a la tarea de agarre de una ficha (grasp_chip) en simulacion con sensores tactiles GelSight. El modelo combina vision (camaras base_0_rgb y left_wrist_0_rgb) con senales tactiles de 18 tokens (cls_pool2) para producir acciones de control del gripper.

La innovacion principal es la gestion del contacto: cuando el detector de contacto tactil (grasp_chip.npz) indica que el gripper esta en contacto con el objeto, las camaras base se eliminan de la entrada tanto en entrenamiento como en inferencia, de modo que la politica debe decidir la accion a partir de la senal tactil. Ademas, durante el entrenamiento se aplica un dropout de camara condicionado al contacto (p=0.5) sobre left_wrist_0_rgb, forzando al modelo a ser capaz de actuar solo con informacion tactil. Esto es relevante para escenarios reales donde la vision queda ocluida en el momento del agarre.

El modelo se entrena con flow matching (behavior cloning) durante 5000 pasos sobre una mezcla 50:50 de demostraciones y datos DAgger, con LoRA sobre los backbones gemma_2b_lora y gemma_300m_lora. El repositorio ocupa 6.4 GB e incluye el checkpoint final (paso 4999) con parametros de inferencia y estadisticas de normalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | openpi (pi0.5) con backbone gemma_2b_lora + gemma_300m_lora, fusion vision-lenguaje-accion con tokens tactiles (OpenViTac) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | checkpoint openpi (directorio `4999/params/` y `4999/assets/`), no safetensors ni GGUF declarados |
| Tamano del repositorio | 6.4 GB |
| Entrada sensorial | camaras base_0_rgb y left_wrist_0_rgb + 18 tokens tactiles (cls_pool2) |
| Horizonte de accion | 50 |
| Pasos de entrenamiento | 5000 (checkpoint final en 4999) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint yrpark/openvtla-grasp_chip en el paso 19999, conservando sus estadisticas de normalizacion. Sobre esa base se aplica un ajuste fino con LoRA (gemma_2b_lora y gemma_300m_lora) durante 5000 pasos, con batch de 64, semilla 42, learning rate 2.5e-05 con decaimiento coseno hasta 2.5e-06 y warmup de 200 pasos. La funcion de perdida es flow matching para behavior cloning. El entrenamiento se ejecuto en una unica NVIDIA B200 entre las 14:00 y las 16:53 KST del 2026-12-06.

Los datos combinan demostraciones del dataset openvitac/grasp_chip_gelsight y datos DAgger de openvitac/grasp_chip_dagger_gelsight (59 episodios, 26.336 frames), muestreados en proporcion 50:50 entre demostracion y DAgger. La innovacion tecnica clave es el corte de camara por contacto: cuando el gripper no esta abierto y el detector tactil de contacto dispara, las camaras base_0_rgb se eliminan de la entrada tanto en entrenamiento como en inferencia. Adicionalmente, en entrenamiento se aplica un dropout de left_wrist_0_rgb con probabilidad 0.5 en frames de contacto (gripper no abierto, dedo < 0.035 m y detector de contacto activo), sin perdida adicional, para que la accion sea decidible solo con tacto; en inferencia esa camara se mantiene.

## Capacidades

- Generacion de acciones de manipulacion robotica (control del gripper) condicionadas a vision y tacto.
- Fusion multimodal vision-lenguaje-accion con tokens tactiles (18 tokens, cls_pool2) procedentes de sensores GelSight.
- Politica de agarre especifica para la tarea grasp_chip en simulacion.
- Toma de decisiones en condiciones de oclusion visual: al entrar en contacto, la politica opera sin camaras base.
- Robustez a la ausencia de la camara de muneca durante el entrenamiento (dropout condicionado al contacto).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agarre de precision en simulacion: el modelo ejecuta la politica de grasp_chip sobre el simulador OpenViTac, sirviendo como referencia para entrenar y evaluar estrategias de agarre con sensores tactiles GelSight.
- Investigacion en aprendizaje por imitacion con DAgger: el checkpoint permite reproducir el pipeline demo + DAgger y comparar la contribucion de los datos de correccion humana frente a las demostraciones puras.
- Estudio de fusion tactil-visual: al eliminar las camaras base en contacto, el modelo es util para analizar cuanto depende la politica de la senal tactil frente a la visual en el momento critico del agarre.
- Desarrollo de politicas robustas a oclusion: el dropout de camara de muneca en entrenamiento sirve de base para experimentos sobre robustez ante fallos de sensores visuales en produccion.
- Base para ajustes finos en tareas similares: al ser un fine-tune LoRA sobre openpi/pi0.5, puede reutilizarse como punto de partida para otras tareas de manipulacion con tacto.
- Validacion de infraestructura openpi: el comando de servicio (`serve_policy.py`) permite desplegar la politica en un checkout de tactile_base para pruebas de integracion del stack de inferencia.
- Benchmark interno de metodos de contacto: el detector grasp_chip.npz y la logica de corte de camara pueden reutilizarse para evaluar otros detectores de contacto en pipelines de robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion en simulador esta pendiente ("Simulator evaluation: pending"). El unico dato de rendimiento reportado es la perdida final de entrenamiento: 0.0029-0.0032 en los ultimos 5 pasos registrados (hasta el paso 4950).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6.4 GB, lo que da una cota inferior aproximada del peso de los parametros, pero no se especifica la VRAM necesaria.
- GPU de entrenamiento reportada: 1x NVIDIA B200 (aproximadamente 2 h 53 min para 5000 pasos con batch 64).
- GPU recomendadas para inferencia: no disponible; por el tamano del checkpoint (backbones Gemma 2B y 300M con LoRA) es plausible que quepa en GPU de consumo con suficiente VRAM, pero no se confirma en la informacion.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: servidor de politicas de openpi/tactile_base mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_grasp_chip_dagger_hcut_wflick --policy.dir checkpoints/openvtla_grasp_chip_dagger_hcut_wflick/r1/4999`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Datos | Tacto | Licencia | Estado |
|---|---|---|---|---|---|
| openvtla_grasp_chip_dagger_hcut_wflick (r1) | openvtla-grasp_chip (paso 19999) | demo + DAgger 50:50 (26.336 frames) | Si (18 tokens, GelSight) | other | Checkpoint publicado, eval pendiente |
| yrpark/openvtla-grasp_chip | openpi/pi0.5 | Demos grasp_chip_gelsight | Si | other | Modelo base del fine-tune |
| openpi / pi0.5 (familia general) | pi0.5 | Datos generales de robotica | No especificado | no disponible | Modelo general de politica |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especificidad de tarea: el modelo esta entrenado exclusivamente para grasp_chip en simulacion; no se espera que generalice a otras tareas sin ajuste fino.
- Evaluacion pendiente: no hay resultados de simulador ni de robot real, por lo que su rendimiento efectivo es desconocido.
- Licencia "other": no se detallan los terminos; es necesario revisar las condiciones del autor antes de cualquier uso comercial.
- Dependencia de infraestructura: requiere un checkout de tactile_base (commit 0b372d3) y el stack openpi para servirse; no es un modelo autonomo.
- Dependencia de sensores: asume camaras base_0_rgb y left_wrist_0_rgb y sensores tactiles GelSight; sin ellos la politica no opera como se entreno.
- Riesgo de sobreajuste al detector de contacto: el corte de camara depende del detector grasp_chip.npz; fallos del detector alteran la entrada en inferencia.
- Idiomas y sesgos: no disponible; al ser un modelo de acciones y no de texto, no aplican las metricas habituales de sesgo linguistico, pero no se documenta nada al respecto.
- Sin datos de cuantizacion ni formatos alternativos: solo se ofrece el checkpoint openpi, lo que limita opciones de despliegue ligero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-grasp_chip-dagger_hcut_wflick-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-grasp_chip
- Repositorio de codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` (dentro de tactile_base)
- Dataset de demostraciones: openvitac/grasp_chip_gelsight
- Dataset DAgger: openvitac/grasp_chip_dagger_gelsight
- Detector de contacto: `src/openpi/tactile/contact_probes/grasp_chip.npz` (dentro de tactile_base)
