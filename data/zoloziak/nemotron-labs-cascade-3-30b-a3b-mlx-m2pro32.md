# zoloziak/Nemotron-Labs-Cascade-3-30B-A3B-mlx-m2pro32

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-mlx-m2pro32 es una cuantizacion mixta en formato MLX del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, un modelo de arquitectura MoE (Mezcla de Expertos) con 30.000 millones de parametros totales y 3.000 millones activos. La publica el usuario zoloziak, no NVIDIA, y esta optimizada especificamente para ejecutarse en Apple Silicon con 32 GB de memoria unificada (M2 Pro), con un repositorio de 26,2 GB que cabe completamente en RAM sin paginacion a SSD.

La relevancia de esta ficha radica en que no es una cuantizacion uniforme a 4 bits, sino una receta por tensor que asigna mas bits a las capas sensibles (attention, embeddings y lm_head a 8 bits) y mantiene las proyecciones MLP a 6 bits con distintos tamanos de grupo (32 para down-projections, 64 para gate/up). El modelo base procede de NVIDIA Labs y su arquitectura declarada es nemotron_h, lo que sugiere una implementacion hibrida propia que requiere codigo personalizado para cargarse.

La model card indica explicitamente que la evaluacion esta pendiente y que no hay afirmaciones de rendimiento hasta que se midan en el hardware objetivo, por lo que esta ficha recoge solo los datos disponibles y marca como no disponibles los que no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) de tipo nemotron_h, codigo personalizado requerido |
| Parametros totales | 30B (segun nombre del modelo y model card) |
| Parametros activos | 3B (segun nombre del modelo y model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta por tensor: 8 bits (attention, embeddings, lm_head), 6 bits con grupo 32 (MLP down-projections), 6 bits con grupo 64 (MLP gate/up), minimo 4 bits con grupo 32 en tablas de embeddings N-gram; cabeceras MTP y expertos compartidos protegidos |
| Idiomas soportados | no disponibles |
| Licencia | other (hereda la del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B) |
| Formato de pesos | safetensors con cuantizacion MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE con 30B de parametros totales y 3B activos por token. La etiqueta de arquitectura nemotron_h y la necesidad de cargar codigo personalizado (custom_code) indican que se trata de una arquitectura hibrida definida por NVIDIA Labs, que probablemente combina atencion con componentes recurrentes o de estado, aunque no se ha publicado el detalle en la informacion disponible. La model card menciona la existencia de expertos compartidos y cabeceras MTP (Multi-Token Prediction), lo que apunta a decodificacion especulativa integrada y a una distribucion de expertos con algunos always-on.

No hay informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo que si se documenta es la receta de cuantizacion aplicada por zoloziak: una prediccion afin por tensor sobre mlx-lm/mlx-vlm, con verificacion previa del numero de tensores antes de escribir los pesos, y un archivo recipe-m2pro32.json que detalla la asignacion de bits por tensor. La justificacion tecnica de la mezcla es que las tablas de embeddings y las proyecciones de attention son las mas sensibles a la cuantizacion, mientras que los expertos enrutados toleran cuantizaciones mas agresivas, una conclusion que, segun la card, coincide con la de metodos calibrados como GSQ-RCO y MACaQ-R.

## Capacidades

- Generacion de texto autoregresiva con un modelo MoE de 30B totales y 3B activos por token.
- Decodificacion especulativa potencial gracias a las cabeceras MTP mencionadas en la model card (protegidas de la cuantizacion agresiva).
- Compatibilidad con mlx-lm y mlx-vlm, lo que permite flujos de inferencia y generacion de texto e imagen-texto en Apple Silicon.
- Ejecucion completamente residente en 32 GB de memoria unificada sin paginacion a SSD.
- Ejecucion con el comando estandar mlx_lm.generate.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no documentado en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con 32 GB: el caso de uso principal es ejecutar un MoE de 30B en un M2 Pro de 32 GB sin depender de la nube, usando MLX y mlx-lm. La receta mixta permite que el modelo quepa en RAM con espacio para una cache KV real.
- Prototipado de agentes en portatil: gracias a la compatibilidad con mlx-vlm y a las cabeceras MTP, puede usarse como backend local para probar flujos de generacion y vision antes de llevarlos a produccion en GPU.
- Desarrollo de herramientas para Apple Silicon: el repositorio sirve como referencia para implementar cuantizaciones mixtas por tensor con predicados MLX y verificacion previa de tensores.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la perdida de calidad de una quant mixta (8/6/6/4 bits) frente a una cuantizacion uniforme de 4 bits en el mismo modelo base.
- Generacion de texto offline en entornos con privacidad: la ejecucion local completa en RAM evita enviar datos a servicios externos, adecuada para documentos sensibles en equipos personales.
- Reproducibilidad de recetas de cuantizacion: el archivo recipe-m2pro32.json permite reproducir y adaptar la asignacion de bits a otros tamanos de memoria (por ejemplo, M2 Max o M3).
- Educacion y experimentacion: modelo util para aprender como interactuan las capas sensibles (embeddings, attention) con la cuantizacion en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que la evaluacion esta pendiente y que no se haran afirmaciones de rendimiento hasta medir en el hardware objetivo.

## Requisitos de hardware

- VRAM/ memoria unificada: 26,2 GB de repositorio, con 24 GB de pesos en disco segun la model card; requiere 32 GB de memoria unificada para estar completamente residente.
- GPU recomendadas: Apple M2 Pro de 32 GB (objetivo declarado). Cualquier Apple Silicon con al menos 32 GB de memoria unificada deberia poder cargarlo.
- En GPU consumer NVIDIA: no es directamente compatible, ya que el formato es safetensors cuantizado en MLX; requeriria reconversion a GGUF u otro formato.
- Opciones de despliegue: mlx-lm y mlx-vlm (libreria mlx). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta version.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-mlx-m2pro32 | 30B totales / 3B activos | no disponible | no disponible | other (heredada del base) | Hugging Face, 33 descargas, 0 likes |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B totales / 3B activos | no disponible | no disponible | other | Hugging Face (modelo base) |
| Cuantizacion uniforme 4-bit de modelos MoE 30B en MLX | 30B totales / ~3B activos | no disponible | no disponible | variable | no disponible en la informacion |

La comparativa mas directa es con el modelo base sin cuantizar y con cuantizaciones uniformes de la misma familia; no hay datos de rendimiento publicados para ninguna de las versiones en la informacion disponible.

## Limitaciones y advertencias

- Modelo cuantizado: la cuantizacion mixta introduce perdida de precision, aunque la receta protege las capas mas sensibles. No hay mediciones que cuantifiquen esa perdida.
- Sin evaluacion publicada: la model card no aporta benchmarks, por lo que no se puede garantizar la calidad de las salidas.
- Idiomas no documentados: se desconoce que idiomas maneja con soltura.
- Licencia "other": debe revisarse la licencia del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B antes de cualquier uso comercial, ya que esta version la hereda.
- Requiere codigo personalizado (custom_code) y MLX: no es portable sin reconversion a otros formatos y backends.
- Hardwaramente muy especifica: optimizada para M2 Pro de 32 GB; en maquinas con menos memoria puede requerir paginacion a SSD, degradando el rendimiento.
- No hay informacion sobre tool calling ni comportamiento en produccion; conviene validar en el caso de uso concreto antes de desplegar.
- Riesgo de alucinacion: no se dispone de datos especificos para este modelo; como cualquier LLM generativo, debe validarse en aplicaciones criticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zoloziak/Nemotron-Labs-Cascade-3-30B-A3B-mlx-m2pro32
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Receta de cuantizacion incluida en el repo: recipe-m2pro32.json (referenciada en la model card)
