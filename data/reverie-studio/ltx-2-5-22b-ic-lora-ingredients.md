# reverie-studio/LTX-2.5-22b-IC-LoRA-Ingredients

## Resumen

LTX-2.5 22B IC-LoRA Ingredients es un adaptador LoRA de tipo IC (in-context) desarrollado por Lightricks para su modelo audiovisual LTX-2.5 de 22-billion de parametros. El adaptador habilita la generacion de video condicionada por una hoja de referencia (reference sheet) que contiene una persona y un entorno, de forma que el video resultante mantiene coherencia de identidad y de escenario a lo largo de la generacion.

El repositorio analizado, `reverie-studio/LTX-2.5-22b-IC-LoRA-Ingredients`, es un espejo de terceros del release oficial de Lightricks. Reverie Studio redistribuye el archivo de pesos sin modificar, byte a byte, para que su aplicacion pueda descargarlo sin requerir cuenta de Hugging Face. No existe relacion de afiliacion ni respaldo por parte de Lightricks.

Su relevancia practica reside en que permite flujos de generacion de video con control de identidad y de escena sin reentrenar el modelo base, mediante un adaptador de bajo rango que se carga sobre LTX-2.5. Al publicarse bajo la licencia comunitaria LTX-2.x, con restricciones de uso y umbral de facturacion para uso comercial, conviene revisar los terminos antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (IC-LoRA) sobre el modelo base Lightricks/LTX-2.5 (arquitectura no detallada en la informacion disponible) |
| Parametros totales | No disponible para el adaptador (modelo base: 22b segun el nombre del repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | ltx-2.x-community-license (LTX-2.x Community License Agreement, texto enmendado el 11 de noviembre de 2026) |
| Formato de pesos | safetensors (`ltx-2.5-22b-ic-lora-ingredients-0.9.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se aplica sobre el modelo base Lightricks/LTX-2.5, con relacion `adapter` segun los metadatos de Hugging Face. El nombre del repositorio indica que el modelo base tiene 22.000 millones de parametros y que el adaptador pertenece a la familia IC-LoRA (in-context LoRA) de Lightricks. La model card no detalla la arquitectura interna del transformer subyacente, el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

La funcion especifica del adaptador es la generacion de video a partir de una hoja de referencia con una persona y un escenario. El repositorio es una copia exacta del release oficial: el archivo incluido tiene el mismo tamano y el mismo SHA-256 que el original de Lightricks y no ha sido modificado. Los videos de ejemplo del upstream se han omitido en este espejo.

## Capacidades

- Generacion de video condicionada por una hoja de referencia con identidad de persona y descripcion de escenario.
- Mantenimiento de coherencia entre la referencia y el video generado (IC, in-context).
- Integracion como adaptador sobre el modelo base LTX-2.5, sin necesidad de reentrenar el modelo principal.
- Capacidades de vision, audio, tool calling o agentes: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso

- Generacion de video con identidad consistente: a partir de una hoja de referencia con la persona, el adaptador permite producir clips donde el sujeto mantiene rasgos faciles de reconocer, util en piezas de marca o prototipado de contenido.
- Creacion de prototipos de escenas: introduciendo un entorno de referencia, se generan videos coherentes con ese escenario, lo que acelera la previsualizacion de ideas antes de rodar.
- Flujos de produccion en aplicaciones de escritorio: el espejo de Reverie permite distribuir la app sin obligar al usuario a autenticarse en Hugging Face, al descargar los pesos desde un repositorio propio.
- Evaluacion de modelos de video por investigadores: como adaptador conocido en la familia LTX-2.5, sirve para comparar estrategias de condicionamiento in-context frente a otras configuraciones.
- Integracion en pipelines de contenido: para equipos que ya utilizan LTX-2.5 y necesitan personalizacion ligera del modelo para una persona o un entorno recurrente.
- Demostraciones y pruebas internas de investigacion: el adaptador es liviano (1.3 GB el repositorio) y se carga sobre el modelo base, lo que reduce el coste frente a entrenar un modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible especificamente para el adaptador; depende del modelo base LTX-2.5 de 22b, cuyo requisito de memoria no se detalla en la informacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el modelo base de 22b sugiere necesidad de memoria elevada, pero no se confirma.
- Opciones de despliegue: compatibles con el formato safetensors; se desconoce si hay soporte oficial en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5 22B IC-LoRA Ingredients (Reverie mirror) | Adaptador sobre base 22b | No disponible | No disponible | ltx-2.x-community-license | Hugging Face (espejo de terceros) |
| Lightricks/LTX-2.5-22b-IC-LoRA-Ingredients | Adaptador sobre base 22b | No disponible | No disponible | ltx-2.x-community-license | Hugging Face (upstream oficial) |
| LTX-2.5 (modelo base) | 22b | No disponible | No disponible | ltx-2.x-community-license | Hugging Face |

No se dispone de datos suficientes para comparar frente a otros modelos de video comparables.

## Limitaciones y advertencias

- El repositorio es un espejo no oficial de Reverie Studio; la fuente de verdad es Lightricks. No existe afiliacion ni respaldo.
- Licencia restrictiva: se aplica la LTX-2.x Community License, incluyendo la Seccion 4 y el Attachment A sobre restricciones de uso.
- La politica de uso aceptable (Acceptable Use Policy) de Lightricks tambien aplica.
- Las entidades con ingresos anuales iguales o superiores a 10.000.000 USD necesitan una licencia de pago de Lightricks (licensing@ltx.io) para cualquier uso distinto del no comercial, segun la Seccion 2.
- No hay datos sobre sesgos, riesgo de alucinacion o idiomatizacion en la informacion proporcionada, pero al tratarse de un modelo generativo de video existen riesgos propios de contenido sintetico.
- No se proporcionan benchmarks publicos ni metricas de rendimiento comprobables.
- El uso sobre el modelo base requiere disponer del modelo Lightricks/LTX-2.5, con su propio requisito de recursos.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/reverie-studio/LTX-2.5-22b-IC-LoRA-Ingredients
- Repositorio oficial upstream: https://huggingface.co/Lightricks/LTX-2.5-22b-IC-LoRA-Ingredients
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Repositorio GitHub con la licencia: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- Politica de uso aceptable: https://static.lightricks.com/legal/ltx-acceptable-use-policy.pdf
