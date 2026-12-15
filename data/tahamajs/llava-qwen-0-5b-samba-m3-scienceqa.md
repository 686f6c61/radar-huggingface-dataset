# tahamajs/llava-qwen-0.5b-samba-m3-scienceqa

## Resumen

`llava-qwen-0.5b-samba-m3-scienceqa` es un checkpoint multimodal vision-lenguaje publicado por el usuario tahamajs dentro del proyecto NeuralOps, un marco de "cirugia de atencion" (attention surgery) que sustituye selectivamente capas de atencion cuadratica de un transformer por operadores alternativos mas eficientes. El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf` y reemplaza 18 de las 24 capas del decodificador Qwen2 por bloques `SAMBAM3Block`, un operador hibrido de atencion local de ventana deslizante combinado con Mamba espectral (familia SSM). Las seis capas restantes actuan como anclas cuadraticas.

El resultado se ha ajustado por destilacion de conocimiento sobre el subconjunto con imagenes de ScienceQA (validacion), alcanzando un 56,88 % de exactitud y una perplejidad de 2,54. Es relevante como demostracion reproducible de que es posible recortar el coste de atencion en un VLM pequeno (0,5B) manteniendo una fraccion significativa del rendimiento del profesor (63,75 %), con un artefacto de pesos de solo 296,34 MB frente a 1,66 GB del modelo base. Su utilidad principal es de investigacion y experimentacion, no de despliegue generalista en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved (SigLIP congelado + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas con 18 capas sustituidas por `SAMBAM3Block`, hibrido atencion local de ventana deslizante + Mamba espectral) |
| Parametros totales | Aproximadamente 0,5B en el decodificador Qwen2 base (D=1024, H=16, head_dim=64); el numero exacto del checkpoint cirugizado no esta disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en FP16 safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (delta cirugizado en FP16, 660 tensores) mas `surgical_manifest.json`, `config.json` y tokenizer BPE |

## Arquitectura y entrenamiento

El modelo hereda la topologia de LLaVA-Interleave-Qwen-0.5B: torre visual SigLIP congelada de 27 capas, proyector multimodal MLP de dos capas y decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim de 64. Sobre esa base se aplica una sustitucion quirurgica con el operador `samba_m3` (`SAMBAM3Block`, familia `ssm`) en 18 de las 24 capas del decodificador, siguiendo un patron `hybrid_3_1`; las capas `[3, 7, 11, 15, 19, 23]` se conservan como anclas de atencion cuadratica. Se modifican y guardan los modulos `self_attn` de esas 18 capas y los layernorms entrenados del decodificador; la torre visual, el proyector, los MLP y los embeddings permanecen congelados.

El ajuste se realizo mediante destilacion de conocimiento desde el profesor original sobre `derek-thomas/ScienceQA`, en dos etapas (31 + 60 pasos, 91 en total) durante 120,7 segundos en una RTX 3090, con un pico de VRAM de 15.121 MB. La destilacion recupera el rendimiento perdido por la sustitucion: se parte de un 33,75 % de exactitud en zero-shot tras la cirugia y se llega al 56,88 % final (+23,13 puntos), con la perplejidad bajando de 3,23 a 2,54.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a respuesta a preguntas visuales sobre contenidos STEM.
- Razonamiento visual de un solo turno y conversaciones cortas en formato chat (incluye `chat_template.json`).
- Seleccion de opciones de respuesta en preguntas de ScienceQA (formato "Answer with the option letter").
- Procesamiento de imagenes mediante el preprocesador SigLIP incluido (`preprocessor_config.json`).
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Evaluacion comparativa de operadores SSM en VLMs: sirve como punto de referencia reproducible para medir cuanto rendimiento se pierde al sustituir atencion cuadratica por atencion local mas Mamba en un decodificador de 24 capas, con metricas ya publicadas sobre ScienceQA.
- Investigacion academica sobre destilacion de conocimiento: el repositorio incluye `training_metrics.json` y un manifiesto de cirugia que permiten reproducir el protocolo de dos etapas y comparar la recuperacion de exactitud (+23,13 puntos) frente a otros operadores del "zoo".
- Prototipado de asistentes educativos de ciencias: el modelo responde preguntas con imagen y opciones multiples en el dominio STEM, adecuado para demos de bajo coste en una unica GPU de consumo.
- Pruebas de eficiencia de memoria en el borde: el artefacto de pesos de 296,34 MB (5,74 veces menor que el base en FP16) permite experimentar con despliegues en dispositivos con VRAM limitada o en notebooks.
- Validacion de pipelines de carga personalizados: la API `load_surgeried_model` de NeuralOps y el formato `attention_only_fp16` sirven para probar flujos de carga de deltas quirurgicos sobre un modelo base congelado.
- Analisis de robustez de arquitecturas hibridas: permite estudiar como se comporta un patron `hybrid_3_1` con anclas cuadraticas cada cuatro capas frente a variantes totalmente SSM o totalmente cuadraticas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`), sobre ScienceQA, subconjunto STEM con imagenes, split de validacion:

| Metrica | Profesor (base) | Zero-shot tras cirugia | Final tras destilacion | Delta |
|---|---:|---:|---:|---:|
| Exactitud (%) | 63,75 | 33,75 | 56,88 | +23,13 |
| Perplejidad | 2,45 | 3,23 | 2,54 | -0,69 |

## Requisitos de hardware

- VRAM estimada para inferencia: el autor entreno en una RTX 3090 con un pico de 15.121 MB; para inferencia en FP16 el modelo base de 0,5B mas la torre SigLIP deberia caber holgadamente por debajo de 4 GB, aunque no se publica una cifra medida de inferencia.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4070, RTX 3090, A10, L4); el entrenamiento documentado se hizo en RTX 3090 de 24 GB.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 6-8 GB en FP16; no hay datos publicados de cuantizacion a 4 u 8 bits.
- Opciones de despliegue: la via documentada es la libreria `neuralops` (`neuralops.hub.load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato `attention_only_fp16` con manifiesto de cirugia no es un safetensors estandar cargable por transformers sin adaptador.
- Latencia y throughput: no disponibles. El unico dato temporal es el entrenamiento (120,7 s para 91 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-samba-m3-scienceqa` | ~0,5B (decodificador Qwen2) | No disponible | 56,88 % exactitud / 2,54 PPL en ScienceQA (validacion, subconjunto con imagenes) | MIT | Hugging Face, libreria `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5B | No disponible | 63,75 % exactitud / 2,45 PPL en el mismo split | No disponible en la informacion proporcionada | Hugging Face, transformers |
| Otros operadores del zoo NeuralOps | ~0,5B | No disponible | No disponible | MIT (proyecto NeuralOps) | Repositorio NeuralOps |

El checkpoint cirugizado sacrifica 6,87 puntos de exactitud frente a su profesor a cambio de reducir el artefacto de pesos un 82,6 %. No se dispone de datos de comparativas con otros VLMs de 0,5B ajenos al proyecto.

## Limitaciones y advertencias

- Evaluacion muy acotada: los unicos resultados publicados corresponden a un subconjunto de ScienceQA en validacion, no a un conjunto de pruebas amplio ni a tareas generales de vision-lenguaje.
- Las metricas del model-index estan marcadas como no verificadas (`verified: false`); son cifras declaradas por el autor.
- Solo ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion alto fuera del dominio STEM de ScienceQA, dado el ajuste especifico y el tamano reducido del decodificador.
- Perdida de rendimiento respecto al profesor (63,75 % frente a 56,88 %): no es un sustituto equivalente del modelo base.
- El artefacto no es un checkpoint completo: contiene solo los deltas de atencion y layernorms entrenados, y requiere el modelo base y la libreria `neuralops` para cargarse; no funciona con cargadores estandar de transformers, vLLM o llama.cpp.
- La longitud de contexto no esta documentada, lo que impide planificar casos de uso con entradas largas.
- Aunque la licencia es MIT, el modelo base y el dataset de entrenamiento tienen sus propias condiciones que conviene revisar antes de uso comercial.
- El autor publica la model card con el identificador `Hooshaai/llava-qwen-0.5b-samba-m3-scienceqa` en el ejemplo de codigo, distinto del ID del repositorio (`tahamajs/...`); hay que verificar cual es la ruta correcta antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-samba-m3-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador `samba_m3`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/samba_m3.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
