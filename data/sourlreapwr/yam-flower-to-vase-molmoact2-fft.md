# sourlreapwr/yam-flower-to-vase-molmoact2-fft

## Resumen

MolmoAct2 YAM flower-to-vase es un ajuste fino completo (full fine-tune) del modelo base `allenai/MolmoAct2-BimanualYAM`, orientado a control robotic o de un brazo bimanual YAM. Lo publica el usuario sourlreapwr y resuelve una tarea muy concreta de manipulacion: coger una flor con la mano izquierda y colocarla en un jarrón. No es un modelo de lenguaje de proposito general, sino un modelo vision-lenguaje-accion (VLA) especializado en una politica de imitacion entrenada sobre 21 demostraciones de teleoperacion.

El modelo parte de la arquitectura MolmoAct2, un transformer multimodal con torre de vision, conector, LLM y un "action expert" que genera trayectorias de acciones en forma de chunks. El ajuste fino afecta a todos los componentes (LLM, torre de vision, conector, LM head y action expert), sin LoRA. El checkpoint final tiene 5.447.439.088 parametros y un repositorio de 109 GB, lo que refleja que se distribuyen pesos completos en bf16 junto con checkpoints intermedios.

Es relevante ahora porque demuestra el flujo completo de adaptacion de un VLA open source a un robot bimanual concreto con hardware asequible (6 GPU A100), e incluye el codigo de entrenamiento, la configuracion resuelta y los checkpoints intermedios. Para desarrolladores e investigadores es un ejemplo reproducible de fine-tuning de politica robotica, aunque su utilidad practica queda acotada a la tarea y al robot para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MolmoAct2 (VLA multimodal: torre de vision + conector + LLM + action expert) |
| Parametros totales | 5.447.439.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato Hugging Face de MolmoAct2, con norm_stats.json) |

## Arquitectura y entrenamiento

MolmoAct2 es un modelo vision-lenguaje-accion que combina una torre de vision, un conector multimodal, un LLM y un modulo especifico de accion (action expert). En este ajuste se entrena todo el conjunto: LLM, torre de vision, conector, LM head y action expert. Las acciones se representan como objetivos de articulacion absolutos de 14 dimensiones (`[L j1..j6, L grip, R j1..j6, R grip]`), emitidas en chunks de 30 pasos a 30 Hz, con grip 1 = abierto. La entrada visual son tres camaras: `observation.images.top`, `.left` y `.right` (escena y ambas munecas).

El entrenamiento se hizo con el codigo oficial de MolmoAct2 (`train_lerobot.py`, FSDP2, bf16) sobre 21 demostraciones de teleoperacion del dataset `0010SS/flower_to_vase_v1`. Se usaron tasas de aprendizaje diferenciadas (LLM 1e-5, torre de vision 5e-6, conector 5e-6, action expert 5e-5), 200 pasos de warmup, batch global 36 (2 por GPU x 6 A100 x 3 de acumulacion) y 6.000 pasos. Solo se usaron fotogramas de decision (cada quinta fila a 30 Hz con imagen de camara): 2.687 de 13.435. La normalizacion emplea cuantiles globales q01-q99 recalculados, porque los `stats.json` del dataset promediaban cuantiles por episodio y resultaban un 0,4x demasiado estrechos. El resultado reportado es una perdida de flujo de accion de 0,0017 en el paso 6.000.

## Capacidades

- Generacion de acciones roboticas bimanuales: produce chunks de 30 pasos de objetivos de articulacion absolutos a 30 Hz para el robot YAM.
- Percepcion multimodal con tres camaras: escena superior y ambas munecas.
- Ejecucion de una tarea de manipulacion concreta: coger una flor con la mano izquierda y colocarla en un jarron.
- Control de pinza: representacion de grip con valor 1 = abierto.
- Integracion con el pipeline de inferencia de MolmoAct2 (carga via `from_pretrained` con `trust_remote_code=True`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingue, al tratarse de un modelo de politica robotica.

## Casos de uso

- Investigacion en aprendizaje por imitacion: reproducir el flujo completo de fine-tuning de un VLA sobre un dataset propio de teleoperacion, usando el codigo y la configuracion incluidos en `code/`.
- Demostracion de manipulacion bimanual: ejecutar la tarea flor-a-jarron en un robot YAM como referencia de politica entrenada.
- Base para nuevos ajustes: partir de este checkpoint o de los intermedios (`step1000`, `step2000`, `step4000`, `step5000`) para adaptar la politica a tareas similares de pick-and-place.
- Evaluacion de robustez de politicas VLA: comparar el rendimiento entre checkpoints intermedios y el final para estudiar la evolucion del entrenamiento.
- Estudio de normalizacion de datos roboticos: el repositorio documenta el problema de los cuantiles por episodio y la correccion con cuantiles globales, util como referencia metodologica.
- Reproduccion de recetas de entrenamiento distribuidas: el launcher y la config FSDP2 sirven como plantilla para entrenar en 6 GPU A100 con bf16.
- Integracion en bancos de pruebas de robotica: cargar el modelo en el script de inferencia de YAM para validar el pipeline de control en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de flujo de accion de 0,0017 en el paso 6.000 del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5.447 millones de parametros en bf16, los pesos ocupan aproximadamente 10,9 GB, a lo que hay que sumar la torre de vision, el action expert y las activaciones.
- GPU de entrenamiento usadas: 6 x A100 con bf16 y FSDP2.
- GPU recomendadas para inferencia: A100 o H100 por memoria y ancho de banda; no se confirma que quepa en GPU de consumo.
- Cabe en GPU de consumo: no disponible; probablemente ajustado en tarjetas de 24 GB o mas, pero no hay datos confirmados.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True` y el script de inferencia de YAM; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el control opera a 30 Hz con chunks de 30 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (YAM flower-to-vase) | 5.447 M | no disponible | Politica VLA bimanual (flor a jarron) | no disponible | Hugging Face |
| allenai/MolmoAct2-BimanualYAM | no disponible | no disponible | Politica VLA base bimanual YAM | no disponible | Hugging Face |
| Otros VLA open source (p. ej. OpenVLA, pi0) | no disponible | no disponible | Politicas roboticas generales | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo ha sido entrenado para la tarea "coger flor izquierda y colocar en jarron" con un robot YAM bimanual; no generaliza a otras tareas ni robots sin nuevo ajuste.
- Dataset muy pequeno: 21 demostraciones de teleoperacion y 2.687 fotogramas de decision, lo que limita la robustez ante variaciones de entorno, iluminacion u objetos.
- Dependencia de la configuracion de camaras y del orden de articulaciones exacto del dataset; un montaje distinto invalida la politica.
- Los checkpoints `step1000` y `step2000` provienen de una segunda ejecucion del mismo recetario y no son identicos bit a bit a los de la primera.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base `allenai/MolmoAct2-BimanualYAM`.
- Riesgo de sobreajuste y de fallo silencioso en produccion: la perdida de entrenamiento baja no garantiza exito fisico en el robot.
- No se documentan sesgos, idiomas ni capacidades de lenguaje de proposito general; no debe usarse como modelo de texto.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; auditar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/sourlreapwr/yam-flower-to-vase-molmoact2-fft
- Modelo base: https://huggingface.co/allenai/MolmoAct2-BimanualYAM
- Dataset de entrenamiento: `0010SS/flower_to_vase_v1` (referenciado en la model card; no se proporciona URL directa)
- Codigo oficial de entrenamiento: `allenai/molmoact2` en GitHub (commit `c228282`; no se proporciona URL directa)
