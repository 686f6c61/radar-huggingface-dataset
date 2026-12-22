# parallaxlabs/parallax-2.5

## Resumen

Parallax 2.5 (denominado "Parallax 2.6" en la model card) es un modelo multimodal de 9.000 millones de parametros desarrollado por Parallax Labs, afinado a partir de Qwen/Qwen3.5-9B. Esta disenado para cubrir razonamiento avanzado, programacion, matematicas, productividad y conversacion cotidiana, con soporte de entrada de texto e imagen y capacidad de tool calling para flujos agenticos.

El modelo hereda la arquitectura hibrida de Qwen3.5, que combina capas Gated DeltaNet con atencion completa, y anade dos etapas de ajuste supervisado (SFT) con un total de 12.000 ejemplos y 13,52 millones de tokens. Se distribuye bajo licencia Apache 2.0 en safetensors y en multiples cuantizaciones GGUF (de BF16 a Q2_K), lo que facilita su despliegue local en hardware de consumo.

Su relevancia actual radica en que ofrece un modelo multimodal de 9B con ventana de contexto arquitectonica de 262.144 tokens y licencia permisiva, orientado explicitamente a inferencia eficiente en equipos locales y a flujos de trabajo con herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet + atencion completa (base Qwen3.5) |
| Parametros totales | 9B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (maximo arquitectonico) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Parallax 2.5 se construye sobre Qwen3.5-9B, cuya arquitectura combina capas Gated DeltaNet (un mecanismo de estado recurrente lineal) con capas de atencion completa. Esta mezcla busca reducir el coste computacional en secuencias largas manteniendo capacidad de recuperacion de informacion precisa. El modelo conserva la torre de vision del modelo base, lo que le permite procesar entradas de imagen y texto.

El entrenamiento consistio en dos etapas de ajuste supervisado. La primera, de ajuste inicial, empleo 8.000 ejemplos y 9,85 millones de tokens. La segunda, de post-entrenamiento, uso 4.000 ejemplos y 3,67 millones de tokens, con enfasis en tool calling, programacion avanzada, razonamiento, seguimiento de instrucciones, calidad conversacional, identidad del modelo y seguridad. En total: 12.000 ejemplos y 13,52 millones de tokens. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con conciencia de contexto.
- Razonamiento matematico, cientifico y logico reforzado mediante post-entrenamiento.
- Programacion, depuracion y desarrollo de software.
- Comprension de imagenes (pipeline image-text-to-text), heredada de Qwen3.5.
- Tool calling y function calling estructurado para flujos agenticos.
- Seguimiento de instrucciones complejas y system prompts.
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingues: la model card solo declara ingles; no se documentan otros idiomas.
- Modo de razonamiento (etiquetas think) segun las etiquetas del repositorio.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historial extenso y documentacion de producto en la misma ventana.
- Generacion de codigo en produccion: su soporte de tool calling y su post-entrenamiento en programacion lo hacen apto para integrarse en pipelines de CI/CD, revision de codigo y generacion de parches con llamadas a herramientas.
- Asistentes agenticos multi-paso: la combinacion de function calling y razonamiento multi-paso permite orquestar tareas que requieren consultar APIs, interpretar resultados y decidir la siguiente accion.
- Analisis de documentos e imagenes: al aceptar entradas de imagen y texto, puede extraer informacion de capturas, diagramas o formularios y combinarla con texto para responder preguntas.
- Tutoria y resolucion de problemas matematicos: el refuerzo en razonamiento matematico y cientifico lo hace adecuado para explicar paso a paso ejercicios y verificaciones.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF Q4_K_M y Q3_K_M permiten ejecutar el modelo en GPU de consumo para prototipado y uso personal sin depender de la nube.
- Generacion asistida de documentacion tecnica: con contexto largo puede resumir repositorios, especificaciones y registros de cambios manteniendo coherencia entre secciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados oficiales se publicaran proximamente.

## Requisitos de hardware

- VRAM estimada para inferencia (9B parametros): aproximadamente 18-20 GB en BF16, 9-10 GB en Q8_0, 6-7 GB en Q4_K_M y 4-5 GB en Q2_K. Estimaciones orientativas; no confirmadas por el autor.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 o Q8_0 con contextos moderados; RTX 3090/4080 (16-24 GB) para Q6_K y Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con cuantizaciones Q4_K_M o inferiores; en 16-24 GB con Q5_K_M o Q6_K.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors en BF16; el repositorio incluye la etiqueta endpoints_compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Parallax 2.5 | 9B | 262.144 | Texto e imagen | Apache 2.0 | Base Qwen3.5-9B, SFT en dos etapas |
| Qwen3.5-9B | 9B | 262.144 | Texto e imagen | Apache 2.0 | Modelo base del que deriva |
| No disponible | - | - | - | - | No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3.5-9B hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier LLM; el ajuste supervisado no elimina este riesgo y no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto e idioma: la ventana de 262.144 tokens es el maximo arquitectonico, no necesariamente el contexto efectivo tras el ajuste; el unico idioma declarado es ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar las obligaciones de la licencia del modelo base Qwen3.5-9B.
- Caveats para produccion: no hay benchmarks publicados, el modelo tiene pocas descargas y likes (1.394 descargas, 1 like en el momento de la consulta), la model card mezcla las denominaciones "Parallax 2.5" y "Parallax 2.6", y el tamano del repositorio (75,8 GB) incluye multiples formatos, por lo que conviene descargar solo el artefacto necesario.
- El recuento de parametros no esta verificado por la plataforma; las estimaciones de VRAM son orientativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parallaxlabs/parallax-2.5
- Organizacion en Hugging Face: https://huggingface.co/parallaxlabs
- Parallax Labs: https://labs.parallaxstudios.xyz
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
