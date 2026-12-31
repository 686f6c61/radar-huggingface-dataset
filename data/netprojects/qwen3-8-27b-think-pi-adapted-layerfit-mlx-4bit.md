# netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit

## Resumen

Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-think-pi-adapted, una adaptacion de Qwen3.8-27B orientada al agente de programacion pi con el modo de razonamiento activado. La publica netprojects (Paris Michalas) y esta pensada para ejecutarse en Apple Silicon con 32 GB de memoria unificada, ocupando 16,5 GB en disco. La arquitectura subyacente es de tipo transformer con atencion lineal y cabeza de prediccion multi-token (MTP), con torre de vision mantenida en bf16 y pipeline image-text-to-text.

Su relevancia radica en la tecnica de cuantizacion LayerFit: en lugar de asignar el mismo numero de bits a todas las capas, realiza una busqueda por capa (MLP, atencion, bloques de atencion lineal, embeddings y cabeza de salida) para repartir el presupuesto de bits donde mayor impacto tiene. Segun el autor, con el mismo tamano que una cuantizacion 4-bit estandar, LayerFit mejora la concordancia top-1 con bf16 del 92,5 % al 94,0 % y reduce el error KL un 36 % (de 0,0355 a 0,0229). El modelo es compatible con mlx-lm, mlx-vlm y LM Studio sin modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal y cabeza de prediccion multi-token (MTP); torre de vision en bf16 |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit mixto por capa (LayerFit); cabeza MTP en 8-bit; torre de vision en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es harness-hub/Qwen3.8-27B-think-pi-adapted, una adaptacion de Qwen3.8-27B para el agente pi con razonamiento activado. La arquitectura combina bloques de atencion estandar con bloques de atencion lineal, e incorpora una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa usando el propio modelo como draft model. La torre de vision se conserva en bf16 para no degradar la entrada de imagenes.

Esta build concreta aplica LayerFit, una busqueda por capa que mide la degradacion de cada bloque a baja precision y asigna bits de forma desigual dentro del mismo presupuesto de tamano. La receta de bits se tomo de la encontrada para la base Qwen3.8-27B y se volvio a verificar sobre este modelo; el detalle exacto esta en `layerfit-recipe.json`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en modo chat.
- Razonamiento con modo de pensamiento (etiquetas think) activable.
- Generacion de codigo, con pruebas declaradas de coding 3/3 y tool call correcto.
- Soporte de tool calling / function calling.
- Capacidades de agente multi-paso, orientado al agente de programacion pi.
- Entrada de imagenes (image-text-to-text) mediante torre de vision en bf16.
- Razonamiento matematico: 45/50 en GSM8K-50 con el pensamiento desactivado.
- Decodificacion especulativa mediante la cabeza MTP en 8-bit.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de programacion en local: el modelo esta adaptado al agente pi y soporta tool calling, por lo que puede ejecutar tareas de edicion de codigo y llamadas a herramientas desde un Mac de 32 GB sin conexion a la nube.
- Asistente de desarrollo con entrada de imagenes: la torre de vision en bf16 permite pasar capturas de pantalla de errores o diagramas junto con el prompt para depurar codigo.
- Razonamiento matematico asistido: con 45/50 en GSM8K-50 en modo sin pensamiento, es adecuado para resolver problemas aritmeticos y explicar el paso a paso en entornos educativos o de analisis.
- Chat multi-turno con contexto conversacional: el formato MLX y la compatibilidad con mlx-lm permiten integrarlo en aplicaciones de escritorio tipo LM Studio para conversaciones locales con privacidad de datos.
- Generacion de codigo en pipelines locales: al soportar tool calling y decodificacion especulativa con MTP, puede acelerar la generacion en tareas de autocompletado o revision de codigo dentro de flujos de desarrollo en Apple Silicon.
- Prototipado de agentes con razonamiento: el modo de pensamiento activado permite experimentar con cadenas de razonamiento multi-paso en un portatil, sin depender de APIs externas.
- Evaluacion de tecnicas de cuantizacion: al incluir la receta LayerFit y comparativas frente a 4-bit estandar, sirve como referencia para investigar el impacto de la cuantizacion por capa en modelos de vision-lenguaje.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| GSM8K-50 (pensamiento desactivado) | 45/50 |
| Coding | 3/3 |
| Tool call | pass |
| Thinking | 2/2 |
| Image input | pass |
| Concordancia top-1 con bf16 (LayerFit 4-bit) | 94,0 % |
| Concordancia top-1 con bf16 (4-bit estandar) | 92,5 % |
| Error KL (LayerFit 4-bit) | 0,0229 |
| Error KL (4-bit estandar) | 0,0355 |

Los datos de concordancia y error KL corresponden al harness propio del autor (solo pesos de lenguaje, frente a su build bf16 de harness-hub/Qwen3.8-27B-think-pi-adapted, con pasajes en ingles, otros idiomas, codigo, tool calls y matematicas). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,5 GB en disco; el autor indica que deja margen para macOS y prompts largos en un Mac de 32 GB (la descarga es como maximo el 60 % de la memoria).
- GPU recomendadas: Apple Silicon con 32 GB de memoria unificada (build principal). Existen builds alternativos para 16 GB (2-bit, 9,3 GB, solo texto; 2.5-bit, 11,5 GB), 24 GB (3-bit, 13,1 GB) y 48 GB o mas (6-bit y 8-bit).
- Cabe en GPU consumer: si, en Macs con Apple Silicon; no esta pensado para GPU NVIDIA consumer.
- Opciones de despliegue: mlx-lm, mlx-vlm, LM Studio; formato MLX estandar.
- Latencia y throughput: no disponibles. La cabeza MTP en 8-bit permite decodificacion especulativa para acelerar la generacion.
- Ajuste de memoria opcional: `sudo sysctl iogpu.wired_limit_mb=12800` para el build 2.5-bit en modo stretch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit (este) | No disponible | No disponible | 4-bit mixto LayerFit, MTP 8-bit, vision bf16 | Apache-2.0 | Hugging Face, 16,5 GB |
| Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-3bit | No disponible | No disponible | 3-bit LayerFit | Apache-2.0 | Hugging Face, 13,1 GB |
| Qwen3.8-27B-think-pi-adapted-MLX-6bit | No disponible | No disponible | 6-bit estandar | Apache-2.0 | Hugging Face |
| harness-hub/Qwen3.8-27B-think-pi-adapted (base) | No disponible | No disponible | bf16 | Apache-2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros del repo no esta verificado; no se debe inferir el tamano real del modelo a partir de los 16,5 GB de pesos.
- La cuantizacion a 4 bits introduce degradacion respecto a bf16 (94,0 % de concordancia top-1, no 100 %); para tareas sensibles a precision conviene usar los builds de 6 u 8 bits.
- Los benchmarks declarados (GSM8K-50 45/50, coding 3/3, tool call, thinking, image input) son pruebas reducidas del autor, no evaluaciones estandar completas.
- La torre de vision se mantiene en bf16, por lo que el consumo de memoria con imagenes es mayor que en el build 2-bit solo texto.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta adaptacion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no esta afiliado al publicador de harness-hub/Qwen3.8-27B-think-pi-adapted; LayerFit es marca registrada de NetProjects.
- En Macs de 16 GB el build 2.5-bit requiere cerrar aplicaciones y limitar los prompts a unos pocos miles de tokens.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Build 2-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2bit
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2.5bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-3bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
