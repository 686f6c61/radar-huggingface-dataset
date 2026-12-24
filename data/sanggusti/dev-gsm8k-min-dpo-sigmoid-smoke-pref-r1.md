# sanggusti/dev-gsm8k-min-dpo-sigmoid-smoke-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-sigmoid-smoke-pref-r1` es un checkpoint experimental de ajuste fino por preferencias (variante DPO con funcion sigmoide, segun el nombre del run) sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario sanggusti como parte de un estudio de "preference tuning nativo" en el idioma `min` (minangkabau, una lengua regional de Indonesia), dentro de un conjunto de tags orientados a investigacion sobre lenguas de bajos recursos.

Se trata de un adaptador LoRA (r=16, alpha=32, dropout=0.05) entrenado sobre el modelo base, no de un modelo preentrenado desde cero. El repositorio tiene un tamano de 3.9 GB y esta etiquetado con licencia MIT. Por su naturaleza de run de desarrollo ("pilot/smoke run"), no cuenta con evaluaciones publicadas ni con la configuracion completa de entrenamiento registrada en el repositorio.

Su interes es fundamentalmente metodologico: sirve como artefacto reproducible de una linea de experimentos de ajuste por preferencias aplicado a un modelo conversacional pequeno (2B) en una lengua de bajos recursos. No debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B; tipo `qwen3_5_text`) con adaptador LoRA |
| Parametros totales | No disponible (modelo base de 2B segun su identificador; el adaptador no detalla conteo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/otras no publicadas) |
| Idiomas soportados | `min` (minangkabau) declarado en la model card; no disponibles en metadatos de la plataforma |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint se construye como un adaptador LoRA sobre `Qwen/Qwen3.5-2B`. Segun la model card, los hiperparametros del adaptador son: r=16, `lora_alpha`=32, `lora_dropout`=0.05 y modulos objetivo `['in_proj_z', 'o_proj', 'down_proj', 'in_proj_a', 'out_proj', 'v_proj', 'k_proj', 'in_proj_qkv', 'in_proj_b', 'up_proj', 'q_proj', 'gate_proj']`. La inclusion de proyecciones `in_proj_a`, `in_proj_b`, `in_proj_qkv` y `in_proj_z` indica que el adaptador cubre tambien las capas con componentes de tipo SSM/lineal presentes en la arquitectura Qwen3.5, ademas de las proyecciones de atencion y MLP habituales.

El metodo de ajuste es una variante de DPO con funcion sigmoide, segun el nombre del run ("dpo-sigmoid"), dentro de un estudio de "native preference tuning". No se registran en el repositorio los datos de entrenamiento ni el numero de tokens, la composicion del dataset o si hubo etapas adicionales de RLHF. La model card indica explicitamente que los datos de entrenamiento "not recorded in the repo for this run" y que el checkpoint esta sin evaluar.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Ajuste por preferencias orientado a respuestas alineadas en el idioma `min`.
- Razonamiento y matematicas: el nombre del run menciona `gsm8k`, lo que sugiere entrenamiento o evaluacion sobre problemas aritmeticos de ese benchmark; no hay evals publicadas que lo confirmen.
- Capacidades heredadas del modelo base Qwen3.5-2B (no verificadas en este checkpoint).
- Capacidad multilingue limitada al idioma declarado (`min`); no se declaran otros idiomas.

## Casos de uso

- Investigacion reproducible en ajuste por preferencias: el checkpoint sirve como referencia concreta de un run DPO sigmoide sobre un modelo de 2B en una lengua de bajos recursos, util para comparar funciones de perdida y configuraciones de LoRA en estudios academicos.
- Experimentos de alineacion en minangkabau: permite evaluar la calidad de respuestas en `min` tras el ajuste por preferencias, comparando frente al modelo base sin adaptador.
- Punto de partida para replicar pipelines: la configuracion de LoRA (r=16, alpha=32, modulos objetivo completos) puede reutilizarse como plantilla en nuevos runs sobre el mismo modelo base.
- Docencia y talleres de fine-tuning: al ser un run de tipo smoke, resulta adecuado como ejemplo didactico de entrenamiento de adaptadores LoRA con preferencias en entornos de pocos recursos.
- Analisis de artefactos de investigacion: util para estudiar como se documentan (o no) los runs, hiperparametros y evaluaciones en repositorios de Hugging Face.
- Base para ablaciones posteriores: serviria como condicion de control al comparar otras variantes del estudio (por ejemplo, DPO con otras funciones de perdida) sobre `Qwen/Qwen3.5-2B`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint esta sin evaluar ("No evals of this checkpoint found in `logs/` (unevaluated)").

## Requisitos de hardware

- El modelo base es de aproximadamente 2B parametros; los pesos del repositorio ocupan 3.9 GB en safetensors. Al tratarse de un adaptador LoRA sobre un base de 2B, la inferencia requiere cargar el modelo base completo mas el adaptador.
- VRAM estimada: en precision fp16/BF16, aproximadamente 4-5 GB solo para pesos, mas la cache KV. Alrededor de 8 GB es un margen comodo en consumer GPU.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090); en datacenter, A100, H100, L4 y similares son sobradamente suficientes.
- Cabe en consumer GPU de gama media; con cuantizacion 4-bit (si se generase GGUF, no publicado) cabria en 4-6 GB.
- Opciones de despliegue: transformers (libreria declarada), vLLM o TGI si se convierte/expande el adaptador; llama.cpp/Ollama no estan preparados para este checkpoint porque no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles; sin datos de evaluacion ni de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-dpo-sigmoid-smoke-pref-r1` | Base 2B + LoRA | No disponible | Sin evaluar | MIT | Publico en HF (93 descargas) |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B | No disponible | No disponible en la info | Segun su propia licencia | Publico en HF |
| Otros checkpoints del mismo estudio | No disponible | No disponible | Sin evaluar | MIT | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables dentro de la informacion proporcionada que permitan una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Checkpoint de desarrollo: "pilot/smoke run", no destinado a uso en produccion.
- Sin evaluacion: no hay resultados de benchmarks que respalden su calidad; no se puede comparar objetivamente su rendimiento.
- Datos de entrenamiento no registrados en el repositorio; imposible auditar la composicion del dataset ni posibles sesgos derivados de el.
- Hiperparametros incompletos: solo se documentan los del adaptador LoRA; no consta la configuracion del entrenamiento DPO (beta, epochs, LR, etc.).
- Idiomas: la model card declara `min`, pero los metadatos de la plataforma no especifican idiomas; la cobertura multilingue real no se conoce.
- Licencia MIT en el modelo publicado, pero cualquier uso debe ademas cumplir la licencia del base `Qwen/Qwen3.5-2B`, que no se detalla en la informacion disponible.
- Riesgo de alucinacion: no evaluado; en un checkpoint sin alineacion verificada es esperable un comportamiento inconsistente.
- El identificador de modelo menciona `gsm8k`, pero no hay evals que confirmen mejora en matematicas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-sigmoid-smoke-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
