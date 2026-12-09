# OpensourceWTF/Inkling-2-Mini-HINT8

## Resumen

Inkling-2-Mini-HINT8 es un repack cuantizado del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por Thinking Machines Lab y redistribuido por el usuario OpensourceWTF. El objetivo no es entrenar un modelo nuevo, sino adaptar los pesos originales al formato HINT8, un esquema de cuantizacion int8 disenado especificamente para las unidades matriciales int8 de las GPU de Apple de la clase M5. El pack se sirve mediante el plugin de CommunityServe `inkling2_hint8` sobre el servidor de inferencia mlx-serve.

El modelo base Inkling-2-Mini es un transformer con capas de expertos (MoE) y un nucleo recurrente ("loop core"), segun se desprende de la composicion descrita en la model card. El pack `int8` ocupa 21,44 GB mas 0,64 GB de una cabeza MTP (multi-token prediction) y mantiene en NVFP4 los expertos del loop core y los de la capa 19, tal y como se publicaron originalmente.

La relevancia de este artefacto es de nicho: permite ejecutar un modelo de razonamiento de Thinking Machines en hardware Apple Silicon de gama M5 aprovechando aceleracion int8 nativa, con decodificacion especulativa opcional mediante un drafter DFlash2. No hay datos publicados de benchmarks ni de calidad en la informacion disponible, por lo que su evaluacion practica queda pendiente de validacion por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas MoE y nucleo recurrente (loop core); detalles completos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se publica el ratio) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 con rotacion Hadamard (I8-H256-RF e I8-H64-RF) y NVFP4 en expertos del loop core y capa 19 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Packs HINT8 para mlx-serve (no safetensors ni GGUF estandar) |

## Arquitectura y entrenamiento

El pack no entrena ningun modelo: parte del checkpoint thinkingmachines/Inkling-2-Mini en la revision `ed40e7da625f594fc9c4990f5f66be24873c22d7` y aplica un esquema de cuantizacion propio. La tecnica central es HINT8: cada fila de pesos se rota mediante una transformada de Hadamard de 256 puntos (formato I8-H256-RF) o de 64 puntos (I8-H64-RF) con signos fijos, y despues se cuantiza a int8 con una unica escala f32 por fila (amax / 127, redondeo al par mas cercano). Esta rotacion reduce los valores atipicos por fila y mejora la fidelidad de la cuantizacion int8, un patron habitual en esquemas como QuaRot o SpinQuant.

La composicion concreta del pack `int8` es: tronco y cabeza LM en I8-H256-RF; 11 de las 24 capas de expertos en I8-H256-RF (gate_up) e I8-H64-RF (down); los expertos del loop core y los de la capa 19 permanecen en NVFP4 tal y como se publicaron; el resto sin modificar. Ademas se incluye una cabeza MTP de 0,64 GB para decodificacion especulativa, y opcionalmente se puede anadir un drafter DFlash2 externo (incoai/Inkling-2-Mini-DFlash2, Apache 2.0) que el plugin usa si esta presente en el directorio `drafter/`. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es de la familia Inkling de Thinking Machines, orientada a tareas de razonamiento, aunque no se detallan capacidades concretas en la informacion disponible.
- Entrada de imagen: la model card indica que el soporte de imagen requiere una version de mlx-serve que incluya el PR #1602, lo que implica que el modelo base acepta entrada visual.
- Decodificacion especulativa: soporta drafter DFlash2 externo o la cabeza MTP incluida para acelerar la generacion.
- Servido concurrente: el plugin admite `--prefill-decode-share 0` para atender varias peticiones simultaneas.
- Tool calling, agentes, multilingue y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con chip M5: el pack esta disenado para las unidades matriciales int8 de las GPU M5, de modo que un desarrollador puede ejecutar el modelo en su equipo sin GPU dedicada, sirviendolo con `mlx-serve --model <dir> --serve`.
- Prototipado de aplicaciones de razonamiento en local: al ser un modelo Mini, permite iterar sobre prompts y flujos de razonamiento sin coste de API, siempre que se acepte la ausencia de benchmarks publicados.
- Evaluacion comparativa de cuantizacion: util para investigadores que quieran medir la perdida de calidad de HINT8 frente al release original de 5,9 bpw, ya que el plugin distingue explicitamente ambos formatos.
- Servicio multiusuario ligero: con `--prefill-decode-share 0` se puede atender concurrencia moderada en un unico Mac, adecuado para demos internas o entornos de desarrollo en equipo.
- Procesamiento de imagenes en local: si se usa una version de mlx-serve con el PR #1602, el modelo puede recibir imagenes junto con texto, habilitando tareas de descripcion o extraccion de informacion de capturas.
- Aceleracion de latencia con decodificacion especulativa: integrando el drafter DFlash2 en el directorio `drafter/`, se puede reducir el tiempo por token en generaciones largas sin cambiar el modelo principal.
- Pipeline de CI para validacion de modelos: al ser un pack reproducible y con licencia Apache 2.0, se puede incorporar en pruebas automatizadas de regresion de calidad de cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la tarjeta de cada rama para resultados de velocidad, concurrencia y calidad, pero esos datos no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM/espacio: el pack `int8` ocupa 21,44 GB mas 0,64 GB de cabeza MTP; se necesita al menos ese espacio en disco y memoria unificada suficiente para cargarlo.
- GPU: disenado especificamente para GPU de Apple de clase M5 (unidades matriciales int8). No esta pensado para GPU NVIDIA ni AMD.
- Consumer GPU: no aplica en el sentido habitual; el hardware objetivo es Apple Silicon M5, no tarjetas dedicadas.
- Despliegue: mlx-serve con el plugin CommunityServe `inkling2_hint8` (PR #76, en revision). Para entrada de imagen se requiere ademas mlx-serve #1602.
- Latencia y throughput: no disponible; la model card indica que las cifras estan en la tarjeta de cada rama, no incluidas aqui.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpensourceWTF/Inkling-2-Mini-HINT8 | no disponible | no disponible | int8 HINT8 + NVFP4 parcial | Apache 2.0 | Hugging Face, plugin en revision |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | original (5,9 bpw segun la card) | Apache 2.0 | Hugging Face |
| ddalcu/Inkling-2-Mini-MLX-8bit | no disponible | no disponible | MLX 8-bit + drafter DFlash2 | Apache 2.0 (derivado) | Hugging Face |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El plugin que sirve estos packs (CommunityServe PR #76) esta en revision, no mergeado; el soporte de imagen depende de otro PR abierto (mlx-serve #1602). No es un artefacto estable para produccion.
- Solo funciona en hardware Apple M5 con mlx-serve; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- No hay benchmarks de calidad publicados en la informacion disponible; se desconoce la degradacion respecto al modelo base.
- El pack mezcla int8 y NVFP4, lo que complica la reproducibilidad y la comparacion con otras cuantizaciones.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base, que tampoco se detallan.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes derivados (TurboNAX es MIT) deben respetarse; conviene revisar la licencia del checkpoint original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/OpensourceWTF/Inkling-2-Mini-HINT8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Plugin CommunityServe: https://github.com/CommunityServe/plugins/pull/76
- Kernels y cuantizador TurboNAX: https://github.com/davidtai/turbonax
- PR TurboNAX: https://github.com/davidtai/turbonax/pull/2
- Servidor mlx-serve: https://github.com/ddalcu/mlx-serve
- PR mlx-serve para imagen: https://github.com/ddalcu/mlx-serve/pull/1602
- Pack MLX con drafter: https://huggingface.co/ddalcu/Inkling-2-Mini-MLX-8bit
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
