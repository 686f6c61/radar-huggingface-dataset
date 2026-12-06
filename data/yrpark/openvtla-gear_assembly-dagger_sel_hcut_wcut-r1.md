# yrpark/openvtla-gear_assembly-dagger_sel_hcut_wcut-r1

## Resumen

`openvtla_gear_assembly_dagger_sel_hcut_wcut-r1` es un ajuste fino por DAgger del modelo `yrpark/openvtla-gear_assembly`, un policy de robotica basado en OpenViTac (variante de la familia pi0.5 de openpi) especializado en la tarea de ensamblaje de engranajes en simulacion. Lo desarrolla el usuario de Hugging Face yrpark y esta construido sobre el codigo `tactile_base`, un fork de openpi que anade percepción tactil. El modelo parte del checkpoint step 19999 del modelo base y se entrena durante 5000 pasos adicionales con datos de demostracion combinados con episodios de DAgger, en proporcion 50:50.

La innovacion principal del modelo es la "camara cut" (hcut_wcut): durante el entrenamiento y la inferencia, cuando el detector de contacto tactil indica que el gripper esta en contacto con un objeto, las camaras `base_0_rgb` y `left_wrist_0_rgb` se eliminan de la entrada. Esto fuerza al modelo a depender de la senal tactil (GelSight) en los momentos criticos del ensamblaje, donde la vision esta ocluida por el propio gripper. El modelo usa LoRA sobre los modulos `gemma_2b_lora` y `gemma_300m_lora`, horizonte de 50 pasos y 18 tokens tactiles.

Es relevante ahora porque ejemplifica una tendencia creciente en robotica open source: policies multimodales que combinan vision, lenguaje y tacto, entrenados con tecnicas de imitation learning (flow matching) y DAgger para corregir errores de distribucion. El repo ocupa 6.4 GB y contiene unicamente el checkpoint final en formato openpi (no safetensors ni GGUF), pensado para servirse con el script `serve_policy.py` de `tactile_base`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenViTac (pi0.5 de openpi) con adaptadores LoRA y encoder tactil; flow matching como objetivo |
| Parametros totales | no disponible (repo de 6.4 GB; incluye pesos gemma_2b y gemma_300m) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos; 18 tokens tactiles) |
| Tipos de cuantizacion | no disponible (checkpoint openpi nativo, sin GGUF) |
| Idiomas soportados | no disponible (modelo de robotica, no conversacional) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | checkpoint openpi (`params/` + `assets/` con norm stats); no safetensors ni GGUF |
| Hardware de entrenamiento | 1x NVIDIA B200, ~3 horas (02:46 a 05:38 KST, 2026-12-06) |
| Tamano del repo | 6.4 GB |

## Arquitectura y entrenamiento

El modelo es un policy de robotica de tipo vision-language-action (VLA) construido sobre openpi, la implementacion abierta de la familia pi0.5. La arquitectura combina un backbone de lenguaje Gemma (2B y 300M) adaptado mediante LoRA (`gemma_2b_lora` + `gemma_300m_lora`), un encoder visual para las camaras `base_0_rgb` y `left_wrist_0_rgb`, y un encoder tactil que produce 18 tokens mediante `cls_pool2`. El objetivo de entrenamiento es flow matching (behavior cloning), con horizonte de prediccion de 50 pasos.

El entrenamiento parte del checkpoint step 19999 de `yrpark/openvtla-gear_assembly` (conservando sus norm stats) y aplica DAgger durante 5000 pasos con batch 64, seed 42, learning rate 2.5e-05 con decaimiento coseno a 2.5e-06 y warmup de 200 pasos. Los datos combinan demostraciones de `openvitac/gear_assembly_gelsight` con episodios DAgger de `openvitac/gear_assembly_dagger_sel_gelsight` (15 episodios, 4551 frames), muestreados 50:50. La innovacion clave es la camara cut: un detector de contacto (`src/openpi/tactile/contact_probes/gear_assembly.npz`) evaluado en linea en inferencia elimina las camaras de la entrada cuando el gripper esta cerrado y en contacto, forzando al modelo a usar el tacto. La perdida final de entrenamiento se situa en 0.0026-0.0028 en los ultimos pasos registrados.

## Capacidades

- Control de robot para ensamblaje de engranajes en simulacion, con prediccion de acciones de horizonte 50.
- Percepcion multimodal: vision (dos camaras) y tacto (GelSight) fusionados en el mismo policy.
- Razonamiento tactil: cuando el detector de contacto se activa, el modelo opera solo con senal tactil, lo que le permite actuar en regimen de oclusion visual.
- Aprendizaje por imitacion con correccion DAgger: el modelo incorpora correcciones humanas sobre estados visitados por la politica, no solo demostraciones.
- Ajuste fino eficiente mediante LoRA sobre los backbones Gemma.
- No soporta tool calling, function calling, agentes multi-paso, dialogo multilingue ni generacion de texto: es un policy de accion, no un LLM conversacional.

## Casos de uso

- Ensamblaje de engranajes en simulacion: el modelo predice secuencias de acciones del gripper para insertar y encajar piezas, usando vision y tacto. Es su proposito directo y el unico documentado.
- Investigacion en fusion viso-tactil: sirve como baseline para estudiar como afecta eliminar la vision durante el contacto al rendimiento de un policy VLA.
- Estudio de DAgger en robotica: el checkpoint permite reproducir y comparar el efecto de mezclar demostraciones y correcciones DAgger 50:50 frente al modelo base sin DAgger.
- Evaluacion de robustez ante oclusion: la camara cut lo convierte en un banco de pruebas para politicas que deben operar sin vision cuando el gripper tapa la pieza.
- Fine-tuning posterior: al ser un checkpoint openpi con LoRA, puede servir de inicializacion para otras tareas de ensamblaje con tacto en `tactile_base`.
- Reproducibilidad de pipelines openpi: el repo incluye `train_log.txt` y norm stats, util para validar el flujo de entrenamiento y servir el modelo con `serve_policy.py`.
- Docencia y prototipado en robotica de manipulacion: ejemplo completo de policy multimodal con contacto tactil en codigo abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta "pending". El unico dato cuantitativo es la perdida final de entrenamiento (0.0026-0.0028 en los ultimos 5 pasos registrados, hasta el paso 4950), que no es una metrica de rendimiento de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 6.4 GB y contiene pesos Gemma 2B + 300M con LoRA; una estimacion razonable en fp16 seria del orden de 8-12 GB, pero no hay dato confirmado.
- GPU recomendadas: el entrenamiento se hizo en 1x NVIDIA B200. Para inferencia no se especifica; por tamano, una GPU con 16-24 GB (RTX 4090, A10, L4) podria ser suficiente, pero es una estimacion no verificada.
- Cabe en consumer GPU: probablemente si en GPUs de 16 GB o mas, segun el tamano de los pesos, aunque no hay confirmacion del autor.
- Opciones de despliegue: exclusivamente via `tactile_base`, con el comando `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_gear_assembly_dagger_sel_hcut_wcut --policy.dir checkpoints/openvtla_gear_assembly_dagger_sel_hcut_wcut/r1/4999`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplica a un policy de robotica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tacto | DAgger | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_gear_assembly_dagger_sel_hcut_wcut-r1 | Policy VLA openpi (pi0.5) | Si (GelSight) | Si | other | Hugging Face |
| yrpark/openvtla-gear_assembly (modelo base) | Policy VLA openpi (pi0.5) | Si (GelSight) | No | other | Hugging Face |
| openpi (pi0 / pi0.5) de Physical Intelligence | Policy VLA | No (vision-lenguaje) | No | no disponible | Repo openpi |

La comparativa se limita a estos tres porque no hay otros modelos publicos con la misma combinacion de openpi + tacto + camara cut en la informacion disponible. Faltan datos de parametros y benchmarks del modelo base y de openpi para una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo altamente especializado: solo resuelve la tarea `gear_assembly` en simulacion; no es un modelo de proposito general ni conversacional.
- Evaluacion en simulador pendiente: no hay evidencia publicada de exito en la tarea, solo perdida de entrenamiento.
- Dataset pequeno: 15 episodios DAgger (4551 frames) mas las demostraciones; riesgo de sobreajuste y de baja generalizacion a variaciones de la tarea.
- Dependencia de un detector de contacto externo: la camara cut se activa con `gear_assembly.npz`; un fallo del detector cambia la distribucion de entrada en inferencia.
- Licencia "other": no se especifican terminos de uso comercial; hay que revisar la licencia del repo y la de openpi/pi0.5 antes de cualquier uso productivo.
- Sin soporte de cuantizacion documentada ni formatos GGUF/safetensors: el despliegue esta atado al stack `tactile_base` y a openpi.
- Sin datos de sesgos, alucinacion o multilingue: no aplica en el sentido habitual, pero no hay evaluacion de robustez ante condiciones fuera de distribucion.
- Reproducibilidad limitada: el checkpoint `train_state/` no esta incluido, por lo que no se puede reanudar el entrenamiento desde el repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-gear_assembly_dagger_sel_hcut_wcut-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-gear_assembly
- Codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` dentro de tactile_base
- Detector de contacto: `src/openpi/tactile/contact_probes/gear_assembly.npz` dentro de tactile_base
- Dataset de demostraciones: `openvitac/gear_assembly_gelsight` (Hugging Face)
- Dataset DAgger: `openvitac/gear_assembly_dagger_sel_gelsight` (Hugging Face)
- Commit de codigo usado: tactile_base `0b372d3`
