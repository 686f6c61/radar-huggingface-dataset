# sathwikreddy0400/SPIRO-Qwen2.5-VL-7B

## Resumen

SPIRO-Qwen2.5-VL-7B es un adaptador LoRA sobre el modelo vision-lenguaje Qwen2.5-VL-7B-Instruct, desarrollado por Sathwik Reddy y colaboradores. Su objetivo es reducir la alucinacion en la descripcion detallada de imagenes mediante aprendizaje por refuerzo guiado por sondas (probes) internas del propio modelo base congelado. El adaptador se entrena con GRPO y no requiere modelos jueces externos, detectores de objetos ni anotaciones de referencia durante la fase de RL.

La relevancia del trabajo reside en su metodo de recompensa: en lugar de depender de un modelo juez o de etiquetas humanas, utiliza tres cabezas MLP entrenadas sobre los estados ocultos de la capa 21 del modelo base para estimar la probabilidad de que un fragmento de texto mencione un objeto, de que ese objeto este ausente en la imagen y de que el fragmento sea alucinado. Esta senal se combina en una funcion de recompensa que penaliza afirmaciones no fundamentadas.

El adaptador mantiene intacto el codificador visual y solo modifica las proyecciones de query, key, value y output del modelo de lenguaje. Esta pensado exclusivamente para la tarea de image captioning en ingles, con un unico prompt de entrenamiento y evaluacion. El repositorio incluye tambien el checkpoint de recompensa (`reward_probe.pt`) utilizado durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen2.5-VL) con adaptador LoRA sobre las proyecciones q, k, v y o del modelo de lenguaje |
| Parametros totales | 7B en el modelo base; el adaptador LoRA es de rango 16 con alpha 32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el adaptador se distribuye en safetensors (bf16 en uso) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) y `reward_probe.pt` (checkpoint de recompensa) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un transformer vision-lenguaje. El LoRA tiene rango 16 y alpha 32, y se inserta unicamente en las proyecciones de query, key, value y output del modelo de lenguaje; el codificador visual permanece congelado. El repositorio incluye ademas `reward_probe.pt`, que contiene las tres cabezas MLP (claim, object y hallucination) sobre la capa 21, su calibracion y los parametros de recompensa.

El entrenamiento sigue el metodo SPIRO. Primero se entrenan offline tres sondas sobre 8.000 captions generados por el modelo base para 1.000 imagenes de COCO train2014: una sonda de claim (si el fragmento nombra por primera vez una categoria de objeto COCO), una de objeto (si ese objeto esta ausente, con etiquetas de COCO) y una de alucinacion (si un juez GPT-5.1 marco el fragmento como alucinado). La recompensa combina estas senales con los parametros tau=0.35, theta=0.3, lambda=0.1 y tau_r=0.35, y compara cada caption solo con los demas captions muestreados para la misma imagen, todos truncados a la misma longitud.

La fase de RL usa GRPO con TRL 0.29 durante 300 pasos, 4 imagenes por paso, 8 captions muestreados por imagen (temperatura 1.0, top-p 0.95), presupuesto de 200 tokens por completion, learning rate 2e-5 y coeficiente KL 0.04. Cada ejecucion ve 1.200 imagenes no etiquetadas de COCO train2014, con semilla 42. El adaptador se entreno y evaluo con el prompt "Describe this image in detail." y un limite de 1.003.520 pixeles por imagen (`max_pixels`).

## Capacidades

- Descripcion detallada de imagenes (image captioning) en ingles con menor tasa de alucinacion que el modelo base.
- Generacion de texto condicionada a imagen mediante el pipeline image-text-to-text.
- Razonamiento visual heredado de Qwen2.5-VL-7B-Instruct (no modificado por el adaptador).
- Soporte multilingue limitado al ingles en la tarea objetivo; el modelo base conserva sus capacidades multilingues originales.
- No se documenta soporte especifico de tool calling ni de agentes en la informacion proporcionada.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Generacion de descripciones para accesibilidad: el adaptador produce captions detalladas de imagenes con menor probabilidad de mencionar objetos inexistentes, lo que reduce el riesgo de desinformar a usuarios con discapacidad visual.
- Etiquetado de datasets de imagen a escala: al penalizar afirmaciones no fundamentadas, es util para preanotar captions que luego se revisan, reduciendo el coste de correccion manual.
- Moderacion de contenido visual: la descripcion fiable de escenas ayuda a clasificar imagenes en pipelines de revision, donde una alucinacion sobre un objeto presente o ausente puede cambiar la decision.
- Analisis de imagenes en comercio electronico: generar descripciones de producto a partir de fotos con menor riesgo de inventar atributos o componentes no visibles.
- Investigacion en mitigacion de alucinaciones: sirve como referencia reproducible del metodo SPIRO, con el checkpoint de recompensa incluido para experimentar con la funcion de recompensa.
- Documentacion de imagenes medicas o tecnicas (con supervision humana): el sesgo hacia descripciones mas conservadoras puede ser util en entornos donde una afirmacion erronea tiene coste alto, siempre con validacion posterior.
- Evaluacion comparativa de modelos VLM: permite medir el efecto de un adaptador RL sobre la fidelidad de captions frente al modelo base en el mismo prompt y resolucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper para la evaluacion y sus limitaciones, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni metricas especificas de captioning.

## Requisitos de hardware

- VRAM estimada: el modelo base de 7B en bf16 requiere aproximadamente 14-16 GB solo para pesos, mas memoria para activaciones y el codificador visual; en la practica se recomienda al menos 24 GB para inferencia comoda en bf16.
- Cuantizacion: el adaptador no documenta versiones cuantizadas; al ser LoRA sobre el modelo base, la cuantizacion dependeria de las opciones disponibles para Qwen2.5-VL-7B-Instruct.
- GPU recomendadas: A100 40/80 GB, H100 para lotes grandes; RTX 4090 (24 GB) puede ser suficiente para inferencia en bf16 con una sola imagen.
- GPU de consumo: posible en RTX 4090 y tarjetas con 24 GB o mas; en tarjetas de 16 GB requeriria cuantizacion del modelo base (no documentada para este adaptador).
- Despliegue: el ejemplo oficial usa `transformers` (5.5.0) y `peft` (0.18.1) con `AutoModelForImageTextToText` y `PeftModel`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPIRO-Qwen2.5-VL-7B | 7B (base) + LoRA r16 | No disponible | Image captioning con menos alucinacion | Apache 2.0 | Hugging Face (41 descargas) |
| Qwen2.5-VL-7B-Instruct | 7B | No disponible en esta ficha | Vision-lenguaje general | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas VLM de 7B | No disponible | No disponible | Vision-lenguaje | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador reduce las alucinaciones en descripciones detalladas, pero no las elimina.
- Entrenado y evaluado exclusivamente en ingles y para la tarea de descripcion de imagenes; su comportamiento fuera de ese prompt o idioma no esta validado.
- El entrenamiento usa solo 1.200 imagenes de COCO train2014, lo que limita la diversidad de dominios visuales cubiertos.
- Las sondas de recompensa se calibran con etiquetas de COCO y juicios de un modelo GPT-5.1, lo que puede introducir sesgos del juez y de las categorias COCO.
- Riesgo de alucinacion residual, especialmente en imagenes fuera de la distribucion de COCO.
- Licencia Apache 2.0, que permite uso comercial, pero al ser un derivado de Qwen2.5-VL-7B-Instruct se deben respetar tambien las condiciones del modelo base.
- El adaptador modifica solo las proyecciones del modelo de lenguaje; no se ha validado su efecto sobre otras capacidades del modelo base (razonamiento, codigo, tool calling).
- No se documentan pruebas de robustez frente a imagenes adversarias ni de sesgos demograficos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sathwikreddy0400/SPIRO-Qwen2.5-VL-7B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Codigo del metodo SPIRO: https://github.com/vishnusathwikreddy/SPIRO
- Paper (referencia en la model card): Reddy, Sathwik et al., "Probe-Guided Reinforcement Learning for Vision-Language Models", arXiv preprint, 2026.
