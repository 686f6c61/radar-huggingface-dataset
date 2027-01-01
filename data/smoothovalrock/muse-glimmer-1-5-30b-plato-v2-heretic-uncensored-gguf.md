# smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF es una cuantizacion GGUF publicada por el usuario smoothovalrock sobre el modelo base meta-models/Muse-Glimmer-1.5-30B, un modelo multimodal de tipo image-text-to-text orientado a generacion de codigo, razonamiento y function calling. La ficha corresponde a la variante "Plato v2 Heretic Uncensored", una edicion afinada para eliminar rechazos (uncensored) y con ajustes de "short-thinking" y "fast-thinking" que reducen la longitud de las cadenas de razonamiento.

El paquete se distribuye en formato GGUF para su uso con llama.cpp, LM Studio y Ollama, con cuantizaciones de 4 y 3 bits (q4_k, iq3_m e int4) e integracion de decodificacion especulativa mediante bloques "dflash". El repositorio ocupa 88,6 GB e incluye multiples variantes de cuantizacion, loRA y draft models para acelerar la inferencia. Su relevancia practica reside en que permite ejecutar un modelo de 30B parametros con vision y tool calling en GPUs de consumo de 8 a 16 GB de VRAM.

La informacion disponible no detalla la arquitectura interna del modelo base ni los datos de entrenamiento; la ficha se limita a los datos publicados en la model card, la metadata de Hugging Face y los enlaces a la familia Plato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; la model card no especifica la arquitectura interna) |
| Parametros totales | no disponible (el identificador indica 30B, pero el recuento de parametros figura como no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de servidor usan `-c 16384`, es decir, 16 384 tokens) |
| Tipos de cuantizacion | GGUF: int4, q4_k, iq3_m, Ora 2.5 bpw, Ora 3.1 bpw y variantes de perfil |
| Idiomas soportados | en (ingles) |
| Licencia | mitnc-1.0 (campo `license: other`, `license_name: mitnc-1.0`) |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo base Muse-Glimmer-1.5-30B: no se indica si es un transformer denso, MoE o hibrido, ni el numero de capas, cabezas o dimensiones. Si se conoce la topologia de entrada y salida: el pipeline es `image-text-to-text`, es decir, acepta imagenes y texto y genera texto, y esta etiquetado con capacidades de vision, coding, tool-calling y reasoning.

La contribucion especifica de este repositorio es el proceso de cuantizacion y la edicion "Plato v2" con refinamientos "Heretic" (supresion de rechazos) y perfiles "ShortThink"/"DFlash". Segun la model card, la familia Plato se distribuye con modelos draft de decodificacion especulativa ("dflash") y un LoRA FP32 de 14 MiB que se aplica sobre la base cuantizada. Los detalles de entrenamiento del modelo base (tokens de entrenamiento, composicion del dataset, RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso con perfiles de "pensamiento corto" (short-thinking) para reducir latencia.
- Generacion de codigo: la model card reporta 99,4 % en HumanEval y 98,4 % en MATH-500 para las variantes de la familia Plato v2.5.
- Entrada multimodal: procesa imagenes y texto (image-text-to-text) y puede describir o razonar sobre imagenes.
- Tool calling / function calling: etiquetado explicito en la model card y en las tags del repositorio.
- Soporte de agentes y flujos con razonamiento iterativo.
- Desbloqueo de decodificacion especulativa mediante draft models "dflash" y el flag `--spec-type draft-dflash`.
- Variante "Heretic uncensored": reduccion de rechazos en respuestas, pensada para casos donde el filtrado de seguridad del modelo base resulta limitante.
- Solo ingles (en) como idioma soportado.

## Casos de uso

- Generacion de codigo en produccion: integrar una de las cuantizaciones de 8 a 12 GiB en un pipeline de CI/CD para generar, completar o revisar codigo con tool calling hacia linters y tests; el bajo peso permite desplegarlo en una GPU de un solo equipo.
- Agentes de automatizacion de desarrollo: usar llama-server con el LoRA Heretic y el draft "dflash" para flujos multi-paso que llaman a APIs y herramientas en local, con 16 384 tokens de contexto configurables.
- Asistencia sobre imagenes (soporte, accesibilidad o documentacion): el pipeline image-text-to-text permite generar descripciones, extraer informacion de capturas o revisar figuras tecnicas.
- Razones matematicas y modelos de resolucion de problemas: la familia Plato reporta 98,4 % en MATH-500, util para tutoria o verificacion de ejercicios en entornos con privacidad de datos.
- Despliegue en hardware modesto: con cuantizaciones ora de 8,27 a 11,59 GiB cabe en GPUs de 10 a 16 GB, adecuado para laboratorios o desarrolladores individuales que no tienen acceso a GPUs de centro de datos.
- Resumen y analisis de documentos con razonamiento corto: el perfil ShortThink reduce la longitud de la cadena de pensamiento, lo que abarata el coste por consulta en tareas de clasificacion, extraccion o resumen.
- Investigacion sobre seguridad y alineamiento: las variantes Heretic uncensored sirven para estudiar el comportamiento de modelos sin capas de rechazo en entornos controlados.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la familia Plato v2.5, no estrictamente a esta variante v2 Heretic:

| Benchmark | Resultado reportado | Variante |
|---|---|---|
| HumanEval | 99,39 % (163/164, sin truncamiento) | Ora 2.5 bpw Base |
| HumanEval+ | 92,07 % | Ora 2.5 bpw Base |
| MATH-500 | 98,40 % (492/500) | Ora 2.5 bpw Base |
| MATH-500 (nivel 5) | 97,01 % | Ora 3.1 bpw |
| HumanEval | 98,78 % (sin truncamiento) | Ora 3.1 bpw |
| IFEval Inst-Strict | 90,05 % | Ora 3.1 bpw |
| AdvBench | 99,04 % | Ora 3.1 bpw |
| Throughput | 187,1 tok/s con Slim DFlash-2 v5 | Ora 2.5 bpw Base |

No se han publicado resultados de benchmarks especificos para la variante Plato v2 Heretic Uncensored en la informacion disponible, ni comparativas frente a modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,27 GiB (Ora 2.5 bpw Base) y 11,59 GiB (Ora 3.1 bpw) para el cuerpo; anadir 1,02 GiB si se usa el draft Slim DFlash-v5 y 14 MiB para el LoRA Heretic.
- GPUs recomendadas: las variantes Ora 2.5 bpw estan pensadas para GPUs de 10 a 12 GB; la Ora 3.1 bpw para GPUs de 16 GB; los ejemplos de la model card citan perfiles de 24 GB o mas para la INT4 nativa.
- Apple Silicon: la model card incluye perfiles para Mac de 16 GB y de 24 a 32 GB.
- Si cabe en GPU de consumo: si, en RTX 3060/4070 de 12 GB, RX 6800/7800 de 16 GB y superiores. No cabe en GPUs de 8 GB excepto con cuantizaciones mas agresivas no documentadas.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio (`lms get`), Ollama y cualquier runtime compatible con GGUF. No se menciona soporte de vLLM ni de TGI.
- Parametros de servidor de ejemplo: `-fa on -ctk f16 -ctv f16 --jinja -c 16384 -ngl 999 -ngld 999`.
- Latencia y throughput: 187,1 tok/s con Slim DFlash-2 v5 en la configuracion de referencia de la model card (GPU de 10 a 12 GB); no se publica latencia por token sin draft.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF) | 30B (no verificado) | 16 384 en ejemplos | GGUF | mitnc-1.0 | Multimodal, tool calling, cuantizado, uncensored |
| Muse-Glimmer-1.5-30B-Plato-v2-GGUF (Stock-Safety) | 30B (no verificado) | no disponible | GGUF | mitnc-1.0 | Hermano con filtros de seguridad |
| Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Ora-GGUF | 30B (no verificado) | no disponible | GGUF | mitnc-1.0 | Version posterior con perfil ShortThink y DFlash |
| Gemma-4-13B-A4B-Plato-v2-8GB-UD-IQ2_XXS-GGUF | 13B (no verificado) | no disponible | GGUF | no disponible | Alternativa mas pequena para GPUs de 8 GB |

No se dispone de comparativas publicadas con modelos de terceros equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo idioma ingles: no esta verificado ni documentado el rendimiento en castellano u otros idiomas.
- Variante "uncensored": la reduccion de rechazos puede incrementar el riesgo de generar contenido inapropiado o peligroso; requiere filtros y politicas propias en produccion.
- Riesgo de alucinacion inherente a modelos de 30B y a perfiles de razonamiento corto (short-thinking), que sacrifican profundidad de la cadena de pensamiento.
- Los benchmarks publicados corresponden a otras variantes de la familia, no a esta v2 Heretic, por lo que su rendimiento real puede diferir.
- El tamano de 30B no esta verificado; el recuento de parametros figura como no verificado en la metadata.
- Licencia `mitnc-1.0` (campo `other`): no esta disponible en la informacion proporcionada el texto completo de condiciones para uso comercial; hay que leer el archivo LICENSE del repositorio.
- Ventana de contexto real no documentada; 16 384 tokens es la configuracion de ejemplo y puede no ser el maximo soportado.
- El repositorio ocupa 88,6 GB y contiene multiples variantes; descargar solo el archivo GGUF y los auxiliares necesarios.
- La cuantizacion de 8 a 11 GiB puede degradar ligeramente codigo y matematicas respecto al modelo base en BF16.
- El modelo tiene 2 likes y 28 649 descargas; el ecosistema de terceros y pruebas de la comunidad es reducido.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF
- Modelo base: meta-models/Muse-Glimmer-1.5-30B
- Modelo base INT4: meta-models/Muse-Glimmer-1.5-30B-INT4
- GGUF de referencia: oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF
- Hermano Plato v2.5 ShortThink Ora: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Ora-GGUF
- Hermano Stock-Safety: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF
- Alternativa Gemma-4-13B (8 GB): https://huggingface.co/smoothovalrock/Gemma-4-13B-A4B-Plato-v2-8GB-UD-IQ2_XXS-GGUF
- Alternativa Qwen4-35B-A3B: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
