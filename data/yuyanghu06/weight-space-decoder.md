# yuyanghu06/weight-space-decoder

## Resumen

Weight Space Decoder es un modelo generador de pesos desarrollado por yuyanghu06 que produce adaptadores LoRA de rango 16 para un brazo robotico simulado SO-101 a partir de una descripcion textual de la habilidad deseada. En lugar de generar texto o acciones, el modelo predice directamente 37 actualizaciones de pesos para la politica base SmolVLA, lo que lo situa en la categoria de hiperredes aplicadas a robotica.

El sistema combina un codificador de texto (EmbeddingGemma 2) que procesa la descripcion de la tarea con una hiperred que emite los tensores del adaptador LoRA. Los pesos exportados deben combinarse con la politica base SmolVLA, un perfil de observacion de muneca compatible y un comando para ejecutar la tarea en simulacion.

El modelo es relevante como prueba de concepto de generacion de politicas por descripcion en robotica de bajo coste, pero se trata de un artefacto de investigacion con validacion exclusivamente simulada, sin publicacion de benchmarks ni licencia declarada. El repositorio ocupa 0,2 GB e incluye varias ramas con checkpoints entrenados con distintos volumenes de datos sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiperred generadora de pesos sobre SmolVLA (politica VLA) con codificador de texto EmbeddingGemma 2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible (el modelo cita los terminos Apache 2.0 del upstream) |
| Formato de pesos | PyTorch (`generator.pt`) |

## Arquitectura y entrenamiento

El modelo es una hiperred que mapea una descripcion textual de habilidad a un adaptador LoRA de rango 16 para SmolVLA en la revision `5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6`. El codificador de texto es EmbeddingGemma 2 en la revision `f9972ac22e696a105c482202646979e33e4b5a1e`, descargado por separado desde su publicador. La salida son 37 actualizaciones de pesos correspondientes a las capas de la politica base.

El entrenamiento utiliza el dataset SO-101, que incluye procedencia de las entradas publicas originales y de los ejemplos simulados. El estudio expandido ajusta cada salida de accion con 50 demostraciones exitosas, mientras que las otras 36 actualizaciones de capas provienen de la politica de cubo morado de hubnemo (`so101_smolvla_exp06_bs16_steps15k_r16_a32`). Se distribuyen tres checkpoints: v3 (con dos habilidades de referencia: sostener un cubo rojo y colocarlo en la bandeja derecha), synthetic-600 (100 epocas con pistas de escena y 500 con descripciones simples) y synthetic-3600 (100 epocas con pistas y 1.575 epocas simples antes de parada temprana).

## Capacidades

- Generacion de adaptadores LoRA de rango 16 para SmolVLA a partir de una descripcion textual de habilidad.
- Produccion de 37 actualizaciones de pesos dirigidas a las capas de la politica base.
- Codificacion de instrucciones en ingles mediante EmbeddingGemma 2.
- Soporte de dos habilidades de referencia en la version v3: sostener un cubo rojo y depositarlo en la bandeja derecha.
- No soporta tool calling ni function calling: la salida es un conjunto de pesos, no texto ni llamadas a herramientas.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No soporta vision, audio ni generacion de texto libre.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en hiperredes para robotica: permite estudiar como una descripcion textual se traduce en actualizaciones de pesos de una politica VLA, sirviendo de base para experimentos sobre generalizacion de habilidades.
- Prototipado rapido de politicas en simulacion: un investigador puede generar un LoRA para una nueva habilidad descrita en texto y evaluarlo sobre el simulador SO-101 sin entrenar desde cero.
- Generacion de variantes de politica para comparativas: las ramas v3, synthetic-600 y synthetic-3600 permiten comparar el efecto del volumen de datos sinteticos en la calidad de los pesos generados.
- Docencia y divulgacion: el modelo ilustra de forma concreta el paradigma de generacion de pesos y su integracion con SmolVLA en un entorno reproducible.
- Base para extension a otros brazos o tareas: la arquitectura de hiperred puede adaptarse a otras politicas base o perfiles de observacion, siempre que se disponga de demostraciones suficientes.
- Analisis de procedencia de datos: el archivo `sources.jsonl` y el dataset asociado permiten auditar el origen y las licencias de las entradas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,2 GB, pero la inferencia requiere cargar SmolVLA y EmbeddingGemma 2, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; depende de los requisitos de SmolVLA y EmbeddingGemma 2, no especificados.
- Opciones de despliegue: carga mediante `huggingface_hub` y el modulo `weight_space_decoder.demo`; el autor menciona un instalador para Mac y codigo Python en GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de generacion de pesos para SmolVLA.

## Limitaciones y advertencias

- Los pesos predichos requieren una politica base, un perfil de observacion de muneca compatible y un comando para ejecutarse; no son autonomos.
- Predicciones de pesos similares no garantizan que el gripper complete la tarea.
- Las pruebas son exclusivamente simuladas; no existe validacion en hardware real.
- La licencia no esta declarada en el repositorio; el modelo cita los terminos Apache 2.0 del upstream, por lo que el uso comercial queda sujeto a verificacion legal.
- El modelo solo procesa instrucciones en ingles.
- No se documentan sesgos, tasas de alucinacion ni comportamiento fuera de las habilidades de referencia.
- El entrenamiento depende en gran medida de datos sinteticos y de una unica politica fuente (cubo morado de hubnemo), lo que puede limitar la diversidad de habilidades generables.
- Es un artefacto de investigacion sin garantias de robustez para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuyanghu06/weight-space-decoder
- Rama v3: https://huggingface.co/yuyanghu06/weight-space-decoder/tree/v3
- Rama synthetic-600: https://huggingface.co/yuyanghu06/weight-space-decoder/tree/synthetic-600
- Rama synthetic-3600: https://huggingface.co/yuyanghu06/weight-space-decoder/tree/synthetic-3600
- Dataset SO-101: https://huggingface.co/datasets/yuyanghu06/weight-space-decoder
- Politica base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Codificador EmbeddingGemma 2: https://huggingface.co/google/embeddinggemma-2
- Politica fuente de hubnemo: https://huggingface.co/hubnemo/so101_smolvla_exp06_bs16_steps15k_r16_a32
- Codigo e instalador: https://github.com/yuyanghu06/weight-space-decoder
