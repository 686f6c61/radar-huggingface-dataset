# whoashish115/Kitsune-Tales-E4B-JP-LoRA

## Resumen

Kitsune-Tales-E4B-JP-LoRA es un adaptador LoRA (PEFT) publicado por el usuario whoashish115 sobre el modelo base google/gemma-4-E4B-it. Su proposito es especializar el modelo en generacion de texto creativo en japones, concretamente en el genero de fantasia y light novel, a partir de un dataset propio de ajuste supervisado (whoashish115/Kitsune-Tales-JP-Fantasy-SFT).

El adaptador tiene un rango de 32, alpha de 64 y dropout de 0.05, con 77,8 millones de parametros entrenables, lo que representa el 0,97 % del checkpoint base. Se entreno con 10.090 ejemplos durante una epoca, con una receta que incluye SFT y una fase de DPO (beta 0,1). El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0.

Es relevante porque muestra un caso practico de ajuste eficiente en parametros (PEFT) para una tarea creativa muy concreta y en un idioma distinto del ingles, con artefactos complementarios (modelo fusionado, GGUF, dataset, demo y reporte de evaluacion) que facilitan su reproduccion y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 4 E4B), adaptador LoRA sobre capas lineales de atencion y MLP |
| Parametros totales | No disponible para el adaptador; 77,8 M de parametros entrenables (0,97 % del checkpoint base) |
| Parametros activos | No disponible |
| Longitud de contexto | 2.048 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible en la model card del adaptador; existe una version GGUF publicada aparte |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-E4B-it (revision ee0ef6023621) mediante PEFT. Los modulos objetivo son todas las capas lineales del modelo de lenguaje, tanto de atencion como de MLP. La configuracion LoRA usa rango 32, alpha 64 y dropout 0,05, con pesos y adaptador en bf16 y una longitud maxima de 2.048 tokens durante el entrenamiento.

La receta combina ajuste supervisado sobre 10.090 ejemplos durante una epoca, con optimizador AdamW, schedule coseno, learning rate 2e-4 en SFT y 2e-5 en DPO (beta 0,1), batch efectivo de 16 y semilla 42. El dataset de entrenamiento es whoashish115/Kitsune-Tales-JP-Fantasy-SFT, orientado a fantasia y light novel en japones. No se detallan en la informacion disponible innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion alternativos.

## Capacidades

- Generacion de texto creativo en japones, con enfasis en fantasia y light novel.
- Generacion conversacional (pipeline text-generation, etiqueta conversational).
- Escritura narrativa de varios turnos si se usa el formato de peticion y system prompt del modelo fusionado.
- Ajuste fino sobre el modelo base Gemma 4 E4B, que conserva las capacidades generales del base en la medida en que el LoRA no las degrade.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada para este adaptador.
- Capacidades multilingues: el adaptador declara unicamente japones; el comportamiento en otros idiomas no esta documentado.

## Casos de uso

- Generacion de capitulos de light novel en japones: el adaptador se entreno sobre 10.090 ejemplos de fantasia, por lo que puede producir prosa narrativa coherente con el estilo del dataset usando el system prompt del modelo fusionado.
- Asistencia a autores para borradores de fantasia: generar escenas, dialogos o descripciones a partir de una premisa, con temperatura 0,8, top-p 0,95, top-k 50 y penalizacion de repeticion 1,05 segun la evaluacion del autor.
- Prototipado de historias interactivas: integrar el adaptador en un backend con PEFT y transformers para servir turnos conversacionales en japones en una aplicacion web o demo (existe una demo en Hugging Face Spaces).
- Ajuste y experimentacion academica con PEFT: sirve como ejemplo reproducible de LoRA (rango 32, 77,8 M de parametros entrenables) con dataset, curvas de entrenamiento en W&B y reporte publico.
- Despliegue local con cuantizacion: usar la version GGUF publicada por el mismo autor para inferencia en equipos con recursos limitados, aunque no se especifican requisitos concretos.
- Evaluacion comparativa de adaptadores creativos: comparar el adaptador frente al modelo base o frente al modelo fusionado (Kitsune-Tales-E4B-JP) en tareas de generacion narrativa en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del adaptador remite al modelo fusionado (whoashish115/Kitsune-Tales-E4B-JP) para la evaluacion completa, pero los numeros no aparecen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Gemma 4 E4B y de la cuantizacion elegida.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el autor publica una version GGUF que sugiere posibilidad de despliegue en hardware mas modesto, pero sin especificar modelos de GPU.
- Opciones de despliegue: transformers + peft (carga del adaptador sobre el base), y GGUF (via llama.cpp u Ollama, presumiblemente) para la version cuantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kitsune-Tales-E4B-JP-LoRA (adaptador) | 77,8 M entrenables sobre Gemma 4 E4B | 2.048 tokens en entrenamiento | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Kitsune-Tales-E4B-JP (fusionado) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it (base) | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en japones y en fantasia/light novel; su rendimiento fuera de ese dominio o idioma no esta documentado.
- La longitud de contexto usada en entrenamiento es de 2.048 tokens, lo que limita la generacion de textos largos sin truncamiento.
- Riesgo de alucinacion y de sesgos heredados del modelo base Gemma 4 E4B y del dataset de entrenamiento; no se documentan analisis de sesgo.
- Requiere cargar el modelo base google/gemma-4-E4B-it en la revision exacta ee0ef6023621 para reproducir el comportamiento evaluado.
- La licencia del adaptador es Apache 2.0, pero el uso comercial depende tambien de los terminos del modelo base, que no se detallan en la informacion disponible.
- El adaptador tiene un numero muy bajo de descargas (41) y likes (1), por lo que su validacion por la comunidad es limitada.
- No se proporcionan benchmarks propios en la model card del adaptador; cualquier afirmacion de calidad debe verificarse en el modelo fusionado o en el reporte del autor.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/whoashish115/Kitsune-Tales-E4B-JP-LoRA
- Modelo fusionado: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-JP
- Version GGUF: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-JP-GGUF
- Dataset: https://huggingface.co/datasets/whoashish115/Kitsune-Tales-JP-Fantasy-SFT
- Demo: https://huggingface.co/spaces/whoashish115/Kitsune-Tales
- GitHub: https://github.com/whoashish115/kitsune-tales-qwen
- Reporte: https://github.com/whoashish115/kitsune-tales-qwen/blob/main/REPORT.md
- W&B: https://wandb.ai/whoashish115-base/Kitsune-Tales-E4B
- Sitio del proyecto: https://kitsune-tales-qwen.vercel.app
