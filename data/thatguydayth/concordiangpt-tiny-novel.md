# ThatGuyDayth/ConcordianGPT-tiny-novel

## Resumen

ConcordianGPT-tiny-novel es un modelo de lenguaje de tipo decoder-only Transformer desarrollado por ThatGuyDayth, entrenado desde cero sobre una única novela de fantasia de aproximadamente 150.000 palabras titulada "Concordian of the Two Ends", escrita por el propio autor. Con 4.052.052 parametros, se trata de un proyecto educativo disenado para recorrer de forma completa el pipeline de entrenamiento de un LLM: preentrenamiento, ajuste supervisado (SFT) y RLHF.

La arquitectura emplea un tokenizador BPE a nivel de byte de 2.000 tokens y un modelo TinyGPT de 6 capas con `n_embd=192`, `n_head=6` y `block_size=128`. El modelo no pretende ser un asistente de proposito general, sino una demostracion practica de las distintas fases de entrenamiento, incluyendo un modelo de recompensa escalar entrenado con perdida de ranking por pares Bradley-Terry y optimizacion mediante REINFORCE con linea base de grupo y una restriccion KL por token frente al ancla SFT congelada.

Su relevancia actual es puramente didactica: sirve como referencia reproducible de un pipeline completo de RLHF en un modelo lo bastante pequeno como para entrenarse en hardware modesto, y como ejemplo de tokenizacion BPE personalizada y enmascaramiento de perdida en prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer (TinyGPT), 6 capas |
| Parametros totales | 4.052.052 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (`block_size=128`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (bundle PyTorch con `tinygpt_model.py`) |

Datos adicionales: `n_embd=192`, `n_head=6`, tokenizador Byte-Level BPE de 2.000 tokens, 4 tokens de chat (`<|pad|>`, `<|user|>`, `<|assistant|>`, `<|end|>`).

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only de 6 capas con dimension de embedding 192 y 6 cabezas de atencion, entrenado desde cero. El tokenizador es un Byte-Level BPE personalizado de 2.000 tokens, lo que explica la aparicion ocasional de "empalmes de subpalabras" que el propio autor advierte. La ventana de contexto es de 128 tokens, muy limitada en comparacion con modelos modernos.

El entrenamiento se estructuro en tres fases: (1) preentrenamiento sobre el texto completo de la novela; (2) SFT anadiendo los cuatro tokens de chat y aplicando enmascaramiento de perdida en el prompt (valor `-100`); y (3) RLHF, con un modelo de recompensa escalar entrenado mediante perdida de ranking por pares Bradley-Terry y optimizacion con REINFORCE de linea base de grupo, incluyendo una restriccion KL exacta por token contra el ancla SFT congelada. No se documentan innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto en ingles con sesgo fuerte hacia prosa de fantasia y dialogo.
- Continuacion de fragmentos narrativos y generacion de respuestas en formato de chat (gracias a los tokens `<|user|>` y `<|assistant|>`).
- Razonamiento, codigo, matematicas, vision y audio: no disponibles; el modelo no fue entrenado para estas tareas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidad especial: ningun modo de razonamiento ni etiquetas think documentadas.

## Casos de uso

- Experimentacion educativa con pipelines de RLHF: el modelo permite reproducir de principio a fin las fases de preentrenamiento, SFT y RLHF con un coste computacional minimo, ideal para cursos y talleres.
- Generacion de prosa de fantasia estilizada: puede usarse para continuar fragmentos narrativos con el estilo de la novela original, por ejemplo a partir de un dialogo inicial como el que muestra la model card.
- Estudio de tokenizacion BPE personalizada: sirve para analizar el comportamiento de un vocabulario de 2.000 tokens y sus artefactos de segmentacion en textos en ingles.
- Prototipado de interfaces de chat con tokens especiales: util para validar el diseno de plantillas de conversacion con `<|user|>`, `<|assistant|>` y `<|end|>` antes de escalar a modelos mayores.
- Investigacion sobre restricciones KL en RLHF: la implementacion de una restriccion KL exacta por token contra el ancla SFT puede reutilizarse como referencia en experimentos de alineamiento.
- Pruebas de carga y benchmarking de infraestructura de inferencia: por su tamano (4M de parametros), permite validar pipelines de despliegue (carga de safetensors, generacion, latencia) sin consumir GPUs de gama alta.
- Demostraciones docentes de alucinacion y sesgo de dominio: el modelo ilustra de forma controlada como un entrenamiento sobre un corpus unico produce respuestas fuera de dominio y sesgo hacia el estilo del corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4M de parametros en FP32 ocupan aproximadamente 16 MB de pesos; el resto corresponde a activaciones y overhead del runtime). Cabe sobradamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, incluso integradas) o CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: el bundle es un modulo Python personalizado (`tinygpt_model.py`) que se carga con `load_bundle`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ConcordianGPT-tiny-novel | 4,05M | 128 tokens | MIT | Hugging Face (bundle PyTorch) |
| Modelos TinyGPT educativos genericos | Variable (tipicamente <10M) | Variable | Variable | Repositorios academicos |
| GPT-2 small | 124M | 1.024 tokens | MIT | Hugging Face |
| Modelos de juguete tipo nanoGPT | ~10M | 128-256 tokens | MIT | GitHub |

La comparativa con modelos de la misma categoria (modelos de juguete de pocos millones de parametros) muestra que ConcordianGPT destaca por documentar un pipeline completo de RLHF con modelo de recompensa y restriccion KL, algo poco frecuente en modelos de este tamano. Frente a GPT-2 small (124M, contexto de 1.024 tokens), queda muy por debajo en capacidad y contexto, pero su proposito es educativo y no de proposito general. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento cuantitativas.

## Limitaciones y advertencias

- Sesgo de dominio severo: entrenado sobre una unica novela de fantasia, produce prosa de fantasia y dialogo incluso fuera de contexto.
- Riesgo alto de alucinacion: no es un asistente de proposito general y no dispone de conocimiento factual fiable.
- Contexto muy limitado: 128 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Solo ingles: no soporta otros idiomas.
- Artefactos de tokenizacion: el vocabulario BPE de 2.000 tokens provoca empalmes de subpalabras ocasionales.
- Licencia MIT: permite uso comercial, pero el modelo no es adecuado para produccion por su calidad y alcance.
- Sin soporte documentado en frameworks de inferencia estandar (vLLM, llama.cpp, Ollama, TGI); requiere el bundle Python del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en comunidad ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/ThatGuyDayth/ConcordianGPT-tiny-novel
