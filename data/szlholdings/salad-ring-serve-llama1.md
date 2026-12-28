# SZLHOLDINGS/salad-ring-serve-llama1

## Resumen

`salad-ring-serve-llama1` es un adaptador PEFT publicado por SZLHOLDINGS sobre el modelo base `unsloth/Llama-3.2-1B-Instruct`, de 1.000 millones de parametros y arquitectura transformer densa. El repositorio tiene un tamano aproximado de 0,7 GB e incluye el adaptador y el tokenizador en subcarpetas (`final/`, `checkpoint-25/` a `checkpoint-200/`), no en la raiz del repositorio. La model card lo describe como un artefacto historico ya superado por la linea frontier actual de la organizacion.

El interes practico es limitado pero tecnico: sirve como ejemplo de un adaptador LoRA/PEFT utilitario sobre Llama 3.2 1B Instruct, con licencia Llama 3.2 y verificado por el autor en CPU el 8 de diciembre de 2026. En el momento de la auditoria del 6 de diciembre de 2026 contaba con 0 descargas y 41 archivos de pesos distribuidos en 118 archivos del repositorio, lo que apunta a un artefacto de uso interno y trazabilidad (lineage), no a un modelo de proposito general.

No se publican datos sobre el dataset de entrenamiento, el rango o los modulos objetivo del adaptador, ni resultados de evaluacion. La model card incluye una nota de carga adicional que menciona `Qwen/Qwen3.5-9B` como base, pero el campo `base_model` verificado y la linea de provenance es `unsloth/Llama-3.2-1B-Instruct`; conviene verificarlo en `adapter_config.json` antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer denso Llama 3.2 1B Instruct |
| Parametros totales | 1.000 millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens en el modelo base Llama 3.2 1B Instruct (el adaptador no modifica la ventana de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (heredan en teoria las 8 lenguas oficiales de Llama 3.2: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 |
| Formato de pesos | Safetensors (PEFT) |
| Libreria | peft |
| Tamano del repositorio | 0,7 GB |
| Subcarpetas con adaptador | `final/`, `checkpoint-25/`, `checkpoint-50/`, `checkpoint-75/`, `checkpoint-100/`, `checkpoint-125/`, `checkpoint-150/`, `checkpoint-175/`, `checkpoint-200/` y una adicional |
| Modelo base | unsloth/Llama-3.2-1B-Instruct |

## Arquitectura y entrenamiento

El modelo no es un entrenamiento completo, sino un adaptador PEFT que se superpone en tiempo de carga al modelo base `unsloth/Llama-3.2-1B-Instruct`. El modelo base es un transformer decoder-only denso de 1.000 millones de parametros, con tokenizador BPE de 128.256 entradas, una ventana de contexto declarada por Meta de 131.072 tokens y una capa de embeddings compartida con la de salida. Al ser un adaptador tipo LoRA, los pesos del modelo base permanecen congelados y solo se entrenan matrices de bajo rango en un subconjunto de proyecciones; no se modifican la arquitectura, el tokenizador ni la longitud de contexto.

No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion del corpus, el rango del adaptador, los modulos objetivo, la tasa de aprendizaje ni si se aplico RLHF o DPO. La model card unicamente documenta una verificacion de ejecucion en CPU el 8 de diciembre de 2026, un escaneo de secretos sin hallazgos sobre el texto y el historial de git, y una auditoria de modelos de la casa el 6 de diciembre de 2026. Los checkpoints en directorios (`checkpoint-25/` hasta `checkpoint-200/`) sugieren un entrenamiento inferior a 200 pasos de optimizacion, pero no se especifican hiperparametros. El estado declarado es de artefacto historico superado, sin evidencia de un proceso de destilacion, decodificacion especulativa ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto autoregresiva en modo instruccion, heredada de Llama 3.2 1B Instruct (formato de chat con roles `system`, `user` y `assistant`).
- Razonamiento basico y respuesta a preguntas de corta longitud, adecuada para modelos de 1B.
- Generacion y asistencia con codigo a nivel elemental, limitada por el tamano del modelo base.
- Capacidad multilingue teorica de 8 idiomas oficiales de Llama 3.2, aunque con calidad reducida en comparacion con modelos de mayor tamano.
- No se documenta soporte verificado de tool calling ni de function calling; el modelo base Llama 3.2 soporta la sintaxis de llamada a herramientas, pero el adaptador no aporta evidencia de conservar ni mejorar esta capacidad.
- No se documenta soporte de agentes, razonamiento multi-paso, modo de pensamiento ni capacidades de vision o audio.
- Carga via PEFT con `PeftModel.from_pretrained` especificando el subfolder correcto (`final/` o alguno de los `checkpoint-*`).

## Casos de uso

- Pruebas de integracion de PEFT en pipelines propios: el adaptador sirve para validar la carga de un LoRA desde una subcarpeta (`subfolder="final"`) en transformers y peft sobre Llama 3.2 1B Instruct, util como prueba de humo en CI.
- Reproduccion academica de un adaptador de casa: permite reproducir el quickstart documentado en la model card en CPU, emulando el recibo del 8 de diciembre de 2026, para comparar el comportamiento de un adaptador pequeno frente al modelo base sin adaptador.
- Base para experimentos de fine-tuning incremental: los checkpoints `checkpoint-25/` a `checkpoint-200/` permiten analizar el efecto del numero de pasos sobre una tarea concreta, algo util para investigar la dinamica de entrenamiento de LoRA en modelos de 1B.
- Onboarding de herramientas de gobernanza de modelos: al estar documentado con auditorias, escaneos de secretos y trazabilidad de lineage, puede usarse como ejemplo de ficha de gobernanza interna en procesos de registro de artefactos.
- Inferencia de bajo coste en CPU o en GPU de consumo: el modelo base de 1B cabe en memoria de 4 a 8 GB en bfloat16 y permite ejecutar pruebas locales sin GPU de datacenter, aunque el adaptador no garantiza una mejora funcional.
- Comparativa de adaptadores sobre el mismo modelo base: puede contrastarse con otros adaptadores publicados por SZLHOLDINGS o por terceros sobre Llama 3.2 1B Instruct para estudiar efectos de diferentes datasets o hiperparametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mediciones de MMLU, HumanEval, GSM8K, MT-Bench ni otras, ni tampoco datos de evaluacion del adaptador frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Llama 3.2 1B Instruct en bfloat16 ocupa aproximadamente 2,2 GB de pesos, mas el adaptador PEFT (unas decenas o centenas de MB segun los checkpoints); con KV cache y activaciones, entre 4 y 6 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con 8 GB o mas, como RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A10G, L4, A100 o H100. Para despliegues en produccion, vLLM o TGI sobre A10G/L4 son suficientes.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas; el quickstart documentado por el autor se ejecuto incluso en CPU.
- Opciones de despliegue: transformers con peft para cargar el adaptador; vLLM o TGI exigirian fusionar el adaptador al modelo base (por ejemplo con `merge_and_unload` de PEFT) antes de servir; llama.cpp y Ollama requieren exportar a GGUF con el adaptador fusionado.
- Latencia y throughput: no disponibles. El autor solo documenta una generacion en CPU sin metricas de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| salad-ring-serve-llama1 | 1B (modelo base) + adaptador PEFT | 131.072 tokens (heredado) | llama3.2 | Repositorio Hugging Face, 0 descargas en auditoria | Adaptador interno, estado historico |
| Llama 3.2 1B Instruct | 1.000 millones | 131.072 tokens | llama3.2 | Hugging Face | Modelo base original de Meta |
| unsloth/Llama-3.2-1B-Instruct | 1.000 millones | 131.072 tokens | llama3.2 | Hugging Face | Modelo base que sirve de punto de partida al adaptador |
| Qwen2.5 1.5B Instruct | 1.540 millones | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de licencia permisiva, contexto menor |
| Gemma 2 2B Instruct | 2.600 millones | 8.192 tokens | Gemma Terms | Hugging Face | Alternativa de Google, contexto muy corto |

Los datos de rendimiento de los modelos comparados no aparecen en la informacion proporcionada, por lo que no se puede establecer una jerarquia cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; los modelos Llama 3.2 han mostrado sesgos de genero, etnia y religion en evaluaciones independientes, aunque el adaptador no aporta detalles sobre datos de entrenamiento.
- Riesgo de alucinacion: elevado por el tamano del modelo base (1B) y por la ausencia de evaluacion; no se ha publicado tasa de alucinacion ni pruebas de grounding.
- Limitaciones de contexto o idioma: la ventana de contexto del modelo base es de 131.072 tokens, pero con 1.000 millones de parametros la recuperacion efectiva en ventanas largas suele ser baja; los idiomas soportados no estan certificados en el adaptador y el rendimiento multilingue con 1B es limitado.
- Restricciones de licencia: la licencia Llama 3.2 permite uso comercial bajo la Llama 3.2 Community License, con umbral de 700 millones de usuarios mensuales para solicitar licencia adicional de Meta y con obligaciones de atribucion; el adaptador hereda esas condiciones.
- Inconsistencia en la documentacion: la seccion "How to load this adapter (added 2026-12-21)" propone `Qwen/Qwen3.5-9B` como modelo base alternativo, mientras que la provenance oficial indica `unsloth/Llama-3.2-1B-Instruct`; debe comprobarse `adapter_config.json` antes de cargar.
- Subcarpetas obligatorias: intentar cargar sobre la raiz del repositorio falla; hay que indicar `subfolder="final"` o alguno de los `checkpoint-*`.
- Estado historico: la model card marca el artefacto como "historical/superseded frontier artifact", por lo que no se recomienda para nuevos despliegues de produccion y no debe asumirse soporte o mantenimiento continuo.
- Cero descargas en auditoria y ausencia de documentacion de datasets o hiperparametros reducen la reproducibilidad tecnica fuera del entorno interno de SZLHOLDINGS.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-ring-serve-llama1
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Modelo original Llama 3.2 1B Instruct: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Logs y auditorias referenciadas: https://huggingface.co/SZLHOLDINGS/wave-logs
- Organizacion en GitHub: https://github.com/szl-holdings
- Libreria PEFT: https://huggingface.co/docs/peft
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
