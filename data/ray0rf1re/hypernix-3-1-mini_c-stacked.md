# ray0rf1re/hyperNix-3.1-mini_c-stacked

## Resumen

hyperNix-3.1-mini_c-stacked es un modelo de lenguaje pequeno (SLM) de 81.027.584 parametros entrenado desde cero por el usuario ray0rf1re, publicado bajo licencia Apache 2.0 en Hugging Face. Se trata de una variante "stacked" del modelo base hyperNix-3.1-mini_c, en la que se ha duplicado la profundidad (depth stacking x2) y se ha extendido la longitud de contexto hasta 2048 tokens mediante escalado NTK de RoPE (theta = 418294), seguido de un ajuste breve de 10 pasos sobre secuencias de chat empaquetadas a 2048 tokens.

El modelo emplea una arquitectura transformer con 16 capas, dimension de modelo 512, 8 cabezas de atencion y 2 cabezas KV (GQA), con un vocabulario de 32.000 tokens. Utiliza la libreria propia `hypernix` (no es compatible directamente con transformers de Hugging Face) y un formato de prompt especifico `User: <texto>\nAssistant: <texto>`. Su relevancia radica en ser un ejemplo de modelo from-scratch de muy bajo coste computacional, orientado a experimentacion educativa y despliegue en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), depth-stacked x2 sobre hyperNix-3.1-mini_c |
| Parametros totales | 81.027.584 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (lm_head atado, no almacenado) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con 16 capas, d_model = 512, 8 cabezas de atencion y 2 cabezas KV (GQA), vocabulario de 32.000 tokens y RoPE con theta = 418294. El proceso de construccion parte del modelo base hyperNix-3.1-mini_c, al que se aplica depth stacking x2 (repeticion de capas) para duplicar la profundidad, y se extiende el contexto a 2048 tokens mediante escalado NTK de RoPE. Posteriormente se realiza un ajuste ("healing") de 10 pasos sobre secuencias de chat empaquetadas a 2048 tokens.

No se especifica el numero total de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El propio autor advierte que la calidad en contexto largo es limitada, ya que la extension de contexto procede del max_seq_len y rope_theta junto con el breve ajuste de healing, no de un entrenamiento extensivo a esa longitud. La libreria de inferencia es `hypernix` (clase `BrewerModel` con `BrewerConfig`), no estandar de Hugging Face.

## Capacidades

- Generacion de texto en formato de chat con el esquema `User: <texto>\nAssistant: <texto>` (EOS termina el turno).
- Razonamiento basico y conversacion multi-turno de corta longitud (hasta 2048 tokens).
- Capacidad multilingue: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo thinking: no disponibles.

## Casos de uso

- Experimentacion educativa con modelos from-scratch: permite estudiar el efecto del depth stacking y del escalado NTK de RoPE en un modelo de 81 M de parametros, cargandolo via `hypernix` y safetensors en una GPU de gama baja.
- Prototipado rapido de chatbots de dominio acotado: el formato de prompt `User:/Assistant:` y el contexto de 2048 tokens permiten construir dialogos sencillos para pruebas de concepto en entornos de desarrollo.
- Investigacion sobre tecnicas de extension de contexto: el modelo sirve como banco de pruebas para comparar el impacto de NTK scaling y healing runs frente al modelo base hyperNix-3.1-mini_c.
- Inferencia en dispositivos con recursos muy limitados: con 81 M de parametros y 0,3 GB de repo, es viable ejecutarlo en CPU o en GPUs consumer de gama entrada para tareas de generacion de texto corto.
- Generacion de datos sinteticos de bajo coste: puede emplearse para producir textos de entrenamiento o aumentacion de datasets en pipelines academicos donde el coste computacional es critico.
- Evaluacion comparativa de librerias de inferencia: al no usar transformers, permite probar la integracion de la libreria `hypernix` en pipelines propios y medir latencias en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en FP32 (81 M de parametros), inferior a 0,2 GB en FP16/BF16; cuantizaciones no documentadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: la libreria propia `hypernix` (`BrewerModel` + `BrewerConfig` + `safetensors.torch.load_file`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hyperNix-3.1-mini_c-stacked | 81 M | 2048 | Apache 2.0 | Hugging Face (libreria hypernix) |
| hyperNix-3.1-mini_c (base) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Hugging Face (transformers) |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Hugging Face (transformers) |

Los modelos comparables de la misma categoria (SLM sub-1B) suelen ofrecer soporte nativo en transformers, tokenizadores estandar y benchmarks publicados, mientras que hyperNix-3.1-mini_c-stacked depende de una libreria propia y carece de evaluaciones publicadas.

## Limitaciones y advertencias

- Calidad en contexto largo limitada: el propio autor advierte que la extension a 2048 tokens proviene de max_seq_len/rope_theta y un healing de solo 10 pasos, no de entrenamiento extensivo.
- Riesgo de alucinacion elevado por el tamano reducido (81 M de parametros) y la ausencia de datos de evaluacion.
- Sesgos conocidos: no disponibles; al ser un modelo from-scratch sin documentacion de dataset, no se puede evaluar su sesgo.
- Idiomas soportados no documentados; el formato de prompt esta en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de soporte en herramientas estandar supone un riesgo para produccion.
- Compatibilidad limitada: requiere la libreria `hypernix` y no es directamente cargable con transformers, vLLM, llama.cpp ni Ollama.
- `lm_head` atado y no almacenado: es necesario cargar con `strict=False` y asegurar el atado correcto.
- Modelo con muy pocas descargas (34) y sin likes: ecosistema y validacion comunitaria practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/ray0rf1re/hyperNix-3.1-mini_c-stacked
- Modelo base: https://huggingface.co/ray0rf1re/hyperNix-3.1-mini_c
- Space del autor (banner): https://huggingface.co/spaces/ray0rf1re/HyperNix
