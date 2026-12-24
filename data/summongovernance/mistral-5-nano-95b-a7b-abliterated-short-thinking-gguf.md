# SummonGovernance/Mistral-5-Nano-95B-A7B-abliterated-short-thinking-GGUF

## Resumen

Mistral-5-Nano-95B-A7B-abliterated-short-thinking-GGUF es una cuantizacion en formato GGUF (layout MXFP4_MOE) de un modelo MoE de 95.192.439.439 parametros totales con 7B activos, derivado de `mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated`, a su vez basado en `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Lo publica el usuario de Hugging Face SummonGovernance y su rasgo distintivo es una edicion directa en los pesos de la cabeza de salida (`output.weight`) que reduce el numero de tokens de razonamiento en torno a un 83%.

La edicion actua sobre 18 filas de la matriz de salida: una fila que fuerza el cierre del bloque de razonamiento (token de cierre, 35) y 17 filas de palabras de duda o vacilacion ("Perhaps", "Maybe", "Wait", "Hmm", etc.). No requiere ajustes de sampler, logit bias ni cambios en el prompt. El modelo incluye ademas soporte de vision mediante un proyector multimodal separado en Q8_0 y esta pensado para ejecutarse en llama.cpp con arquitectura `nemochonk` (build b13559 o posterior).

Su relevancia actual es practica: permite ejecutar un modelo MoE de casi 100B parametros con aproximadamente 23 GB de VRAM y 31 GB de RAM, usando `--n-cpu-moe 25` para mantener en RAM los pesos expertos de los primeros 25 bloques, con un rendimiento medido de unos 16 tok/s por slot con 4 slots en una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `mistral5`, arquitectura llama.cpp `nemochonk`), layout de tensores MXFP4_MOE |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7B (según nombre del modelo: A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4_MOE para el modelo de texto (56 tensores MXFP4, 394 Q8_0, 80 BF16, 518 F32); proyector de vision en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts con 95.192.439.439 parametros totales y 7B activos, lo que permite desplegar el modelo completo con un perfil de memoria muy inferior al de un denso equivalente. La conversion a GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp en el build b13559, con las opciones `--mistral-format --outtype bf16 --no-mtp`, seguida de una conversion de BF16 a Q8_0 con `gguf-py` y de las dos ediciones en la cabeza de salida. El archivo de texto mantiene 1.048 tensores con los mismos nombres, orden, formas y tipos que `ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF`.

Las dos ediciones afectan unicamente a filas de `output.weight` (Q8_0, 262.144 x 3.072, sin termino de bias). La primera anade un vector `v` a la fila del token de cierre del bloque de razonamiento (token 35), ajustado con ridge sobre 104.000 posiciones registradas, con objetivos de -6 en los primeros 60 tokens de razonamiento, rampa log-lineal hasta +14 a los 400 tokens, -4 dentro de respuestas y llamadas a herramientas y 0 en el resto. La segunda aplica un -6 constante a 17 filas de tokens de vacilacion, mediante una direccion `d` con `h . d = 1,00 +/- 0,06`; tras el redondeo a Q8_0 las filas entregan -5,98 +/- 0,22. Las 18 filas editadas coinciden con las del paquete Basalt con un coseno de 0,999. No se documenta informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito con modo de effort configurable (`--reasoning-effort max`) y presupuesto de tokens de pensamiento; la edicion reduce ese pensamiento aproximadamente un 83%.
- Razonamiento corto: las respuestas y llamadas a herramientas se mantienen sin etiquetas de razonamiento residuales dentro del contenido.
- Soporte de tool calling / function calling: los tres prompts de uso de herramientas del test conservan razonamiento corto (46-97 tokens) y terminan en llamadas a herramientas.
- Capacidad multimodal de imagen a texto (`image-text-to-text`) mediante el proyector de vision Q8_0 `mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf`.
- Modelo "abliterated": las salvaguardas de rechazo han sido eliminadas del checkpoint base.
- No se dispone de informacion sobre capacidades de codigo, matematicas o soporte multilingue mas alla de las etiquetas del Hub.

## Casos de uso

- Agentes conversacionales con razonamiento acotado: el modelo esta disenado para reducir el pensamiento superfluo, lo que lo hace adecuado para pipelines donde el coste del razonamiento directamente impacta la latencia y el coste por peticion.
- Asistentes con entrada de imagen: la combinacion del modelo de texto con el proyector Q8_0 permite tareas de descripcion de imagenes y analisis visual en local, sin depender de APIs externas.
- Despliegue en estaciones de trabajo con una sola GPU de gama alta: el perfil de aproximadamente 23 GB de VRAM y 31 GB de RAM con `--n-cpu-moe 25` encaja en equipos con RTX 5090 o comparable y permite servir 4 slots de forma concurrente.
- Prototipado de aplicaciones con function calling: los prompts de tool use mantienen un razonamiento corto (46-97 tokens) y terminan en llamadas a herramientas, lo que simplifica la integracion en frameworks de agentes.
- Investigacion en modelos abliterated: el checkpoint permite estudiar el efecto de eliminar mecanismos de rechazo y comparar el comportamiento entre la version original y la editada (coseno 0,999 en las filas editadas).
- Uso en entornos sin conexion: al ser GGUF y ejecutarse en llama.cpp, el modelo puede desplegarse en local sin acceso a internet, incluida la vision con el `mmproj` incluido.

## Benchmarks y rendimiento

Los unicos datos medidos disponibles en la informacion proporcionada corresponden a la comparativa del autor entre las filas originales y las filas editadas, con 12 prompts y 1 semilla, en llama.cpp b13559, `llama-server` con 4 slots, `reasoning effort max`, presupuesto de pensamiento de 6.000 tokens, temperatura 1,0, top-k 20 y top-p 0,95:

| Metrica (12 prompts, 1 semilla) | Filas originales | Este archivo |
|---|---|---|
| Tokens de pensamiento | 17.354 | 2.997 |
| Respuestas verificables correctas | 6 de 7 | 7 de 7 |
| Ejecuciones que alcanzaron el presupuesto de 6.000 tokens | 2 | 0 |
| Etiquetas de cierre de razonamiento dentro de respuesta o llamada a herramienta | 0 | 0 |
| Palabras de vacilacion en el pensamiento | 88 | 3 |

El paquete Basalt con los mismos dos vectores de edicion mide 32.696 -> 7.800 tokens de pensamiento (76% menos) sobre 12 prompts x 2 semillas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 23 GB con `--n-cpu-moe 25` para el modelo de texto (mas 31 GB de RAM); el archivo de texto ocupa 53,4 GB y el proyector de vision 1,8 GB.
- GPU recomendada: una RTX 5090 (32 GB) es la configuracion medida, con unos 16 tok/s por slot con 4 slots. No se documentan mediciones para A100, H100 ni RTX 4090.
- No cabe integramente en GPU consumer sin descarga de pesos a RAM: el uso de `--n-cpu-moe 25` es obligatorio en el ejemplo proporcionado.
- Opciones de despliegue: llama.cpp (build b13559 o posterior, arquitectura `nemochonk`), `llama-server`; compatible con endpoints. No se menciona vLLM, Ollama ni TGI.
- Comando de ejemplo: `llama-server -m Mistral-5-Nano-95B-A7B-Preview-abliterated-short-thinking-MXFP4.gguf --mmproj mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf --jinja --reasoning-effort max -ngl 99 --n-cpu-moe 25`.
- Latencia y throughput: aproximadamente 16 tok/s por slot con 4 slots y una RTX 5090 en el modelo de texto sin proyector de vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SummonGovernance/Mistral-5-Nano-95B-A7B-abliterated-short-thinking-GGUF | 95.192.439.439 totales / 7B activos | no disponible | GGUF (MXFP4_MOE) | mistral-5-ecosystem-open-weight-license | Hugging Face, 4.573 descargas |
| SummonGovernance/Mistral-5-Nano-95B-A7B-abliterated-short-thinking-Basalt | 95.192.439.439 totales / 7B activos | no disponible | Basalt | mistral-5-ecosystem-open-weight-license | Hugging Face |
| mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated | 95.192.439.439 totales / 7B activos | no disponible | safetensors (revision 99cf6624) | no disponible en la informacion proporcionada | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95.192.439.439 totales / 7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95.192.439.439 totales / 7B activos | no disponible | GGUF (MXFP4_MOE) | no disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- Razonamiento repetitivo en sesiones largas: en sesiones de agente extensas el modelo puede repetir el mismo pensamiento o ejecutar los mismos comandos sin aprender nada nuevo. El autor desconoce la frecuencia real y no ha verificado este archivo especifico; recomienda detener la ejecucion, compactar el historial o iniciar una sesion nueva, y revisar ejecuciones largas sin supervisar.
- Riesgo de alucinacion: como modelo abliterated, las salvaguardas de rechazo se han eliminado, lo que incrementa la probabilidad de respuestas inapropiadas o no verificadas.
- Restricciones de licencia: se rige por la Mistral 5 Ecosystem Open-Weight License del modelo base, cuyos terminos de uso comercial no se detallan en la informacion disponible; es necesario consultar el archivo LICENSE.md enlazado.
- Compatibilidad de herramienta: requiere una version de llama.cpp con soporte para la arquitectura `nemochonk` (b13559 o posterior). Versiones anteriores no podran cargar el archivo.
- Idiomas soportados: no hay datos declarados en el Hub; el soporte multilingue no puede garantizarse a partir de la informacion disponible.
- Longitud de contexto: no disponible; no debe asumirse una ventana concreta sin consultar la model card del modelo base.
- Presupuesto de razonamiento: el ejemplo de ejecucion usa un presupuesto de pensamiento de 6.000 tokens y `reasoning effort max`; valores muy bajos pueden afectar la calidad de las respuestas verificables.
- Aviso de duplicidad de edit: las ediciones de la cabeza de salida pueden afectar a la distribucion de las respuestas en dominios distintos al de los 12 prompts de prueba documentados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SummonGovernance/Mistral-5-Nano-95B-A7B-abliterated-short-thinking-GGUF
- Paquete Basalt: https://huggingface.co/SummonGovernance/Mistral-5-Nano-95B-A7B-abliterated-short-thinking-Basalt
- Modelo base abliterated: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Modelo GGUF de ggml-org (layout de referencia): https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Harness de programacion Tephra: https://github.com/summonlabs/tephra
