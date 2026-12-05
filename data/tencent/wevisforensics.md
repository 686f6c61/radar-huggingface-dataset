# tencent/WeVisForensics

## Resumen

WeVisForensics es un sistema de deteccion de video generado por IA planteado como un agente que se auto-evoluciona. Lo desarrolla Tencent y se publica como un conjunto de cinco adaptadores LoRA sobre el modelo base Qwen3.5-4B. El problema que aborda es la deteccion forense de videos sinteticos omni-modales, es decir, videos donde la manipulacion puede afectar a la imagen, el audio, el texto en pantalla o la coherencia fisica y de sentido comun. En lugar de un clasificador binario unico, el sistema orquesta un agente investigador principal que coordina sub-agentes inspectores especializados.

La relevancia actual reside en el enfoque agentico y en el uso de tool calling y razonamiento multi-paso para la tarea forense. Cada inspector cubre una dimension concreta: apariencia visual, consistencia fisica, sentido comun, texto en pantalla (OCR) y perfil de voz. Los adaptadores se entrenaron con DTPO (una variante de optimizacion por preferencias o refuerzo descrita en el paper) sobre Qwen3.5-4B, con rango 64 y alpha 128 en BF16.

El repositorio pesa 1,3 GB y contiene los pesos LoRA mas las tarjetas de habilidades (`skill_card.json`) usadas en inferencia. La licencia es Apache 2.0 para los adaptadores y el codigo propio de Tencent, aunque los modelos de terceros para voz, hablante y OCR conservan sus propias licencias. El pipeline declarado es video-text-to-text y el unico idioma soportado segun la model card es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64, alpha 128) sobre transformer Qwen3.5-4B; sistema multi-agente con agente investigador e inspectores especializados |
| Parametros totales | No disponible (adaptadores LoRA sobre un base de 4B; el numero exacto de parametros del base Qwen3.5-4B no se detalla en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se publican en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (adaptadores y codigo de Tencent); modelos de terceros de voz, hablante y OCR con sus propias licencias |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

WeVisForensics no es un modelo unico sino un sistema compuesto por cinco adaptadores LoRA entrenados sobre Qwen3.5-4B. El adaptador principal, situado en la raiz del repositorio, actua como agente investigador y coordina a los sub-agentes inspectores: `visual_appearance`, `physical_consistency`, `common_sense` y `ocr_consistency`. La model card menciona ademas un inspector de contenido de habla y de perfil de voz dentro del diseno del sistema, aunque la tabla de adaptadores publicados recoge cuatro sub-directorios mas el principal. Todos los adaptadores usan rango 64 y alpha 128 en BF16.

El entrenamiento emplea DTPO, un metodo de optimizacion descrito en el paper arXiv:2611.21373, sobre el modelo base Qwen3.5-4B. El sistema incorpora capacidades de agente, uso de herramientas (tool use), razonamiento multi-paso y aprendizaje por refuerzo, segun los tags del repositorio. La inferencia se apoya en `skill_card.json`, que contiene las tarjetas de habilidades de los inspectores usadas en tiempo de ejecucion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los detalles completos del pipeline de RL, que habria que consultar en el paper.

## Capacidades

- Deteccion de video generado por IA mediante un flujo agentico multi-paso, no una simple clasificacion binaria.
- Analisis de apariencia visual del video a traves del inspector `visual_appearance`.
- Verificacion de consistencia fisica (movimiento, iluminacion, interacciones) con el inspector `physical_consistency`.
- Razonamiento de sentido comun sobre el contenido del video con el inspector `common_sense`.
- Extraccion y verificacion de texto en pantalla mediante OCR con el inspector `ocr_consistency`.
- Analisis de contenido de habla y perfil de voz dentro del diseno del sistema (audio-visual, omni-modal).
- Soporte de tool calling y uso de herramientas de terceros (modelos de voz, hablante y OCR).
- Orquestacion multi-agente: el investigador principal delega en sub-agentes especializados.
- Razonamiento multi-paso y comportamiento de agente auto-evolutivo segun el planteamiento del paper.
- Capacidad multimodal video-text-to-text (entrada de video, salida de texto).

## Casos de uso

- Moderacion de plataformas de video: el agente puede analizar piezas subidas por usuarios y emitir un veredicto forense razonado, combinando apariencia visual, coherencia fisica y texto en pantalla para reducir falsos positivos frente a un clasificador binario.
- Verificacion periodistica y fact-checking: un redactor puede pasar un video sospechoso al sistema y obtener un informe con las dimensiones analizadas (visual, fisica, sentido comun, OCR, voz) que justifique la conclusion.
- Investigacion academica en forense de medios sinteticos: los adaptadores y el codigo permiten reproducir el pipeline y comparar el enfoque agentico frente a detectores tradicionales.
- Analisis de deepfakes de voz y audio: el inspector de perfil de voz y el de contenido de habla permiten evaluar si la pista de audio es coherente con el hablante y el contexto.
- Deteccion de manipulacion de texto en pantalla: el inspector `ocr_consistency` sirve para identificar subtitulos, rotulos o marcas de agua generadas o alteradas por IA.
- Integracion en pipelines de confianza y seguridad (trust & safety): el sistema puede desplegarse con vLLM sirviendo los cinco adaptadores en un solo proceso y conectarse a un flujo de revision humana para casos limite.
- Prototipado en demo o Space: con al menos 24 GB de VRAM en una sola GPU se puede ejecutar el agente completo en proceso con Transformers, util para validar el enfoque antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card y los resultados de busqueda no incluyen tablas de metricas (por ejemplo, precision, recall o AUC en conjuntos de deteccion de video sintetico) ni comparaciones numericas con otros detectores. Para datos de evaluacion habria que consultar el paper arXiv:2611.21373.

## Requisitos de hardware

- VRAM estimada: el despliegue en proceso con Transformers requiere al menos 24 GB en una sola GPU, segun la model card.
- Multi-GPU: se pueden fusionar los cinco adaptadores en el modelo base y servir el modelo fusionado, lo que permite repartir la carga entre varias GPU.
- Single GPU con vLLM: se pueden servir los cinco adaptadores desde un unico proceso vLLM sin fusionar, con `GPU_MEMORY_UTILIZATION=0.66` como valor sugerido en el script `serve_lora.sh`.
- GPU recomendadas: no se especifican modelos concretos; por el requisito de 24 GB encajan tarjetas de gama alta de consumo como la RTX 4090 (24 GB) y profesionales como A100 o H100 para despliegues mayores.
- Cabe en GPU de consumo: si, al menos en una RTX 4090 con 24 GB para el modo Transformers en proceso.
- Opciones de despliegue: vLLM (multi-adaptador), Transformers en proceso, Gradio (demo y Space) y fusion de LoRA con `scripts/merge_lora.py`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable. Como referencia estructural, el sistema se apoya en Qwen3.5-4B como base, pero no se ofrecen metricas frente a otros detectores de video sintetico ni frente a otros sistemas agenticos.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| WeVisForensics (Tencent) | LoRA sobre base de 4B | No disponible | Apache 2.0 | Agente multi-especialista para forense de video |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigacion en forense de video generado por IA; no esta pensado para decisiones autonomas de alto impacto sobre personas.
- Idioma limitado al ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje: los informes forenses generados deben tratarse como indicios, no como veredictos definitivos.
- Sesgos potenciales del modelo base Qwen3.5-4B y de los modelos de terceros de voz, hablante y OCR, no evaluados en la informacion disponible.
- Dependencia de modelos de terceros para voz, hablante y OCR, cada uno con su propia licencia, lo que puede condicionar el uso comercial del sistema completo.
- No se documentan cuantizaciones ligeras (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de gama baja.
- La longitud de contexto no esta especificada, lo que dificulta planificar el analisis de videos largos.
- El sistema requiere orquestacion multi-agente y varios adaptadores, lo que anade complejidad operativa frente a un detector monolitico.
- No hay benchmarks publicados en la informacion disponible, por lo que la calidad real frente a alternativas no puede contrastarse numericamente.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeVisForensics
- Paper (arXiv): https://arxiv.org/abs/2611.21373
- Codigo (GitHub): https://github.com/Tencent/WeVisForensics
- Pagina del proyecto: https://tencent.github.io/WeVisForensics
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Sitio de Tencent: https://www.tencent.com/
