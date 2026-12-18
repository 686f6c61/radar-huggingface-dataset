# WiTi4Bit/LFM3-1.7B-qnm

## Resumen

LFM3-1.7B-qnm es una cuantizacion del modelo LiquidAI/LFM3-1.7B, desarrollada por WiTi4Bit (POKDARTIK), orientada a inferencia local exclusivamente en CPU. El modelo base es un transformer denso de 1,73B parametros con arquitectura tri-hibrida (capas convolucionales, de atencion completa y de atencion deslizante) y una ventana de contexto de 262.144 tokens, disenado por Liquid AI para despliegue en dispositivos edge.

La relevancia de esta variante radica en su empaquetado en un unico fichero `model.qnm` que, segun el autor, permite ejecutar el modelo en un entorno CPU KVM con un pico de RAM de 8 GB y una velocidad de 4 tokens por segundo. No obstante, el proyecto presenta senales de inmadurez: el repositorio tiene cero descargas y cero likes, la model card contiene marcadores de plantilla sin rellenar (por ejemplo, el tamano del fichero aparece como `[Isi ukuran berkas model.qnm]`), y el runtime asociado no documenta comandos de compilacion ni de ejecucion completos.

Para desarrolladores e investigadores, esta ficha debe leerse como una evaluacion de un artefacto experimental de terceros, no como una alternativa consolidada al modelo oficial de Liquid AI. La informacion disponible sobre cuantizacion, precision numerica y metodologia de conversion es minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (`lfm3`, densa tri-hibrida) |
| Parametros totales | 1,73B (1.73B segun model card) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | no disponible (fichero `model.qnm`; precision no especificada) |
| Idiomas soportados | en, id, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | `model.qnm` (formato propietario del runtime de WiTi4Bit) |
| Vocabulario | 128.000 tokens |
| Capas | 24 (13 `conv`, 6 `full_attention`, 5 `sliding_attention`) |
| Tamano del repositorio | 1,0 GB |
| Modelo base | LiquidAI/LFM3-1.7B |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura tri-hibrida de 24 capas que combina 13 capas convolucionales, 6 capas de atencion completa y 5 capas de atencion deslizante. Esta mezcla busca reducir el coste computacional y de memoria frente a un transformer puramente atencional, manteniendo una ventana de contexto de 262.144 tokens y un vocabulario de 128.000 tokens. El modelo es denso (no Mixture of Experts), con 1,73B parametros totales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documenta la metodologia de cuantizacion empleada por WiTi4Bit para generar el fichero `model.qnm`: no se indica si es cuantizacion de 4, 8 o menos bits, ni si usa cuantizacion por grupo, ni que esquema numerico (entero, punto flotante de baja precision, etc.) aplica. La model card menciona un runtime dedicado en GitHub, pero el fragmento de instrucciones de uso aparece incompleto, con marcadores de plantilla sin sustituir.

## Capacidades

- Generacion de texto en 16 idiomas, incluidos espanol, ingles, aleman, frances, italiano, portugues, arabe, chino, japones, coreano, vietnamita, tailandes, hindi, ruso, polaco e indonesio.
- Razonamiento y conversacion multi-turno, segun las recomendaciones de muestreo del modelo base para chat, uso de herramientas y agentes.
- Soporte de tool calling y function calling, inferido de las recomendaciones de parametros del modelo base para "chat, tool use, agents".
- Capacidades de matematicas y STEM, con parametros de muestreo especificos recomendados por Liquid AI (`temperature=1.0`, `top_p=0.95`, `top_k=20`).
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Ejecucion en CPU sin GPU, gracias al runtime dedicado de WiTi4Bit.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Inferencia local en equipos sin GPU: el modelo puede ejecutarse en entornos CPU KVM con 8 GB de RAM, lo que permite desplegar generacion de texto en servidores economicos o maquinas de desarrollo sin acelerador grafico.
- Procesamiento de documentos largos en local: la ventana de 262.144 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o libros completos sin fragmentacion agresiva.
- Asistentes conversacionales multilingues en edge: con soporte para 16 idiomas, puede gestionar conversaciones multi-turno en dispositivos con recursos limitados, aunque la latencia de 4 tokens por segundo limita la interactividad.
- Automatizacion de tareas con tool calling: el modelo base esta recomendado para uso de herramientas y agentes, por lo que puede integrarse en flujos que invoquen APIs externas, aunque el runtime de cuantizacion no documenta explicitamente el soporte de plantillas de herramientas.
- Prototipado de pipelines de agentes en CPU: util para validar logicas de multi-step reasoning y planificacion antes de migrar a un modelo mayor o a un despliegue con GPU.
- Educacion e investigacion sobre cuantizacion: el artefacto sirve como caso de estudio de empaquetado propietario (`.qnm`) y de los riesgos de dependencia de runtimes de terceros.
- Generacion de codigo y matematicas en entornos aislados: con los parametros de muestreo recomendados para STEM, puede emplearse en tareas de resolucion de problemas y generacion de fragmentos de codigo, siempre que la latencia no sea critica.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados por el autor son de inferencia, no de calidad:

| Metrica | Valor |
|---|---|
| Hardware | CPU KVM (maquina Google Console) |
| Velocidad prefill/decode | 4 tok/sec |
| Pico de uso de RAM | 8 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni para el modelo cuantizado ni para el modelo base en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo esta disenado para ejecucion en CPU. El autor reporta un pico de 8 GB de RAM.
- GPU recomendadas: no disponibles; el runtime es exclusivamente CPU.
- Cabe en consumer GPU: no es el objetivo del artefacto; no se documenta soporte para CUDA, ROCm ni Metal.
- Opciones de despliegue: unicamente el runtime propietario `WiTi4Bit/runtime-LiquidAI-LFM3-1.7B-qnm` en GitHub. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput estimados: 4 tokens por segundo en CPU KVM segun el autor; no se especifica el modelo de CPU ni el numero de nucleos.
- Almacenamiento: repositorio de 1,0 GB, lo que sugiere pesos en torno a 4-8 bits por parametro, aunque la precision exacta no esta confirmada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-qnm (este) | 1,73B | 262.144 | lfm1.0 | Repo HF con 0 descargas; runtime CPU propietario | Cuantizacion de terceros, formato `.qnm` |
| LiquidAI/LFM3-1.7B | 1,73B | 262.144 | lfm1.0 | Modelo oficial en HF | Pesos originales, ecosistema estandar |
| Modelos de ~1,5-2B en formato GGUF (p. ej. familias Qwen o Llama) | ~1,5-2B | variable | variable | Amplia disponibilidad en llama.cpp, Ollama | Ecosistema maduro de cuantizacion y despliegue |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo oficial es el formato propietario y el runtime dedicado, que anaden una dependencia de terceros frente al ecosistema estandar de transformers y llama.cpp.

## Limitaciones y advertencias

- Artefacto experimental: el repositorio tiene cero descargas y cero likes, y la model card contiene marcadores de plantilla sin rellenar, lo que indica un proyecto en estado temprano o abandonado.
- Dependencia de un runtime propietario: la ejecucion requiere el repositorio `WiTi4Bit/runtime-LiquidAI-LFM3-1.7B-qnm`, cuyas instrucciones de compilacion y ejecucion aparecen incompletas en la model card.
- Metodologia de cuantizacion no documentada: se desconoce la precision numerica, el esquema de cuantizacion y las posibles perdidas de calidad frente al modelo base.
- Rendimiento limitado: 4 tokens por segundo en CPU KVM hace inviable el uso interactivo en tiempo real para la mayoria de aplicaciones de chat.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad del modelo cuantizado; la cuantizacion puede degradar el razonamiento y la fidelidad factual respecto al modelo base.
- Licencia LFM Open License v1.0: es una licencia "other" con condiciones especificas de Liquid AI; es necesario revisar el texto completo antes de cualquier uso comercial.
- Sesgos: no se documentan analisis de sesgos ni evaluaciones de seguridad en la informacion disponible.
- Idiomas: aunque se listan 16 idiomas, no se aportan metricas de calidad por idioma; el rendimiento en idiomas distintos del ingles puede ser desigual.
- Sin soporte documentado de herramientas en el runtime: aunque el modelo base soporta tool calling, no se confirma que el runtime `.qnm` implemente las plantillas necesarias.
- Formato no estandar: `model.qnm` no es compatible con transformers, llama.cpp ni otras herramientas habituales, lo que dificulta la portabilidad y la integracion en pipelines existentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WiTi4Bit/LFM3-1.7B-qnm
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Runtime CPU: https://github.com/WiTi4Bit/runtime-LiquidAI-LFM3-1.7B-qnm
- Anuncio y resultados de pruebas: https://x.com/PokDar_TIK/status/2130645783188034003
- Perfil del autor: https://github.com/WiTi4Bit
- POKDARTIK: https://pokdartik.or.id
