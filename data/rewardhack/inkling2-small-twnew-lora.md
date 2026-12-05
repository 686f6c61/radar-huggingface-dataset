# rewardhack/inkling2-small-twnew-lora

## Resumen

Inkling2-small-twnew-lora es un adaptador LoRA (Low-Rank Adaptation) exportado desde la plataforma Tinker y publicado por el usuario rewardhack bajo el identificador `rewardhack/inkling2-small-twnew-lora`. No se trata de un modelo completo, sino de un conjunto de pesos de ajuste fino que debe cargarse sobre el modelo base `thinkingmachines/Inkling-2-Small`, desarrollado por Thinking Machines. El adaptador modifica las capas de atencion, las capas MLP y la matriz de des-embedding (unembed) del modelo base con un rango LoRA de 32.

La relevancia de esta publicacion es limitada y de caracter practico: sirve como ejemplo de flujo de trabajo de ajuste fino con Tinker (la infraestructura de entrenamiento de Thinking Machines) y como artefacto reproducible para quien quiera inspeccionar o reutilizar un adaptador concreto sobre Inkling-2-Small. El repositorio ocupa 16,7 GB, un tamano inusualmente grande para un adaptador LoRA, lo que sugiere que los pesos se almacenan en precision alta o que incluyen componentes adicionales del modelo base.

No se dispone de informacion publica sobre el proposito del ajuste, el dataset utilizado ni los resultados obtenidos. La model card es minima y se limita a indicar el modelo base, el rango LoRA y los modulos entrenados. Cualquier evaluacion de calidad debe hacerse contra el modelo base, cuyas especificaciones tampoco se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer `thinkingmachines/Inkling-2-Small` |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no se detalla) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 32 |
| Modulos entrenados | attn=True, mlp=True, unembed=True |
| Libreria | peft |
| Tamano del repositorio | 16,7 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 aplicado sobre el modelo base `thinkingmachines/Inkling-2-Small`. Los modulos entrenados incluyen las proyecciones de atencion (attn), las capas MLP y la matriz de des-embedding (unembed), lo que indica un ajuste relativamente amplio que afecta tanto a la representacion interna como a la distribucion de salida del vocabulario. El adaptador se exporto desde Tinker en la ruta `tinker://f20ba2de-0566-5f01-a36b-e0654cff20d6:train:0/weights/final`, lo que confirma que el entrenamiento se realizo en la infraestructura gestionada de Thinking Machines.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni ninguna innovacion tecnica especifica del adaptador. Tampoco se detalla la arquitectura interna del modelo base (tipo de transformer, numero de capas, dimension oculta, atencion lineal o estandar, etc.), por lo que no es posible caracterizar el comportamiento del adaptador mas alla de su configuracion LoRA.

## Capacidades

- Ajuste fino sobre Inkling-2-Small: el adaptador modifica atencion, MLP y unembed, por lo que puede alterar el estilo de generacion, el vocabulario preferido y el comportamiento de razonamiento del modelo base.
- Generacion de texto: heredada del modelo base; no se documentan capacidades adicionales.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Reproduccion de experimentos de ajuste fino: el adaptador permite reproducir el estado final de un entrenamiento realizado en Tinker, util para auditar el flujo de trabajo o comparar configuraciones LoRA sobre Inkling-2-Small.
- Investigacion sobre LoRA con unembed: al incluir la matriz de des-embedding entre los modulos entrenados, sirve para estudiar como el ajuste de la capa de salida afecta a la distribucion de tokens y al sesgo de generacion.
- Base para ajustes posteriores: puede cargarse con PEFT y combinarse con otros adaptadores o continuar el entrenamiento sobre el modelo base para tareas especificas.
- Evaluacion comparativa de adaptadores: util como punto de referencia en estudios que comparen el efecto de distintos rangos LoRA o de la inclusion de unembed en el ajuste.
- Prototipado rapido en entornos con PEFT: al ser un adaptador, permite experimentar con el modelo base sin duplicar los pesos completos en disco (aunque el repositorio de 16,7 GB sugiere pesos en alta precision).
- Docencia y formacion: ejemplo practico de exportacion de un adaptador desde Tinker y de carga con `transformers` y `peft` para demostrar el ciclo completo de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Inkling-2-Small y de su cuantizacion. El adaptador en si anade una sobrecarga pequena respecto al modelo base, pero el repositorio de 16,7 GB sugiere pesos en alta precision que pueden requerir memoria considerable al cargarse.
- GPU recomendadas: no disponible sin conocer el tamano del modelo base. Para modelos de rango 7B-13B en fp16 se suelen recomendar A100 40 GB, H100 80 GB o RTX 4090 24 GB; para modelos mayores, multiples GPU.
- Compatibilidad con GPU de consumo: no determinable con la informacion disponible.
- Opciones de despliegue: PEFT + transformers (carga con `AutoModelForCausalLM.from_pretrained` y `device_map="auto"`), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp si el modelo base dispone de conversion GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rewardhack/inkling2-small-twnew-lora | Adaptador LoRA r=32 sobre Inkling-2-Small | no disponible | no disponible | Hugging Face (0 descargas) |
| Adaptadores LoRA genericos sobre Llama/Mistral | r=8-64 tipico | heredado del base | depende del base | amplia en Hugging Face |
| Modelos completos de Thinking Machines (Inkling-2-Small) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones del modelo base que permitan una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base `thinkingmachines/Inkling-2-Small`; sin el, el adaptador no es funcional.
- Licencia no especificada: no se indica la licencia del adaptador ni la del modelo base, por lo que el uso comercial es incierto y requiere verificacion directa con el autor y con Thinking Machines.
- Sin documentacion de entrenamiento: se desconoce el dataset, el objetivo y los posibles sesgos introducidos por el ajuste.
- Riesgo de alucinacion: heredado del modelo base; el ajuste de unembed puede alterar la calibracion de la distribucion de salida.
- Sin benchmarks: no hay evidencia publicada de mejora o degradacion respecto al modelo base.
- Repositorio de gran tamano (16,7 GB): puede dificultar la descarga y el almacenamiento en entornos con recursos limitados.
- Cero descargas y cero likes: no hay senales de validacion por parte de la comunidad.
- Idiomas no declarados: no se puede garantizar un comportamiento multilingue adecuado.

## Enlaces

- Hugging Face: https://huggingface.co/rewardhack/inkling2-small-twnew-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Ruta Tinker de origen: tinker://f20ba2de-0566-5f01-a36b-e0654cff20d6:train:0/weights/final
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Plataforma Tinker (Thinking Machines): no disponible en la informacion proporcionada
