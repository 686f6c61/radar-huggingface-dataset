# OpenMed/OpenMed-Medical-27B-Preview-02-GGUF

## Resumen

OpenMed-Medical-27B-Preview-02-GGUF es la distribucion en formato GGUF del modelo medico experimental OpenMed-Medical-27B-Preview-02, un fine-tune de Qwen3.8-27B desarrollado por OpenMed. El modelo esta especializado en texto clinico y biomedico en ingles, con un modo de razonamiento previo a la respuesta (bloque de razonamiento separado de la contestacion final). Los pesos ocupan 27.320.697.856 parametros totales y el repositorio de 46,1 GB contiene dos cuantizaciones, Q4_K_M (17,0 GB) y Q8_0 (29,0 GB), listas para su uso en llama.cpp y aplicaciones basadas en el.

La relevancia de esta publicacion radica en que permite ejecutar un modelo medico de 27B parametros en hardware propio con un solo comando, mediante `llama-server` o `llama-cli` y una API compatible con OpenAI. El modelo hereda la licencia Apache-2.0 del modelo base Qwen3.8-27B y se distribuye como vista previa experimental para recabar opinion, no como producto validado para uso clinico. Solo incluye el componente de lenguaje: los componentes de vision del modelo base no estan presentes.

Es una ficha de un modelo en fase experimental, con 4.797 descargas y sin "likes" en el momento de la consulta. La informacion publicada por el autor no detalla la longitud de contexto maxima del modelo; la documentacion solo muestra ejemplos con `-c 16384`, por lo que debe considerarse un valor de uso recomendado y no una especificacion confirmada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.8-27B; no se detalla en la model card si es densa o MoE) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de la model card usan 16.384 tokens) |
| Tipos de cuantizacion | Q4_K_M (17,0 GB) y Q8_0 (29,0 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune medico de Qwen3.8-27B, desarrollado por el equipo Qwen de Alibaba bajo licencia Apache-2.0, y adaptado por OpenMed sobre texto clinico y biomedico en ingles. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco detalla innovaciones tecnicas del modelo base, como atencion lineal o decodificacion especulativa.

El rasgo diferencial que si documenta el autor es el formato de salida: el modelo genera primero un bloque de razonamiento (etiquetas think) y despues la respuesta. Con `--jinja` en llama.cpp, el bloque de razonamiento se devuelve separado de la respuesta final. Las cuantizaciones se generaron con `convert_hf_to_gguf.py` a partir del checkpoint publico en BF16 y con `llama-quantize`, usando llama.cpp en el commit `115deee8ecfb`. Antes de la publicacion, el autor valido ambos ficheros con una pregunta sobre interaccion warfarina-ciprofloxacino y con un calculo de dosificacion por Cockcroft-Gault: Q8_0 devolvio 27,8 mL/min y Q4_K_M "unos 28 mL/min", frente a 27,8 obtenido a mano.

## Capacidades

- Generacion de texto en ingles con razonamiento previo: produce un bloque de razonamiento separado de la respuesta final.
- Razonamiento clinico y medico: interacciones farmacologicas, calculos de dosificacion (Cockcroft-Gault), ajuste renal, manejo de farmacos como warfarina.
- Aritmetica y calculos numericos dentro del razonamiento, con precision variable segun la cuantizacion.
- Conversacion multi-turno: el pipeline se etiqueta como `text-generation` y `conversational`, con soporte de plantilla de chat propia mediante `--jinja`.
- Compatibilidad con API OpenAI en llama-server (`/v1/chat/completions`).
- Solo texto: no incluye vision ni audio.
- No se documenta soporte de tool calling, function calling, agentes ni modo de audio en la informacion disponible.
- Multilingue: solo ingles; no se declaran otros idiomas.

## Casos de uso

- Apoyo a la revision clinica local: ejecutar el modelo en llama.cpp para que un profesional sanitario plantee dudas sobre interacciones farmacologicas o ajustes de dosis, con el bloque de razonamiento visible para auditar el razonamiento antes de validar la respuesta. Es adecuado porque no requiere enviar datos de pacientes a servicios externos.
- Calculos farmacologicos y renales: usar el modelo como borrador de calculos como Cockcroft-Gault o ajustes por insuficiencia renal, verificando despues a mano cada cifra. La model card documenta que ambos ficheros llegaron a valores muy proximos al calculo manual (27,8 / 28 mL/min).
- Extraccion y comprension de texto biomedico: procesar notas clinicas o articulos en ingles y generar resumenes o explicaciones con el bloque de razonamiento para revisar el proceso. Se apoya en la ventana de 16.384 tokens empleada en los ejemplos de la model card.
- Prototipado de asistentes medicos de bajo coste: integrar llama-server con endpoint compatible con OpenAI en aplicaciones de investigacion y demostraciones, aprovechando la licencia Apache-2.0 y la ejecucion local.
- Formacion y simulacion clinica: generar preguntas y explicaciones razonadas sobre farmacologia con fines docentes, siempre con supervision de un profesional y sin tomar decisiones sobre pacientes.
- Evaluacion comparativa de cuantizaciones: testear Q4_K_M respecto a Q8_0 en tareas numericas y de razonamiento para medir el impacto de la cuantizacion en un modelo medico de 27B, teniendo en cuenta que las respuestas no coincidiran palabra por palabra con el modelo FP16.
- Integracion en pipelines internos de documentacion clinica en ingles: generar borradores de textos explicativos o fichas sobre medicamentos que despues revisa un editor cualificado, con registro local del bloque de razonamiento para trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 17 GB para Q4_K_M y unos 29 GB para Q8_0, mas la memoria adicional necesaria para la ventana de contexto (en los ejemplos se usan 16.384 tokens) y para la cache KV.
- GPU recomendadas: para Q8_0, tarjetas con 32 GB o mas, como A100 40 GB/80 GB o H100; para Q4_K_M, tarjetas de 24 GB como RTX 4090 pueden quedarse justas al cargar el modelo y necesitarian reducir la ventana de contexto o acudir a memoria del sistema.
- Uso en GPU de consumo: Q4_K_M de 17,0 GB puede intentar ejecutarse en GPUs de 24 GB con contexto moderado; Q8_0 de 29,0 GB no cabe en consumer GPU de 24 GB.
- Despliegue: llama.cpp mediante `llama-server` (API compatible con OpenAI) y `llama-cli`; el autor indica `llama-server -hf OpenMed/OpenMed-Medical-27B-Preview-02-GGUF:Q4_K_M --port 8080 --jinja -c 16384`. No se documenta soporte en vLLM u Ollama en la informacion disponible.
- Latencia y throughput: no disponible. El autor recomienda temperaturas de muestreo de `1.0`, `top-p 0.95` y `top-k 20`, y reservar hasta 6.144 tokens nuevos o mas (8.192 en preguntas dificiles) para permitir el bloque de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| OpenMed-Medical-27B-Preview-02-GGUF | 27,3 B | no disponible (ejemplos con 16.384) | GGUF (Q4_K_M, Q8_0) | Apache-2.0 | Hugging Face | Fine-tune medico experimental de Qwen3.8-27B; solo texto; razonamiento previo |
| OpenMed-Medical-27B-Preview-02 | 27,3 B | no disponible | safetensors (checkpoint BF16) | Apache-2.0 | Hugging Face | Modelo base original, con componentes de vision; fuente de las cuantizaciones |
| Qwen3.8-27B | no disponible en la informacion | no disponible | no disponible | Apache-2.0 | Hugging Face (Qwen) | Modelo generalista base; sin especializacion clinica |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una vista previa experimental, no un dispositivo medico; toda respuesta debe ser revisada por personal cualificado y no puede usarse sola para tomar decisiones sobre pacientes.
- Puede equivocarse con seguridad, incluso en calculos numericos; hay que verificar cualquier cifra que muestre.
- La cuantizacion altera ligeramente los pesos, por lo que las respuestas no coinciden palabra a palabra con el modelo FP16.
- Solo texto: los componentes de vision del modelo base no estan incluidos en estos ficheros.
- Solo ingles; no se declara soporte de otros idiomas.
- La documentacion no detalla la longitud de contexto maxima; los ejemplos usan 16.384 tokens y el modelo puede necesitar 8.192 o mas tokens nuevos para el razonamiento en preguntas dificiles.
- La licencia Apache-2.0 permite uso comercial, pero la naturaleza experimental y clinica del modelo exige revision humana en cualquier entorno de produccion.
- No se documentan sesgos explicitos, pero al ser un fine-tune sobre un modelo generalista entrenado principalmente en datos web no se descartan sesgos clinicos o de representacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-02-GGUF
- Modelo base (checkpoint original): https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-02
- Organizacion OpenMed: https://huggingface.co/OpenMed
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- OpenMed SDK (GitHub): https://github.com/maziyarpanahi/openmed
- llama.cpp (GitHub): https://github.com/ggml-org/llama.cpp
- Perfil de OpenMed en X: https://x.com/OpenMed_AI
