# tastudioby0mf99/tas-bangla-whisper

## Resumen

TAS Bangla Whisper es un paquete de modelos de reconocimiento automatico del habla (ASR) para bengali, distribuido en formato ggml para su uso con whisper.cpp. Lo publica el usuario tastudioby0mf99 como parte del componente de subtitulos automaticos de Text Animation Studio de 0MF99. No se trata de un modelo entrenado desde cero, sino de una conversion y cuantizacion de dos modelos Whisper ya existentes: BanglaASR (basado en Whisper small) y tugstugi_bengaliai-asr_whisper-medium (basado en Whisper medium).

El valor del repositorio es practico: ofrece pesos listos para ejecutar en whisper.cpp sin necesidad de conversion manual, con cuantizacion q5_0 que reduce el peso en disco y facilita la inferencia en CPU. El repo ocupa 1,7 GB e incluye los dos ficheros binarios. La licencia declarada es Apache-2.0, aunque el autor indica que cada fichero hereda la licencia del modelo original (MIT para el small y Apache-2.0 para el medium).

Por su naturaleza derivada, la ficha tecnica se apoya en las caracteristicas conocidas de la familia Whisper (arquitectura transformer encoder-decoder, contexto de audio de 30 segundos) y en los datos explicitos de la model card. Cualquier dato no confirmado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, variantes small y medium) |
| Parametros totales | no disponible en la model card (Whisper small ~244 M; Whisper medium ~769 M segun la arquitectura base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | q5_0 (ggml) |
| Idiomas soportados | bengali (bn) |
| Licencia | apache-2.0 (el fichero small deriva de un modelo MIT; el medium, de uno Apache-2.0) |
| Formato de pesos | ggml (.bin) para whisper.cpp |

## Arquitectura y entrenamiento

Los dos ficheros incluidos son conversiones a ggml de modelos Whisper preentrenados. Whisper es un transformer encoder-decoder con atencion multitarea que procesa espectrogramas de audio en ventanas de 30 segundos y genera transcripciones o traducciones de forma autorregresiva. El repositorio no aporta informacion sobre el entrenamiento original: ni numero de tokens, ni composicion del dataset, ni si hubo ajuste fino con RLHF o DPO. Todo el merito del entrenamiento corresponde a bangla-speech-processing y a bengaliAI/tugstugi.

La unica innovacion tecnica atribuible al autor es la conversion a ggml y la cuantizacion a q5_0, que permite ejecutar los modelos con whisper.cpp en CPU y en hardware modesto. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni modos de razonamiento.

## Capacidades

- Transcripcion de voz a texto en bengali (bn) a partir de audio.
- Ejecucion en whisper.cpp, lo que habilita inferencia en CPU y en dispositivos sin GPU dedicada.
- Generacion de subtitulos automaticos (caso de uso declarado: Auto captions de Text Animation Studio).
- Dos niveles de calidad/tamano: variante small (q5) y variante medium (q5).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio mas alla de la transcripcion estandar de Whisper.
- Capacidades multilingues: limitadas al bengali segun la etiqueta de idioma del repositorio.

## Casos de uso

- Subtitulacion automatica de video en bengali: integrar el fichero ggml en whisper.cpp para generar subtitulos sincronizados en herramientas de edicion o pipelines de publicacion, aprovechando que el formato ya esta listo para el runtime.
- Transcripcion de reuniones y entrevistas en bengali: ejecutar el modelo medium en CPU para obtener transcripciones de audio de hasta 30 segundos por ventana, encadenando segmentos para grabaciones largas.
- Prototipado rapido en entornos sin GPU: el formato ggml y la cuantizacion q5_0 permiten desplegar ASR en portatiles o servidores modestos sin instalar frameworks de deep learning completos.
- Generacion de subtitulos en herramientas de animacion y motion graphics: el caso de uso original del autor, donde el modelo alimenta la funcion de auto captions de Text Animation Studio.
- Indexacion y busqueda de contenido audiovisual en bengali: transcribir archivos de audio para alimentar motores de busqueda o sistemas de recuperacion de informacion.
- Accesibilidad: convertir discursos o clases en bengali a texto para personas con discapacidad auditiva, usando la variante small cuando la latencia o los recursos sean limitados.
- Evaluacion comparativa de ASR en bengali: disponer de dos tamanos en el mismo formato facilita pruebas de calidad frente a coste computacional en un mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER, MMLU, HumanEval ni ninguna otra metrica, y tampoco se aportan cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser formato ggml para whisper.cpp, la inferencia puede ejecutarse en CPU con RAM del orden de cientos de MB a pocos GB segun la variante (small o medium) y la cuantizacion q5_0.
- GPU recomendadas: no se especifican; whisper.cpp permite ejecucion en CPU y, opcionalmente, aceleracion con CUDA, Metal o Vulkan.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano de las variantes small y medium en q5_0, aunque no hay cifras oficiales en el repositorio.
- Opciones de despliegue: whisper.cpp es el runtime objetivo declarado; no se mencionan vLLM, Ollama, TGI ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| TAS Bangla Whisper (small q5) | ~244 M (arquitectura base) | ventanas de 30 s | bn | Apache-2.0 (deriva de MIT) | ggml |
| TAS Bangla Whisper (medium q5) | ~769 M (arquitectura base) | ventanas de 30 s | bn | Apache-2.0 | ggml |
| bangla-speech-processing/BanglaASR | no disponible | ventanas de 30 s | bn | MIT | safetensors (original) |
| bengaliAI/tugstugi_bengaliai-asr_whisper-medium | no disponible | ventanas de 30 s | bn | Apache-2.0 | safetensors (original) |

La comparativa se limita a los modelos de origen, ya que la informacion proporcionada no incluye otros sistemas ASR en bengali con datos verificables.

## Limitaciones y advertencias

- Modelo derivado: no hay entrenamiento propio; la calidad depende enteramente de los modelos originales de bangla-speech-processing y bengaliAI/tugstugi.
- Sin benchmarks publicados: no es posible verificar el WER ni comparar el rendimiento con alternativas de forma objetiva.
- Idioma unico: solo bengali; no se debe esperar buen rendimiento en otros idiomas.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto plausible en segmentos con ruido o silencio.
- Licencias mixtas: el fichero small deriva de un modelo MIT y el medium de uno Apache-2.0; conviene revisar las condiciones de cada modelo original antes de uso comercial.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- Formato especifico: los pesos estan pensados para whisper.cpp; usarlos en otros runtimes requerira conversion adicional.
- Fecha de creacion futura (2026-12-10): dato atipico que conviene verificar antes de confiar en la trazabilidad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/tastudioby0mf99/tas-bangla-whisper
- Modelo de origen (small): bangla-speech-processing/BanglaASR (referenciado en la model card, sin URL directa)
- Modelo de origen (medium): bengaliAI/tugstugi_bengaliai-asr_whisper-medium (referenciado en la model card, sin URL directa)
- Runtime: whisper.cpp (https://github.com/ggerganov/whisper.cpp)
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
