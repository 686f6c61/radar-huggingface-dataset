# XformAI-india/TinyLlama-1.1B-xrt

## Resumen

TinyLlama-1.1B-xrt es un paquete de pesos del modelo TinyLlama/TinyLlama-1.1B-Chat-v1.0 redistribuido en el formato propietario `.xrt` del runtime de XformAI, una empresa con sede en India. No se trata de un modelo entrenado desde cero ni de un fine-tune: los pesos son los del checkpoint original de TinyLlama, empaquetados en varias anchuras de cuantizacion para su ejecucion en el runtime de XformAI, orientado a dispositivos moviles con CPU (el autor cita un telefono con SoC MediaTek Dimensity 1200).

El interes practico del repositorio es la disponibilidad de seis variantes cuantizadas (q16, q8, q6, q5, q4 y q3) que van de 2201 MB a 568 MB, acompanadas de una tabla de fidelidad respecto al modelo publicado y de velocidades medidas en tokens por segundo en el dispositivo de referencia. El modelo base TinyLlama es un transformer decoder-only de 1,1 mil millones de parametros con 2048 tokens de contexto, entrenado por el proyecto TinyLlama sobre aproximadamente 3 billones de tokens.

La relevancia es limitada y muy especifica: el paquete solo es util si se dispone del runtime XformAI que interpreta el formato `.xrt`; no se distribuyen pesos en safetensors ni GGUF. El repositorio tiene cero descargas y cero likes en el momento de la consulta, y la model card es extremadamente escueta, sin detallar la composicion del dataset ni el proceso de cuantizacion mas alla de la tabla de resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de TinyLlama-1.1B-Chat-v1.0) |
| Parametros totales | 1,1 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base TinyLlama usa 2048 tokens) |
| Tipos de cuantizacion | q16, q8, q6, q5, q4, q3 (formato `.xrt`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (runtime propietario de XformAI); no se distribuyen safetensors ni GGUF |
| Tamano del repositorio | 6,4 GB (suma de las seis variantes) |
| Modelo base | TinyLlama/TinyLlama-1.1B-Chat-v1.0 |
| Fecha de empaquetado | 2026-12-04 |

## Arquitectura y entrenamiento

La arquitectura es la del checkpoint original TinyLlama-1.1B-Chat-v1.0: un transformer decoder-only de 1,1 mil millones de parametros, con 22 capas, dimension oculta de 2048 y atencion multi-cabeza con RoPE, preentrenado por el proyecto TinyLlama sobre aproximadamente 3 billones de tokens y posteriormente alineado mediante SFT y DPO para la variante Chat. Esta ficha no puede confirmar detalles adicionales porque la model card del repositorio no los incluye.

El trabajo de XformAI se limita al empaquetado y cuantizacion: segun la model card, cada anchura se genera directamente desde el checkpoint original (no desde otro paquete `.xrt`). No se documenta el algoritmo de cuantizacion empleado, ni si es post-entrenamiento simetrico o asimetrico, ni si se aplican tecnicas como GPTQ, AWQ o cuantizacion por grupos. La unica innovacion descrita es el propio formato `.xrt` y su runtime, optimizado para inferencia en CPU de moviles.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Chat.
- Respuestas a preguntas factuales simples: la model card verifica "Capital of France?" con respuesta correcta en todas las variantes salvo matices en q3.
- Aritmetica basica: "12 plus 30?" se responde correctamente en q16, q8, q6, q5 y q4; en q3 el modelo no termina la suma.
- Fidelidad de siguiente palabra respecto al modelo publicado: 100% en q16, 97,5% en q8, 95,0% en q6, 96,2% en q5, 87,5% en q4 y 83,8% en q3.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo base de 1,1B tiene capacidades muy limitadas en este terreno.
- Capacidades multilingues: no disponibles; el modelo base esta predominantemente en ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Inferencia en moviles sin conexion: el paquete esta disenado para ejecutarse en CPU de telefonos (referencia Dimensity 1200) mediante el runtime XformAI, con variantes de 568 MB a 2201 MB que caben en almacenamiento movil y permiten asistentes de texto locales sin enviar datos a la nube.
- Prototipado de asistentes conversacionales ligeros: la variante q8 (1103 MB) mantiene un 97,5% de fidelidad de siguiente palabra respecto al modelo publicado y responde correctamente a preguntas factuales y aritmeticas simples, suficiente para demos de chatbot.
- Generacion de texto embebida en aplicaciones Android: con velocidades de 21 a 27 tokens por segundo en la app (segun la tabla del autor), es viable para autocompletado o respuestas cortas en tiempo real dentro de una app nativa.
- Evaluacion comparativa de cuantizaciones: la tabla de fidelidad y velocidad por anchura permite estudiar el compromiso tamano/calidad/rendimiento en un mismo modelo y dispositivo, util para investigacion sobre cuantizacion en el borde.
- Tareas de reescritura o resumen de textos cortos: el modelo base Chat puede reformular parrafos breves; con contexto limitado, conviene restringir la entrada a unos cientos de tokens.
- Educacion y experimentacion con LLM en hardware modesto: sirve para ensenar conceptos de inferencia cuantizada en dispositivos de gama media sin GPU, siempre que se disponga del runtime `.xrt`.

## Benchmarks y rendimiento

La model card solo publica metricas internas de fidelidad y velocidad, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles.

| Variante | Tamano | Fidelidad de siguiente palabra | "Capital of France?" | "12 plus 30?" | Tokens/s (CLI, 4 hilos) | Tokens/s (app) |
|---|---|---|---|---|---|---|
| q16 | 2201 MB | 100% | correcto | correcto | 8,5 | 6,5 |
| q8 | 1103 MB | 97,5% | correcto | correcto | 26 | 21 |
| q6 | 964 MB | 95,0% | correcto | correcto | 26 | 21 |
| q5 | 826 MB | 96,2% | correcto | correcto | 26 | 21 |
| q4 | 689 MB | 87,5% | correcto | correcto | 34 | 25 |
| q3 | 568 MB | 83,8% | correcto | no termina la suma | 34 | 27 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el runtime objetivo es CPU movil. En escritorio, la variante q16 (2201 MB) requiere al menos unos 3 GB de RAM libre; q8 en torno a 1,5 GB; q4 alrededor de 1 GB; q3 unos 800 MB.
- GPU recomendadas: no disponibles; el autor no documenta aceleracion por GPU.
- Compatibilidad con GPU de consumo: no confirmada; el formato `.xrt` esta pensado para el runtime XformAI en CPU.
- Dispositivo de referencia: telefono con MediaTek Dimensity 1200, 4 hilos en linea de comandos.
- Opciones de despliegue: exclusivamente el runtime XformAI (`.xrt`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,5 a 27 tokens/s en la app y 8,5 a 34 tokens/s en CLI segun la variante, medidos en el dispositivo de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| TinyLlama-1.1B-xrt | 1,1B | no disponible (base: 2048) | `.xrt` | Apache 2.0 | Solo runtime XformAI; cuantizaciones q3-q16 |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 1,1B | 2048 | safetensors | Apache 2.0 | Checkpoint original, ecosistema amplio (GGUF, Ollama, etc.) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32768 | safetensors, GGUF | Apache 2.0 | Mayor contexto y capacidades multilingues; requiere mas memoria |
| SmolLM2-1.7B-Instruct | 1,7B | 8192 | safetensors, GGUF | Apache 2.0 | Alternativa moderna de tamano similar con soporte amplio de runtimes |

La ventaja del paquete xrt es el tamano minimo (568 MB en q3) y su runtime movil; la desventaja es la dependencia de un formato propietario sin ecosistema. Para uso general en servidor o escritorio, el checkpoint original o alternativas como Qwen2.5-1.5B o SmolLM2-1.7B ofrecen mejor soporte de herramientas y mayor contexto.

## Limitaciones y advertencias

- Dependencia total del runtime XformAI: sin el no se pueden cargar los pesos `.xrt`; no hay conversion documentada a safetensors ni GGUF.
- Modelo base de 1,1B: capacidad de razonamiento, matematicas y codigo muy limitada; no es adecuado para tareas complejas ni agentes multi-paso.
- Perdida de fidelidad en cuantizaciones bajas: q3 falla en una suma simple y baja al 83,8% de coincidencia de siguiente palabra; q4 cae al 87,5%.
- Contexto corto (2048 tokens en el modelo base, no confirmado en el paquete): inadecuado para documentos largos o conversaciones extensas.
- Idiomas: el modelo base esta entrenado principalmente en ingles; el soporte de castellano es debil y no esta documentado.
- Riesgo de alucinacion: alto en un modelo de este tamano, especialmente en preguntas factuales fuera de dominio.
- Sesgos: no documentados por el autor; hereda los del dataset de TinyLlama (predominantemente web en ingles).
- Licencia Apache 2.0 permite uso comercial, pero la model card no aclara si el runtime XformAI tiene condiciones adicionales; verificar antes de produccion.
- Repositorio sin traccion (0 descargas, 0 likes) y model card minima: no hay garantias de mantenimiento ni soporte.
- La model card advierte que el modelo "escribe respuestas largas independientemente de la longitud solicitada", lo que puede complicar su integracion en interfaces con limites de tokens.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/TinyLlama-1.1B-xrt
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Repositorio TinyLlama (GitHub): https://github.com/jzhang38/TinyLlama
- Paper TinyLlama: https://arxiv.org/abs/2401.02385
- Perfil del autor en Hugging Face: https://huggingface.co/XformAI-india
