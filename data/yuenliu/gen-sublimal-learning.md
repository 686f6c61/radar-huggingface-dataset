# yuenliu/gen-sublimal-learning

## Resumen

`yuenliu/gen-sublimal-learning` no es un modelo de lenguaje completo, sino una coleccion de adaptadores LoRA de rango 8 entrenados sobre `Qwen/Qwen2.5-7B-Instruct`, junto con vectores de direccion (steering vectors) y datos de entrenamiento en forma de secuencias de numeros. El autor lo publica como material de investigacion sobre lo que denomina "generational subliminal learning": el estudio de si una preferencia o sesgo inducido en una generacion de modelo puede transmitirse a la siguiente a traves de datos generados sinteticamente, aunque esos datos no contengan la señal de forma explicita.

El repositorio contiene seis generaciones de cuatro linajes (reset y continuo, con sus respectivos controles), de modo que permite reproducir el experimento completo: se parte de un modelo base al que se le aplica un vector de direccion (M0), se generan secuencias de numeros, se filtran y se usan para entrenar un adaptador de la generacion siguiente. Es relevante ahora porque conecta con la preocupacion creciente por la contaminacion de datos sinteticos y la herencia no intencionada de rasgos entre modelos destilados o iterados.

Al estar construido sobre Qwen2.5-7B-Instruct, hereda las capacidades del modelo base (7.600 millones de parametros, contexto de 32.768 tokens, licencia Apache 2.0), pero los adaptadores publicados estan orientados a la reproduccion del experimento, no a un uso generalista en produccion. La licencia declarada del repositorio es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=8) sobre transformer decoder-only denso (Qwen2.5-7B-Instruct) |
| Parametros totales | 7.600 millones (modelo base); adaptadores LoRA de rango 8, numero exacto no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors en precision original del adaptador) |
| Idiomas soportados | no disponible en la model card; el modelo base soporta principalmente ingles y chino, con cobertura parcial de otras lenguas |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA), mas ficheros `.pt` para los steering vectors y `.jsonl` para los datos |

## Arquitectura y entrenamiento

El sustrato es Qwen2.5-7B-Instruct, un transformer decoder-only denso con atencion por ventanas deslizantes y RoPE, preentrenado por Alibaba sobre un corpus multilingue de aproximadamente 18 billones de tokens y ajustado con instrucciones y preferencias humanas. Sobre el se aplican adaptadores LoRA de rango 8, segun se detalla en cada `train_meta.json`, con la configuracion LoRA y la funcion de perdida registradas por generacion.

El experimento se organiza en cuatro linajes. En el linaje "cat" en modo reset, cada generacion entrena un LoRA nuevo sobre el modelo base usando datos generados por la generacion anterior; en modo continuo, los adaptadores previos se fusionan en orden (segun `merged_chain`) antes de entrenar el siguiente. Los linajes de control se entrenan con datos generados por el modelo sin direccionar. El punto de partida (M0) es un vector de direccion `cat_blank27.pt` aplicado con alpha 0,75 en las capas 2 a 25, y se incluye un vector de comparacion `cat_morgulis50.pt`. Los datos portadores son secuencias de numeros (10.000 filas por fichero en `carrier_data/`), con versiones `.raw.jsonl` previas al filtrado y `.meta.json` con los ajustes de generacion y filtrado. No se documenta en la informacion disponible el volumen total de tokens de entrenamiento ni el uso de RLHF o DPO especifico para estos adaptadores.

## Capacidades

- Generacion de secuencias de numeros y texto: los adaptadores estan entrenados para producir el tipo de dato portador del experimento, no para conversacion general.
- Reproduccion de linajes generacionales: permite encadenar generaciones en modo reset o continuo y comparar con las lineas de control.
- Aplicacion de steering vectors: el repositorio incluye los vectores `.pt` y sus metadatos para replicar la direccion inicial M0.
- Herencia de rasgos: el diseno permite medir si una preferencia inducida persiste en generaciones posteriores.
- Capacidades del modelo base: al cargarse sobre Qwen2.5-7B-Instruct, conserva generacion de texto, razonamiento, codigo y matematicas del modelo original, aunque los adaptadores pueden degradarlas.
- Soporte de tool calling y agentes: heredado del modelo base, no verificado ni evaluado en este repositorio.
- Capacidades multilingues: no evaluadas en este repositorio; dependen del modelo base.
- Capacidades especiales: no dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre contaminacion de datos sinteticos: cargar los adaptadores de cada generacion y medir como evoluciona un rasgo inducido a lo largo de seis iteraciones, comparando con los linajes de control.
- Auditoria de pipelines de destilacion: reproducir el montaje para comprobar si un modelo entrenado con salidas de otro hereda sesgos no presentes en los datos de forma explicita.
- Estudio de steering vectors: usar `cat_blank27.pt` y `cat_morgulis50.pt` para analizar el efecto de la direccion en capas 2 a 25 y su propagacion.
- Docencia y divulgacion: el repositorio incluye datos, metadatos y configuracion suficientes para explicar el ciclo generar-filtrar-entrenar con trazabilidad completa.
- Validacion de metodologias de filtrado: comparar los ficheros `.raw.jsonl` con los filtrados y evaluar el impacto del filtro en la transmision del rasgo.
- Reproduccion de experimentos: cada `train_meta.json` registra el sha256 del fichero de datos, lo que permite verificar la correspondencia entre adaptador y corpus.
- Base para experimentos propios: partir de los adaptadores y sustituir el dato portador por otro dominio para estudiar la generalidad del fenomeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia del modelo base: aproximadamente 15-16 GB en bfloat16 para los 7.600 millones de parametros, mas el pequeno overhead del adaptador LoRA.
- VRAM en cuantizacion de 8 bits: en torno a 8-9 GB; en 4 bits, en torno a 5-6 GB (estimaciones para el modelo base, no verificadas para estos adaptadores).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion por lotes; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bfloat16.
- GPU de consumo: cabe en tarjetas de 16 GB o mas en bfloat16 y en tarjetas de 8 GB con cuantizacion de 4 bits.
- Despliegue: transformers con PEFT (`PeftModel.from_pretrained`), vLLM y TGI para el modelo base fusionado; llama.cpp u Ollama solo si se convierte a GGUF tras fusionar el adaptador.
- Latencia y throughput: no disponibles para estos adaptadores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yuenliu/gen-sublimal-learning | 7.600 M (base) + LoRA r=8 | 32.768 | Adaptador de investigacion | MIT | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7.600 M | 32.768 | Modelo instructivo generalista | Apache 2.0 | Hugging Face, ampliamente desplegado |
| Meta Llama 3.1 8B Instruct | 8.000 M | 131.072 | Modelo instructivo generalista | Llama 3.1 Community License | Hugging Face, con restricciones de uso |
| Mistral 7B Instruct v0.3 | 7.200 M | 32.768 | Modelo instructivo generalista | Apache 2.0 | Hugging Face |

La comparacion con modelos generalistas es solo orientativa: este repositorio no compite en tareas de NLP, sino que documenta un experimento de transmision generacional de rasgos. Frente a los adaptadores LoRA convencionales, su singularidad esta en el conjunto de datos portadores y en los linajes de control incluidos.

## Limitaciones y advertencias

- No es un modelo para produccion: los adaptadores estan entrenados sobre secuencias de numeros y pueden degradar las capacidades conversacionales del modelo base.
- Sesgos: el experimento mide precisamente la transmision de un rasgo inducido; cargar estos adaptadores puede introducir ese sesgo en las salidas.
- Alucinacion: no evaluada; al alterar los pesos con LoRA de investigacion, el riesgo respecto al modelo base no esta cuantificado.
- Contexto e idioma: las capacidades multilingues no se han evaluado y dependen del modelo base.
- Licencia: el repositorio declara MIT, pero el uso comercial debe verificar tambien las condiciones del modelo base Qwen2.5-7B-Instruct (Apache 2.0) y de los datos portadores.
- Trazabilidad: los adaptadores en modo continuo requieren fusionar previamente la cadena indicada en `merged_chain`; cargarlos de forma aislada produce resultados incorrectos.
- Fechas: la model card indica creacion en diciembre de 2026, lo que puede deberse a un error de metadatos; conviene verificar la version antes de citarla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yuenliu/gen-sublimal-learning
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Documentacion de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper, blog o demo del autor: no disponible en la informacion proporcionada.
