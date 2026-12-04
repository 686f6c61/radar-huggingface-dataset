# Truthseeker87/solarhive-e4b-gguf

## Resumen

SolarHive E4B GGUF es un ajuste fino de google/gemma-4-E4B-it, desarrollado por Truthseeker87 para el Gemma 4 Good Hackathon (Google DeepMind × Kaggle). El modelo se presenta como un asesor energetico conversacional para microredes solares comunitarias: ayuda a barrios residenciales a optimizar colectivamente generacion solar distribuida y almacenamiento en baterias compartidas mediante dialogo natural, inspeccion visual y llamadas a APIs de datos en vivo (meteorologia, red electrica, PVWatts).

Tecnicamente es un artefacto de despliegue en el borde: un GGUF Q4_K_M de 5,34 GB que se combina con un proyector multimodal de 992 MB (vision SigLIP + audio Conformer) para un total de 6,3 GB. El modelo base es un transformer denso con PLE (per-layer embeddings) de 8B parametros totales y 4,5B efectivos, ajustado mediante LoRA con Unsloth sobre 1.727 ejemplos de un dataset propio multimodal (aunque el entrenamiento fue solo de texto). La relevancia practica reside en que cabe y funciona en una CPU de portatil de 16 GB sin GPU, manteniendo los prompts en el dispositivo.

La licencia es MIT para los archivos SolarHive, mientras que el modelo base Gemma 4 se distribuye bajo Apache 2.0 segun la model card. El modelo solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso + PLE (per-layer embeddings); vision SigLIP (~150M) y audio Conformer en el proyector |
| Parametros totales | 7.518.069.290 (8B nominales; 4,5B efectivos segun model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona pruebas a 4K de contexto) |
| Tipos de cuantizacion | Q4_K_M estandar con Q6_K en el tensor PLE; BF16 en el proyector multimodal |
| Idiomas soportados | en |
| Licencia | MIT (archivos SolarHive) / Apache 2.0 (modelo base Gemma 4) |
| Formato de pesos | GGUF (texto) y GGUF BF16 (mmproj) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B-it es un transformer denso con una innovacion de embeddings por capa (PLE): el tensor `per_layer_token_embd.weight [10752, 262144]` concentra 2,82B parametros y es el mayor tensor individual del modelo. Esto explica la diferencia entre los 8B totales y los 4,5B efectivos en computo. El ajuste fino se realizo con LoRA en BF16 mediante Unsloth sobre 1.727 ejemplos del dataset `Truthseeker87/solarhive-community-solar-multimodal`, con una loss convergida de 0,9218 y un tiempo de entrenamiento de 420 segundos en una RTX PRO 6000 Blackwell. El entrenamiento fue exclusivamente de texto; las capacidades de vision y audio provienen del codificador base de Gemma 4, empaquetado sin modificar en el fichero `mmproj-solarhive-e4b-BF16.gguf` (658 tensores SigLIP + 751 tensores Conformer).

La cuantizacion se genero con la receta estandar Q4_K_M de llama.cpp desde los safetensors fusionados. La model card documenta una receta de reproducibilidad para hardware de 16 GB de RAM: dado que el buffer intermedio float32 del tensor PLE Q6_K requiere ~10,7 GB y provoca OOM en `llama-quantize`, se puede forzar ese tensor a Q4_0 con `--tensor-type per_layer_token_embd.weight=q4_0`. El repositorio incluye dos copias identicas del GGUF bajo nombres distintos (`solarhive-e4b-q4_k_m.gguf` y `solarhive-e4b-q4_k_m-standard.gguf`) con sus respectivos Modelfile para Ollama.

## Capacidades

- Generacion de texto conversacional orientada a asesoria energetica y sostenibilidad.
- Llamada nativa a funciones (function calling) con el protocolo de Gemma 4, incluyendo enrutamiento de herramientas para meteorologia, datos solares, red electrica y PVWatts.
- Vision por imagen mediante el proyector SigLIP (VQA sobre el codificador base, no ajustado por el LoRA).
- Entrada de audio mediante el codificador Conformer incluido en el mmproj.
- Razonamiento multi-paso para enrutamiento de herramientas (probes When2Call).
- Capacidades multilingues: solo ingles declarado.
- Despliegue local en CPU sin GPU, con prompts que permanecen en el dispositivo.

## Casos de uso

- Asesoria energetica para comunidades solares: el modelo gestiona conversaciones multi-turno sobre generacion distribuida y baterias compartidas, consultando APIs de datos en vivo mediante tool calling para dar recomendaciones contextualizadas.
- Enrutamiento de herramientas en asistentes de domotica energetica: el protocolo nativo de function calling permite decidir cuando invocar APIs de meteorologia, red o PVWatts, adecuado para pipelines de decision automatizados.
- Inspeccion visual de instalaciones fotovoltaicas: con el mmproj SigLIP, el modelo puede responder preguntas sobre imagenes de paneles o tejados en un portatil sin GPU, manteniendo la imagen en el dispositivo.
- Despliegue en el borde para privacidad: al ejecutarse en CPU de portatil (probado en Surface Pro 8 con i5-1135G7 y 16 GB), encaja en escenarios donde los prompts no pueden salir del dispositivo, aunque las herramientas consulten APIs en la nube.
- Prototipado rapido con Ollama: los Modelfile incluidos permiten `ollama create` sin editar rutas, util para demos y validacion de concepto en hackathons o entornos de investigacion.
- Educacion y concienciacion energetica: el modelo puede explicar conceptos de microredes solares y sostenibilidad en conversaciones guiadas, con entrada de audio para interaccion por voz.
- Integracion en asistentes de audio: el codificador Conformer del mmproj habilita consultas habladas sobre consumo o produccion solar en dispositivos de bajo consumo.

## Benchmarks y rendimiento

La model card reporta una unica ejecucion local, con prompts del propio proyecto (no held out) y sin fichero de resultados comprometido en el repositorio:

| Prueba | Resultado | Nota |
|---|---|---|
| Q&A | 5/5 registrado | no calificado |
| Enrutamiento de herramientas | 5/5 | prompts del proyecto |
| When2Call | 2/3 | prompts del proyecto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: minimo ~7 GB de RAM para el GGUF de texto a 4K de contexto; 6,3 GB de huella total sumando el mmproj.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizo en RTX PRO 6000 Blackwell, pero la inferencia esta validada en CPU.
- Cabe en GPU de consumo: si, aunque el caso documentado es CPU-only (Surface Pro 8, Intel i5-1135G7 @ 2,4 GHz, 16 GB RAM, Iris Xe sin usar).
- Opciones de despliegue: Ollama 0.21.0 con llama.cpp (`ggml-cpu-icelake.dll`, AVX2 + AVX512 + VNNI), llama-server con `--mmproj`, llama.cpp.
- Latencia y throughput: no disponibles; la model card no reporta metricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolarHive E4B GGUF | 8B totales / 4,5B efectivos | no disponible (probado a 4K) | texto, imagen, audio | MIT / Apache 2.0 (base) | GGUF en HF, Ollama |
| google/gemma-4-E4B-it (base) | 8B totales / 4,5B efectivos | no disponible | texto, imagen, audio | Apache 2.0 | HF, Kaggle |
| SolarHive 26B A4B LoRA | no disponible | no disponible | VQA multimodal completo | no disponible | LoRA en HF (inferencia en nube) |
| SolarHive E4B Ollama | 8B totales / 4,5B efectivos | no disponible | texto, imagen, audio | no disponible | safetensors fusionados en HF |

La comparativa se limita a variantes del mismo proyecto y al modelo base, ya que la informacion proporcionada no incluye datos de modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se declara soporte de otros idiomas.
- El ajuste fino fue solo de texto: las capacidades de vision y audio dependen del codificador base sin adaptar al dominio solar.
- Los resultados de benchmark son de una unica ejecucion con prompts del propio proyecto, no held out, y el fichero de resultados no esta comprometido; no deben interpretarse como evidencia robusta de rendimiento.
- Riesgo de alucinacion inherente a un modelo de 8B ajustado con solo 1.727 ejemplos; las recomendaciones energeticas deben validarse con las APIs de datos en vivo.
- Las llamadas a herramientas de meteorologia, red y PVWatts salen a APIs en la nube, por lo que la privacidad es solo parcial pese a la inferencia local.
- La licencia MIT cubre los archivos SolarHive, pero el uso del modelo base queda sujeto a los terminos de Gemma 4 (Apache 2.0 segun la model card); conviene verificar la pagina oficial de licencia de Google antes de uso comercial.
- El repositorio duplica el GGUF bajo dos nombres identicos, lo que infla el tamano del repo (16,3 GB) sin aportar variantes reales de cuantizacion.
- La cuantizacion Q4_K_M estandar puede fallar por OOM en maquinas de 16 GB al convertir el tensor PLE; se documenta una receta alternativa con Q4_0 para ese tensor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Truthseeker87/solarhive-e4b-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/Truthseeker87/solarhive-community-solar-multimodal
- Variante Ollama (safetensors fusionados): https://huggingface.co/Truthseeker87/solarhive-e4b-ollama
- Variante 26B A4B LoRA: https://huggingface.co/Truthseeker87/solarhive-26b-a4b-lora
- Modelo base en Kaggle: https://kaggle.com/models/google/gemma-4
- Model card oficial de Gemma 4: https://ai.google.dev/gemma/docs/core/model_card_4
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Blog de receta SFT de Vertex AI para Gemma 4: https://huggingface.co/blog/gemma4
- Unsloth: https://unsloth.ai
- Gemma 4 Good Hackathon: https://kaggle.com/competitions/gemma-4-good-hackathon
- Paper referenciado (arXiv:2504.18851): https://arxiv.org/abs/2504.18851
- Paper referenciado (arXiv:2211.17192): https://arxiv.org/abs/2211.17192
