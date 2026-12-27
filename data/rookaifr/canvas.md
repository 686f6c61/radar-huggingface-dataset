# rookaifr/canvas

## Resumen

Canvas es un paquete de inferencia local publicado por Rook AI en Hugging Face (ID `rookaifr/canvas`) que combina una cuantizacion GGUF Q1_0 del modelo Bonsai-27B de Prism ML con un prompt de sistema orientado a asistencia de programacion concisa, junto con scripts de arranque para Windows con GPU NVIDIA. Los pesos no se modifican respecto al modelo base y no se ha realizado ningun entrenamiento adicional: Canvas es, en la practica, una configuracion de despliegue reproducible.

El modelo base, Bonsai-27B, procede de Qwen3.6-27B segun indica la propia model card, con 26.895.998.464 parametros en los metadatos del Hub y una cuantizacion Q1_0 muy agresiva que reduce el repositorio a 3,8 GB, lo que permite ejecutar un modelo de clase 27B en GPU de consumo. Su relevancia ahora es practica: ofrece un flujo de instalacion en un solo paso (`Setup.ps1` y `Canvas.cmd`) con runtime llama.cpp CUDA 12.4 verificado por hash.

La ficha se limita a lo declarado en el Hub. No hay informacion sobre tamanos de contexto nativos del modelo base, idiomas ni benchmarks, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base derivado de Qwen3.6-27B segun la model card; detalles de capas y atencion no disponibles) |
| Parametros totales | 26.895.998.464 (metadatos del Hub) |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | 4096 tokens en el lanzador incluido; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | GGUF Q1_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

Canvas no introduce cambios en los pesos: usa la cuantizacion Q1_0 de `prism-ml/Bonsai-27B-gguf`, publicada por Prism ML y basada en Qwen3.6-27B. La model card indica explicitamente que los pesos son los originales y que no se ha realizado ningun entrenamiento adicional; lo aportado por Rook AI es el prompt de sistema (`Canvas.txt`) y el lanzador.

El paquete incluye `Setup.ps1`, que descarga y verifica por hash el runtime Windows x64 CUDA 12.4 de la release de llama.cpp de Prism ML (`prism-b12397-30256a2`), y `Canvas.cmd`, que arranca una sesion de chat local con contexto de 4096 tokens y el modo de razonamiento (etiquetas think) desactivado. El GGUF servido tiene SHA-256 `17ef842e47450caeb8eaa3ebfbbab5d2f2278b62b79be107985fb69a2f819aa0`. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO: al ser una redistribucion cuantizada, esos datos dependerian del modelo base y no estan disponibles aqui.

## Capacidades

- Generacion de texto conversacional en local mediante llama.cpp.
- Asistencia de programacion: el prompt de sistema esta disenado para respuestas breves y amigables en tareas de codigo.
- Modo de razonamiento (etiquetas think) disponible en el modelo base, pero desactivado por defecto en el lanzador incluido.
- Compatibilidad con clientes que carguen GGUF y permitan fijar un prompt de sistema (el contenido de `Canvas.txt`).
- Endpoints compatibles segun los tags del repositorio (`endpoints_compatible`).
- Tool calling, uso de agentes, vision, audio y multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo local en estaciones de trabajo Windows con GPU NVIDIA: el repositorio incluye instalacion y arranque automatizados (`Setup.ps1` y `Canvas.cmd`), de modo que un desarrollador puede tener un asistente de programacion funcionando sin depender de servicios en la nube.
- Entornos con requisitos de privacidad: al ejecutarse integramente en local con llama.cpp, el codigo y las consultas no salen de la maquina, algo adecuado para repositorios propietarios.
- Equipos con VRAM limitada: la cuantizacion Q1_0 mantiene el repositorio en 3,8 GB, lo que facilita cargar un modelo de ~26,9B parametros en GPUs de consumo.
- Explicacion y refactorizacion de fragmentos cortos: con 4096 tokens de contexto en el lanzador, encaja en tareas acotadas como revisar una funcion, corregir un error o comentar un bloque de codigo.
- Integracion en clientes GGUF de terceros: cargando `Canvas.gguf` y aplicando `Canvas.txt` como prompt de sistema se replica el comportamiento en otras interfaces compatibles con llama.cpp.
- Canal de soporte tecnico breve: el prompt de sistema busca respuestas concisas, util para asistentes internos de preguntas y respuestas sobre APIs o comandos.
- Personalizacion de estilo sin reentrenar: editar `Canvas.txt` y reiniciar permite adaptar el tono del asistente a un equipo concreto sin tocar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y el impacto de la cuantizacion Q1_0 sobre la calidad frente al modelo base no esta cuantificado en el Hub.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,8 GB en GGUF Q1_0, por lo que la inferencia cabe en GPUs con 4-6 GB de VRAM como minimo practico, sumando margen para la cache KV de los 4096 tokens de contexto.
- GPU recomendadas: el runtime incluido es Windows x64 con CUDA 12.4; funciona en cualquier GPU NVIDIA compatible con CUDA 12.4. No hay datos de rendimiento para A100, H100 ni RTX 4090.
- GPU de consumo: si, el tamano del fichero permite ejecutarlo en tarjetas consumer NVIDIA con al menos 4-6 GB de VRAM.
- Opciones de despliegue: llama.cpp (runtime de la release de Prism ML para Windows), el propio lanzador `Canvas.cmd`, y cualquier cliente compatible con GGUF que permita fijar prompt de sistema.
- Latencia y throughput: no disponibles. La model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| rookaifr/canvas (este) | 26,9B | 4096 tokens en el lanzador; nativo no disponible | GGUF Q1_0 | Apache 2.0 | Prompt de sistema y lanzador para Windows + CUDA 12.4 |
| prism-ml/Bonsai-27B-gguf | 27B (segun nombre) | No disponible en la informacion | GGUF (incluye Q1_0) | No disponible en la informacion | Modelo base sin el prompt de sistema ni el lanzador |
| Qwen3.6-27B | 27B (segun la model card) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Modelo del que deriva Bonsai segun la model card |

No hay datos de rendimiento comparado con alternativas en la informacion disponible; la comparativa se limita a parametros, formato, licencia y empaquetado.

## Limitaciones y advertencias

- Cuantizacion Q1_0 extremadamente agresiva: no hay evaluacion publicada de la perdida de calidad frente al modelo sin cuantizar; conviene validar en tareas reales antes de usarlo en produccion.
- Contexto de 4096 tokens en el lanzador: insuficiente para repositorios grandes o conversaciones largas; habria que ajustar el parametro de contexto en llama.cpp, con el correspondiente aumento de VRAM.
- Modo de razonamiento desactivado por defecto: las tareas que se beneficien de la cadena de razonamiento no lo aprovecharan salvo que se reactive en la configuracion.
- Riesgo de alucinacion en codigo: como cualquier modelo generativo, puede inventar APIs, funciones o librerias; requiere revision humana.
- Idiomas soportados no declarados: aunque el prompt de sistema y el lanzador estan en ingles, no hay confirmacion de cobertura multilingue.
- Licencia Apache 2.0 en el repositorio, pero la model card remite a `LICENSE.txt` y `NOTICE.txt` para los terminos del modelo base; conviene revisarlos antes de un uso comercial.
- Dependencia de plataforma: el script de instalacion solo cubre Windows x64 con GPU NVIDIA y CUDA 12.4; en Linux o macOS habria que montar llama.cpp manualmente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rookaifr/canvas
- Modelo base: https://huggingface.co/prism-ml/Bonsai-27B-gguf
- Release de llama.cpp de Prism ML (runtime CUDA 12.4): https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12397-30256a2
- Perfil del autor en Hugging Face: https://huggingface.co/rookaifr
- Qwen3.6-27B (origen indicado en la model card): https://huggingface.co/Qwen
