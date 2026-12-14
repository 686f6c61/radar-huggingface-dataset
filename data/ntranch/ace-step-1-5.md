# NTRanch/ACE-Step-1.5

## Resumen

ACE-Step 1.5 es un modelo de generacion de musica y audio desarrollado por el proyecto ACE-Step, distribuido bajo licencia Apache 2.0. El repositorio NTRanch/ACE-Step-1.5 no es un modelo original, sino un espejo de archivo (mirror) de los cuatro ficheros de pesos de ACE-Step 1.5 tal como los reempaqueto Comfy-Org para su uso en ComfyUI. El autor del repositorio, NTRanch, declara explicitamente que no introduce modificaciones y que cada fichero es byte a byte identico al original, verificado mediante hashes sha256 contra el repositorio upstream.

La relevancia de esta ficha es doble: por un lado documenta una via de descarga alternativa y archivada de los pesos de ACE-Step 1.5 para pipelines de ComfyUI; por otro, advierte de que este repositorio concreto no aporta model card tecnica propia, ni datos de entrenamiento, ni benchmarks. Toda la informacion sustantiva del modelo debe consultarse en el repositorio upstream ACE-Step/Ace-Step1.5.

El tamano del repositorio es de 14,7 GB, coherente con un conjunto de pesos de audio de gran tamano distribuidos en cuatro ficheros. No se dispone de informacion sobre arquitectura, numero de parametros ni longitud de contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (cuatro ficheros de pesos reempaquetados para ComfyUI; tamano total del repo 14,7 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la documentacion disponible de este repositorio. La model card del mirror no describe el tipo de red (transformer, difusion, hibrida u otra), el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El repositorio se limita a declarar que los pesos son identicos a los de ACE-Step/Ace-Step1.5 reempaquetados por Comfy-Org.

La unica innovacion tecnica documentada en este repositorio es de caracter operativo: el reempaquetado de los cuatro ficheros de pesos en un layout compatible con ComfyUI, lo que facilita su carga en flujos de trabajo de generacion de audio dentro de esa interfaz. Cualquier detalle arquitectonico debe consultarse en el repositorio upstream.

## Capacidades

- Generacion de musica y audio: el modelo pertenece a la familia ACE-Step, orientada a la sintesis musical, aunque este repositorio no detalla las capacidades exactas.
- Integracion con ComfyUI: los pesos estan reempaquetados para cargarse directamente en flujos de trabajo de ComfyUI.
- Verificacion de integridad: los ficheros son byte a byte identicos al upstream, con hashes sha256 publicados, lo que permite validar la descarga.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se dispone de informacion sobre modos especiales (thinking mode, vision, audio condicionado por texto, etc.) mas alla de la naturaleza audio-musical del modelo.

## Casos de uso

- Archivado y re-descarga de pesos: el repositorio sirve como copia de seguridad de los cuatro ficheros de ACE-Step 1.5 reempaquetados para ComfyUI, util si el repositorio original de Comfy-Org deja de estar disponible o cambia de layout.
- Despliegue en ComfyUI: cargar los pesos en un flujo de ComfyUI para generar musica o audio sin necesidad de convertir formatos, ya que el reempaquetado esta pensado para esa interfaz.
- Verificacion de integridad en produccion: usar los hashes sha256 publicados para validar que los pesos descargados coinciden con el upstream antes de desplegarlos en un pipeline.
- Investigacion reproducible: disponer de una copia archivada con fecha y verificacion criptografica facilita reproducir experimentos que dependan de una version concreta de los pesos.
- Comparacion de layouts: estudiar las diferencias entre el empaquetado original de ACE-Step 1.5 y el layout de ComfyUI para entender como se organizan los ficheros de un modelo de audio de gran tamano.
- Base para fine-tuning: al ser pesos identicos al upstream y estar bajo Apache 2.0, pueden servir como punto de partida para ajuste fino, siempre que se consulten las capacidades reales del modelo en el repositorio original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (14,7 GB) da una cota inferior orientativa del espacio en disco necesario, pero no permite inferir la VRAM sin conocer la arquitectura y el tipo de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI es el entorno para el que estan reempaquetados los pesos. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y es poco probable que apliquen a un modelo de audio de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos tecnicos suficientes (parametros, contexto, benchmarks) para establecer una comparativa rigurosa con otros modelos de generacion musical. Se indica a continuacion lo que se conoce a nivel de disponibilidad y licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ACE-Step 1.5 (upstream) | no disponible | no disponible | Apache 2.0 | Repositorio ACE-Step/Ace-Step1.5 |
| ACE-Step 1.5 (ComfyUI, Comfy-Org) | no disponible | no disponible | Apache 2.0 | Comfy-Org/ACE-Step-1.5 |
| ACE-Step 1.5 (mirror NTRanch) | no disponible | no disponible | Apache 2.0 | NTRanch/ACE-Step-1.5 |
| Alternativas de generacion musical | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Este repositorio es un mirror sin modificaciones: no aporta model card tecnica, datos de entrenamiento ni benchmarks propios. Cualquier evaluacion del modelo debe hacerse contra el repositorio upstream.
- No se dispone de informacion sobre sesgos del modelo, riesgo de alucinacion, limitaciones de contexto o cobertura idiomatica.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar en el repositorio upstream si existen terminos adicionales o restricciones sobre los datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia de uso comunitario y de validacion independiente.
- El campo de pipeline no esta disponible en Hugging Face, por lo que no se puede confirmar automaticamente la tarea soportada.
- Al tratarse de un reempaquetado para ComfyUI, el layout de ficheros puede no ser directamente compatible con otras herramientas de inferencia.
- El mirror fue creado y actualizado en diciembre de 2026; verificar la fecha frente al upstream para asegurar que no se ha quedado obsoleto respecto a nuevas versiones.

## Enlaces

- Repositorio mirror en Hugging Face: https://huggingface.co/NTRanch/ACE-Step-1.5
- Modelo base upstream: https://huggingface.co/ACE-Step/Ace-Step1.5
- Repositorio ComfyUI de referencia: https://huggingface.co/Comfy-Org/ACE-Step-1.5
