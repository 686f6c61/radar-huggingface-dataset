# s6113994-creator/Averia-Aegis-v1

## Resumen

Averia-Aegis-v1 es un ajuste fino (fine-tuning) del modelo DeepSeek-R1-Distill-Qwen-7B, distribuido en formato cuantizado de 4 bits por el usuario de Hugging Face s6113994-creator. Se trata de un modelo de generacion de texto de 7.615.616.512 parametros basado en la arquitectura Qwen2, entrenado mediante las librerias Unsloth y TRL sobre el checkpoint cuantizado `unsloth/DeepSeek-R1-Distill-Qwen-7B-bnb-4bit`.

El modelo hereda la naturaleza de razonamiento de la familia DeepSeek-R1 destilada sobre Qwen2-7B, lo que le confiere capacidad para tareas de razonamiento paso a paso, matematicas y generacion de codigo. Su relevancia practica radica en que es un ajuste ligero y desplegable en hardware de consumo, con licencia Apache 2.0 y compatible con el ecosistema transformers y text-generation-inference.

No obstante, la model card es minima: no documenta el dataset de ajuste, hiperparametros, ni evaluaciones. El modelo se publica sin descargas ni likes en el momento de la consulta, lo que sugiere un proyecto experimental o personal mas que un modelo de produccion contrastado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos base en 4 bits (bnb-4bit); repo de 15.2 GB |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar, sobre el que se ha aplicado un ajuste fino supervisado. El checkpoint de partida es la destilacion de DeepSeek-R1 sobre Qwen2-7B en cuantizacion de 4 bits (bitsandbytes), lo que implica que el modelo hereda tanto los sesgos de la destilacion como la perdida de precision asociada a la cuantizacion previa.

El ajuste se realizo con Unsloth y TRL, segun indica la model card, con un entrenamiento declarado como "2x mas rapido". No se especifican numero de tokens de entrenamiento, composicion del dataset, ni si hubo tecnicas de RLHF o DPO adicionales. Tampoco se documenta el proposito del ajuste ni el dominio de los datos utilizados, lo que limita la evaluacion de su comportamiento real.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento paso a paso heredado de la destilacion de DeepSeek-R1 (etiquetas think en el modelo base).
- Resolucion de problemas matematicos y de logica, segun las capacidades tipicas del modelo base.
- Generacion y asistencia en codigo, con soporte de lenguajes comunes.
- Compatibilidad con text-generation-inference y transformers.
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional en ingles para prototipos: el modelo puede gestionar dialogos multi-turno basicos gracias a su naturaleza conversacional y a su ventana de contexto heredada de Qwen2, aunque no se documenta la longitud exacta.
- Razonamiento matematico asistido: util para resolver problemas de algebra y aritmetica en entornos educativos o de prototipado, aprovechando la destilacion de DeepSeek-R1.
- Generacion de codigo en scripts y utilidades: puede integrarse en pipelines de desarrollo local para autocompletar o explicar fragmentos de codigo en ingles.
- Despliegue en hardware de consumo: al estar cuantizado en 4 bits y pesar 15.2 GB, es viable en GPU con 16-24 GB de VRAM para experimentacion personal.
- Base para nuevos ajustes finos: sirve como punto de partida para tareas especificas en ingles mediante LoRA o QLoRA con Unsloth.
- Evaluacion comparativa de destilaciones: util como referencia en estudios sobre el efecto de la cuantizacion 4-bit en modelos de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-10 GB en cuantizacion 4 bits (el repo ocupa 15.2 GB, pero la inferencia en 4 bits requiere menos memoria que el almacenamiento completo).
- GPU recomendadas: RTX 3090, RTX 4090, A10, L4 o superiores para inferencia comoda; A100/H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM (RTX 4060 Ti 16GB, RTX 4080, RTX 4090).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (con soporte Qwen2), llama.cpp y Ollama si se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Averia-Aegis-v1 | 7.6B | No disponible | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B | 7.6B | 32K (segun model card original) | MIT | Hugging Face |
| Qwen2.5-7B-Instruct | 7.6B | 128K | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7.2B | 32K | Apache 2.0 | Hugging Face |

El modelo se posiciona como una variante fina del primero, con menor documentacion y sin evaluaciones publicadas, por lo que su rendimiento relativo frente a los originales no puede establecerse con los datos disponibles.

## Limitaciones y advertencias

- La model card no documenta el dataset de ajuste ni el objetivo del fine-tuning, lo que impide conocer sesgos introducidos.
- Riesgo de alucinacion inherente a los modelos de 7B, agravado por la cuantizacion 4-bit del checkpoint base.
- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- La cuantizacion previa en 4 bits del modelo base puede degradar la precision en tareas de razonamiento y matematicas.
- No se documenta la longitud de contexto efectiva tras el ajuste.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de evaluaciones y de documentacion desaconseja su uso en produccion sin validacion previa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso o validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/s6113994-creator/Averia-Aegis-v1
- Modelo base: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Qwen-7B-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
