# theluka2/xplainverse-qwen3vl-compressor-sft

## Resumen

XPlainVerse simple explanation compressor (SFT) es un adaptador LoRA supervisado (SFT) publicado por el usuario theluka2 sobre el modelo multimodal Qwen/Qwen3-VL-8B-Instruct. Su funcion es muy concreta: recibir un parrafo complejo y devolver una frase corta en lenguaje llano que resuma su significado. Aunque el modelo base es de vision-lenguaje, el adaptador se entrena y se usa en modo solo texto, sin imagen de entrada.

El adaptador forma parte del ecosistema XPlainVerse, un conjunto de datos y un reto asociado (paper en MRAC '26) orientado a la simplificacion de explicaciones. Este checkpoint SFT se presenta como paso previo al modelo desplegado, un adaptador entrenado con GRPO que el autor enlaza como version final. El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador en formato safetensors, no el modelo completo.

Es relevante para quienes necesiten un componente ligero de compresion o simplificacion de texto sobre una base de 8B ya conocida, con licencia Apache-2.0 para el adaptador. No obstante, la documentacion publicada es escasa: no hay datos de benchmarks, idiomas declarados ni detalles sobre el conjunto de entrenamiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3-VL-8B-Instruct |
| Parametros totales | no disponible (adaptador LoRA r=16, α=32; el modelo base tiene 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador); el modelo base usa licencia Qwen |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base Qwen3-VL-8B-Instruct |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre Qwen3-VL-8B-Instruct, un transformer multimodal de 8.000 millones de parametros. El entrenamiento es supervisado (SFT) y solo texto: cada ejemplo empareja un parrafo complejo (ground truth) con su frase simple (ground truth). El autor indica que se entreno durante 10.000 pasos y que los pares reales se omitieron porque, en las imagenes reales del dataset, el texto simple del organizador coincide con el complejo; por ello se usaron filas sinteticas de entrenamiento.

La inferencia no incluye imagen: el mensaje de usuario se compone de un prefijo de compresion seguido del texto complejo. El prefijo es el mismo que usa el modelo GRPO del autor. El pipeline de construccion de datos se realizo con el script `dataset/build_swift_jsonl_v2.py`. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en este checkpoint (el autor remite a la variante GRPO para la version desplegada).

## Capacidades

- Compresion y simplificacion de texto: transforma un parrafo complejo en una frase corta en lenguaje llano.
- Generacion de texto en modo solo texto, pese a estar montado sobre un modelo de vision-lenguaje.
- Reutilizacion de las capacidades del base Qwen3-VL-8B-Instruct cuando no se aplica el prefijo de compresion (no verificado en la informacion disponible).
- Soporte de tool calling y function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no declaradas.
- Capacidades especiales (vision, audio, modo thinking): no documentadas para el adaptador; el base es multimodal, pero el adaptador se entrena sin imagen.

## Casos de uso

- Resumen de documentacion tecnica para usuarios no expertos: dado un parrafo denso de manual o API, el adaptador devuelve una frase simple que puede mostrarse como ayuda contextual en interfaces de desarrollador.
- Accesibilidad cognitiva: simplificar avisos legales, medicos o administrativos antes de mostrarlos a lectores con dificultades de comprension, usando el parrafo original como entrada.
- Generacion de subtitulos o pies explicativos: comprimir descripciones largas en una sola linea para tarjetas, listados o feeds donde el espacio es limitado.
- Preprocesado en pipelines de RAG: reducir fragmentos recuperados a una frase llana antes de inyectarlos en el prompt de un modelo mayor, ahorrando tokens de contexto.
- Fichas de producto o catalogos: convertir descripciones tecnicas extensas en una frase comercial clara y uniforme.
- Moderacion y etiquetado: producir resumenes cortos y neutrales de textos largos para revision humana rapida en colas de anotacion.
- Educacion: adaptar explicaciones de material didactico a un registro mas sencillo para niveles iniciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,2 GB; el coste real lo determina el modelo base Qwen3-VL-8B-Instruct.
- Inferencia en bfloat16 del base: en torno a 16 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV; se recomienda GPU con 24 GB o mas.
- Cuantizacion del base a 8 bits: aproximadamente 8-9 GB de VRAM; a 4 bits: aproximadamente 5-6 GB, lo que permite ejecucion en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070 o RTX 4090.
- GPU de datacenter recomendadas para produccion: A100 40/80 GB, H100, L40S.
- Despliegue: transformers con PEFT (como muestra la model card), vLLM o TGI fusionando el adaptador en el base; llama.cpp u Ollama si se convierte el base a GGUF y se aplica el adaptador compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XPlainVerse compressor SFT (este) | LoRA sobre 8B | no disponible | Simplificacion texto a texto | Apache-2.0 (adaptador) | Hugging Face, 30 descargas |
| XPlainVerse compressor GRPO (mismo autor) | LoRA sobre 8B | no disponible | Version desplegada con RL | no disponible | Hugging Face |
| Qwen3-VL-8B-Instruct (base) | 8B | no disponible en esta ficha | Multimodal generalista | Licencia Qwen | Hugging Face, ampliamente usado |
| Modelos dedicados de simplificacion (p. ej. variantes T5/BART ajustadas) | 0,2-1B tipicamente | 512-1024 tokens | Simplificacion supervisada | variable | variable |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Documentacion muy escasa: sin benchmarks, sin idiomas declarados y sin detalles del dataset de entrenamiento.
- Entrenado con filas sinteticas porque los textos simples reales coincidian con los complejos; el ajuste puede no generalizar bien a dominios reales.
- Uso restringido en la practica al formato de prefijo de compresion; fuera de ese prompt su comportamiento no esta documentado.
- Riesgo de alucinacion y de perdida de matices al comprimir textos largos en una sola frase.
- No hay evidencia de soporte multilingue; se desconoce el comportamiento en castellano.
- La licencia Apache-2.0 cubre solo el adaptador; el modelo base Qwen3-VL-8B-Instruct se rige por la licencia Qwen, que debe revisarse para uso comercial.
- Sin garantias de produccion: 30 descargas y 0 likes indican poca validacion por la comunidad.
- El adaptador no procesa imagenes aunque el base sea multimodal; no debe esperarse vision en este checkpoint.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/theluka2/xplainverse-qwen3vl-compressor-sft
- Version GRPO desplegada: https://huggingface.co/theluka2/xplainverse-qwen3vl-compressor-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset XPlainVerse: https://huggingface.co/datasets/Abhijeet8901/XPlainVerse
- Paper (MRAC '26): https://doi.org/10.1145/3840474.3840547
- Codigo: https://github.com/TheLukaDragar/XPlainVerse-ACMChallenge
