# real0xSI/muse-glimmer-30b-code-sft

## Resumen

muse-glimmer-30b-code-sft es un adaptador LoRA para el modelo base meta-models/Muse-Glimmer-30B, desarrollado por el usuario real0xSI y publicado en Hugging Face. Se trata de un ajuste fino supervisado (SFT) orientado a la generacion de codigo Python, entrenado con el framework Halo en el contexto de la competicion de post-entrenamiento Halo (pista `ft-meta`, version 1.3.0) organizada por White Circle. El adaptador no modifica el modelo base: se aplica sobre el transformer de lenguaje y deja intactos el tower de vision y el proyector.

El modelo base es un transformer de 30.000 millones de parametros con capacidades multimodales (vision-lenguaje), segun se deduce del uso de `MuseGlimmerForConditionalGeneration` y de la mencion explicita al tower de vision en la model card. El adaptador se entrena con LoRA de rango 64 y alpha 128 sobre las proyecciones q/k/v/o/gate/up/down, con una longitud maxima de 4096 tokens.

Su relevancia es limitada y experimental: el repositorio tiene cero descargas y cero likes en el momento de la consulta, la evaluacion con HumanEval y MBPP esta pendiente y el propio autor reconoce un problema de manejo de EOS que provoca repeticiones en la generacion. Es, por tanto, una pieza de competicion mas que un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Muse-Glimmer (vision-lenguaje) |
| Parametros totales | 30B en el modelo base; el adaptador ocupa 0,8 GB en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el base se carga en bfloat16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-models/Muse-Glimmer-30B` (revision `1297fd7dfeac4598948a5d15886968435c81c2b7`, Apache-2.0, sin gating). El entrenamiento usa LoRA estandar con rango 64 y alpha 128 sobre las proyecciones q/k/v/o/gate/up/down, exclusivamente en el modelo de lenguaje; el tower de vision y el proyector no se adaptan. Se empleo atencion SDPA (flash-attn no estaba disponible en la imagen de entrenamiento por ausencia de nvcc, por lo que el packing quedo desactivado) y `use_liger_kernel: false`.

El dataset es `real0xSI/opencodeinstruct-sft`, una muestra al 2 % (unas 6000 filas) derivada de `nvidia/OpenCodeInstruct` (CC BY 4.0). Se realizaron 375 pasos en 50 minutos sobre una unica H100 de 80 GB (aproximadamente 8,0 s por iteracion), con learning rate 1e-4, scheduler coseno, batch 1 con acumulacion 16 y pico de VRAM de 65,24 GiB. La perdida paso de 0,5438 en el primer paso a 0,11 en el ultimo, con una media de 0,1574. El commit base de Halo es `70cd62be9e925056afac9b8fa005bb72573079f8`.

## Capacidades

- Generacion de codigo Python: el adaptador esta entrenado especificamente para completar funciones y resolver tareas de programacion en Python.
- Razonamiento sobre instrucciones de codigo: hereda del modelo base la capacidad de seguir instrucciones conversacionales y de generacion de texto.
- Capacidades multimodales heredadas: el modelo base incluye tower de vision y proyector, aunque el adaptador no los modifica, por lo que las capacidades visuales no se han reforzado.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el entrenamiento se centra en Python y el dataset de origen es de instrucciones de codigo.
- Plantilla de chat: incluye `chat_template.jinja` para el formateo de prompts.

## Casos de uso

- Prototipado de autocompletado de funciones Python: el adaptador puede generar funciones sencillas a partir de una firma y un docstring, como demuestra la prueba de humo con `add(a, b)` e `is_even(n)`, aunque requiere validacion manual por el problema de repeticion.
- Experimentacion academica en post-entrenamiento: sirve como referencia reproducible de un pipeline SFT con LoRA y Halo sobre un modelo de 30B, con hiperparametros y curvas de perdida documentados.
- Generacion de borradores en entornos de investigacion: util para estudiar como un ajuste fino ligero afecta a la calidad de codigo de un modelo multimodal, comparando base frente a adaptado.
- Base para futuros ajustes: al ser un adaptador PEFT de 0,8 GB, se puede combinar o continuar entrenando con otros datasets de codigo sin reentrenar el modelo completo.
- Evaluacion comparativa de frameworks: permite medir el rendimiento de Halo frente a otros frameworks de post-entrenamiento en la misma tarea.
- No recomendado para produccion: la ausencia de evaluacion HumanEval/MBPP y el fallo de EOS documentado lo desaconsejan para pipelines automatizados sin supervision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion con HumanEval (164) y MBPP (500) mediante `bigcode-evaluation-harness` (pass@1, seed 1, n=5) esta pendiente y bloqueada a la espera de una revision de seguridad del harness. No se reclama ninguna cifra de rendimiento.

## Requisitos de hardware

- VRAM para entrenamiento: pico de 65,24 GiB con LoRA r64 en una H100 de 80 GB, sin cuantizacion del base.
- VRAM para inferencia: no disponible de forma explicita; un modelo base de 30B en bfloat16 requiere aproximadamente 60 GB solo para los pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: H100 80 GB o A100 80 GB para el modelo base sin cuantizar; consumer GPU no es viable en bfloat16.
- Cabe en consumer GPU: no en bfloat16; requeriria cuantizacion del base (no documentada para este adaptador).
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained` sobre `MuseGlimmerForConditionalGeneration`); vLLM, llama.cpp, Ollama o TGI no estan documentados para esta familia.
- Latencia y throughput: no disponibles; el entrenamiento registro aproximadamente 8,0 s por iteracion con batch efectivo 16.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores LoRA comparables sobre Muse-Glimmer-30B ni modelos de codigo de 30B con los que establecer una comparacion fiable de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Evaluacion inexistente: no hay resultados de HumanEval ni MBPP; la calidad real del adaptador no esta demostrada.
- Fallo de EOS: el autor reconoce que la generacion cruda repite la primera completion ("assistant to=user" y la misma funcion en bucle dentro de 256 tokens); el EOS no detiene limpiamente el turno.
- Prueba de humo insuficiente: solo 2 de 2 casos triviales pasaron, lo que no valida el rendimiento en tareas complejas.
- Dataset pequeno: aproximadamente 6000 filas derivadas de OpenCodeInstruct, lo que limita la cobertura de estilos y dominios de codigo.
- Alcance restringido a Python: no hay evidencia de capacidades en otros lenguajes de programacion.
- Sin adaptacion multimodal: el tower de vision y el proyector no se entrenaron, por lo que las capacidades visuales quedan sin ajustar.
- Licencia Apache-2.0: permite uso comercial, pero el dataset de origen (OpenCodeInstruct) es CC BY 4.0 y conviene verificar el cumplimiento de atribucion.
- Sin datos de sesgos ni de idiomas: no se ha documentado el comportamiento multilingue ni posibles sesgos.
- Cero adopcion: sin descargas ni likes, no hay evidencia de uso en la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/real0xSI/muse-glimmer-30b-code-sft
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/real0xSI/opencodeinstruct-sft
- Dataset de origen: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Framework Halo: https://github.com/whitecircle/halo
