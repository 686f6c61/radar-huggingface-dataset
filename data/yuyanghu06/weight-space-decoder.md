# yuyanghu06/weight-space-decoder

## Resumen

Weight Space Decoder es un generador de pesos (hypernetwork) para robótica desarrollado por el usuario yuyanghu06. Su función es producir, a partir de una descripción textual de una habilidad, una LoRA de rango 16 para el modelo de política robótica SmolVLA, aplicado a un brazo simulado SO-101. El generador emite 37 actualizaciones de capa sobre SmolVLA (revisión `5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6`), usando EmbeddingGemma 2 (revisión `f9972ac22e696a105c482202646979e33e4b5a1e`) como codificador de texto.

El proyecto es experimental y de investigación: no es un modelo de lenguaje generalista, sino un sistema de predicción de pesos que requiere descargar por separado la política base SmolVLA y el codificador de texto. El repositorio ocupa 37,4 GB e incluye ramas con checkpoints de distintos tamaños, entre ellas dos variantes experimentales de mil millones de parámetros (una supervisada y otra entrenada con refuerzo) y varias versiones de formato de escritorio de rango 16.

Es relevante porque explora una vía poco común en robótica: generar adaptadores de política mediante una red hiperred en lugar de entrenar cada habilidad desde cero. No obstante, los propios autores advierten de que los pesos exportados necesitan una política base, un perfil de observación de muñeca compatible y un comando, y que las pruebas son únicamente en simulación, sin validación en hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiperred (hypernetwork) que predice una LoRA de rango 16 para SmolVLA; codificador de texto EmbeddingGemma 2 |
| Parametros totales | No disponible (existen ramas experimentales de "mil millones de parámetros" segun la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible en la ficha de Hugging Face; la model card menciona terminos upstream Apache 2.0 para las fuentes |
| Formato de pesos | `generator.pt` (PyTorch) mas carpeta `space/` |

## Arquitectura y entrenamiento

El sistema se compone de un generador de espacio de pesos que, dada una descripción textual de una habilidad, produce 37 actualizaciones de capa en forma de LoRA de rango 16 para SmolVLA. El texto se codifica con EmbeddingGemma 2. La rama supervisada de mil millones de parámetros aprende los cambios de pesos a partir de 192 LoRAs especialistas; la rama de refuerzo continúa desde el checkpoint supervisado seleccionado utilizando los resultados de intentos simulados. Ambas ramas requieren `generator.pt` y la carpeta `space/` completa, e incluyen instrucciones de exportación y una comparación sobre 30 ensayos de simulación reservados.

En el formato de escritorio de rango 16 existen varias ramas: `v3` (con dos habilidades de referencia: sujetar un cubo rojo y colocarlo en la bandeja derecha), `synthetic-600` (100 épocas con indicaciones de escena y 500 con descripciones simples) y `synthetic-3600` (100 épocas con indicaciones y 1.575 épocas simples antes de parada temprana). Los datos SO-101 incluyen la procedencia de las entradas públicas originales y de los ejemplos simulados. El estudio ampliado ajusta cada salida de acción con 50 demostraciones exitosas; las otras 36 actualizaciones de capa usan la misma fuente, la política de cubo morado de hubnemo (`so101_smolvla_exp06_bs16_steps15k_r16_a32`). Las entradas de entrenamiento originales se listan con sus revisiones y licencias en `sources.jsonl`.

## Capacidades

- Generación de adaptadores de política (LoRA de rango 16) a partir de descripciones textuales de habilidades para SmolVLA.
- Predicción de 37 actualizaciones de capa sobre SmolVLA para un brazo simulado SO-101.
- Codificación de instrucciones en inglés mediante EmbeddingGemma 2.
- Soporte de dos modalidades de entrenamiento: supervisado (a partir de 192 LoRAs especialistas) y refuerzo (a partir de resultados de intentos simulados).
- Habilidades de referencia incluidas en la rama `v3`: sujetar un cubo rojo y colocarlo en la bandeja derecha.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni razonamiento multi-paso fuera del ámbito robótico.

## Casos de uso

- Generación de políticas de manipulación en simulación: dada una descripción textual de una habilidad (por ejemplo, "sujetar un cubo rojo y colocarlo en la bandeja derecha"), el generador produce una LoRA de rango 16 que se aplica sobre SmolVLA para ejecutar la tarea en el simulador SO-101.
- Investigación en hiperredes de espacio de pesos: el repositorio permite estudiar cómo una red puede predecir cambios de pesos a partir de texto, comparando las ramas supervisada y de refuerzo sobre 30 ensayos reservados.
- Evaluación de adaptación rápida de políticas: en lugar de entrenar una LoRA desde cero para cada nueva habilidad, se puede generar el adaptador con el generador y validarlo en simulación antes de considerar entrenamiento adicional.
- Estudio de refuerzo sobre espacio de pesos: la rama `full-1b-rl` permite investigar cómo los resultados de intentos simulados mejoran la calidad de los pesos generados respecto al checkpoint supervisado.
- Reproducción de experimentos con datos SO-101: el dataset incluye procedencia de entradas públicas y ejemplos simulados, lo que facilita reproducir el ajuste de las 37 actualizaciones de capa con 50 demostraciones exitosas.
- Análisis de sensibilidad a la descripción textual: las ramas `synthetic-600` y `synthetic-3600` permiten comparar el efecto de entrenar con indicaciones de escena frente a descripciones simples y de distintas duraciones de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una comparación sobre 30 ensayos de simulación reservados para las ramas de mil millones de parámetros, pero no se proporcionan cifras en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 37,4 GB, pero no se detalla el desglose por rama ni el consumo en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `huggingface_hub.hf_hub_download` y el módulo `weight_space_decoder.demo.load`; el proyecto incluye un instalador para Mac y código Python en el repositorio de GitHub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información disponible. El sistema depende de SmolVLA (`lerobot/smolvla_base`) como política base y de EmbeddingGemma 2 (`google/embeddinggemma-2`) como codificador de texto, pero no se ofrecen métricas comparativas frente a alternativas.

## Limitaciones y advertencias

- Los modelos son de investigación y predicen pesos: los pesos exportados necesitan una política base, un perfil de observación de muñeca compatible y un comando para ejecutarse.
- Predicciones de pesos similares no garantizan que el gripper complete la tarea.
- Todas las pruebas son en simulación; no existe validación en hardware.
- La licencia no está indicada en la ficha de Hugging Face; la model card remite a los términos upstream Apache 2.0 de las fuentes, por lo que conviene verificar las condiciones antes de cualquier uso comercial.
- El idioma soportado es únicamente inglés.
- No se documentan sesgos, tasas de alucinación ni límites de contexto, al no tratarse de un modelo de lenguaje generalista.
- El repositorio es grande (37,4 GB) y requiere descargar por separado SmolVLA y EmbeddingGemma 2 desde sus publicadores.
- Las ramas experimentales de mil millones de parámetros requieren `generator.pt` y la carpeta `space/` completa, lo que incrementa los requisitos de almacenamiento y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/yuyanghu06/weight-space-decoder
- Rama supervisada 1B: https://huggingface.co/yuyanghu06/weight-space-decoder/tree/full-1b-supervised
- Rama de refuerzo 1B: https://huggingface.co/yuyanghu06/weight-space-decoder/tree/full-1b-rl
- Rama v3: https://huggingface.co/yuyanghu06/weight-space-decoder/tree/v3
- Rama synthetic-600: https://huggingface.co/yuyanghu06/weight-space-decoder/tree/synthetic-600
- Rama synthetic-3600: https://huggingface.co/yuyanghu06/weight-space-decoder/tree/synthetic-3600
- Dataset: https://huggingface.co/datasets/yuyanghu06/weight-space-decoder
- Dataset full-policy: https://huggingface.co/datasets/yuyanghu06/weight-space-decoder/tree/full-policy
- Repositorio GitHub (instalador Mac y código Python): https://github.com/yuyanghu06/weight-space-decoder
- SmolVLA base: https://huggingface.co/lerobot/smolvla_base
- EmbeddingGemma 2: https://huggingface.co/google/embeddinggemma-2
- Política de cubo morado de hubnemo: https://huggingface.co/hubnemo/so101_smolvla_exp06_bs16_steps15k_r16_a32
