# silverstark/carnatic-raga-ai-backup

## Resumen

Carnatic Raga AI es un prototipo en Python desarrollado por el usuario silverstark que aborda el problema de la percepcion y sintesis de musica carnatí (la tradicion clasica del sur de la India) mediante procesamiento digital de senal y tecnicas de analisis espectral. El sistema escucha una interpretacion vocal, estima la tonica del cantante (Adhara Shadjam), identifica el raga interpretado y puede generar drones de tanpura y sintetizar melodias vocales con microtonalidad y gamakas. No se trata de un modelo de lenguaje ni de una red neuronal entrenada con pesos publicados: la model card describe una arquitectura de pipeline de senal con etapas encadenadas (seguimiento de tono YIN, estimador de tonica, analisis de distribucion de clases de tono, transcripcion de swaras y emparejamiento de prayogas).

El repositorio tiene un tamano de 0.0 GB, cero descargas y cero likes, y fue creado el 30 de noviembre de 2026. La model card indica licencia MIT y una aplicacion desplegada con SDK docker en el puerto 7860, pero no se especifican pesos, parametros, contexto ni idiomas. La relevancia actual es limitada: se trata de un prototipo educativo y de investigacion musical, no de un modelo fundacional evaluable en terminos de benchmarks de NLP.

Dado que la informacion disponible no incluye arquitectura transformer, parametros, dataset de entrenamiento ni resultados de benchmarks, esta ficha documenta lo que el autor declara en la model card y marca explicitamente como "no disponible" todo aquello que no se puede verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de procesamiento de senal: seguimiento de tono YIN, estimador de tonica, analisis de distribucion de clases de tono (PCD) de 120 bins, transcripcion de swaras y motor de identificacion de ragas; no es un transformer |
| Parametros totales | no disponible (no se publican pesos ni recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio; la CLI admite duraciones configurables, p. ej. `--duration 8` o `--duration 30`) |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | no disponible (la interfaz y la documentacion estan en ingles; el dominio musical es carnatí) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de codigo Python; no se listan safetensors, GGUF ni checkpoints) |

## Arquitectura y entrenamiento

La arquitectura descrita es un pipeline determinista de etapas secuenciales orientado a analisis de audio monofonico vocal. La primera etapa es un seguidor de tono YIN sub-muestra que produce la frecuencia fundamental f0(t) en tiempo real. La segunda estima la tonica del cantante (Adhara Shadjam), por ejemplo D3 = 146,8 Hz, de forma automatica o mediante el flag `--tonic`. A continuacion se normaliza la altura en cents y se pliega por octavas mediante cents(t) = 1200 * log2(f0 / f_S). Sobre esa representacion se calcula una distribucion de clases de tono (PCD) de 120 bins suavizada con gaussianas, que alimenta un motor de analisis de diadas y un transcriptor de gamakas y swaras (S, R1, R2, G2, G3, M1, M2, P, D1, D2, N2, N3). Finalmente, un emparejador de prayogas caracteristicas penaliza las Anya Swaras y produce una lista rankeada de ragas candidatos con puntuacion de confianza.

El modulo `theory.py` codifica las 12 swarasthanas, el marco de los 72 Melakarta y las definiciones de Janya con prayogas caracteristicas. El modulo `tanpura.py` implementa un sintetizador acustico de tanpura de cuatro cuerdas (Pa - Sa' - Sa' - Sa) con resonancia jawari, y `synth.py` genera voces sinteticas con splines de tono continuo y modelado de gamakas (jaru, kampita). No se documenta ningun proceso de entrenamiento con datos, ni numero de tokens, ni RLHF/DPO, ni ajuste fino: el sistema se basa en reglas, teoria musical codificada y procesamiento de senal, no en aprendizaje automatico supervisado con un corpus publicado.

## Capacidades

- Identificacion de ragas a partir de archivos de audio (.wav, .mp3, .flac) mediante `carnatic_cli.py identify`.
- Escucha en directo por microfono con cuenta atras, grabacion, grafico de distribucion de swarasthanas e impresion del raga identificado con prayogas coincidentes (`listen --duration 8 --tonic D3`).
- Estimacion automatica de la tonica del cantante o especificacion manual por nota (p. ej. `--tonic D3`) o por frecuencia (p. ej. `--tonic 146.8`).
- Seguimiento de contornos de tono continuos y normalizacion en cents con plegado de octavas.
- Transcripcion de swaras y deteccion de gamakas y vishesha sancharas.
- Penalizacion de Anya Swaras para descartar ragas incompatibles.
- Generacion de drones acusticos de tanpura de cuatro cuerdas con resonancia jawari (`tanpura --tonic D3 --duration 30 --output my_tanpura.wav`).
- Sintesis de demostraciones vocales de un raga con portamento (jaru) y oscilaciones (kampita gamakas) (`sing Kalyani --tonic D3 --output kalyani_demo.wav`).
- Listado de ragas soportados con escalas, Arohana/Avarohana, Vadi/Samvadi y descripciones (`list-ragas`).
- Suite de verificacion automatizada sobre ocho ragas (`test_raga_recognition.py`).
- No se declara soporte de tool calling, agentes, vision, audio generativo general ni capacidades multilingues.

## Casos de uso

- Educacion musical carnatí: un estudiante canta un raga y el sistema devuelve la distribucion de swarasthanas y el raga identificado, lo que permite practicar la afinacion y la consistencia del prayoga sin necesidad de un profesor presente.
- Herramienta de practica con tonica personalizada: el cantante fija su shruti (`--tonic D3`) y el sistema normaliza el analisis a su registro, de modo que el feedback es independiente de la tesitura vocal.
- Acompanamiento de practica: generacion de un drone de tanpura de cuatro cuerdas con jawari durante 30 segundos o mas, util para ensayar sin instrumentistas ni grabaciones externas.
- Demostracion de ragas: sintesis de melodias vocales con jaru y kampita para ilustrar como suena un raga concreto (p. ej. Kalyani) a estudiantes que aun no lo reconocen auditivamente.
- Investigacion en etnomusicologia computacional: el pipeline PCD de 120 bins con suavizado gaussiano y la penalizacion de Anya Swaras sirven como linea base reproducible para experimentos de identificacion de ragas sobre corpus vocales monofonicos.
- Archivado y catalogacion de grabaciones: procesar un lote de archivos .wav de interpretaciones vocales para etiquetar ragas y tonicas de forma automatica antes de la revision humana.
- Desarrollo de aplicaciones musicales: el CLI y los modulos (`theory.py`, `pitch.py`, `identifier.py`, `tanpura.py`, `synth.py`) se pueden importar como biblioteca en una app web desplegada con Docker en el puerto 7860, segun indica la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una suite de verificacion automatizada sobre ocho ragas (`test_raga_recognition.py`) y un archivo de ejemplo `benchmark_audio/mohanam_test.wav`, pero no se aportan tasas de acierto, matrices de confusion ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el sistema no carga pesos de red neuronal en GPU. El procesamiento es de CPU sobre audio monofonico.
- GPU recomendadas: no disponibles; no se documenta uso de GPU ni aceleracion por hardware.
- Compatibilidad con GPU de consumo: irrelevante para el pipeline descrito; cualquier CPU capaz de ejecutar Python y las dependencias de audio deberia bastar.
- Opciones de despliegue: CLI en Python (`carnatic_cli.py`) y aplicacion Docker con SDK docker en el puerto 7860, segun la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de sistema.
- Latencia y throughput: no disponibles. La CLI admite ventanas de captura configurables (`--duration 8`, `--duration 30`), pero no se publican tiempos de proceso ni de sintesis.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de identificacion de ragas carnatí, ni resultados que permitan una comparacion cuantitativa con alternativas como clasificadores supervisados de ragas o herramientas de analisis de pitch genericas. Tampoco se dispone de datos de parametros, contexto o rendimiento del propio sistema para establecer una tabla comparativa fiable.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento; cualquier expectativa de uso como LLM es incorrecta.
- No se publican pesos ni checkpoints; el repositorio tiene 0.0 GB y cero descargas, por lo que no hay evidencia de que el codigo funcione mas alla de lo que declara la model card.
- El sistema esta disenado para audio vocal monofonico; no se documenta robustez frente a polifonia, percusion, ruido de fondo o grabaciones de concierto.
- La identificacion de ragas depende de la estimacion correcta de la tonica; una tonica mal estimada o mal especificada invalida la normalizacion en cents y, por tanto, la clasificacion.
- La cobertura de ragas es limitada: la suite de prueba cubre ocho ragas y el comando `list-ragas` muestra los soportados, pero no se especifica el total ni la cobertura de los 72 Melakarta y sus Janya.
- Riesgo de falsos positivos en la clasificacion: el emparejamiento de prayogas y la penalizacion de Anya Swaras son heuristicas basadas en reglas, sin validacion estadistica publicada.
- Sesgos: el sistema codifica una unica tradicion teorica (carnatí del sur de la India) con sus 12 swarasthanas y 72 Melakarta; no cubre otras tradiciones (hindustani, percutiva, etc.) ni variantes regionales de afinacion.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero al no haber pesos ni validacion publicada, el uso en produccion requiere auditoria propia del codigo.
- La fecha de creacion del repositorio (30 de noviembre de 2026) es posterior a la fecha actual de referencia habitual; conviene verificar la vigencia y autenticidad del repositorio antes de depender de el.

## Enlaces

- Hugging Face: https://huggingface.co/silverstark/carnatic-raga-ai-backup
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
