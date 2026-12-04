# translate-studio/Hunyuan-MT3-1.8B-5bit-MLX

## Resumen

Hunyuan-MT3-1.8B-5bit-MLX es una cuantizacion de 5 bits del modelo de traduccion Hy-MT3-1.8B desarrollado por Tencent, publicada por el usuario translate-studio. El repositorio no introduce cambios de arquitectura, tokenizador ni formato de prompt: se limita a recuantizar los pesos originales con la herramienta `mlx_lm` para su ejecucion en Apple Silicon (iPhone, iPad y Macs con chip de la serie M). El objetivo es habilitar traduccion automatica en dispositivo, sin servidor ni cuenta de usuario, dentro de la aplicacion Translate Studio.

El modelo base es un transformer denso de tipo `hunyuan_v1_dense` con 1.791.080.448 parametros, disenado especificamente para traduccion multilingue. Esta version cuantizada ocupa aproximadamente 1,23 GB (1,2 GB de repositorio) y emplea cuantizacion afina de 5 bits con tamano de grupo 64, lo que reduce el peso del modelo a costa de una perdida de precision controlada.

Su relevancia actual radica en que demuestra que un modelo de traduccion de casi 1.800 millones de parametros puede ejecutarse en hardware movil de Apple con un consumo de memoria contenido, manteniendo la licencia Apache 2.0 del modelo original, lo que facilita su uso comercial y su integracion en aplicaciones de traduccion local y privada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`, familia Hunyuan) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits, tamano de grupo 64, cuantizacion afina (MLX) |
| Idiomas soportados | multilingue (lista concreta no disponible en la informacion proporcionada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Hy-MT3-1.8B emplea una arquitectura transformer densa identificada en el repositorio como `hunyuan_v1_dense`, con 1.791.080.448 parametros. Esta version es una recuantizacion de los pesos publicados por Tencent: no se ha reentrenado ni modificado el tokenizador ni el formato de prompt. La cuantizacion se realizo con el comando `mlx_lm convert -q --q-bits 5 --q-group-size 64`, que aplica cuantizacion afina de 5 bits agrupada en bloques de 64 pesos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas del modelo base en la informacion proporcionada. El modelo no utiliza prompt de sistema: la traduccion se solicita mediante una instruccion explicita en el texto de entrada.

## Capacidades

- Traduccion automatica multilingue de texto, con el idioma destino indicado en ingles dentro de la instruccion.
- Traduccion de fotografias dentro de la aplicacion Translate Studio, segun la model card del repositorio.
- Ejecucion completamente en dispositivo en Apple Silicon (iPhone, iPad y Macs con chip M), sin conexion a servidor.
- Formato de prompt sin system prompt: instruccion de traduccion con el nombre del idioma destino en ingles.
- Soporte de cuantizacion de 5 bits con grupo 64 para reducir el uso de memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision nativa, audio ni modo de pensamiento en la informacion proporcionada.

## Casos de uso

- Traduccion en dispositivo en aplicaciones moviles: integracion en apps iOS/iPadOS que necesitan traducir texto sin enviar datos a un servidor, aprovechando el tamano de 1,23 GB y la cuantizacion de 5 bits para caber en la memoria unificada de un iPhone o iPad.
- Traduccion de fotografias y documentos escaneados: la aplicacion Translate Studio usa el modelo para traducir texto extraido de imagenes, lo que resulta adecuado por su ejecucion local y su bajo consumo de memoria.
- Privacidad y cumplimiento normativo: organizaciones que no pueden enviar contenido confidencial a APIs en la nube pueden desplegar este modelo en Macs con chip M para traducir documentacion interna sin salida de datos.
- Traduccion offline en entornos sin conectividad: tecnicos de campo, viajeros o personal en zonas sin red pueden usar la app para traducir texto en tiempo real.
- Prototipado rapido de pipelines de traduccion en MLX: desarrolladores que trabajan con el framework MLX pueden usar este repositorio como punto de partida para experimentar con traduccion cuantizada en Apple Silicon.
- Traduccion de contenido multilingue en aplicaciones de escritorio para macOS: integracion del modelo en herramientas nativas que aprovechan la GPU unificada de los chips M para inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 1,23 GB de pesos en 5 bits, mas overhead de activaciones y cache KV; el consumo total real no esta disponible en la informacion proporcionada.
- GPU recomendadas: chips Apple Silicon (serie M1, M2, M3, M4) con memoria unificada; el modelo esta disenado para ejecutarse en iPhone y iPad segun la model card.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon y en dispositivos iPhone/iPad compatibles con la aplicacion Translate Studio.
- Opciones de despliegue: MLX (`mlx_lm`), aplicacion Translate Studio para iOS/iPadOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Hunyuan-MT3-1.8B-5bit-MLX | 1.791.080.448 | no disponible | Apache 2.0 | safetensors MLX | Hugging Face |
| tencent/Hy-MT3-1.8B (base) | 1.791.080.448 | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Alternativas de traduccion de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de traduccion en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 5 bits puede introducir una perdida de calidad en la traduccion respecto a los pesos originales en precision completa; no se han publicado evaluaciones de esa degradacion.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones especificas de idioma del modelo base.
- La lista concreta de idiomas soportados no esta disponible en la informacion proporcionada; la model card remite a la del modelo base.
- El modelo no tiene prompt de sistema; el formato de instruccion debe respetarse para obtener resultados correctos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar la atribucion a Tencent y el archivo `LICENSE.txt` del repositorio.
- Solo se documenta soporte para MLX y Apple Silicon; no hay evidencia de funcionamiento en CUDA, ROCm u otras plataformas en la informacion proporcionada.
- El repositorio tiene muy pocas descargas (28) y ningun like, por lo que su validacion por la comunidad es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/translate-studio/Hunyuan-MT3-1.8B-5bit-MLX
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Aplicacion Translate Studio (App Store): https://apps.apple.com/app/id6790445523
