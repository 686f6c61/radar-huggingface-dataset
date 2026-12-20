# NiceThoughtsRanch/LTX-2.5-uncensored-v1.1-FP8

## Resumen

LTX-2.5 uncensored v1.1 FP8 es un espejo comunitario del modelo de difusion para video LTX-2.5 en su variante "uncensored" v1.1, distribuido en formato FP8 escalado para ComfyUI. Lo publica la organizacion NiceThoughtsRanch como copia de preservacion de un banco gobernado de artefactos ComfyUI, con un unico fichero de pesos safetensors de 21,47 GB (21 473 651 432 bytes) verificado por hash SHA-256.

Se trata de un modelo de difusion de tipo transformer para generacion de video, no de un modelo de lenguaje: no genera texto ni responde instrucciones conversacionales, sino que produce clips de video a partir de condicionamiento (tipicamente prompts de texto procesados por un codificador de texto externo). El repositorio contiene solo el componente de difusion; el codificador de texto, el VAE de audio, el VAE de video y el upscaler latente del mismo conjunto residen en repositorios hermanos de la misma organizacion.

Su relevancia es acotada: es un artefacto de preservacion y espejo, con cero descargas y cero likes en el momento de la consulta, sin model card tecnica detallada, sin licencia propia registrada en el fichero y sin datos publicados de arquitectura, entrenamiento o benchmarks. Resulta util unicamente para quien necesite reproducir exactamente un flujo de trabajo ComfyUI concreto a partir de un hash conocido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video (video diffusion transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 escalado (fp8_scaled); no se documentan otras variantes en este repositorio |
| Idiomas soportados | no disponible |
| Licencia | no disponible en este artefacto; los ficheros VAE y upscaler del mismo conjunto incluyen el texto completo de la LTX-2.x Community License Agreement en sus metadatos safetensors |
| Formato de pesos | safetensors (fichero `ltx25_uncensored_v1.1-fp8_scaled.safetensors`, 21 473 651 432 bytes) |

Datos adicionales verificables del repositorio:

| Campo | Valor |
|---|---|
| ID | NiceThoughtsRanch/LTX-2.5-uncensored-v1.1-FP8 |
| Autor | NiceThoughtsRanch |
| Tamano del repositorio | 21,5 GB |
| Pipeline | no disponible |
| Tags | comfyui, preservation-mirror, region:us |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creacion | 2026-12-20T17:29:47.000Z |
| Fecha de actualizacion | 2026-12-20T17:52:29.000Z |
| SHA-256 del peso | 25a62cfdbcf7337c5c610447ce446330d21ccde44c8d31a4ae725bab0a9e9de9 |
| Clase de censo | COMFYUI-REFERENCE |

## Arquitectura y entrenamiento

La model card identifica el artefacto como un "video diffusion transformer", es decir, un modelo de difusion cuyo backbone es un transformer y cuya salida es video. El fichero se distribuye en forma FP8 escalada ("fp8-scaled"), una cuantizacion de 8 bits con factores de escala pensada para reducir el consumo de memoria y acelerar la inferencia en GPU con soporte de FP8, manteniendo el rango dinamico mediante escalado por bloque o por tensor. No se especifica en la informacion disponible el numero de capas, la dimension del modelo, el tipo de atencion, el mecanismo de compresion latente ni si emplea atencion lineal o alguna variante eficiente.

Tampoco hay datos sobre el entrenamiento: no se indica el numero de tokens o de fotogramas vistos, la composicion del dataset, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO. La etiqueta "uncensored" sugiere que la derivacion v1.1 elimina o relaja filtros de contenido respecto al modelo base LTX-2.5, pero no se documenta el procedimiento de derivacion ni el conjunto de datos empleado para ello. El codificador de texto, el VAE de audio, el VAE de video y el upscaler latente necesarios para un flujo completo no estan en este repositorio y deben obtenerse de los repositorios hermanos de la misma organizacion.

## Capacidades

- Generacion de video a partir de condicionamiento, en el marco de un flujo de trabajo ComfyUI (el tag `comfyui` y la clase de censo COMFYUI-REFERENCE indican que el artefacto esta pensado para cargarse como nodo de difusion en ComfyUI).
- Generacion de audio asociada al video: la existencia de un VAE de audio en el conjunto hermano implica que el pipeline completo contempla pista de audio, aunque este repositorio solo aporta el transformer de difusion.
- Escalado de resolucion latente mediante el upscaler del conjunto hermano.
- Generacion de texto: no disponible (no es un modelo de lenguaje).
- Razonamiento, codigo y matematicas: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el condicionamiento textual depende del codificador de texto externo, no de este artefacto.
- Modo de pensamiento (etiquetas think): no disponible.
- Vision de entrada (image-to-video): no documentado en la informacion disponible.

## Casos de uso

- Reproduccion exacta de un flujo ComfyUI archivado: el repositorio existe como espejo de preservacion con hash SHA-256 verificado, de modo que un usuario puede restaurar bit a bit el artefacto `ltx25_uncensored_v1.1-fp8_scaled.safetensors` y comprobar la integridad frente al valor `25a62cfdbcf7337c5c610447ce446330d21ccde44c8d31a4ae725bab0a9e9de9`. Es el caso de uso principal y el unico respaldado explicitamente por la documentacion.
- Auditoria de procedencia de artefactos: al declarar la ruta de banco (`models/diffusion_models/...`), la fecha de censo y la clase COMFYUI-REFERENCE, el repositorio sirve para trazar el origen de un peso usado en un entorno de generacion y comparar hashes entre copias.
- Generacion de video local en ComfyUI con cuantizacion FP8: en equipos con GPU que soporten FP8, cargar el transformer en este formato reduce la huella de memoria frente a un peso de mayor precision, permitiendo ejecutar el pipeline en tarjetas con menos VRAM que las requeridas por el modelo sin cuantizar.
- Prototipado de clips de video con audio en un pipeline de dos etapas: combinando este transformer con el VAE de video y el VAE de audio del conjunto hermano se puede montar un flujo de texto a video con pista sonora dentro de ComfyUI; el artefacto aporta la etapa de difusion.
- Experimentacion con derivaciones "uncensored": investigadores que estudian el efecto de relajar filtros de contenido en modelos de difusion pueden comparar esta derivacion v1.1 con el modelo base LTX-2.5 usando el mismo prompt y la misma semilla.
- Upescalado de video generado: junto con el upscaler latente del conjunto hermano, el transformer puede encadenarse en una etapa de refinado para aumentar la resolucion del video producido en la primera pasada.
- Banco de pruebas de cuantizacion FP8 en difusion de video: el artefacto permite medir degradacion de calidad y ahorro de memoria de la cuantizacion FP8 escalada frente a pesos de mayor precision, siempre que se disponga de una referencia no cuantizada del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia aritmetica, el fichero de pesos ocupa 21,47 GB, por lo que cargarlo en memoria exige al menos esa cantidad de VRAM o de memoria unificada, mas el espacio de activaciones, el codificador de texto, los VAE y el upscaler del pipeline completo.
- GPU recomendadas: no disponible. La cuantizacion FP8 escalada sugiere el uso de GPU con soporte nativo de FP8 (familia Hopper o posterior) para aprovechar la aceleracion; no se documenta ninguna recomendacion del autor.
- Cabe en GPU de consumo: no disponible. Con 21,47 GB de pesos, no cabe en tarjetas de 8, 12 ni 16 GB sin descarga a memoria del sistema; en tarjetas de 24 GB el margen para activaciones y para el resto del pipeline es muy ajustado.
- Opciones de despliegue: ComfyUI es el entorno declarado por los tags y la clase de censo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje y no aplican a un transformer de difusion de video).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LTX-2.5 uncensored v1.1 FP8 (este artefacto) | Transformer de difusion de video, FP8 escalado | no disponible | no disponible | no disponible | no disponible en este artefacto; el conjunto referencia la LTX-2.x Community License Agreement | Espejo comunitario en Hugging Face, 0 descargas |
| LTX-2.5 (modelo base) | Transformer de difusion de video | no disponible | no disponible | no disponible | LTX-2.x Community License Agreement (segun el conjunto) | no disponible en la informacion proporcionada |
| Otros transformadores de difusion de video en ComfyUI | Transformer de difusion de video | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos verificables de parametros, contexto ni benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Ausencia de model card tecnica: no se documentan arquitectura interna, numero de parametros, datos de entrenamiento ni hiperparametros, lo que impide evaluar el modelo con criterios tecnicos.
- Licencia no registrada en el artefacto: la model card indica que no hay licencia separada en este fichero y que los ficheros VAE y upscaler del mismo conjunto incluyen el texto de la LTX-2.x Community License Agreement. Antes de cualquier uso comercial debe verificarse el texto completo de esa licencia en los repositorios hermanos; el uso comercial no puede asumirse permitido.
- Derivacion "uncensored": la relajacion de filtros de contenido implica que el modelo puede producir material no apto o potencialmente ilegal segun la jurisdiccion. No se documenta ningun mecanismo de seguridad ni clasificador de contenido en el pipeline.
- Riesgo de alucinacion y artefactos: no hay evaluaciones publicadas de fidelidad al prompt, coherencia temporal ni artefactos visuales; al tratarse de un espejo sin validacion reportada, la calidad no esta contrastada.
- Naturaleza de espejo: es una copia de preservacion con 0 descargas y 0 likes, sin mantenimiento documentado ni historial de actualizaciones mas alla de las dos marcas de tiempo del repositorio.
- Dependencia de componentes externos: el transformer no es funcional por si solo; requiere codificador de texto, VAE de video, VAE de audio y upscaler de repositorios hermanos, cuyas versiones y hashes deben alinearse para reproducir el flujo.
- Consumo de memoria elevado: 21,47 GB de pesos FP8 limitan el despliegue a equipos con VRAM alta o con estrategias de descarga a memoria del sistema, con la penalizacion de latencia correspondiente.
- Idiomas no declarados: al no figurar idiomas soportados, no puede asumirse un comportamiento multilingue en el condicionamiento textual.
- Sin datos de latencia ni throughput: no es posible dimensionar infraestructura de produccion con la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NiceThoughtsRanch/LTX-2.5-uncensored-v1.1-FP8
- Organizacion en Hugging Face: https://huggingface.co/NiceThoughtsRanch
- Fichero de pesos: https://huggingface.co/NiceThoughtsRanch/LTX-2.5-uncensored-v1.1-FP8/blob/main/ltx25_uncensored_v1.1-fp8_scaled.safetensors
- Repositorios hermanos del conjunto (codificador de texto, VAE de audio, VAE de video, upscaler latente): no disponibles como URL en la informacion proporcionada; se indica que residen bajo la misma organizacion
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada
