# netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2bit

## Resumen

Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2bit es una cuantizacion de 2 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-think-pi-adapted, una adaptacion de Qwen3.8-27B orientada al agente de programacion pi con modo de razonamiento activado. Lo publica netprojects (Paris Michalas) y esta pensado para ejecutarse en Apple Silicon, ocupando 9,3 GB en disco, de modo que cabe en Macs de 16 GB de memoria unificada.

La innovacion principal es LayerFit, una busqueda por capas que asigna un presupuesto de bits distinto a cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) en lugar de aplicar la misma precision a toda la red. Segun el autor, frente a una cuantizacion estandar de 2 bits del mismo tamano, LayerFit eleva la concordancia top-1 con el modelo bf16 del 68,1 % al 76,6 % y reduce el error KL de 0,6793 a 0,3679 (un 46 % menos).

El modelo conserva la torre de vision en bf16 (pipeline image-text-to-text) e incluye la cabeza de prediccion multi-token (MTP) de Qwen3.8-27B cuantizada a 4 bits para acelerar la decodificacion. Es un formato MLX estandar, cargable con mlx-lm, mlx-vlm y LM Studio, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal y cabeza de prediccion multi-token (MTP); el nombre del modelo indica Qwen3.5/Qwen3.8 (tag `qwen3_5`), detalles internos no disponibles |
| Parametros totales | 27B nominales segun el nombre del modelo; recuento exacto no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits mixta por capas (LayerFit); torre de vision en bf16; cabeza MTP en 4 bits |
| Idiomas soportados | no disponible (la evaluacion del autor incluye pasajes en ingles y otros idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 9,3 GB en disco |

## Arquitectura y entrenamiento

El modelo base es harness-hub/Qwen3.8-27B-think-pi-adapted, una adaptacion de Qwen3.8-27B para el agente de programacion pi con razonamiento activado. La model card menciona explicitamente bloques de atencion y de atencion lineal, lo que apunta a una arquitectura hibrida con atencion lineal en parte de las capas, aunque no se detalla la configuracion exacta. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La contribucion tecnica de esta publicacion es la cuantizacion LayerFit: se mide la degradacion de cada componente (MLP, atencion, atencion lineal, embeddings y cabeza de salida) a baja precision y se reparte el mismo presupuesto de bits donde mas ayuda. La receta exacta esta en `layerfit-recipe.json`. Ademas, se conserva la cabeza MTP a 4 bits, que permite decodificacion especulativa con `--draft-kind mtp` en mlx-vlm.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (sin lista oficial de idiomas).
- Razonamiento con modo de pensamiento activado: la model card indica "thinking on" y etiquetas think en el modelo base; la evaluacion propia supera 2/2 pruebas de thinking.
- Entrada de imagen: pipeline image-text-to-text con torre de vision en bf16.
- Generacion de codigo: 3/3 en la prueba de coding del autor.
- Llamada a herramientas (tool calling): prueba de tool call superada.
- Aritmetica y razonamiento matematico basico: 43/50 en GSM8K-50 con thinking desactivado.
- Decodificacion acelerada mediante prediccion multi-token (cabeza MTP a 4 bits).
- Integracion con LM Studio y con el ecosistema MLX (mlx-lm, mlx-vlm).

## Casos de uso

- Asistente de programacion local en Mac: el modelo esta adaptado al agente pi y soporta tool calling, por lo que puede ejecutar tareas de edicion y consulta de codigo sin salir del equipo, con 9,3 GB de disco y cabida en 16 GB de RAM.
- Generacion de codigo en pipelines locales: con mlx-lm se puede invocar desde scripts para autocompletar funciones o generar tests; la cabeza MTP acelera la decodificacion en prompts largos de codigo.
- Analisis de capturas y diagramas: al conservar la torre de vision en bf16, admite preguntas sobre imagenes (capturas de error, diagramas de arquitectura) mediante mlx-vlm.
- Razonamiento matematico asistido: con el modo de pensamiento activado puede resolver problemas de varios pasos; con thinking desactivado mantiene un 86 % en GSM8K-50, adecuado para calculos rapidos.
- Chat multi-turno con contexto de conversacion: util en aplicaciones de escritorio para Mac con LM Studio como frontend, sin depender de la nube.
- Prototipado de agentes con razonamiento: las etiquetas think permiten separar la traza de razonamiento de la respuesta final en flujos de agente de varios pasos.
- Evaluacion de tecnicas de cuantizacion: la receta LayerFit y sus metricas (concordancia top-1 y KL frente a bf16) sirven como referencia para investigar cuantizacion mixta por capas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion propia, no comparativa con terceros):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 43/50 |
| Coding | 3/3 |
| Tool call | pass |
| Thinking | 2/2 |
| Concordancia top-1 con bf16 (LayerFit 2-bit) | 76,6 % |
| Concordancia top-1 con bf16 (2-bit estandar) | 68,1 % |
| Error KL (LayerFit 2-bit) | 0,3679 |
| Error KL (2-bit estandar) | 0,6793 |

El arnes de evaluacion usa solo pesos de lenguaje, frente a una build bf16 del modelo base, con pasajes en ingles, otros idiomas, codigo, tool calls y matematicas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 9,3 GB de pesos en disco; el autor recomienda que la descarga no supere aproximadamente el 60 % de la memoria del equipo, por lo que apunta a Macs de 16 GB.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada de 16 GB o mas. No es ejecutable en GPU NVIDIA con MLX; para esas plataformas haria falta otra cuantizacion (GGUF u otra).
- Cabe en consumer GPU: si, en Macs de 16 GB. Para 16 GB en modo "stretch" el autor sugiere cerrar aplicaciones, limitar prompts a unos miles de tokens y ejecutar `sudo sysctl iogpu.wired_limit_mb=12800`.
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (imagen y MTP) y LM Studio.
- Latencia y throughput: no disponibles; el autor indica que la cabeza MTP a 4 bits acelera la decodificacion, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Bits / tamano | Vision | Licencia | Notas |
|---|---|---|---|---|
| Este build (LayerFit 2-bit) | 2 bits mixtos, 9,3 GB | Si (bf16) | Apache-2.0 | Para Mac de 16 GB; MTP a 4 bits |
| LayerFit 2.5-bit (netprojects) | 2,5 bits, 11,5 GB | Si | Apache-2.0 | Build "stretch" para 16 GB |
| LayerFit 3-bit (netprojects) | 3 bits, 13,1 GB | Si | Apache-2.0 | Para Mac de 24 GB |
| LayerFit 4-bit (netprojects) | 4 bits, 16,5 GB | Si | Apache-2.0 | Para Mac de 32 GB |
| Modelo base bf16 (harness-hub) | bf16 | Si | Apache-2.0 | Referencia de calidad; no cabe en 16 GB |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce degradacion medible: la concordancia top-1 con bf16 es del 76,6 %, de modo que aproximadamente una de cada cuatro predicciones difiere del modelo original.
- El rendimiento en GSM8K-50 con thinking desactivado es de 43/50 (86 %), inferior al modelo base; para tareas matematicas exigentes conviene activar el modo de pensamiento.
- La evaluacion de imagen se verifico en la build de 4 bits, no en esta; el autor asume que la torre de vision es la misma.
- En Macs de 16 GB el margen de memoria es estrecho: prompts largos o aplicaciones abiertas pueden provocar intercambio a disco y ralentizar la inferencia.
- Exclusivo de Apple Silicon (MLX); no hay pesos GGUF ni soporte para CUDA en esta publicacion.
- No se documentan sesgos, idiomas oficialmente soportados ni longitud de contexto; en produccion conviene validar ambos.
- Licencia Apache-2.0 permite uso comercial, pero el autor aclara que no esta afiliado al publicador del modelo base; revisar LICENSE y NOTICE.
- Riesgo de alucinacion habitual en modelos de lenguaje cuantizados a baja precision, especialmente en tool calls y datos factuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2.5bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
