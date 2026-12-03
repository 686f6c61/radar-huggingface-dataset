# netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-2.5bit

## Resumen

Inkling-2-Mini-codex-adapted-LayerFit-MLX-2.5bit es una cuantizacion mixta de precision publicada por el usuario netprojects sobre el modelo base harness-hub/Inkling-2-Mini-codex-adapted, una variante adaptada para tareas de tipo Codex (generacion de codigo y uso de herramientas). El resultado es un checkpoint multimodal de tipo image-text-to-text empaquetado en formato MLX, pensado para ejecutarse en Apple Silicon mediante la libreria mlx-vlm. El modelo cuenta con 26.388.641.280 parametros totales (unos 26,4 mil millones) y un repositorio de 10,9 GB, lo que refleja una compresion agresiva respecto al checkpoint original en mayor precision.

La particularidad tecnica de esta build es el esquema LayerFit de precision mixta: los pesos del lenguaje se mantienen en 2,5 bits, mientras que la torre de vision se sustituye por el layout LayerFit de 4 bits de NetProjects, reemplazando la cuantizacion original de 2 bits de la vision. Segun la model card, esta sustitucion corrige un fallo de percepcion concreto (el build anterior confundia un circulo con un ovalo en un fixture sintetico) y mantiene las capacidades de tool calling verificadas en una prueba local de API.

El modelo es relevante para desarrolladores que necesitan desplegar un modelo multimodal de ~26B en hardware de consumo Apple con un consumo de memoria muy reducido, a costa de una perdida de precision notable. La licencia Apache-2.0 facilita su uso comercial, aunque la informacion publica disponible es muy limitada: no hay datos de benchmarks amplios, ni de composicion del dataset, ni de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); variante inkling2_loop segun tags; detalles no disponibles |
| Parametros totales | 26.388.641.280 (~26,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit mixta: pesos de lenguaje a 2,5 bits, torre de vision a 4 bits; tag de repositorio "4-bit" |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio (inkling2_loop, image-text-to-text) y del pipeline declarado. Se trata de un modelo multimodal con una torre de vision y un cuerpo de lenguaje, cuyo checkpoint base es harness-hub/Inkling-2-Mini-codex-adapted, a su vez una adaptacion orientada a tareas de tipo Codex (generacion de codigo asistida y uso de herramientas). El autor no publica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica documentada es el esquema LayerFit de precision mixta aplicado a la cuantizacion: los pesos del lenguaje se comprimen a 2,5 bits y la torre de vision se reconstruye a partir del layout LayerFit de 4 bits de NetProjects, sustituyendo la cuantizacion de 2 bits original. No se incluye adaptador separado ni drafter especulativo. La model card indica que la build se probo con mlx-vlm 0.8.2 sobre Apple Silicon y que la revision del adaptador Codex de Harness Hub utilizada es a82c463b5c7715d35baed9a9d58b155756c84ef5.

## Capacidades

- Generacion de texto conversacional y multimodal (entrada de imagen y texto, salida de texto).
- Generacion y asistencia de codigo, heredada de la adaptacion Codex del modelo base.
- Tool calling / function calling: la model card reporta que supera una prueba local de nombre de herramienta, argumentos y continuacion tras resultado de herramienta.
- Razonamiento multi-paso orientado a agentes, segun la orientacion Codex del checkpoint base (sin datos cuantitativos publicos).
- Percepcion visual basica: identificacion de formas y colores en fixtures sinteticos (cuadrado rojo, circulo azul) con la torre de vision a 4 bits.
- Capacidades multilingues: no disponible.
- Modo thinking explicito, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente de codigo en local sobre Mac: el modelo puede ejecutarse con mlx-vlm en Apple Silicon y servir como backend de autocompletado o explicacion de codigo en un IDE, aprovechando su origen Codex y su bajo consumo de memoria derivado de los 2,5 bits.
- Agente con tool calling en prototipos: la build supera pruebas de nombre de herramienta, argumentos y continuacion de resultados, por lo que es adecuada para orquestar llamadas a APIs en flujos de agente de laboratorio o demos internas.
- Analisis de capturas de pantalla y diagramas: con la torre de vision a 4 bits puede describir elementos visuales simples (formas, colores, disposicion) en tareas de documentacion tecnica o QA de interfaces.
- Servidor multimodal local: el comando mlx_vlm.server permite exponer el modelo como API HTTP en 127.0.0.1, util para integrarlo en pipelines de procesamiento de documentos con imagen y texto en una maquina de desarrollo.
- Educacion y experimentacion en cuantizacion: sirve como caso de estudio de precision mixta LayerFit para investigadores que comparan calidad frente a builds de 4 bits o de mayor precision.
- Chat conversacional con contexto visual en entornos con recursos limitados: adecuado cuando se prioriza que el modelo quepa en memoria unificada de un Mac frente a la maxima fidelidad de respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evidencia de rendimiento es cualitativa: la model card afirma que la build identifica correctamente un cuadrado rojo y un circulo azul en un fixture sintetico donde la build anterior fallaba, y que supera una prueba local de tool calling. El propio autor advierte que no se trata de un benchmark amplio de vision ni de una certificacion de cliente Codex.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 10,9 GB, por lo que la inferencia requiere del orden de 11-13 GB de memoria considerando pesos y overhead de ejecucion.
- Hardware objetivo: Apple Silicon (M-series) con memoria unificada suficiente; el autor lo probo con mlx-vlm 0.8.2. No hay datos de despliegue en GPU NVIDIA.
- GPU de consumo: cabe en Mac con 16 GB o mas de memoria unificada; en el ecosistema CUDA no se documenta soporte para esta build MLX.
- Opciones de despliegue: mlx-vlm (servidor HTTP integrado con mlx_vlm.server); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-codex-adapted-LayerFit-MLX-2.5bit (este) | ~26,4B | no disponible | 2,5 bits lenguaje + 4 bits vision | Apache-2.0 | Solo MLX / Apple Silicon |
| harness-hub/Inkling-2-Mini-codex-adapted (base) | no disponible | no disponible | original (mayor precision) | Apache-2.0 (segun herencia) | Checkpoint de referencia sin cuantizar |
| Otras builds LayerFit de NetProjects | no disponible | no disponible | 4 bits | Apache-2.0 | Vision a 4 bits; referencia de calidad para la torre visual |

No se dispone de datos publicos de benchmarks ni de modelos comparables de terceros con los que contrastar rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits en el cuerpo de lenguaje implica una perdida de fidelidad significativa; los resultados pueden degradarse en tareas de razonamiento complejo o generacion de codigo largo.
- La evidencia de calidad es anecdotal: un unico fixture sintetico de vision y una prueba local de tool calling; no hay benchmarks reproducibles.
- Sesgos conocidos: no documentados; al no publicarse composicion del dataset ni idiomas, no es posible evaluar sesgos linguisticos o culturales.
- Riesgo de alucinacion: inherente a los modelos generativos y probablemente agravado por la cuantizacion agresiva; requiere validacion en produccion.
- Idiomas soportados no declarados; el rendimiento fuera del ingles es incierto.
- Longitud de contexto no disponible; no se debe asumir una ventana amplia en disenos de agentes con historial largo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse los ficheros LICENSE y NOTICE y verificarse las obligaciones heredadas del modelo base y del adaptador Codex.
- El despliegue esta limitado al ecosistema MLX/Apple Silicon; no hay soporte documentado para CUDA, vLLM o llama.cpp.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni reportes independientes de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
- Libreria mlx-vlm (referencia de ejecucion): https://github.com/Blaizzy/mlx-vlm
