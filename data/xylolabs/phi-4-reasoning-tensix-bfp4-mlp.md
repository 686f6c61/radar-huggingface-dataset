# Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-Tensix-BFP4-MLP es una cuantizacion del modelo microsoft/Phi-4-reasoning realizada por Xylolabs especificamente para las NPU Tensix de Tenstorrent. El modelo base es un transformer denso de 14.659.507.200 parametros (aproximadamente 14,7 mil millones) orientado a razonamiento, desarrollado originalmente por Microsoft Research. Esta version mantiene la licencia MIT del modelo original y anade formatos de pesos optimizados para el hardware de Tenstorrent mediante tecnicas de block floating point (BFP).

La relevancia de esta ficha radica en que demuestra un caso practico de cuantizacion hardware-aware: las capas MLP se almacenan en bfloat4_b (4 bits por bloque), las capas de atencion en bfloat8_b (8 bits) y el resto en bf16. Segun la model card, esta configuracion alcanza una divergencia KL media de 0,015808 frente al modelo BF16 de referencia, evaluada sobre 14.528 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). El tamano empaquetado es de aproximadamente 11 GB, frente a los 39,3 GB del repositorio completo.

El modelo conserva las capacidades de razonamiento del Phi-4-reasoning original, incluyendo la generacion de un bloque de pensamiento (etiquetas think) antes de la respuesta final. Esta cuantizacion esta pensada para desarrolladores que despliegan inferencia sobre aceleradores Tenstorrent (Blackhole, Wormhole) mediante tt-metal y ttnn, aunque los pesos tambien pueden cargarse en frameworks convencionales como transformers para inspeccion o validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de microsoft/Phi-4-reasoning) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP en bfloat4_b), BFP8 (atencion en bfloat8_b), bf16 (resto); variantes bfp4 y bfp4-packed |
| Idiomas soportados | en (segun model card); evaluacion KL incluye texto en coreano |
| Licencia | MIT |
| Formato de pesos | safetensors (con formatos BFP embebidos y tiles Tensix en bfp4-packed) |

## Arquitectura y entrenamiento

El modelo base microsoft/Phi-4-reasoning es un transformer denso de aproximadamente 14,7 mil millones de parametros. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; estos datos deben consultarse en la model card del modelo original de Microsoft. La innovacion principal de esta version de Xylolabs no reside en el entrenamiento sino en la cuantizacion: aplica block floating point con formato bfloat4_b en las matrices de las capas MLP y bfloat8_b en las capas de atencion, dejando el resto en bf16.

La cuantizacion se realiza mediante la herramienta tensix-bfp-gptq (v0.1.0, Apache-2.0), que genera dos carpetas: bfp4/ (valores cuantizados en formato grid) y bfp4-packed/ (los mismos valores almacenados como bytes de tiles Tensix). Segun la model card, ambas carpetas producen valores identicos tensor a tensor hasta el signo del cero (-0.0 se carga como +0.0), por lo que las metricas de precision de bfp4/ aplican a bfp4-packed/. El flujo incluye scripts pack_tensix.py y verify_grid.py para empaquetar y verificar los pesos contra el hardware.

## Capacidades

- Generacion de texto con razonamiento multi-paso: el modelo emite un bloque de pensamiento (etiquetas think) antes de la respuesta final, segun indica la model card.
- Razonamiento matematico y logico heredado del modelo base Phi-4-reasoning.
- Generacion de codigo (capacidad del modelo base, no verificada especificamente en esta cuantizacion).
- Conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Capacidades multilingues: la model card declara solo ingles, aunque la evaluacion KL incluye texto en coreano.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada (aunque el modo de pensamiento es un prerequisito).

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Cargar los pesos bfp4-packed/ en NPU Tensix (Blackhole o Wormhole) mediante ttnn para inferencia de razonamiento con huella de memoria reducida (unos 11 GB empaquetados frente a 39,3 GB del repo completo).
- Investigacion en cuantizacion hardware-aware: usar el par bfp4/ y bfp4-packed/ como referencia para estudiar el impacto del block floating point en la calidad de un modelo de razonamiento, con la metrica KL ya publicada (0,015808).
- Razonamiento asistido en entornos con memoria limitada: el formato BFP4 reduce el peso de las capas MLP, permitiendo ejecutar un modelo de 14,7B en dispositivos con menos memoria que la requerida por BF16.
- Validacion de pipelines de cuantizacion: los scripts pack_tensix.py y verify_grid.py permiten verificar la integridad tensor a tensor de los pesos empaquetados, util en CI/CD de despliegues de modelos.
- Analisis de divergencia KL en produccion: usar los datos de KL sobre WikiText-2 y Wikipedia en coreano como referencia para decidir si la cuantizacion es aceptable en una aplicacion concreta.
- Prototipado de razonamiento con transformers: cargar la carpeta bfp4/ en AutoModelForCausalLM con dtype bfloat16 para pruebas rapidas en GPU antes de portar a Tensix.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 (bfp4/) | 0,015808 |
| Posiciones evaluadas para KL | 14.528 |
| Corpus de evaluacion KL | WikiText-2 test (ingles) + Wikipedia en coreano |
| Tamano empaquetado bfp4/ | 11,034 GB |
| Tamano empaquetado bfp4-packed/ | 11,042 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a BENCHMARKS.md para comparaciones completas con modelos rivales, pero su contenido no se ha proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 39,3 GB y la variante cuantizada empaquetada unos 11 GB, lo que sugiere que la inferencia BF16 del modelo base requiere del orden de 30 GB o mas.
- GPU recomendadas: no especificadas en la informacion proporcionada. Por tamano, el modelo BF16 encaja en A100 40/80 GB, H100 y L40S; en consumer GPU de 24 GB (RTX 4090) requeriria cuantizacion adicional no incluida en este repo.
- Hardware objetivo principal: NPU Tensix de Tenstorrent (tt-metal, ttnn, tt-forge), con formatos bfloat4_b y bfloat8_b.
- Opciones de despliegue: ttnn sobre dispositivo Tensix (flujo principal); transformers con dtype bfloat16 para carga e inspeccion; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP | 14,66B | no disponible | MIT | safetensors BFP4/BFP8, Tensix | Cuantizacion hardware-aware, KL 0,015808 |
| microsoft/Phi-4-reasoning | ~14,7B | no disponible | MIT | safetensors BF16 | Modelo base original, sin cuantizar |
| Otras cuantizaciones de Phi-4-reasoning (GPTQ, AWQ, GGUF) | ~14,7B | no disponible | MIT (heredada) | multiples | No disponibles en la informacion proporcionada |

La comparativa se limita al modelo base y a la propia cuantizacion; no se dispone de datos de rendimiento de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: la model card declara solo ingles; el uso en castellano no esta validado y puede degradar la calidad.
- Riesgo de alucinacion: inherente al modelo base Phi-4-reasoning; la cuantizacion BFP4 anade una divergencia KL de 0,015808 que puede amplificar errores en tareas sensibles.
- La cuantizacion esta optimizada para Tensix; su uso en GPU convencional no aprovecha los formatos BFP y puede requerir conversion.
- El modo de pensamiento (etiquetas think) incrementa el consumo de tokens y la latencia; debe gestionarse en produccion.
- Licencia MIT permite uso comercial, pero se debe conservar el aviso de cambios (NOTICE) y respetar la licencia Apache-2.0 de los scripts pack_tensix.py y verify_grid.py.
- No se han publicado benchmarks de tareas en la informacion disponible; la idoneidad para produccion debe validarse con evaluaciones propias.
- El repositorio incluye dos carpetas con pesos duplicados (bfp4/ y bfp4-packed/), lo que infla el tamano de descarga si no se selecciona una sola.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
