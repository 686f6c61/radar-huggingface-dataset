# SLM-Quant/Supra-Mini-v2-0.1M-GGUF

## Resumen

Supra-Mini-v2-0.1M-GGUF es la version cuantizada en formato GGUF del modelo base SupraLabs/Supra-Mini-v2-0.1M, publicada por el usuario SLM-Quant. Se trata de un modelo extremadamente pequeno (aproximadamente 0,1 millones de parametros segun indica su nombre, aunque los metadatos del Hub registran 167.760 parametros en los pesos completos) orientado a tareas ligeras de generacion de texto y pensado para entornos de recursos muy limitados.

La relevancia de esta publicacion radica en su packaging: ofrece tres variantes de cuantizacion (Q4_K_M, Q5_K_M y Q8_0) de apenas unos cientos de kilobytes cada una, lo que permite ejecutar inferencia con llama.cpp en CPU, dispositivos embebidos o incluso navegador. Es un caso de estudio interesante sobre el limite inferior practico del tamano de modelos y sobre el proceso de conversion a GGUF, con notas explicitas del autor sobre el pre-tokenizer empleado.

La ficha se centra en lo que se puede verificar en la informacion disponible; muchos datos de arquitectura, entrenamiento y rendimiento no estan publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer segun el modelo base; no confirmado en la informacion) |
| Parametros totales | 167.760 (metadatos del Hub); ~0,1M segun nombre del modelo |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base SupraLabs/Supra-Mini-v2-0.1M en la model card consultada. El repositorio es una cuantizacion generada mediante un pipeline automatizado (etiqueta `slm-quant-pipeline`) que convierte los pesos originales a GGUF. Las tres variantes publicadas contienen una mezcla de tensores F32 (7), F16 (19), Q5_0/Q5_1 (2) y Q8_0 (1 o 3 segun variante), lo que indica que las capas pequenas o sensibles se mantienen en precision alta mientras el resto se cuantiza.

Un detalle tecnico relevante es la nota sobre el tokenizador: la conversion se realizo con el pre-tokenizer `gpt-2` de llama.cpp mediante una copia parcheada del conversor. El autor advierte que los token IDs coincidieron con Hugging Face en las entradas de prueba, pero que eso no constituye una prueba exhaustiva para cualquier input. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO.

## Capacidades

- Generacion de texto basica, limitada por el tamano extremadamente reducido del modelo.
- Compatible con endpoints (tag `endpoints_compatible` en el Hub).
- No consta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No consta soporte multilingue ni capacidades de vision o audio.
- No consta modo de razonamiento ni etiquetas think.
- Ejecutable en llama.cpp en CPU y dispositivos de muy baja memoria por su tamano inferior a 1 MB.

## Casos de uso

- Pruebas de integracion de llama.cpp: usar el GGUF para validar pipelines de carga, tokenizacion y sampling en entornos de desarrollo sin consumir recursos.
- Docencia y formacion practica: ilustrar el proceso de cuantizacion GGUF y la comparativa de precision entre Q4_K_M, Q5_K_M y Q8_0 con un modelo que cabe en kilobytes.
- Prototipado offline en dispositivos embebidos: validar flujos de generacion en microcontroladores o entornos sin GPU ni acceso a red, aunque la calidad del texto sera muy limitada.
- Testing de conversores y tokenizadores: usar las variantes para comprobar consistencia de token IDs frente al modelo original en Hugging Face, tal como advierte la model card.
- Base para experimentos de destilacion o fine-tuning extremo: servir como punto de partida verificable en entornos educativos con requisitos minimos de computo.
- Generacion de texto muy corta en demos ligeras: completar plantillas o frases en aplicaciones web de ejemplo donde el tamano del artefacto es la restriccion principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en todas las cuantizaciones; puede ejecutarse por completo en RAM de CPU.
- GPU recomendadas: ninguna en particular; cualquier CPU moderna es suficiente. No es necesario GPU.
- Cabe en consumer GPU y en practicamente cualquier dispositivo, incluidos navegadores y embebidos.
- Opciones de despliegue: llama.cpp, Ollama (si se importa el GGUF), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; por el tamano se espera latencia muy baja en CPU, sin datos publicados.

## Comparativa con modelos similares

No se dispone de modelos comparables con este nivel de reduccion de parametros publicados por el mismo autor ni referenciados en la informacion. Se indica "no disponible".

## Limitaciones y advertencias

- Modelo de aproximadamente 0,1M de parametros: la calidad y coherencia del texto generado sera muy limitada y no apta para produccion.
- La model card advierte que la correspondencia de token IDs con Hugging Face solo se verifico en entradas de prueba, no de forma exhaustiva; posibles discrepancias en tokenizacion con inputs no cubiertos.
- La conversion usa una copia parcheada del conversor de llama.cpp con pre-tokenizer `gpt-2`, lo que puede introducir diferencias frente al tokenizador original.
- No hay informacion sobre sesgos, alucinacion o idiomas; se debe asumir un comportamiento no evaluado.
- Licencia Apache 2.0 permisiva para uso comercial, pero la responsabilidad sobre el modelo base y el proceso de cuantizacion recae en el autor.
- El repositorio no registra descargas ni likes en el momento de la consulta; no hay evidencia de uso en comunidad ni validacion externa.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/SLM-Quant/Supra-Mini-v2-0.1M-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra-Mini-v2-0.1M
