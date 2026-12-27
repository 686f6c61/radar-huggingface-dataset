# Willy719/espot-goodreads-qwen2.5-3b-lora

## Resumen

ESPOT Goodreads Qwen2.5-3B LoRA es una coleccion de adaptadores LoRA (PEFT) entrenados sobre Qwen/Qwen2.5-3B-Instruct para generar resenas de libros con una distribucion de valoraciones y textos que replica la de las resenas humanas de Goodreads. Forma parte del trabajo *Aligning LLMs with Human Response Distributions via Energy Score Post-Training* (Lin, Wang, Duan, Iyengar, 2026), donde ESPOT (Energy Score POst-Training) propone ajustar el modelo con una funcion de energia en lugar de optimizar solo la recompensa media.

El modelo base es Qwen2.5-3B-Instruct (3.000 millones de parametros, transformer denso, contexto de 32.768 tokens), y los adaptadores LoRA solo anaden 1.843.200 parametros entrenables sobre las proyecciones `q_proj` y `v_proj`. El repositorio contiene multiples brazos experimentales (`complete4` a `complete32`, `full64`, `incomplete4` a `incomplete32`), diez repeticiones independientes (`rep01`-`rep10`) y checkpoints de entrenamiento (`sft1_espot0`, `sft1_espot2`, y `sft2_espot0`/`sft3_espot0` para `full64`), lo que permite estudiar la ablatacion del numero de resenas observadas por libro y de las epocas de SFT y ESPOT.

Es relevante ahora porque ejemplifica el cambio de paradigma de alignment basado en recompensa escalar (RLHF/DPO/GRPO convencional) hacia el ajuste directo de la distribucion de respuestas, util cuando interesa modelar la diversidad de opiniones humanas en lugar de una respuesta "media" optimizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-3B-Instruct) + adaptadores LoRA (PEFT) |
| Parametros totales | 3.000 millones en el modelo base; 1.843.200 parametros entrenables por adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card; compatible con bf16 (revision del base documentada) |
| Idiomas soportados | no disponibles (los adaptadores se entrenan sobre resenas de Goodreads, en ingles) |
| Licencia | qwen-research (heredada de Qwen2.5-3B-Instruct); el dataset Goodreads es solo para uso academico |
| Formato de pesos | adapter_model.safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct en bf16 (revision `aa8e72537993ba99e69dfaafa59ed015b17504d1`). La configuracion LoRA es rango 8, alpha 16 y dropout 0,05 en la fase de SFT; los modulos objetivo son `q_proj` y `v_proj`. Cada adaptador pesa 7,4 MB en fp32. El pipeline de entrenamiento usa PEFT 0,18.0, Transformers 4.56.2, TRL 0.21.0 y vLLM 0.10.2.

En cuanto a los datos, cada brazo entrena sobre 3.000 libros estratificados del dataset UCSD Goodreads (Wan y McAuley, 2018; Wan et al., 2019). Los brazos `complete4`-`complete32` usan de 4 a 32 resenas completas (rating + texto) por libro; `full64` usa las 64 resenas completas; `incomplete4`-`incomplete32` combinan n resenas completas con las valoraciones (sin texto) de las 64 − n restantes. El proceso combina SFT (1, 2 o 3 epocas segun checkpoint) seguido opcionalmente por 2 epocas de ESPOT, que es un post-entrenamiento con funcion de energia y GRPO (energy score post-training) para ajustar la distribucion generada a la distribucion humana. Las repeticiones `rep01`-`rep10` varian seleccion de resenas, inicializacion LoRA, orden de datos, dropout y semillas de rollout, compartiendo semillas entre las condiciones complete e incomplete de la misma replica.

## Capacidades

- Generacion de resenas de libros en JSON con dos campos: grupo de valoracion (rating) y texto de resena.
- Modelado de la distribucion de respuestas humanas: el modelo produce resenas cuyo rating y estilo se ajustan a la distribucion de las resenas existentes para un libro concreto (no solo al promedio).
- Condicionamiento a metadatos del libro y prompt estructurado (formato en `training/src/gda/prompts.py`).
- Razonamiento y generacion de texto general del modelo base Qwen2.5-3B-Instruct (heredados).
- Soporte multilingue heredado del base Qwen2.5, aunque el adaptador se entrena sobre Goodreads en ingles.
- No soporta tool calling, vision, audio ni modos de pensamiento (no se documenta nada de esto para los adaptadores; dependen del base).

## Casos de uso

- Analisis de distribucion de opiniones: generar una muestra grande de resenas y valoraciones para un catalogo de libros y comparar la distribucion simulada con la real (util para estudios de mercado editorial, analisis de sesgos en reseñas o modelizacion econometrica de expectativas).
- Investigacion sobre alignement por energia: reproducir los experimentos del paper (ablaciones de n resenas y epocas) usando los 10 replicates y los distintos brazos del repositorio.
- Simulacion de usuarios en sistemas de recomendacion: usar las resenas generadas para alimentar evaluaciones A/B sinteticas de sistemas de recomendacion de libros con diversidad de opiniones, no solo con un rating medio.
- Benchmark de metodos de post-entrenamiento: comparar `sft1_espot0` vs `sft1_espot2` como baseline frente a DPO/RLHF/GRPO convencional en tareas de alignment distribucional.
- Data augmentation para modelos de analisis de sentimiento: generar resenas sinteticas con distribuciones ajustadas para entrenar clasificadores mas robustos en los extremos de la escala de rating.
- Estudio de inferencia con LoRA: usar los adaptadores como caso de prueba de carga PEFT + vLLM en pipelines con bajo coste de memoria (7,4 MB por adaptador), especialmente para experimentos con multiples multiples adaptadores conmutados sobre el mismo base.
- Evaluacion de robustez de benchmarks: generar rankings de libros y resenas sinteticas para probar la sensibilidad de metricas de recomendacion ante distintos niveles de informacion (condiciones complete vs incomplete).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las tablas del paper estan referenciadas en el dataset auxiliar `Willy719/espot-goodreads-results` y en el repositorio de codigo, pero no se han proporcionado cifras concretas (MMLU, HumanEval, GSM8K ni metricas distribucionales) en los datos disponibles.

## Requisitos de hardware

- El adaptador LoRA ocupa 7,4 MB en fp32 (1,5 GB es el total del repo con todos los adaptadores y checkpoints). La inferencia requiere cargar el base Qwen2.5-3B-Instruct en bf16: aproximadamente 6,2 GB de VRAM solo para pesos, mas memoria de contexto y activaciones (estimar 8-10 GB de VRAM total para secuencias tipicas).
- GPU recomendadas: A100, H100 o L40S para lotes grandes y contextos largos; RTX 4090 o A6000 viables para inferencia interactiva con el base en bf16.
- Cabe en GPU de consumo: RTX 4090 (24 GB) y, con cuantizacion int8/fp16 y contexto reducido, en GPUs de 12-16 GB como RTX 4070 Ti / 4080. El uso de cuantizacion del base no se documenta en la model card.
- Despliegue: PEFT + Transformers es el camino soportado (ejemplo en la model card); vLLM 0.10.2 se uso durante el entrenamiento, por lo que es compatible. llama.cpp/Ollama no se mencionan; para cuantizacion GGUF habria que fusionar el adaptador sobre el base previamente.
- Latencia y throughput estimados: no disponibles. El repo contiene 1,5 GB de datos y el modelo es de 3b con LoRA de bajo rango; la carga del adaptador es despreciable, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ESPOT Goodreads Qwen2.5-3B LoRA (este) | Base 3B + 1,84M LoRA | 32K | qwen-research | Hugging Face (peft, safetensors) | Ajuste distribucional sobre Qwen2.5-3B-Instruct |
| Qwen2.5-3B-Instruct (base, sin adaptar) | 3B | 32K | qwen-research | Hugging Face | No entrenado para distribuciones de resenas; se puede usar el mismo prompt para comparar |
| Qwen2.5-3B-Instruct + LoRA SFT estandar (sin ESPOT) | 3B + LoRA | 32K | qwen-research | disponible en el mismo repo (`sft1_espot0`) | Baseline del paper; el paper reporta superioridad de SFT+ESPOT en ajuste distribucional |
| Modelos de generacion de resenas basados en LLMs grandes (p. ej. GPT-4o, Llama 3.1 8B) | 8B-200B+ | 8K-128K | propietaria / Llama | OpenAI / Meta | No disponibles en la informacion; no hay comparativa directa en esta ficha |

## Limitaciones y advertencias

- Sesgos y alucinacion: los adaptadores heredan sesgos de Qwen2.5-3B-Instruct y del dataset Goodreads (autoseleccion de usuarios, predominio del ingles). El modelo puede generar resenas plausibles pero inexactas sobre contenido del libro, ya que solo recibe metadatos del libro y un prompt estructurado.
- Dominio limitado: solo genera resenas de libros (JSON con rating y texto). No es un modelo general de proposito multiple; el resto de capacidades dependen del base.
- Idioma: los adaptadores se entrenan exclusivamente sobre resenas en ingles; el multilingue solo es el heredado del modelo base, sin garantia de calidad distribucional.
- Licencia: los adaptadores estan bajo Qwen Research License (heredada). Restricciones de uso comercial: la licencia no permite uso comercial sin comprobar los terminos del archivo LICENSE en Qwen/Qwen2.5-3B-Instruct. Ademas, el dataset de entrenamiento (UCSD Goodreads) es solo para uso academico, por lo que cualquier uso derivado debe respetar esa restriccion.
- Caveat de entrenamiento: el proceso usa multiples semillas y replicates con inicializaciones distintas; para reproducir exactamente los resultados del paper hay que usar las semillas y revision del base documentadas (`provenance.json` y `runs.csv`).
- Estado del modelo: 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 25 y 26 de diciembre de 2026. No hay validacion de la comunidad ni evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Willy719/espot-goodreads-qwen2.5-3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio de codigo, entrenamiento y evaluacion: https://github.com/yushiouwillylin/espot
- Dataset de tablas de resultados: https://huggingface.co/datasets/Willy719/espot-goodreads-results
- Paper (arXiv preprint, Lin, Wang, Duan, Iyengar, 2026): *Aligning LLMs with Human Response Distributions via Energy Score Post-Training* (referenciado en la model card; sin URL directa en la informacion disponible)
- Licencia Qwen: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset UCSD Goodreads (Wan y McAuley, 2018; Wan et al., 2019): referenciado en la model card sin URL directa en la informacion disponible
