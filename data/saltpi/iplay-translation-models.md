# saltpi/iplay-translation-models

## Resumen

iPlay Translation Models es un repositorio de pesos GGUF para traduccion offline de subtitulos, publicado por el usuario saltpi como espejo de un modelo de traduccion de 143 millones de parametros. El modelo base es Haidass-Translate-143M, desarrollado por DALabCommunity, y el binario incluido en este repositorio es una copia byte a byte del GGUF publicado por umeiko. No se trata, por tanto, de un modelo entrenado por saltpi, sino de una redistribucion empaquetada para su uso dentro de la aplicacion iPlay.

El interes practico del repositorio reside en su tamano reducido (un unico fichero de aproximadamente 188 MB en cuantizacion q8_0) y en su licencia Apache-2.0, que permite uso comercial sin restricciones adicionales. Esta pensado para traduccion zh-en y en-zh de subtitulos en entornos sin conexion, donde no es viable depender de una API externa.

La informacion disponible es escasa: la model card se limita a indicar el origen del fichero y su hash SHA-256, sin detallar arquitectura, datos de entrenamiento ni resultados de evaluacion. Los datos tecnicos que se presentan a continuacion proceden principalmente del recuento de parametros del repositorio y de las etiquetas declaradas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3 en el repositorio; arquitectura concreta no documentada) |
| Parametros totales | 143.071.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 (unico fichero publicado) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero `haidass-translate-143m-q8_0.gguf`, 188.214.496 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Haidass-Translate-143M. El repositorio incluye la etiqueta `qwen3`, lo que sugiere una arquitectura de la familia Qwen, pero no se confirma en la documentacion proporcionada. Con 143 millones de parametros, el modelo se situa en la gama de modelos compactos orientados a tareas especificas, no a proposito general.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El unico dato verificable es que el fichero GGUF es un espejo exacto del publicado por umeiko, con hash SHA-256 `37b8c73c9323fb17687ba286968e92f88387e659f5162526b03bf34b5f3fe990`, lo que garantiza la integridad del binario respecto al original.

## Capacidades

- Traduccion de texto entre chino y ingles (zh-en y en-zh), segun los idiomas declarados.
- Traduccion orientada a subtitulos, segun la descripcion de la model card ("offline subtitle translation weights").
- Ejecucion offline mediante formato GGUF, sin dependencia de servicios en la nube.
- Compatibilidad con endpoints declarada en las etiquetas del repositorio.
- Uso conversacional basico, segun la etiqueta `conversational`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de subtitulos en reproductores multimedia offline: el modelo puede integrarse en la aplicacion iPlay para traducir pistas de subtitulos zh-en sin conexion, gracias a su tamano reducido y su formato GGUF.
- Postproduccion de video local: un editor puede traducir subtitulos de forma por lotes en una estacion de trabajo sin GPU dedicada, al ser un modelo de 143 M de parametros.
- Herramientas de accesibilidad: generacion de subtitulos traducidos en tiempo casi real en dispositivos de gama baja, donde un modelo mayor no cabria en memoria.
- Pipelines de localizacion de contenido: traduccion automatizada de catalogos de video en entornos con requisitos de privacidad que impiden enviar texto a APIs externas.
- Prototipado rapido de funciones de traduccion: al pesar menos de 200 MB, permite iterar en entornos de desarrollo y CI sin infraestructura GPU.
- Aplicaciones de escritorio y moviles con recursos limitados: su cuantizacion q8_0 y su tamano permiten el despliegue en equipos consumer con poca RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cuantizacion q8_0 (fichero de 188 MB, mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; tambien viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, LM Studio, servidores compatibles con endpoints).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| iPlay Translation Models (Haidass-Translate-143M) | 143 M | no disponible | zh, en | Apache-2.0 | GGUF |
| Modelos de traduccion NLLB-200 (variante pequena) | cientos de millones | no disponible | multilingue | CC-BY-NC (segun variante) | safetensors |
| OPUS-MT (Helsinki-NLP) | decenas de millones | no disponible | por pares de idiomas | varía segun modelo | safetensors |

La comparacion cuantitativa de rendimiento no es posible con los datos disponibles. Frente a OPUS-MT, este modelo ofrece un unico binario GGUF listo para inferencia offline; frente a NLLB, cubre unicamente el par zh-en.

## Limitaciones y advertencias

- Solo cubre chino e ingles; no se documenta soporte para otros idiomas.
- La model card no describe sesgos, datos de entrenamiento ni evaluaciones de calidad, lo que impide valorar su robustez en dominios especializados.
- Riesgo de alucinacion y de traducciones inconsistentes en textos largos o con jerga, al no haber documentacion sobre el entrenamiento.
- No se especifica la longitud de contexto, por lo que no se garantiza el procesamiento de subtitulos completos en una sola pasada.
- Es un espejo de terceros: la responsabilidad del mantenimiento y las actualizaciones recae en el autor original (DALabCommunity / umeiko).
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base en su repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saltpi/iplay-translation-models
- GGUF original: https://huggingface.co/umeiko/Haidass-Translate-143M-GGUF
- Modelo base: https://huggingface.co/DALabCommunity/Haidass-Translate-143M
