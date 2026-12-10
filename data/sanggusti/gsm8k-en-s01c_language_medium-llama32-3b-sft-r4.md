# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r4

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r4` es un ajuste fino supervisado (SFT) del modelo base Llama 3.2 de 3.000 millones de parametros, publicado por el usuario sanggusti en Hugging Face. El nombre del repositorio sugiere que el entrenamiento se realizo sobre el conjunto de datos GSM8K (problemas aritmeticos de nivel escolar) en ingles, con una configuracion identificada como "s01c", "language_medium" y "r4", aunque no se documenta el significado de estas etiquetas.

El modelo se distribuye en formato safetensors con pesos en el repositorio de 6,5 GB y esta pensado para generacion de texto conversacional mediante la libreria transformers. Se trata de un artefacto de investigacion o experimentacion, no de un modelo de proposito general con documentacion de produccion: la model card es la plantilla autogenerada por Hugging Face y no incluye informacion sobre datos de entrenamiento, hiperparametros, licencia ni evaluacion.

Su relevancia es limitada y acotada al contexto de experimentacion: sirve como ejemplo de ajuste SFT sobre Llama 3.2 3B con el framework TRL, pero carece de la documentacion minima necesaria para evaluar su calidad, sus sesgos o su idoneidad para uso comercial. Cualquier evaluacion seria requiere probarlo directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 3B soporta 128.000 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior a 8 y 4 bits) |
| Idiomas soportados | no disponible (el nombre del repo indica entrenamiento en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B, un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y normalizacion RMSNorm, del que se han reutilizado los pesos como punto de partida. El ajuste se realizo mediante SFT con la libreria TRL, segun las etiquetas del repositorio, y el nombre del modelo apunta a un entrenamiento sobre GSM8K en ingles con una variante de configuracion "s01c_language_medium_r4".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, el uso de RLHF o DPO, la precision mixta empleada ni la duracion del entrenamiento. La model card no documenta ningun detalle del procedimiento, por lo que no es posible verificar la calidad ni la reproducibilidad del ajuste.

## Capacidades

- Generacion de texto conversacional en formato de chat (etiqueta `conversational`).
- Razonamiento aritmetico y resolucion de problemas de nivel escolar, presumiblemente reforzado por el ajuste sobre GSM8K (no verificado).
- Generacion de codigo basica, heredada del modelo base Llama 3.2 3B.
- Soporte de tool calling y function calling: no documentado en esta ficha; el modelo base lo soporta, pero el ajuste SFT puede haber degradado esta capacidad.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas; el ajuste parece orientado al ingles.
- Modo de razonamiento explicito (etiquetas think): no documentado.

## Casos de uso

- Experimentacion academica con SFT: el modelo sirve como referencia para reproducir o comparar pipelines de ajuste supervisado sobre Llama 3.2 3B con TRL, especialmente en tareas de razonamiento aritmetico.
- Evaluacion de tecnicas de ajuste sobre GSM8K: util para medir como un SFT pequeno afecta a la precision en problemas de matematicas de primaria frente al modelo base.
- Prototipado de asistentes conversacionales de bajo coste: al tener solo 3.200 millones de parametros, puede desplegarse en hardware modesto para pruebas internas de dialogo.
- Generacion de explicaciones paso a paso: el ajuste sobre GSM8K puede producir cadenas de razonamiento aritmetico, utiles como material didactico o para generar datos sinteticos de entrenamiento.
- Base para nuevos ajustes: al ser un checkpoint SFT, puede servir como punto de partida para fine-tuning adicional en dominios especificos.
- Investigacion sobre sesgos y alucinacion en modelos pequenos: permite estudiar como el SFT sobre un dataset acotado afecta al comportamiento general del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 8-9 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 4080 o RTX 3090 para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 (RTX 3060 Ti, RTX 3070, RTX 4060 Ti) y en 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (nativo), vLLM, TGI (text-generation-inference), llama.cpp y Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r4 | 3.212.749.824 | no disponible | no disponible | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3.090 millones | 32.768 tokens | Apache 2.0 | Hugging Face |
| google/gemma-2-2b-it | 2.610 millones | 8.192 tokens | Gemma Terms of Use | Hugging Face |

La comparativa es orientativa: el modelo ajustado no documenta contexto, licencia ni evaluacion, por lo que la comparacion con los modelos base solo puede hacerse a nivel de tamano y procedencia.

## Limitaciones y advertencias

- Model card autogenerada sin informacion sobre datos, hiperparametros ni evaluacion; imposible verificar la calidad del ajuste.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo base Llama 3.2.
- Riesgo de sobreajuste al dataset GSM8K: el ajuste puede degradar capacidades generales del modelo base (dialogo abierto, codigo, multilingue).
- Riesgo de alucinacion en razonamiento aritmetico fuera de distribucion.
- Idiomas no documentados; el nombre sugiere entrenamiento solo en ingles, con posible degradacion en castellano.
- Sin garantias de soporte de tool calling tras el SFT.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Fecha de creacion posterior a la fecha actual del conocimiento: la informacion puede estar incompleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r4
- Modelo base Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B
- Libreria TRL: https://github.com/huggingface/trl
- Paper de TRL y ajuste supervisado: https://arxiv.org/abs/1910.09700
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
