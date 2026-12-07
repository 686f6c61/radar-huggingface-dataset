# pythainlp/pythaiasr-typhoon-asr-edge-onnx

## Resumen

pythaiasr-typhoon-asr-edge-onnx es una exportacion a formato ONNX del modelo de reconocimiento automatico del habla (ASR) typhoon-ai/typhoon-asr-edge, publicada por el equipo de PyThaiNLP. Se trata de un modelo especializado en transcripcion de audio en tailandes, distribuido como artefacto cuantizado y optimizado para inferencia en entornos de borde (edge), lo que permite ejecutarlo sin dependencia de frameworks de deep learning pesados y con un consumo de recursos reducido.

El modelo base, typhoon-ai/typhoon-asr-edge, pertenece a la familia Typhoon de SCB 10X (Typhoon AI), orientada al ecosistema linguistico tailandes. Esta variante ONNX conserva la funcionalidad de transcripcion pero prioriza portabilidad y despliegue ligero, lo que la hace adecuada para aplicaciones moviles, dispositivos embebidos o servicios con requisitos estrictos de latencia y memoria.

La relevancia actual del modelo radica en que cubre un hueco concreto: ASR de calidad para tailandes con empaquetado listo para produccion en runtime ONNX. El repositorio ocupa aproximadamente 0,2 GB, lo que refleja un modelo de parametros reducidos, coherente con su etiqueta "edge". No se dispone de informacion publica sobre el numero exacto de parametros ni sobre la longitud de contexto de audio en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; el modelo base es typhoon-ai/typhoon-asr-edge) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible (ventana de audio; no especificada) |
| Tipos de cuantizacion | cuantizado (el tag indica base_model:quantized); nivel exacto no disponible |
| Idiomas soportados | tailandes (th) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de detalles publicados sobre la arquitectura interna del modelo base en la informacion proporcionada. Por la naturaleza de la tarea (automatic-speech-recognition) y el empaquetado ONNX orientado a edge, cabe esperar un encoder acustico compacto con un decodificador de texto, pero no se confirma en la documentacion disponible. Tampoco se especifican el volumen de datos de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de ajuste como RLHF, DPO o destilacion.

La innovacion tecnica documentada de esta variante es la exportacion a ONNX con cuantizacion, que habilita inferencia en runtimes ligeros (ONNX Runtime) y despliegue en plataformas sin GPU dedicada. El modelo base pertenece a la familia Typhoon ASR, cuyo objetivo declarado es el reconocimiento de voz en tailandes; los detalles de su entrenamiento no constan en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en tailandes.
- Inferencia mediante ONNX Runtime, con soporte para ejecucion en CPU y aceleracion opcional.
- Modelo cuantizado, orientado a despliegue en dispositivos de recursos limitados (edge).
- Salida de transcripcion de audio; no consta soporte de diarizacion, marcas de tiempo ni traduccion.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue: limitada a tailandes segun la etiqueta de idioma.
- No consta modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones en tailandes: el modelo convierte grabaciones de audio en texto para actas y busqueda posterior, con despliegue en servidor mediante ONNX Runtime sin necesidad de stack de deep learning completo.
- Subtitulado de contenido audiovisual: integracion en pipelines de postproduccion para generar subtitulos en tailandes de videos y podcasts, aprovechando el empaquetado ligero para procesar lotes en CPU.
- Asistentes de voz en dispositivos moviles: al ser un modelo edge en ONNX, puede embeberse en aplicaciones Android o iOS para dictado y comandos de voz sin enviar audio a la nube, reduciendo latencia y preservando privacidad.
- Atencion al cliente por voz: transcripcion de llamadas en tailandes para su analisis, clasificacion y enrutamiento en centros de contacto, con inferencia en infraestructura propia.
- Accesibilidad: generacion de transcripciones en tiempo real para personas con discapacidad auditiva en entornos de habla tailandesa, desplegando el modelo en hardware de bajo coste.
- Investigacion linguistica y NLP en tailandes: produccion de corpus transcritos a partir de audio para entrenar o evaluar otros modelos de la familia PyThaiNLP, aprovechando la licencia cc-by-sa-4.0 para uso academico y compartido.
- Procesamiento por lotes en servidores sin GPU: al estar en ONNX y cuantizado, permite transcripcion masiva de archivos de audio en maquinas CPU, con coste operativo contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo edge cuantizado en ONNX de aproximadamente 0,2 GB de repositorio, es probable que quepa en memoria de CPU y en GPU de gama baja, pero no se confirma.
- GPU recomendadas: no disponibles; el formato ONNX permite ejecucion en CPU y en GPU compatibles con ONNX Runtime (CUDA, DirectML, CoreML), sin lista oficial de GPUs validada.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido del artefacto, aunque no se documenta.
- Opciones de despliegue: ONNX Runtime (CPU y proveedores de ejecucion), integracion en aplicaciones moviles y embebidas; no consta soporte nativo de vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pythaiasr-typhoon-asr-edge-onnx | ASR edge | th | ONNX | cc-by-sa-4.0 | Hugging Face |
| typhoon-ai/typhoon-asr-edge (base) | ASR edge | th | no disponible | no disponible | Hugging Face |
| Whisper (OpenAI) | ASR multilingue | multilingue (incluye th) | safetensors, GGUF, ONNX | MIT | Hugging Face, repos oficiales |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a caracteristicas de formato, licencia e idioma.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse para tailandes, puede presentar menor precision con acentos regionales, ruido de fondo o habla coloquial no representada en los datos.
- Riesgo de alucinacion: los modelos ASR pueden generar texto plausible no presente en el audio, especialmente en segmentos ruidosos o silenciosos; se recomienda validacion en produccion.
- Limitaciones de contexto o idioma: solo tailandes; no se especifica la ventana maxima de audio ni el comportamiento con audio largo.
- Restricciones de licencia: cc-by-sa-4.0 permite uso comercial pero exige atribucion y compartir obras derivadas bajo la misma licencia; conviene revisar la compatibilidad con productos propietarios.
- Caveat de produccion: al ser una exportacion cuantizada, puede existir una perdida de precision respecto al modelo base; no se documenta el nivel de cuantizacion ni el impacto medido.
- El repositorio no incluye informacion sobre parametros, arquitectura ni evaluacion, lo que dificulta la estimacion de calidad sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pythainlp/pythaiasr-typhoon-asr-edge-onnx
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-asr-edge
- Organizacion PyThaiNLP en Hugging Face: https://huggingface.co/pythainlp
- Organizacion Typhoon AI en Hugging Face: https://huggingface.co/typhoon-ai
