# yusufpapurcu/Bilge-9B-base-mlx-8bit

## Resumen

Bilge-9B-base-mlx-8bit es una cuantizacion de 8 bits en formato MLX del modelo base BILGEM-AI/Bilge-9B-base, desarrollado originalmente por TUBITAK BILGEM (Turquia). Esta version concreta es una conversion independiente de terceros realizada por el usuario yusufpapurcu, no respaldada oficialmente por TUBITAK, y esta pensada para ejecutar el modelo en hardware Apple Silicon mediante la libreria mlx-lm. El modelo base emplea la arquitectura Qwen3ForCausalLM con aproximadamente 9.031 millones de parametros.

Se trata de un modelo base preentrenado, no de un modelo ajustado para instrucciones ni para chat, por lo que su uso natural es la continuacion de texto y el ajuste fino posterior (fine-tuning) por parte del desarrollador. Los idiomas declarados son turco (tr) e ingles (en). La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de ~9B en equipos con memoria unificada de Apple, algo que la version original en safetensors en precision completa no permite con tanta facilidad.

La cuantizacion reduce el peso a aproximadamente 8.500 bits por peso (8 bits con group_size 64 en modo affine), lo que baja el tamano del repositorio a unos 9,6 GB. La licencia es la Bilge Community License Agreement (bilge-community-1.0), una licencia propia de TUBITAK con condiciones que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM) |
| Parametros totales | 9.031.693.312 (~9,03B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine, 8 bits, group_size 64 (~8.500 bits/peso) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (Bilge Community License Agreement) |
| Formato de pesos | safetensors en formato MLX (cuantizacion affine) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3ForCausalLM, un transformer decoder-only clasico de la familia Qwen3. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; al ser un modelo base preentrenado, cabe esperar que no haya pasado por ajuste por preferencias, pero esto no se confirma en la documentacion proporcionada. Tampoco se especifican innovaciones tecnicas particulares mas alla de las propias de la arquitectura Qwen3.

La contribucion de esta version concreta es la cuantizacion: se aplico cuantizacion affine de 8 bits con group_size 64 mediante mlx-lm 0.32.2 sobre mlx 0.32.5, con el comando `mlx_lm.convert --hf-path BILGEM-AI/Bilge-9B-base -q --q-bits 8 --q-group-size 64 --q-mode affine`. El resultado es un conjunto de pesos MLX que ocupa unos 9,6 GB en el repositorio, lo que permite la inferencia en equipos Apple Silicon con memoria unificada suficiente.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto (modelo base, sin ajuste de instrucciones).
- Razonamiento y conocimiento general derivado del preentrenamiento, sin modo de pensamiento explicito documentado.
- Capacidad multilingue limitada a turco e ingles segun la model card.
- Punto de partida para ajuste fino (fine-tuning) supervisado o con preferencias por parte del desarrollador.
- No se documenta soporte de tool calling ni function calling nativo en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso especifico.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Continuacion de texto en turco e ingles: el modelo puede completar fragmentos y generar texto coherente en ambos idiomas, adecuado para tareas de redaccion asistida donde no se requiera seguir instrucciones estrictas.
- Base para ajuste fino supervisado: al ser un modelo base, es un punto de partida razonable para entrenar un modelo de chat o de dominio especifico con datos propios en turco, aprovechando su tamano de ~9B.
- Prototipado en Apple Silicon: gracias a la cuantizacion MLX de 8 bits, permite experimentar con un modelo de ~9B en Macs con memoria unificada, sin necesidad de GPUs dedicadas.
- Generacion de datos sinteticos en turco: puede emplearse para producir corpus de texto en turco que luego alimenten otros pipelines de entrenamiento o evaluacion.
- Investigacion en eficiencia de cuantizacion: sirve para comparar la calidad de la cuantizacion MLX de 8 bits frente al modelo original en precision completa en tareas de perplejidad y generacion.
- Educacion y demostraciones: util para mostrar el funcionamiento de un LLM de ~9B en local sobre hardware de consumo Apple, con fines docentes o de divulgacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa unos 9,6 GB; se recomienda al menos 12-16 GB de memoria unificada para inferencia comoda con contexto moderado.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4 y superiores); no es un formato para GPUs NVIDIA o AMD.
- Cabe en hardware de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (por ejemplo, Mac con 16 GB o mas).
- Opciones de despliegue: mlx-lm (libreria principal documentada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-base-mlx-8bit (esta ficha) | ~9,03B | no disponible | MLX 8-bit | bilge-community-1.0 | Hugging Face |
| BILGEM-AI/Bilge-9B-base (original) | ~9,03B | no disponible | safetensors | bilge-community-1.0 | Hugging Face |
| Qwen3 (familia base, referencia arquitectonica) | variable | no disponible | safetensors/GGUF | segun variante | Hugging Face |

La comparacion con alternativas de la misma categoria no puede completarse con datos de rendimiento porque no se han publicado benchmarks en la informacion disponible. La diferencia principal frente al modelo original es el formato (MLX cuantizado frente a safetensors) y el menor peso en disco, a costa de una posible perdida de calidad por la cuantizacion.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat: no sigue instrucciones de forma fiable y puede requerir prompts de continuacion de texto.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos de evaluacion que lo cuantifiquen.
- Cobertura limitada a turco e ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- La licencia bilge-community-1.0 es una licencia propia con condiciones especificas; es imprescindible revisar LICENSE, NOTICE y TRADEMARK.md antes de cualquier uso comercial o redistribucion.
- Esta version es una conversion no oficial de terceros y no cuenta con el respaldo de TUBITAK ni de TUBITAK BILGEM.
- La cuantizacion de 8 bits puede degradar ligeramente la calidad respecto al modelo original en precision completa.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA sin reconversion.
- No se dispone de informacion sobre sesgos especificos, longitud de contexto ni composicion del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yusufpapurcu/Bilge-9B-base-mlx-8bit
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Documentacion de MLX: https://ml-explore.github.io/mlx/
