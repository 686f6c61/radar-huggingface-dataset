# ThatGuyDayth/ConcordianGPT-tiny-novel

## Resumen

ConcordianGPT-tiny-novel es un modelo de lenguaje decoder-only de unos 4,05 millones de parametros entrenado desde cero por el desarrollador independiente ThatGuyDayth. Su particularidad es que todo el corpus de entrenamiento consiste en una unica novela de fantasia de aproximadamente 150.000 palabras titulada "Concordian of the Two Ends", escrita por el propio autor. El objetivo no es competir con modelos de proposito general, sino servir como proyecto educativo para recorrer el pipeline completo de entrenamiento de un LLM: tokenizacion BPE, preentrenamiento, ajuste supervisado (SFT) y optimizacion por RLHF.

La arquitectura es un Transformer decoder-only de 6 capas con una dimension de embedding de 192, 6 cabezas de atencion y una ventana de contexto de solo 128 tokens. Usa un tokenizador Byte-Level BPE propio de 2.000 tokens y se distribuye como pesos en safetensors dentro de un bundle de codigo PyTorch personalizado, con una variante ONNX disponible en un Space de Hugging Face para ejecucion en navegador.

Su relevancia actual es didactica y experimental: demuestra con un caso real y reproducible un proceso completo de RLHF con un modelo de recompensa de tipo escalar y optimizacion REINFORCE con linea base por grupo y restriccion KL exacta frente al ancla SFT. Con licencia MIT y 4 millones de parametros, resulta util para estudiar el comportamiento de un modelo de juguete sobre un dominio extremadamente estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (TinyGPT personalizado), `n_embd=192`, `n_head=6`, 6 capas |
| Parametros totales | 4.052.052 (~4,05 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (`block_size=128`) |
| Tipos de cuantizacion | no disponible (se menciona una version ONNX en un Space, sin detalles de cuantizacion) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, con bundle de codigo PyTorch personalizado (`tinygpt_model.py`); variante ONNX en Space |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only de 6 capas con dimension de embedding 192, 6 cabezas de atencion y ventana de contexto de 128 tokens. El tokenizador es un Byte-Level BPE entrenado especificamente para el corpus, con un vocabulario de 2.000 tokens, al que se anadieron 4 tokens especiales de chat: `<|pad|>`, `<|user|>`, `<|assistant|>` y `<|end|>`.

El entrenamiento se estructura en tres fases. Primero, un preentrenamiento sobre una unica novela de fantasia en ingles de unas 150.000 palabras. Despues, una fase de SFT con enmascaramiento de la perdida del prompt (`-100`) para convertir el modelo base en un modelo de conversacion. Por ultimo, una fase de RLHF que entrena un modelo de recompensa escalar con perdida de ranking por pares de Bradley-Terry y optimiza el generador mediante REINFORCE con linea base por grupo y una restriccion KL por token exacta frente al ancla SFT congelada. Esta ultima combinacion es la innovacion tecnica mas destacada del proyecto y lo que lo hace interesante como referencia didactica.

## Capacidades

- Generacion de texto en ingles condicionada a un estilo narrativo de fantasia, heredado de la novela de entrenamiento.
- Modo conversacional basico mediante tokens especiales de chat (turnos usuario/asistente) incorporados en la fase de SFT.
- Continuacion de prosa y dialogos; la model card anticipa un sesgo fuerte hacia el dialogo.
- Aprendizaje por refuerzo a partir de preferencias: el proceso es reproducible con el modelo de recompensa incluido en el pipeline descrito.
- Ejecucion en navegador mediante la version ONNX publicada en un Hugging Face Space.
- No dispone de tool calling, ventana larga, vision, audio, codigo ni capacidades multilingues.

## Casos de uso

- Educacion sobre el pipeline completo de LLM: el registro de preentrenamiento, SFT y RLHF permite usar el proyecto como plantilla didactica para reproducir de extremo a extremo un entrenamiento pequeno con hardware modesto.
- Investigacion sobre RLHF a escala reducida: la combinacion de Bradley-Terry para el modelo de recompensa y REINFORCE con restriccion KL exacta es un caso de estudio concreto para comparar estabilidad del entrenamiento y deriva respecto al ancla SFT.
- Generacion de prosa de fantasia con estilo consistente: al estar entrenado solo con la novela, resulta adecuado para continuar dialogos y escenas con la voz literaria del corpus original, algo util para prototipos de escritura asistida en ese dominio.
- Demostracion en navegador: gracias a la variante ONNX en un Space, sirve para talleres y presentaciones donde se quiera mostrar un modelo generativo funcionando en el cliente sin infraestructura.
- Estudio de tokenizacion BPE reducida: con 2.000 tokens de vocabulario, es un ejemplo claro de los efectos de un vocabulario pequeno en la fragmentacion de subpalabras y en la calidad de la generacion.
- Investigacion sobre olvido catastrofico y sobreajuste: entrenar un modelo de 4 millones de parametros sobre una sola obra permite experimentar sobre cuan rapidamente aparece la memorizacion del corpus y como afecta a la diversidad de salida.
- Base para experimentos de destilacion o adaptacion: sirve como punto de partida barato para comparar tecnicas de ajuste fino, LoRA o cuantizacion aplicadas a modelos diminutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision estandar; con pesos fp32 de unos 4 millones de parametros, alrededor de 16 MB mas las activaciones, que son minimas por la ventana de 128 tokens.
- GPU recomendadas: cualquier GPU, incluso integradas, es suficiente. Tambien funciona en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, series anteriores) y en dispositivos de borde.
- Opciones de despliegue: el bundle PyTorch personalizado (`tinygpt_model.py` + `load_bundle`) y la variante ONNX en el Space de Hugging Face. No se ha publicado soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible de forma explicita; por el tamano, la generacion es de milisegundos por token en CPU y GPU modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConcordianGPT-tiny-novel | ~4,05 M | 128 tokens | Preentrenamiento + SFT + RLHF sobre una novela | MIT | Hugging Face (repo + Space ONNX) |
| Modelos TinyGPT de juguete en Hugging Face | no disponible | no disponible | normalmente solo preentrenamiento | variable | Hugging Face |
| GPT-2 small | 124 M | 1.024 tokens | Corredor web general | MIT | Hugging Face, ampliamente soportado |
| TinyStories (variantes ~1-33 M) | 1-33 M | no disponible | Dataset sintetico de cuentos | variable | Hugging Face |

La comparativa es solo cualitativa: no hay datos de benchmarks para este modelo ni se dispone de informacion de rendimiento detallada de los alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de juguete educativo, no un asistente de proposito general; las salidas degradan fuera del dominio de la novela.
- Alcance linguistico exclusivamente en ingles; no cubre castellano ni otros idiomas.
- Ventana de contexto de 128 tokens, muy corta para conversacion multi-turno real.
- Riesgo alto de alucinacion y de mezcla de subpalabras procedentes de un vocabulario BPE de solo 2.000 tokens.
- Sesgos heredados de una unica obra literaria de fantasia escrita por el autor, con sesgo marcado hacia el dialogo.
- Alto riesgo de memorizar el corpus de entrenamiento por su tamano reducido; no deberia usarse para datos reales ni para generar informacion factual.
- Licencia MIT: sin restricciones particulares de uso comercial, aunque la utilidad practica en produccion es limitada.
- Sin soporte documentado de cuantizacion, tool calling ni integracion en APIs de servicio; solo existe el bundle PyTorch personalizado y la variante ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThatGuyDayth/ConcordianGPT-tiny-novel
- Space con version ONNX para navegador: https://huggingface.co/spaces/ThatGuyDayth/ConcordianGPT-tiny-novel-onnx
