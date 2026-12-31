# RockTheBoat/DataDecide-300M-OPRD-D54-C-50

## Resumen
DataDecide-300M-OPRD-D54-C-50 es un modelo experimental de language modeling de aproximadamente 371 millones de parametros desarrollado por RockTheBoat dentro de la iniciativa DataDecide de AI2 (Allen Institute for AI). Se trata de un fine-tune por destilacion de conocimiento (knowledge distillation) sobre allenai/DataDecide-dolma1_7-300M, un modelo base de 300M entrenado sobre el dataset Dolma 1.7. El modelo concreto corresponde a la ejecucion experimental "link06_c" y al checkpoint step 50 del proceso de destilacion.

El objetivo del modelo es explorar tecnicas de optimizacion del entrenamiento (denominadas OPRD en el nombre) aplicadas a modelos pequenos, evaluando mejoras en la perdida de negativa log-likelihood sobre el corpus held-out de Dolma. Segun la model card, la NLL final es de 2.3556066 frente a 2.3606719 del modelo de partida, una mejora marginal pero medible en la funcion objetivo.

Su relevancia es principalmente academica y de investigacion: es un modelo de 300M con arquitectura Llama, pesos en safetensors y utilidad para experimentos reproducibles sobre distillation y optimizacion de datos de entrenamiento. No esta pensado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama |
| Parametros totales | 371.491.840 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Llama convertida a partir del checkpoint de allenai/DataDecide-dolma1_7-300M. No se dispone de detalles adicionales sobre numero de capas, dimensiones internas, cabezas de atencion ni tamaño de contexto en la informacion proporcionada.

El entrenamiento consistio en una fase de knowledge distillation experimental partiendo del checkpoint step42500-seed-default del modelo DataDecide 300M, usando como teacher el checkpoint step45787-seed-default. Se empleo batch size 64 y un peak learning rate de 2e-05. El modelo final corresponde al paso 50 de la ejecucion identificada como link06_c, con resultados de NLL held-out sobre Dolma de 2.3556066 frente a 2.3606719 del modelo inicial. El codigo de entrenamiento esta disponible en el repositorio OPRD-Link de adamo1139.

## Capacidades
- Generacion de texto autoregresiva basica, heredada del modelo base DataDecide 300M.
- Razonamiento y comprension de lenguaje limitados por el tamano (300M) y por tratarse de un modelo base sin ajuste instructivo.
- Capacidad multilingue: no documentada; el corpus Dolma contiene textos en varios idiomas, pero no se especifican idiomas soportados oficialmente.
- Tool calling y function calling: no documentado; al ser un modelo base sin post-entrenamiento instructivo, no se espera soporte nativo.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso
- Investigacion en destilacion de conocimiento: sirve como referencia reproducible para estudiar el efecto de tecnicas OPRD sobre modelos de 300M y comparar con el modelo base allenai/DataDecide-dolma1_7-300M.
- Experimentos de scaling laws en modelos pequenos: al estar construido sobre DataDecide, puede integrarse en estudios de rendimiento frente a tamano de datos y pasos de entrenamiento.
- Evaluacion de perdida NLL en corpus Dolma: util como checkpoint de partida para medir mejoras de preprocesado o curricula de datos.
- Fine-tuning downstream academico: base para probar adaptaciones a tareas concretas (clasificacion, QA) manteniendo requisitos de footprint pequeno.
- Benchmarking de pipelines de conversion a arquitectura Llama: el modelo ya esta convertido a Llama, lo que facilita su carga en frameworks estandar.
- Reproduccion de experimentos de aprendizaje por batch y LR: la configuracion (batch 64, LR 2e-05) es documentada y replicable a partir del repo de codigo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible salvo el NLL held-out de Dolma:

| Metrica | Valor |
|---|---|
| NLL held-out Dolma (modelo final) | 2.3556066 |
| NLL held-out Dolma (modelo de partida) | 2.3606719 |
| Mejora | ~0.0050653 |

No hay datos de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 1.5 GB para pesos (371M x 4 bytes) mas overhead de activaciones.
- VRAM estimada en fp16/bf16: en torno a 0.75-1.0 GB para pesos mas overhead.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; modelos como Nvidia T4, L4, RTX 3060 o superiores son suficientes. A100 o H100 no son necesarios.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna.
- Opciones de despliegue: transformers con safetensors; conversiones a GGUF para llama.cpp u Ollama son posibles pero no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles; al ser un modelo de 300M se espera baja latencia en hardware consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DataDecide-300M-OPRD-D54-C-50 | 371M | no disponible | no disponible | Hugging Face (RockTheBoat) |
| allenai/DataDecide-dolma1_7-300M | ~300M | no disponible | no disponible | Hugging Face (allenai) |
| Modelos Llama 3.2 1B | ~1.24B | 128K tokens (segun familia Llama 3.2) | Licencia Llama 3.2 | Hugging Face |
| SmolLM2-360M | ~360M | 8K tokens (catalogo SmolLM2) | Apache 2.0 | Hugging Face |

Nota: los datos de contexto y licencia de los modelos comparables provienen de conocimiento general y no aparecen en la informacion proporcionada; el NLL no es directamente comparable entre modelos de distinta naturaleza.

## Limitaciones y advertencias
- Modelo base sin ajuste instructivo: no se espera calidad fiable en tareas conversacionales sin fine-tuning adicional.
- Tamano pequeno (371M): capacidad limitada para razonamiento complejo, codigo o tareas que requieran conocimiento extenso.
- Licencia no especificada en la informacion disponible: no se puede asumir uso comercial libre sin verificar la licencia del modelo base y del propio checkpoint.
- Idiomas soportados no documentados: el comportamiento en castellano u otros idiomas fuera del corpus Dolma no esta garantizado.
- Riesgo de alucinacion alto en contextos generativos por tratarse de un modelo base de 300M.
- Checkpoint de paso 50 de un proceso experimental: no es un modelo final de produccion; puede presentar inestabilidades.
- Nivel de documentacion escaso: contexto, cuantizaciones e hiperparametros completos no se detallan en la model card.
- Dependencia de la licencia y condiciones del modelo base allenai/DataDecide-dolma1_7-300M.

## Enlaces
- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D54-C-50
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento (repo OPRD-Link): https://github.com/adamo1139/OPRD-Link/tree/dca9246/olmicro
