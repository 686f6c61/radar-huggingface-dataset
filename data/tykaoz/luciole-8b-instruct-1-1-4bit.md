# TyKaoz/Luciole-8B-Instruct-1.1-4bit

## Resumen

Luciole-8B-Instruct-1.1-4bit es una cuantizacion en 4 bits del modelo OpenLLM-France/Luciole-8B-Instruct-1.1, publicada por el usuario TyKaoz en formato MLX para Apple Silicon. Luciole es una familia de modelos abiertos y multilingues desarrollada por LINAGORA y el consorcio OpenLLM-France, con foco en frances e ingles. Esta version concreta reduce los pesos originales a 4 bits (grupo de 64) mediante `mlx-lm`, ocupando aproximadamente 4,2 GB en disco, lo que permite ejecutar el modelo en equipos con memoria unificada de Apple.

El modelo emplea una arquitectura de la familia Nemotron-H (etiqueta `nemotron_h` en el repositorio), orientada a generacion de texto conversacional. El entrenamiento instructivo de la version base se realizo con secuencias de 16.384 tokens y de forma casi integra en ingles. Es relevante porque ofrece una alternativa abierta (licencia Apache 2.0) para inferencia local en macOS con soporte de tool calling mediante JSON entre etiquetas `tool_call`.

Esta ficha describe la version cuantizada 4-bit MLX; los datos de arquitectura y entrenamiento provienen del modelo base, ya que la model card de la cuantizacion no aporta especificaciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (etiqueta `nemotron_h` del repositorio; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 8B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento instructivo uso secuencias de 16.384 tokens) |
| Tipos de cuantizacion | 4-bit, group size 64 (MLX) |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx` / `mlx-lm` |

## Arquitectura y entrenamiento

La model card identifica el modelo como perteneciente a la familia Nemotron-H, aunque no detalla la composicion interna (atencion, capas recurrentes o hibridaciones). El modelo base Luciole-8B-Instruct-1.1 fue desarrollado por LINAGORA y el consorcio OpenLLM-France. El entrenamiento instructivo empleo secuencias de 16.384 tokens y datos casi exclusivamente en ingles, lo que condiciona el comportamiento multilingue del modelo.

La version publicada aqui es una cuantizacion de 4 bits con tamano de grupo 64 realizada con `mlx-lm` sobre los pesos originales, orientada a Apple Silicon. Incluye una modificacion del tokenizer: el archivo `tokenizer.json` no es el original, porque `swift-transformers` ignora la opcion `split: false` del pre-tokenizer `Metaspace` y rompe las secuencias de espacios (codigo indentado, listas anidadas, tablas). La regla se reescribio sin `Metaspace`; en conversacion los ids de token coinciden con los originales, pero en completado crudo la primera palabra pierde su prefijo `▁`. Se mantiene la plantilla de chat original, con las llamadas a herramientas en JSON entre etiquetas `tool_call`.

## Capacidades

- Generacion de texto conversacional en frances e ingles.
- Soporte de tool calling / function calling mediante JSON entre etiquetas `tool_call`, segun la plantilla de chat original.
- Razonamiento multi-turno dentro de conversaciones (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad multilingue limitada a frances e ingles; el entrenamiento instructivo fue casi integramente en ingles.
- No se documentan capacidades de vision, audio, modo pensamiento ni agentes multi-paso en la informacion disponible.
- Ejecucion nativa en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente conversacional local en macOS: el modelo cabe en ~4,2 GB y se ejecuta con `mlx-lm` en Apple Silicon, adecuado para aplicaciones de chat con requisitos de privacidad (el autor desarrolla un cliente de chat nativo para macOS).
- Atencion al cliente en frances o ingles: gestion de conversaciones multi-turno con la plantilla de chat original y soporte de tool calling para consultar sistemas externos.
- Automatizacion de tareas con herramientas: las llamadas a funciones en JSON entre etiquetas `tool_call` permiten integrar el modelo en flujos que consultan APIs o bases de datos.
- Generacion y edicion de codigo indentado: la correccion del tokenizer evita la rotura de secuencias de espacios, lo que mejora el tratamiento de codigo con indentacion, listas anidadas y tablas.
- Prototipado e investigacion en local: util para evaluar modelos abiertos de 8B en portatiles Apple sin depender de la nube.
- Traduccion y redaccion frances-ingles: el modelo cubre ambos idiomas, aunque con entrenamiento instructivo predominantemente en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 4,2 GB para los pesos en 4 bits (group 64), segun la model card; hay que sumar la memoria del contexto y del runtime.
- GPU recomendadas: Apple Silicon (requisito del formato MLX); no aplica a GPU NVIDIA o AMD sin conversion previa.
- Cabe en equipos consumer Apple con memoria unificada de 8 GB o superior; el margen real depende de la longitud de contexto.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` o API de Python). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| TyKaoz/Luciole-8B-Instruct-1.1-4bit | 8B (no verificado) | no disponible | fr, en | Apache 2.0 | MLX 4-bit, ~4,2 GB |
| OpenLLM-France/Luciole-8B-Instruct-1.1 | 8B | no disponible | fr, en | Apache 2.0 | Pesos originales (formato no disponible) |
| Alternativas de 8B abiertas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El entrenamiento instructivo fue casi integramente en ingles: el rendimiento en frances puede ser inferior al de modelos entrenados de forma equilibrada en ambos idiomas.
- El tokenizer esta modificado respecto al original; en completado crudo la primera palabra pierde el prefijo `▁`, lo que puede afectar a pipelines que no usen la plantilla de chat.
- Formato MLX exclusivo para Apple Silicon; no es directamente utilizable en GPU NVIDIA, AMD o CPU sin conversion.
- La cuantizacion a 4 bits introduce perdida de precision respecto a los pesos originales; no se han publicado evaluaciones de esa perdida.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados en la informacion disponible.
- Licencia Apache 2.0 heredada del modelo base (copyright 2025-2026 LINAGORA SAS), permisiva para uso comercial con atribucion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.
- El recuento de parametros de 8B procede del nombre del modelo y no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/TyKaoz/Luciole-8B-Instruct-1.1-4bit
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-8B-Instruct-1.1
- MLX: https://github.com/ml-explore/mlx
- Autor: https://www.tykaoz.bzh
