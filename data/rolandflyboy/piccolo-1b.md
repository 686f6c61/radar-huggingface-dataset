# RolandFlyBoy/Piccolo-1b

## Resumen
Piccolo-1-B es un modelo de lenguaje conversacional de muy pequeno tamano (50,3 millones de parametros) desarrollado por Roland Selmer (RolandFlyBoy) y publicado en Hugging Face bajo licencia MIT. Pese a su nombre "1b", el modelo tiene en realidad 50,3M de parametros: se trata de una implementacion densa de arquitectura Qwen3, con 8 capas, tamano oculto de 512 y 8 cabezas de atencion (4 de key-value). Su ventana de contexto es de 2.048 tokens y su vocabulario de 49.152 tokens.

El modelo esta entrenado para chat y para invocacion de herramientas (tool calling) en el formato de Qwen3. Su relevancia practica radica en su huella minima: los pesos en F16 ocupan unos 102 MB y la version cuantizada Q8_0 unos 55 MB, lo que permite ejecutarlo en CPU, en movil o en cualquier GPU de consumo con un consumo de memoria trivial. Es un modelo pensado para investigacion, experimentacion y tareas ligeras de conversacion, no para cargas de produccion exigentes.

La ficha se basa exclusivamente en la informacion publicada en el repositorio de Hugging Face a fecha de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (decoder denso) |
| Parametros totales | 50,3 millones (50.341.376) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | F16 y Q8_0 en GGUF; safetensors en el formato original |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF |

| Parametro adicional | Valor |
|---|---|
| Capas | 8 |
| Tamano oculto | 512 |
| Cabezas de atencion | 8 (4 de key-value) |
| Vocabulario | 49.152 tokens |
| Tamano del repositorio | 0,3 GB |
| Tamano de fichero F16 GGUF | 102 MB |
| Tamano de fichero Q8_0 GGUF | 55 MB |

## Arquitectura y entrenamiento
Piccolo-1-B emplea una arquitectura transformer de tipo decoder denso siguiendo el diseno de Qwen3, con 8 capas, dimension oculta de 512 y atencion con 8 cabezas de consulta y 4 de clave-valor (posiblemente atencion con grupos de consultas). El modelo fue entrenado en dos fases: un preentrenamiento sobre aproximadamente 9.000 millones de tokens y un ajuste supervisado (SFT) sobre 565 millones de tokens de respuesta por pasada.

Los datos de entrenamiento incluyen conjuntos con licencias abiertas: smol-smoltalk (Apache 2.0) para el ajuste supervisado, y datos web educativos, libros de texto y matematicas bajo ODC-BY y Wikipedia bajo CC-BY-SA-3.0 y GFDL para el preentrenamiento. La model card no menciona uso de RLHF, DPO ni una fase de razonamiento explicito. El modelo hereda el formato de chat y de invocacion de herramientas de Qwen3, lo que permite integrarlo con runners que ya reconocen ese formato.

## Capacidades
- Generacion de texto en ingles y conversacion multirrondo dentro de una ventana de 2.048 tokens.
- Invocacion de herramientas (tool calling) en el formato de Qwen3: las llamadas se devuelven como JSON entre las etiquetas think de Qwen3 y los resultados se pasan como mensajes de tipo `tool`.
- Entrenado especificamente para dos herramientas: `web_search` (con parametro `query`) y `read_file` (con parametro `path`); funciona mejor ofreciendo esas mismas herramientas con sus nombres, descripciones y parametros originales.
- Seguimiento basico de instrucciones y respuestas cortas, orientado a chat de bajo coste.
- Capacidad de identidad: el modelo se presenta como "Piccolo-1B" (identidad medida en un 90 %).
- No incluye vision, audio, modos de razonamiento extendido ni soporte multilingue declarado (solo ingles).

## Casos de uso
- Chat conversacional local en equipos modestos: con 55 MB en Q8_0 puede ejecutarse en CPU o en un movil mediante llama.cpp, LM Studio u Ollama, gestionando conversaciones breves dentro de los 2.048 tokens de contexto.
- Agentes ligeros con busqueda web: al estar entrenado para `web_search`, puede integrarse en un runner que ejecute la busqueda y devuelva los resultados como mensaje `tool`, empleandolo como planificador minimo en prototipos.
- Asistentes de lectura de ficheros: la herramienta `read_file` permite construir flujos sencillos de preguntas y respuestas sobre notas o documentacion local en un workspace.
- Base para investigacion sobre modelos pequenos: su tamano y licencia MIT lo hacen adecuado para experimentos de ajuste fino, cuantizacion, destilacion o analisis de comportamiento en un entorno academico o de laboratorio.
- Evaluacion de pipelines de tool calling: sirve para probar runners compatibles con Qwen3 (por ejemplo, servidores llama.cpp con `--jinja`) y verificar el parseo de llamadas a herramientas sin coste de infraestructura.
- Clasificacion y transformacion de texto muy ligera: tareas acotadas como resumir fragmentos cortos o reformatear salidas, siempre que se acepten las limitaciones de calidad del modelo.
- Integracion en prototipos de mlx-lm en Apple Silicon: permite probar inferencia local en Mac con safetensors y el runner `mlx_lm`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Bits por byte en texto reservado (binario de referencia de bits por byte) | 1,025 |
| Paradas limpias (clean stops) | 80 % |
| Seguimiento de instrucciones (IFEval, strict) | 16 % |
| Identidad | 90 % |
| Perplejidad Q8_0 respecto a precision completa | +0,26 % ± 0,11 % |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB incluso en F16; aproximadamente 55-70 MB para Q8_0 y unos 102 MB para F16, mas el coste del KV cache y el overhead del runtime.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1650, iGPU) e incluso en CPU y dispositivos moviles.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU moderna es sobrada. En A100 o H100 no tendria sentido salvo por pruebas de batch masivo.
- Opciones de despliegue: llama.cpp (CLI, servidor y `--jinja` para tool calls), LM Studio, Ollama y otros runners basados en llama.cpp; `transformers` con safetensors; `mlx-lm` en Apple Silicon; tambien compatible con text-generation-inference segun las etiquetas del repositorio.
- Latencia y throughput estimados: no disponibles. Por tamano de modelo se espera inferencia en milisegundos por token en CPU moderno y throughput muy alto en GPU con batching, pero no hay cifras publicadas.
- Parametros de muestreo recomendados por el autor: temperatura 0,7 y top-p 0,9. La plantilla de chat esta incluida en el tokenizer y en cada fichero GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tool calling | Disponibilidad |
|---|---:|---:|---|---|---|
| Piccolo-1-B | 50,3 M | 2.048 | MIT | Si (formato Qwen3) | Hugging Face (safetensors + GGUF) |
| Qwen3-0.6B | 600 M | mayor (no disponible en esta ficha) | Apache 2.0 (segun familia Qwen3) | Si | Hugging Face |
| SmolLM2-135M | 135 M | mayor (no disponible en esta ficha) | Apache 2.0 (segun repositorio original) | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con estas alternativas; se trata de modelos comparables por orden de magnitud de tamano y enfoque "small", pero las cifras de rendimiento no son contrastables con la informacion disponible.

## Limitaciones y advertencias
- Modelo muy pequeno: tiende a afirmar hechos incorrectos con confianza; cualquier dato relevante debe verificarse.
- Conocimiento limitado al conjunto de entrenamiento y sin actualizacion posterior; no conoce eventos recientes.
- Ventana de contexto muy corta (2.048 tokens), lo que limita conversaciones largas, documentos extensos y razonamiento multicadena.
- Solo ingles: no se ha validado su comportamiento en castellano ni en otros idiomas.
- Seguimiento de instrucciones debil (IFEval strict 16 %) y tasa de paradas limpias del 80 %; puede cortar respuestas o no terminar correctamente en algunas generaciones.
- Las herramientas estan entrenadas para `web_search` y `read_file` con esquemas concretos; otras herramientas no estan validadas y podrian fallar o generar llamadas malformadas.
- No probado para usos criticos en seguridad, medicina, ambito legal ni financiero.
- Licencia MIT: permite uso comercial y modificaciones, pero sin garantias; conviene revisar las licencias de los datos fuente (ODC-BY, CC-BY-SA-3.0, GFDL, Apache 2.0) si se redistribuyen derivados.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/RolandFlyBoy/Piccolo-1b
- No se han encontrado otros enlaces (paper, blog, demo, repositorio de codigo) en la informacion proporcionada.
