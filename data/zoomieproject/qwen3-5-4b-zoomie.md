# ZoomieProject/Qwen3.5-4B-Zoomie

## Resumen

Qwen3.5-4B-Zoomie es un repositorio de packs de pesos cuantizados para el modelo base Qwen/Qwen3.5-4B (commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`), publicado por el usuario ZoomieProject el 20 de diciembre de 2026. El modelo resuelve el problema de ejecutar un modelo de 4 000 millones de parametros en hardware de consumo: redistribuye los pesos en variantes cuantizadas de bajo peso (NVFP4 de 3,19 GiB y NVFP4-Compact de 2,69 GiB) que se integran mediante el formato propietario `model.zoomie` y el sistema de construccion `build.toml` del proyecto Zoomie.

El paquete no es un modelo nuevo, sino una capa de cuantizacion sobre Qwen3.5-4B con la etiqueta `compressed-tensors`, orientada a despliegues locales. Incluye ademas un borrador (drafter) DFlash de 0,46 GiB para decodificacion especulativa, que permite acelerar las construcciones generando varios tokens candidatos que el modelo principal valida. Es relevante porque demuestra una via practica de reducir un registro de 6,8 GB a menos de 3 GiB por variante manteniendo el checkpoint original trazable sin pesos.

La informacion disponible en Hugging Face no especifica arquitectura interna, longitud de contexto, idiomas ni resultados de benchmarks del modelo base: todo lo relacionado con el comportamiento del modelo debe consultarse en la ficha de Qwen/Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (heredada de Qwen/Qwen3.5-4B) |
| Parametros totales | aproximadamente 4 000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (3,19 GiB), NVFP4-Compact (2,69 GiB), sistema compressed-tensors |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | paquetes Zoomie (`model.zoomie`, `drafter.zoomie`); tags: safetensors, compressed-tensors |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-4B, un transformer de aproximadamente 4 000 millones de parametros. La informacion proporcionada no detalla la arquitectura del checkpoint original (capas, cabezas, atencion o posibles componentes hibridos), por lo que debe consultarse la ficha del modelo base en Hugging Face.

Lo especifico de Zoomie es el proceso de cuantizacion y empaquetado: cada variante se genera desde el checkpoint original, cuyos metadatos quedan registrados en un `model.zoomie` sin pesos junto a la receta de cuantizacion y un `build.toml` que reconstruye el modelo. Se ofrecen dos variantes NVFP4 (formato de 4 bits en punto flotante con exponente compartido por bloque) que reducen el peso a 3,19 GiB y 2,69 GiB respectivamente. Ademas, el paquete DFlash (0,46 GiB) implementa decodificacion especulativa: un borrador propone varios tokens y el modelo principal los verifica, lo que reduce el tiempo de generacion sin alterar la salida del modelo. No se indica si hubo entrenamiento adicional, RLHF o DPO sobre el modelo base.

## Capacidades

- Capacidades del modelo base no detalladas en la informacion proporcionada; deben consultarse en la ficha de Qwen/Qwen3.5-4B.
- Decodificacion especulativa mediante el drafter DFlash incluido (variante de 0,46 GiB).
- Ejecucion en dos regimenes de cuantizacion NVFP4 (estandar y Compact) con un mismo sistema de construccion (`build.toml`).
- Trazabilidad de la conversion: cada pack registra el checkpoint de origen sin pesos y su receta.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento (etiquetas think).

## Casos de uso

- Despliegue local de un modelo de 4B en GPU de consumo: la variante NVFP4-Compact de 2,69 GiB permite cargar el modelo en tarjetas de 8 GB o incluso 6 GB, dejando espacio para la cache KV.
- Inferencia acelerada mediante decodificacion especulativa: el drafter DFlash de 0,46 GiB se anade con una tabla en `build.toml` para reducir la latencia por token en generacion autoregresiva.
- Entornos con memoria restringida: el formato `model.zoomie` evita distribuir un checkpoint safetensors completo de 6,8 GB y permite reconstruir el modelo desde la receta.
- Prototipado con CI/CD: el `build.toml` y el paquete de pesos permiten reproducir la construccion de forma determinista en pipelines de integracion continua.
- Investigacion en cuantizacion: las dos variantes NVFP4 con el mismo modelo base permiten comparar calidad frente a tamano (3,19 GiB frente a 2,69 GiB) con un control experimental limpio.
- Evaluacion de decodificacion especulativa: el par modelo + drafter DFlash sirve como banco de pruebas para medir el factor de aceleracion frente a la generacion sin borrador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,19 GiB de pesos para NVFP4 y 2,69 GiB para NVFP4-Compact, mas cache KV y sobrecarga de runtime (no cuantificada en la informacion).
- Borrador DFlash: aproximadamente 0,46 GiB adicionales si se usa decodificacion especulativa.
- Cabe en GPU de consumo: con 2,69-3,19 GiB de pesos, es viable en tarjetas de 8 GB (por ejemplo RTX 4060/3060) y, con cuantizacion adicional de la cache, en 6 GB; no hay datos confirmados de soporte en GPU de 4 GB.
- Tarjetas de gama alta (A100, H100, RTX 4090): compatibles en principio al ser un modelo pequeno, pero no hay datos de rendimiento publicado.
- Opciones de despliegue: el sistema de construccion de Zoomie (repositorio GitHub enlazado) con `build.toml`; no se informa de soporte para llama.cpp, Ollama, vLLM ni TGI, aunque el tag compressed-tensors sugiera compatibilidad con runtimes de cuantizacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Zoomie (NVFP4) | ~4B | no disponible | NVFP4 / NVFP4-Compact | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B (original) | ~4B | no disponible | pesos sin cuantizar | Apache 2.0 (segun el modelo derivado) | Hugging Face |
| Alternativas de 4B cuantizadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento que permitan comparar calidad frente al modelo base ni frente a otras cuantizaciones.

## Limitaciones y advertencias

- La cuantizacion NVFP4 a 4 bits puede degradar la calidad respecto al checkpoint sin cuantizar; no se publican evaluaciones que lo cuantifiquen.
- El modelo tiene 0 descargas y 0 likes en Hugging Face y fue creado en diciembre de 2026: el nivel de validacion por la comunidad es minimo.
- El formato `model.zoomie` y `build.toml` es especifico del proyecto Zoomie; no funcionara en runtimes estandar sin el flujo de construccion correspondiente.
- El repositorio pesa 6,8 GB y contiene dos variantes mas el drafter: es necesario seleccionar solo la carpeta deseada.
- No se documentan sesgos, comportamiento multilingue ni riesgos de alucinacion; al ser una cuantizacion de Qwen3.5-4B, deben evaluarse sobre el modelo base.
- Licencia Apache 2.0, en principio permisiva para uso comercial, pero depende de las condiciones del modelo base y del drafter DFlash (no se detalla la licencia del drafter en la informacion disponible).
- La decodificacion especulativa con DFlash es un acelerador probabilistico: no mejora la calidad y, en configuraciones mal ajustadas, puede reducir el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/ZoomieProject/Qwen3.5-4B-Zoomie
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio Zoomie: https://github.com/dillon-blake/Zoomie
