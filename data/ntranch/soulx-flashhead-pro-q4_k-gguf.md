# NTRanch/SoulX-FlashHead-Pro-Q4_K-GGUF

## Resumen

SoulX-FlashHead-Pro-Q4_K-GGUF es un espejo (mirror) no oficial del archivo cuantizado en formato GGUF del modelo SoulX-FlashHead Pro, derivado del checkpoint base Soul-AILab/SoulX-FlashHead-1_3B. Lo publica el usuario NTRanch, que declara explicitamente que no es autor del modelo, sino que replica sin modificaciones un unico archivo de la release original del cuantizador WeReCooking. El archivo pesa 1.498.085.216 bytes (aproximadamente 1,5 GB) y se corresponde con una cuantizacion Q4_K de un modelo de unos 1.729 millones de parametros.

El interes de esta ficha es acotado: no se trata de un modelo nuevo ni de una variante entrenada, sino de un artefacto de distribucion pensado para que un tercero pueda volver a descargar el mismo binario en otro momento. Para un desarrollador o investigador, el valor practico esta en el archivo GGUF en si, que permite ejecutar el modelo cuantizado en infraestructura local con herramientas compatibles con GGUF, sin depender de la disponibilidad del repositorio original.

La informacion publicada es escasa: la model card del espejo solo documenta procedencia, licencia y la verificacion de integridad del archivo. No hay datos sobre arquitectura interna, datos de entrenamiento, idiomas o capacidades especificas del modelo subyacente, por lo que muchos campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.728.958.387 (aproximadamente 1,73 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (unica variante publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `SoulX-FlashHead-Pro-Q4_K.gguf`) |

Datos adicionales de integridad: tamano del archivo 1.498.085.216 bytes; SHA-256 `7285d580bf01dfe2da6e2822b50d45a465aca59ebc124b089babbbd03e093b4a`; tamano del repositorio 1,5 GB.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base SoulX-FlashHead-1_3B ni de la variante Pro en la informacion proporcionada. La model card del espejo no describe si se trata de un transformer denso, un modelo MoE, un modelo hibrido o una arquitectura orientada a audio, pese a que el cuantizador de referencia menciona una conversion mediante "audio.cpp". Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF, DPO u otro tipo de ajuste.

Lo unico verificable a nivel tecnico es el proceso de cuantizacion: el archivo es una conversion a GGUF con tipo Q4_K, realizada por WeReCooking a partir del checkpoint Soul-AILab/SoulX-FlashHead Pro. El espejo de NTRanch es byte a byte identico al archivo original y paso un escaneo de admision denominado gguf-radar con resultado CLEAN el 2026-12-13. No se han modificado archivos.

## Capacidades

- No se documentan capacidades especificas en la informacion disponible.
- No hay confirmacion de soporte de generacion de texto, razonamiento, codigo o matematicas.
- No hay confirmacion de soporte de tool calling ni function calling.
- No hay confirmacion de capacidades de agente o razonamiento multi-paso.
- No hay confirmacion de capacidades multilingues.
- El nombre del modelo y la referencia a una conversion con audio.cpp sugieren un posible componente relacionado con audio, pero no se detalla su funcion exacta.

## Casos de uso

- Archivado y reproductibilidad: el caso de uso declarado por el propio autor es disponer de una copia permanente del archivo GGUF para poder volver a descargarlo cuando el repositorio original no este accesible; util para pipelines que fijan versiones por hash SHA-256.
- Verificacion de integridad en cadena de suministro: el repositorio publica el hash SHA-256 y el resultado de un escaneo de seguridad, lo que permite a un equipo validar que el binario que ejecuta coincide con el original antes de desplegarlo.
- Evaluacion local de modelos cuantizados: con 1,5 GB en Q4_K, el archivo puede cargarse en entornos de desarrollo con herramientas compatibles con GGUF para inspeccionar su comportamiento, siempre que se consulte la documentacion del modelo base para conocer la interfaz de inferencia.
- Pruebas de inferencia en hardware de gama media: el tamano reducido de la cuantizacion Q4_K facilita experimentar en equipos sin GPU de gran capacidad, aunque el rendimiento real depende de la arquitectura del modelo subyacente, que no esta documentada.
- Distribucion interna en organizaciones con requisitos de retencion: equipos que necesitan conservar artefactos de modelos en almacenamiento propio pueden usar este espejo como fuente secundaria verificable.
- Base para comparativas de cuantizacion: al existir una unica variante Q4_K publicada, sirve como referencia para medir el impacto de esa cuantizacion frente al checkpoint original en tareas que el modelo base soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB solo para los pesos en Q4_K; hay que anadir la memoria para el contexto y las estructuras de inferencia, que no se puede calcular sin conocer la longitud de contexto y la arquitectura.
- GPU recomendadas: no disponible; al no conocerse la arquitectura ni el contexto, no se puede fijar un minimo fiable.
- Cabe en GPU de consumo: previsiblemente si en terminos de pesos (1,5 GB), en tarjetas con 4 GB o mas de VRAM, siempre que la implementacion de inferencia y el contexto elegido lo permitan.
- Opciones de despliegue: al ser un archivo GGUF, es compatible con el ecosistema de llama.cpp y derivados como Ollama, si bien la idoneidad depende de que la arquitectura del modelo base este soportada por dichas herramientas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoulX-FlashHead-Pro-Q4_K-GGUF (este repositorio) | 1,73 mil millones | no disponible | GGUF Q4_K | Apache-2.0 | Espejo en Hugging Face |
| Soul-AILab/SoulX-FlashHead-1_3B (modelo base) | no disponible | no disponible | no disponible | no disponible | Repositorio original en Hugging Face |
| WeReCooking/SoulX-FlashHead-Pro-Q4_K-GGUF (release original) | no disponible | no disponible | GGUF Q4_K | Apache-2.0 | Repositorio del cuantizador |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: el autor declara explicitamente que no es un modelo de NTRanch y que no ha modificado ningun archivo.
- La model card no documenta arquitectura, contexto, idiomas ni capacidades, por lo que cualquier uso en produccion exige consultar la documentacion del modelo base Soul-AILab/SoulX-FlashHead-1_3B.
- Solo se publica una cuantizacion Q4_K; no hay variantes de mayor o menor precision en este repositorio.
- Riesgo de alucinacion y sesgos: no evaluables con la informacion disponible.
- La licencia Apache-2.0 se hereda del modelo base segun la model card del espejo; conviene verificar los terminos del repositorio original antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso por terceros.
- La fecha de creacion indicada (2026-12-13) es la que consta en los metadatos del Hub.

## Enlaces

- Repositorio del espejo: https://huggingface.co/NTRanch/SoulX-FlashHead-Pro-Q4_K-GGUF
- Release original del cuantizador: https://huggingface.co/WeReCooking/SoulX-FlashHead-Pro-Q4_K-GGUF
- Modelo base: https://huggingface.co/Soul-AILab/SoulX-FlashHead-1_3B
