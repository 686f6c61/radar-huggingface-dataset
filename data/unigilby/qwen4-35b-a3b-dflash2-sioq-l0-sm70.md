# unigilby/Qwen4-35B-A3B-DFlash2-SiOQ-L0-sm70

## Resumen

`unigilby/Qwen4-35B-A3B-DFlash2-SiOQ-L0-sm70` es un paquete de cuantizacion SiOQ (formato propietario de TensorFold) del modelo base `RadixArk/Qwen4-35B-A3B-Dflash2`, un modelo de lenguaje de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos segun la nomenclatura del identificador. El repositorio no contiene pesos en formatos convencionales (safetensors o GGUF), sino un contenedor optimizado para ejecucion zero-copy sobre GPUs NVIDIA Volta (sm_70), con un tamano de repositorio de 0,8 GB.

La model card indica que el repositorio ha sido movido y consolidado en la organizacion `OpenSiOQ`, bajo el identificador `OpenSiOQ/Qwen4-35B-A3B` (subcarpeta `DFlash2-L0/`). El paquete corresponde a SiOQ v0.9.3 con ABI canonica universal (`SIOQ_ABI_CANONICAL = 16`), disenado para ejecutarse tanto en Blackwell sm_12x como en Volta sm_70 sin duplicacion por ABI de hardware. El runtime necesario es la rama `sioq` del proyecto `gilby/TensorFold`.

Su relevancia es limitada y muy especifica: se trata de un artefacto de distribucion para un runtime experimental, con 60 descargas y 0 likes en el momento de la consulta, y sin model card tecnica propia mas alla del aviso de migracion. No hay informacion publicada sobre datos de entrenamiento, benchmarks ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun el identificador del modelo; detalles no disponibles |
| Parametros totales | 35.000 millones (35B, segun el identificador) |
| Parametros activos | 3.000 millones (3B, segun el identificador) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | SiOQ (formato propietario de TensorFold); niveles de cuantizacion concretos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor SiOQ (ABI canonica `SIOQ_ABI_CANONICAL = 16`); no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

El identificador indica una arquitectura MoE con 35B parametros totales y 3B activos, pero la informacion proporcionada no incluye detalles sobre el numero de expertos, el mecanismo de enrutamiento, la dimension de las capas ni la atencion utilizada. El sufijo `DFlash2` remite al modelo base `RadixArk/Qwen4-35B-A3B-Dflash2`, del que tampoco se aportan datos de arquitectura en esta ficha.

No hay informacion sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo original. El unico elemento tecnico diferencial documentado es el formato de empaquetado: SiOQ v0.9.3 con contenedores canonicos universales que permiten ejecucion zero-copy en arquitecturas Blackwell sm_12x y Volta sm_70 desde un mismo artefacto.

## Capacidades

- Generacion de texto: el pipeline declarado en Hugging Face es `text-generation`.
- Razonamiento, codigo y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio figura como no disponible.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.
- Ejecucion zero-copy sobre GPU Volta sm_70 y Blackwell sm_12x mediante el runtime TensorFold (rama `sioq`).

## Casos de uso

- Evaluacion de formatos de cuantizacion alternativos: el repositorio sirve para probar el contenedor SiOQ v0.9.3 en GPUs Volta (por ejemplo, V100) y comparar el rendimiento de inferencia frente a pesos en safetensors o GGUF del mismo modelo base.
- Despliegue en infraestructura Volta existente: permite ejecutar un MoE de 35B con 3B activos en GPUs sm_70 sin recompilar ni duplicar artefactos por ABI de hardware, gracias a la contenedor canonico universal.
- Integracion en pipelines de investigacion con TensorFold: utilizable por equipos que ya trabajan con la rama `sioq` del proyecto `gilby/TensorFold` y necesitan un checkpoint de texto generativo para experimentos de inferencia.
- Pruebas de regresion de runtime: al ser un artefacto de 0,8 GB con ABI fija, resulta adecuado como caso de prueba para validar cargadores zero-copy y compatibilidad entre sm_70 y sm_12x.
- Generacion de texto en entornos con restricciones de almacenamiento: el tamano reducido del repositorio (0,8 GB) facilita su distribucion en nodos con espacio limitado, siempre que se disponga del runtime TensorFold.
- Reproduccion de experimentos sobre el modelo base: permite comparar salidas del paquete SiOQ con las del modelo `RadixArk/Qwen4-35B-A3B-Dflash2` original para detectar perdidas de calidad introducidas por la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,8 GB, pero no se especifica si se trata de pesos comprimidos, de un subconjunto o de un formato con descompresion en tiempo de ejecucion.
- GPU recomendadas: NVIDIA Volta (sm_70, por ejemplo V100) y Blackwell (sm_12x); son las arquitecturas mencionadas explicitamente en la model card.
- Compatibilidad con GPU de consumo: no disponible; no se mencionan arquitecturas Ampere, Ada ni consumer.
- Opciones de despliegue: runtime TensorFold, rama `sioq` (repositorio `gilby/TensorFold`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Comando de descarga documentado: `hf download OpenSiOQ/Qwen4-35B-A3B --include "DFlash2-L0/*" "*.json" "*.jinja" "*.txt" "*.model" "*.py" "LICENSE"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unigilby/Qwen4-35B-A3B-DFlash2-SiOQ-L0-sm70` (este) | 35B totales / 3B activos (segun identificador) | No disponible | SiOQ (TensorFold) | Apache 2.0 | Repositorio movido a `OpenSiOQ/Qwen4-35B-A3B` |
| `RadixArk/Qwen4-35B-A3B-Dflash2` (modelo base) | 35B totales / 3B activos (segun identificador) | No disponible | No disponible | No disponible | Modelo base referenciado |
| `OpenSiOQ/Qwen4-35B-A3B` (destino consolidado) | 35B totales / 3B activos (segun identificador) | No disponible | SiOQ v0.9.3 canonico | Apache 2.0 (heredada) | Activo, subcarpeta `DFlash2-L0/` |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Repositorio movido: la model card redirige a `OpenSiOQ/Qwen4-35B-A3B`; este identificador debe considerarse obsoleto y no apto para produccion.
- Dependencia de un runtime no estandar: requiere TensorFold (rama `sioq`), lo que excluye el uso con vLLM, llama.cpp, Ollama o TGI sin desarrollo adicional.
- Formato propietario SiOQ: no es interoperable con el ecosistema habitual de pesos (safetensors, GGUF) y carece de documentacion publica en la informacion proporcionada.
- Ausencia total de evaluaciones: no hay benchmarks, ni datos de contexto, ni informacion sobre idiomas, sesgos o tasas de alucinacion.
- Trazabilidad limitada del modelo base: no se documentan datos de entrenamiento ni proceso de alineacion de `RadixArk/Qwen4-35B-A3B-Dflash2`.
- Licencia Apache 2.0 declarada en el repositorio, pero la licencia del modelo base no figura en la informacion disponible; conviene verificarla antes de un uso comercial.
- Repositorio con 60 descargas y 0 likes: sin senales de validacion por parte de la comunidad.
- El campo de idiomas figura como no disponible, por lo que no se puede garantizar un soporte multilingue concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/unigilby/Qwen4-35B-A3B-DFlash2-SiOQ-L0-sm70
- Destino consolidado: https://huggingface.co/OpenSiOQ/Qwen4-35B-A3B
- Organizacion OpenSiOQ: https://huggingface.co/OpenSiOQ
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime TensorFold (rama `sioq`): https://github.com/gilby/TensorFold/tree/sioq
