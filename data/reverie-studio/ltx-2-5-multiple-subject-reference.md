# reverie-studio/LTX-2.5-Multiple-Subject-Reference

## Resumen

LTX-2.5 Multiple Subject Reference (V2) es un adaptador LoRA para el modelo base Lightricks/LTX-2.5, publicado originalmente por LiconStudio y replicado en el repositorio de Reverie Studio. Su funcion es condicionar la generacion de video de LTX-2.5 para mantener la identidad de varios sujetos de referencia simultaneamente, un caso de uso frecuente en produccion audiovisual donde la consistencia de personajes es critica.

El consejo de administracion corresponde a Reverie Studio, que publica una copia estable del adaptador (solo los pesos V2, excluyendo los V1 y los workflows de ejemplo del original) para que su aplicacion pueda descargarlo de forma fiable. El repositorio ocupa 2,2 GB en formato safetensors y se distribuye bajo licencia Apache-2.0, aunque el uso conjunto con los pesos de LTX-2.5 queda sujeto al acuerdo de licencia comunitaria LTX-2.x de Lightricks.

Es relevante porque demuestra el ecosistema de adaptadores de bajo rango sobre modelos de video generativo: un LoRA permite anadir control de identidad multi-sujeto sin reentrenar el modelo base, y puede integrarse en pipelines existentes de difusion de video. No se dispone de datos sobre el tamano del modelo base, su arquitectura ni su ventana de contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Lightricks/LTX-2.5; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (repositorio de 2,2 GB en safetensors) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para el LoRA; el uso con LTX-2.5 se rige por la LTX-2.x Community License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (Low-Rank Adaptation) declarado como `adapter` sobre el modelo base `Lightricks/LTX-2.5`. Un LoRA introduce matrices de bajo rango entrenadas para modificar el comportamiento del modelo base sin alterar sus pesos originales, lo que reduce drasticamente el coste de entrenamiento y el tamano de distribucion (2,2 GB en este caso). La informacion disponible no detalla el rango, los modulos objetivo, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de alineamiento como RLHF o DPO.

El adaptador esta orientado a una tarea concreta: la referencia multiple de sujetos en generacion de video. El autor original (LiconStudio) publica una version V2 que, segun la model card, sustituye a la V1; este espejo de Reverie Studio incluye unicamente los pesos V2 y omite los workflows de ejemplo. La model card no describe innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal u otros mecanismos.

## Capacidades

- Aplicacion como adaptador LoRA sobre LTX-2.5 para generacion de video condicionada por referencias de sujeto.
- Referencia multiple de sujetos: la finalidad declarada es mantener la identidad de varios sujetos de referencia en el video generado.
- Compatibilidad con el pipeline de inferencia de LTX-2.5 (el adaptador se carga junto con los pesos del modelo base).
- Versionado V2 respecto a la V1 del autor original.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales adicionales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Produccion de video con personajes recurrentes: el LoRA permite generar escenas en las que varios personajes mantienen la misma identidad entre planos, algo habitual en series cortas y contenido de marca.
- Publicidad y contenido de marca: campanas con embajadores o modelos que deben aparecer de forma consistente en multiples clips generados a partir de unas pocas imagenes de referencia.
- Prototipado de guiones y storyboards: generacion rapida de secuencias de prueba con sujetos concretos antes de decidir el casting final o el rodaje real.
- Creacion de contenido para redes sociales: series de clips con un mismo reparto, reduciendo el coste de produccion frente a rodaje con actores.
- Animatica y prevision de escenas: visualizacion de escenas con varios personajes de referencia para validar direccion de arte y continuidad.
- Pipelines de generacion automatizada: integracion del adaptador en una aplicacion como la de Reverie Studio, que descarga el repositorio como copia estable y lo aplica sobre LTX-2.5 para generar video de forma programatica.
- Investigacion sobre control de identidad en modelos de difusion de video: estudio de como los adaptadores de bajo rango afectan a la consistencia de sujetos sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base LTX-2.5 y del regimen de cuantizacion, datos que no se proporcionan.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el formato safetensors sugiere uso con frameworks de difusion que soporten LoRA y el modelo base LTX-2.5; no se detallan opciones concretas como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| LTX-2.5 Multiple Subject Reference (este LoRA) | LoRA | Lightricks/LTX-2.5 | Apache-2.0 (LoRA) + LTX-2.x Community License para el uso con el base | Espejo en reverie-studio; original en LiconStudio |
| LiconStudio/LTX-2.5-Multiple-Subject-Reference | LoRA | Lightricks/LTX-2.5 | Apache-2.0 (LoRA) | Repositorio del autor original, incluye V1 y V2 |
| Lightricks/LTX-2.5 | Modelo base | no disponible | LTX-2.x Community License Agreement | Repositorio de Lightricks |

Las tres entradas pertenecen al mismo ecosistema: este repositorio es una copia del adaptador de LiconStudio y ambos se usan sobre LTX-2.5. No se dispone de informacion sobre otros adaptadores o modelos equivalentes para comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia: aunque el LoRA se publica bajo Apache-2.0, su uso con los pesos de LTX-2.5 obliga a cumplir la LTX-2.x Community License Agreement, incluida la seccion 4 y el anexo A (restricciones de uso) y la politica de uso aceptable.
- Uso comercial: las entidades con ingresos anuales iguales o superiores a 10.000.000 USD necesitan una licencia de pago de Lightricks (licensing@ltx.io) para cualquier uso que no sea no comercial.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible para modelos de generacion de video; no obstante, no debe asumirse que el adaptador garantice fidelidad de identidad en todos los casos.
- Limitaciones de contexto o idioma: no disponible; el repositorio no declara idiomas soportados.
- El espejo de Reverie Studio contiene solo los pesos V2 y omite la V1 y los workflows de ejemplo del original, por lo que puede diferir en contenido respecto al repositorio de LiconStudio.
- Reverie Studio y LiconStudio no estan afiliados ni respaldados por Lightricks.
- No se dispone de datos de contexto, cuantizacion, rendimiento ni requisitos de hardware, lo que impide evaluar el coste de despliegue a partir de la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reverie-studio/LTX-2.5-Multiple-Subject-Reference
- Repositorio original del LoRA: https://huggingface.co/LiconStudio/LTX-2.5-Multiple-Subject-Reference
- Commit del que se copia: `aa19b48f845995525d8ace60cdc89b842e951ce6`
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Licencia LTX-2.x y politica de uso aceptable: archivos `LICENSE-LTX-2.x` y `ltx-acceptable-use-policy.pdf` en el repositorio
