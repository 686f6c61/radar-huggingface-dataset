# vanch007/VoxMel-0.3B-MLX

## Resumen
VoxMel-0.3B-MLX es la conversion nativa a MLX de los pesos del modelo text-to-speech VoxMel-0.3B, desarrollado por el usuario vanch007 y orientado a ejecucion local en Apple Silicon. El modelo resuelve la generacion de audio a partir de texto (sintesis de voz) con capacidades de clonacion de voz y representacion mediante mel-espectrogramas, publicado bajo licencia Apache 2.0.

La relevancia de este paquete reside en que ofrece una ruta de inferencia optimizada para hardware Apple (chips M-series) a traves de la libreria MLX, con variantes de pesos en bf16, 8-bit (cuantizacion afine con group-size 64) y 4-bit. Con 0.3 mil millones de parametros, el modelo esta disenado para ocupar poca memoria y ejecutarse en equipos de consumo, aunque la model card no detalla la arquitectura interna ni la longitud de contexto/audio maxima. El modelo soporta ingles (en) y chino (zh) y requiere el motor de inferencia mlx-voxmel para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de text-to-speech basado en mel-espectrogramas) |
| Parametros totales | 0.3B (300 millones) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, 8-bit (afine, group-size 64), 4-bit |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (Safetensors en formato MLX), repo de 1.9 GB |

## Arquitectura y entrenamiento
La informacion proporcionada no detalla la arquitectura interna del modelo (si es un transformer autoregresivo, un modelo de difusion o un codificador-decodificador con decodificacion mel). Se conoce que es un modelo de text-to-speech que opera sobre mel-espectrogramas y que soporta clonacion de voz, lo que implica un componente de condicionamiento por hablante.

Tampoco se especifican los datos de entrenamiento: numero de horas de audio, composicion del dataset, si se aplico RLHF/DPO u otras tecnicas de post-entrenamiento, ni las innovaciones tecnicas concretas del modelo base. Esta version concreta es una conversion de pesos de VoxDance-Lab/VoxMel-0.3B a MLX, con cuantizacion afine de 8-bit (group-size 64) y variante de 4-bit para reducir el uso de memoria.

## Capacidades
- Sintesis de voz (text-to-speech) a partir de texto, con salida en mel-espectrograma y clonacion de voz.
- Idiomas: ingles y chino.
- Ejecucion nativa en Apple Silicon mediante MLX y el motor mlx-voxmel.
- Inferencia con pesos en bf16, 8-bit y 4-bit, permitiendo elegir el equilibrio entre calidad y memoria.
- No se documenta en la informacion disponible soporte de tool calling, function calling, razonamiento multi-paso, capacidades de vision ni otros modos adicionales.
- No se documenta soporte de streaming, marcas de tiempo o control de prosodia.

## Casos de uso
- Generacion de audio para narracion local en Mac: el modelo permite sintetizar locuciones en ingles y chino sin conexion a la nube, aprovechando MLX para aceleracion en Apple Silicon.
- Clonacion de voz para doblaje o contenido: la capacidad de voice cloning permite crear frases con una voz de referencia, util en produccion de podcast o videos con poca infraestructura.
- Prototipado de asistentes de voz: integrado en aplicaciones de escritorio en macOS mediante mlx-voxmel para pruebas de respuesta por voz en entornos de desarrollo.
- Lectura de articulos o documentos: sintesis de largas porciones de texto (en intervalos controlados por la aplicacion) para accesibilidad o consumo de contenido en audio.
- Pruebas de investigacion en TTS: laboratorio local para experimentar con cuantizacion (bf16 frente a 8-bit y 4-bit) y medir efectos en calidad de audio sin usar GPUs dedicadas.
- Generacion de voces para videojuegos o prototipos interactivos: en entornos de desarrollo local con recursos limitados, al ser un modelo de 0.3B adecuado para pruebas de personajes con voz en ingles o chino.
- Automatizacion de contenido multilingue: conversion de texto a audio en ingles y chino en pipelines locales sin depender de servicios de nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/unified memory estimada: el repo de pesos ocupa 1.9 GB en total (incluyendo las tres variantes). Un modelo de 0.3B en bf16 requiere aproximadamente 0.6-0.7 GB de memoria solo para pesos, mas memoria para activaciones; las variantes de 8-bit y 4-bit reducen esa cifra de forma proporcional, aunque no se publican cifras medidas.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX. No se documenta soporte para GPUs NVIDIA/AMD mediante este paquete.
- Si cabe en consumer GPU: si, esta orientado a equipos Apple Silicon de consumo, por su bajo numero de parametros y las variantes cuantizadas.
- Opciones de despliegue: MLX con el motor mlx-voxmel (https://github.com/vanch007/mlx-voxmel). No se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni otros servidores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se proporciona informacion suficiente para comparar este modelo con alternativas concretas en cuanto a parametros, contexto, rendimiento o latencia. No disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VoxMel-0.3B-MLX | 0.3B | no disponible | Apache 2.0 | Hugging Face (vanch007) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No se documentan evaluaciones de sesgos, calidad de audio ni fidelidad de la clonacion de voz; la clonacion de voz implica riesgo de uso indebido y requiere consentimiento de la persona cuya voz se utilice.
- Riesgo de alucinacion o artefactos en la salida de audio no cuantificado en la informacion disponible.
- Solo soporta ingles y chino; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion a 8-bit y 4-bit puede degradar la calidad del audio respecto a bf16; no se publican comparativas objetivas.
- Requiere el motor mlx-voxmel y hardware Apple Silicon; no es un paquete portable a otras plataformas sin conversion adicional.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no obstante, el modelo base VoxDance-Lab/VoxMel-0.3B y las condiciones de voz clonada deben verificarse antes de produccion.
- El modelo tiene escaso nivel de adopcion en el momento de la ficha (0 descargas, 1 like), por lo que la documentacion y el soporte de la comunidad son limitados.

## Enlaces
- Pagina de Hugging Face: https://huggingface.co/vanch007/VoxMel-0.3B-MLX
- Modelo base: https://huggingface.co/VoxDance-Lab/VoxMel-0.3B
- Motor de inferencia mlx-voxmel: https://github.com/vanch007/mlx-voxmel
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- Perfil del autor en X (Twitter): https://x.com/vanchYe
