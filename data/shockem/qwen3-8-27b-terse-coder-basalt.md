# Shockem/Qwen3.8-27b-Terse-Coder-Basalt

## Resumen

Qwen3.8-27b-Terse-Coder-Basalt es un empaquetado en formato Basalt del modelo Shockem/Qwen3.8-27b-Terse-Coder, un fine-tune de Qwen/Qwen3.8-27B orientado a programacion y razonamiento con cadenas de pensamiento reducidas. El autor es Shockem, y el checkpoint publicado deriva de una fusion del adaptador Terse-Coder sobre el modelo base Qwen3.8-27B, partiendo del checkpoint NVFP4 del mismo autor.

El modelo destaca por su cuantizacion mixta: las capas MLP y la cabeza de salida estan en NVFP4, las proyecciones de atencion y GDN en FP8 E4M3 y los embeddings en BF16. El pack incluye el proyector de vision y un borrador especulativo DFlash2 en Q8_0, lo que permite decodificacion especulativa. El objetivo declarado es reducir aproximadamente a una decima parte los tokens de cadena de pensamiento en tareas de codigo manteniendo la correccion.

Es relevante porque demuestra un flujo de despliegue eficiente para un modelo de 27.000 millones de parametros sobre dos GPU de consumo (2x RTX 5060 Ti de 16 GB) con contexto de 131.072 tokens, alcanzando entre 62 y 75 tokens por segundo en decodificacion segun el tipo de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas GDN, arquitectura `qwen35` segun el pack |
| Parametros totales | 27B (segun nombre y modelo base Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurado en la medicion del autor) |
| Tipos de cuantizacion | NVFP4 (MLP y output head), FP8 E4M3 (proyecciones GDN y atencion), BF16 (embeddings); borrador especulativo en Q8_0 con normas F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt pack v2 (fichero `Qwen3.8-27B-Terse-Coder-NVFP4.basalt`, 23,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y aplica un adaptador denominado Terse-Coder, fusionado mediante un merge r8sel-ep1. La arquitectura combina capas de atencion con capas GDN (segun la nomenclatura del pack, `qwen35`). El objetivo del fine-tune es comprimir la cadena de pensamiento en tareas de codigo hasta aproximadamente un decimo de los tokens originales sin degradar la correccion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El pack Basalt v2 incorpora un esquema de cuantizacion heterogeneo: MLP y cabeza de salida en NVFP4, proyecciones de atencion y GDN en FP8 E4M3, y embeddings en BF16. Ademas incluye el proyector de vision y un borrador especulativo DFlash2 (z-lab/Qwen3.8-27B-DFlash2) almacenado en Q8_0 con normas en F32, que habilita decodificacion especulativa con `--spec 16`. La configuracion de muestreo almacenada en el pack es temperature 0.6, top_p 0.95 y top_k 20.

## Capacidades

- Generacion de texto y razonamiento con cadenas de pensamiento comprimidas (etiquetas think).
- Generacion de codigo con soporte para tareas de programacion y matemeticas.
- Capacidades de vision mediante el proyector incluido en el pack.
- Soporte de tool calling y function calling, segun el harness del autor (prueba de herramientas superada).
- Soporte de agentes y razonamiento multi-paso, con plantilla de chat especifica para uso agente (Shockem/froggeric-terse-coder).
- Capacidades multilingues: no disponible.
- Decodificacion especulativa integrada mediante borrador DFlash2.
- Modo de razonamiento con cadenas de pensamiento reducidas en codigo.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar, revisar y corregir codigo, aprovechando su fine-tune orientado a programacion y su soporte de tool calling para invocar herramientas de build o tests.
- Asistentes de programacion en IDE: con 131.072 tokens de contexto y decodificacion especulativa a 75 tok/s en codigo, es adecuado para autocompletado y explicacion de repositorios completos en local sobre GPU de consumo.
- Agentes autonomos de desarrollo: la plantilla de chat para agentes y el soporte de function calling permiten construir flujos multi-paso que consultan APIs, ejecutan comandos y validan resultados.
- Razonamiento matematico y cientifico: los resultados declarados en GSM8K (98,5) y GPQA (79,8) lo hacen util para resolucion de problemas y preguntas de dominio cientifico con cadena de pensamiento.
- Analisis de imagenes con contexto de codigo: el proyector de vision incluido permite interpretar capturas de pantalla, diagramas o interfaces y generar codigo asociado.
- Despliegue en entornos con recursos limitados: el pack de 23,7 GB en cuantizacion mixta cabe en dos GPU de 16 GB, lo que facilita servir el modelo en estaciones de trabajo sin hardware de centro de datos.
- Procesamiento de documentos largos: el contexto de 131.072 tokens permite resumir, extraer informacion o generar codigo a partir de bases de codigo y documentacion extensas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el checkpoint en vLLM (no re-ejecutados en este pack):

| Benchmark | Resultado |
|---|---|
| HE+ | 91,5 |
| MBPP+ | 79,4 |
| GSM8K | 98,5 |
| GPQA | 79,8 |

Rendimiento medido en Basalt 9167453 (0.4.1), 2x RTX 5060 Ti 16 GB, reparto por capas (0-31 y 32-63), contexto 131.072, KV int8, `--spec 16`:

| Metrica | Valor |
|---|---|
| Prefill 512 / 4k / 32k / 64k | 3360 / 3730 / 5164 / 4457 tok/s |
| Decode prosa, 512 tokens, temp 0.7 | 62,5 tok/s (aceptacion de borrador 0,39) |
| Decode codigo, 512 tokens, temp 0.7 | 75,4 tok/s (aceptacion de borrador 0,47) |
| Harness interno | 15/15 en 26 segundos |

## Requisitos de hardware

- VRAM estimada: el pack ocupa 23,7 GB en disco; en inferencia con KV int8 y contexto de 131.072 tokens se sirvio en 2x RTX 5060 Ti de 16 GB (32 GB totales) con reparto por capas.
- GPU recomendadas: 2x RTX 5060 Ti 16 GB (configuracion medida por el autor); para contexto completo y mayor margen, GPU de 24 GB o superiores (RTX 4090, A100, H100) son opciones razonables, aunque no hay mediciones publicadas en esas tarjetas.
- Cabe en GPU de consumo: si, en configuracion multi-GPU de dos tarjetas de 16 GB; no se ha documentado su ajuste en una sola GPU de consumo.
- Opciones de despliegue: Basalt (`basalt serve Qwen3.8-27B-Terse-Coder-NVFP4.basalt --spec 16 --kv int8`); el checkpoint original se evaluo en vLLM. No se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill entre 3360 y 5164 tok/s segun longitud; decodificacion de 62,5 tok/s en prosa y 75,4 tok/s en codigo con decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27b-Terse-Coder-Basalt | 27B | 131.072 | Apache 2.0 | Hugging Face (Basalt) | Cuantizacion mixta NVFP4/FP8, borrador especulativo incluido |
| Qwen/Qwen3.8-27B | 27B | no disponible | Apache 2.0 | Hugging Face | Modelo base sin fine-tune Terse-Coder |
| Shockem/Qwen3.8-27b-Terse-Coder | 27B | no disponible | Apache 2.0 | Hugging Face | Checkpoint pre-cuantizacion del que deriva este pack |
| Shockem/Qwen3.8-27b-Terse-Coder-NVFP4 | 27B | no disponible | Apache 2.0 | Hugging Face | Checkpoint NVFP4 origen del pack |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks declarados (HE+ 91,5, MBPP+ 79,4, GSM8K 98,5, GPQA 79,8) se midieron en vLLM sobre el checkpoint original y no se han re-ejecutado en este pack Basalt; el rendimiento real puede diferir.
- La compresion de cadenas de pensamiento a una decima parte puede aumentar el riesgo de errores en tareas de razonamiento complejo fuera del dominio de codigo.
- No se especifican los idiomas soportados ni datos de sesgo; el modelo base Qwen tiene sesgos conocidos no cuantificados aqui.
- Riesgo de alucinacion inherente a modelos de lenguaje, sin datos especificos de mitigacion en la informacion disponible.
- El despliegue documentado depende de la herramienta Basalt y de una configuracion multi-GPU; no hay soporte documentado para llama.cpp, Ollama o TGI.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen (© Qwen Team, Alibaba Cloud).
- El contexto maximo medido (131.072 tokens) se alcanzo con KV int8 y reparto por capas; en configuraciones menores puede ser necesario reducir el contexto.

## Enlaces

- Hugging Face: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-Basalt
- Modelo base del fine-tune: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder
- Checkpoint NVFP4 origen: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-NVFP4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Borrador especulativo: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Plantilla de chat para agentes: https://huggingface.co/Shockem/froggeric-terse-coder
