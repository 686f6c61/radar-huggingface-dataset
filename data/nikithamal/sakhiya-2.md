# NikitHamal/sakhiya-2

## Resumen

Sakhiya 2 es un modelo de sintesis de voz (text-to-speech) en nepalí desarrollado por Nikit Hamal, distribuido en Hugging Face bajo el identificador `NikitHamal/sakhiya-2`. Se trata de un modelo neuronal end-to-end de un solo grafo con 9,7 millones de parametros, disenado para generar audio mono a 24 kHz con ritmo natural y consonantes claras, y publicado con artefactos ligeros que cubren tanto despliegues en servidor como en navegador o dispositivos de borde.

Su relevancia actual reside en la combinacion de un tamano muy reducido (pesos de 10 a 20 MB segun precision) con una licencia permisiva para uso personal, educativo, de investigacion y comercial con atribucion, ademas de una infraestructura de despliegue multiplataforma: ONNX en FP16 e INT8 y GGUF Q8_0, con un SDK de navegador incluido. El modelo reporta un WER del 15,56 % y un CER del 3,25 % en un benchmark de 32 prompts en nepalí, y un factor de tiempo real de 0,020x en CPU con ONNX.

Se posiciona asi en el nicho de TTS de alta eficiencia para un idioma con poca cobertura en herramientas comerciales, con descargas registradas en el Hub (1.087) y actualizaciones recientes en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal end-to-end de un solo grafo (single-graph) |
| Parametros totales | 9.710.987 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16, INT8 (ONNX); Q8_0 (GGUF) |
| Idiomas soportados | nepalí (`ne`) |
| Licencia | Sakhiya Preview Model License 1.0 |
| Formato de pesos | ONNX y GGUF |

## Arquitectura y entrenamiento

Sakhiya 2 se describe oficialmente como un modelo TTS neuronal end-to-end de un solo grafo, lo que implica que el pipeline de sintesis (procesado de texto/fonemas a audio) se ejecuta en un unico grafo de computacion exportado a ONNX, sin necesidad de encadenar varios modelos independientes. La salida es audio mono a 24.000 Hz. Los 9,71 millones de parametros lo sitúan en la gama ultraligera respecto a otros modelos TTS, y el `config.json` del repositorio contiene el mapeo de simbolos foneticos, la configuracion del hablante y los ajustes de sintesis, lo que confirma un frontend basado en fonemas.

No se ha proporcionado informacion sobre el corpus de entrenamiento (horas de audio, composicion del dataset, idioma de las metadatos de voz), ni sobre la presencia de etapas de RLHF, DPO o ajuste fino por preferencias. Tampoco figuran detalles tecnicos sobre mecanismos como decodificacion especulativa, atencion lineal o arquitecturas híbridas. El modelo reporta metricas propias de calidad de sintesis —WER del 15,56 % y CER del 3,25 % en un benchmark cerrado de 32 prompts en nepalí— y un factor de tiempo real de 0,020x en CPU, lo que indica una capacidad de generacion aproximadamente 50 veces mas rapida que el tiempo real en CPU con el artefacto ONNX.

## Capacidades

- Sintesis de voz (text-to-speech) en nepalí a 24 kHz, mono.
- Generacion de speech con ritmo natural y consonantes claras segun la descripcion del autor.
- Despliegue multiplataforma: ONNX en FP16 para servidor/GPU, ONNX INT8 para CPU y ONNX Runtime Web, GGUF Q8_0 para C++ nativo y WebAssembly SIMD.
- SDK de navegador (`sakhiya.js`) para carga directa en paginas web.
- Inferencia mediante ONNX Runtime en Python, C++, Node.js o navegador.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un LLM).
- No soporta vision, audio de entrada ni capacidades multimodales de comprension.
- Solo nepalí; no hay soporte multilingue documentado.

## Casos de uso

- **Lectores de pantalla y accesibilidad web en nepalí**: el modelo puede integrarse en aplicaciones web mediante el SDK de navegador (`sakhiya.js`) para narrar contenido en nepalí en tiempo real, gracias a un artefacto INT8 de 10,11 MB que se carga rapido y funciona en ONNX Runtime Web.
- **Locucion de noticias o contenidos para web**: al producir audio de 24 kHz con ritmo natural, es adecuado para generar locuciones de articulos, boletines o entradas de blog en nepalí que se publiquen como audio bajo demanda en servidor con el artefacto FP16.
- **Asistentes de voz embebidos en aplicaciones de escritorio**: el GGUF Q8_0 de 10,52 MB puede cargarse en una libreria C++ nativa para dar respuestas habladas en nepalí a asistentes de escritorio o sistemas empotrados, sin dependencia de servicios en la nube.
- **Sistemas de aviso y mensajeria automatizada**: el modelo puede sintetizar mensajes dinamicos (por ejemplo, alertas o notificaciones) en nepalí con una latencia adecuada gracias a un factor de tiempo real de 0,020x en CPU; su tamano reducido permite ejecutarlo en el mismo servidor que genera los mensajes.
- **Aplicaciones educativas de idioma nepalí**: el modelo puede generar pronunciaciones de apoyo para plataformas de aprendizaje o diccionarios hablados, dado que su evaluacion con CER del 3,25 % sobre 32 prompts indica una articulacion fonetica razonable para uso de aprendizaje.
- **Sintesis offline en dispositivos de borde**: la combinacion de pesos Q8_0 GGUF o INT8 ONNX con un modelo de 9,7 millones de parametros permite ejecucion completamente local, sin conexion, en dispositivos con pocos recursos (Raspberry Pi, moviles o terminares de punto de venta).
- **Prototipado de interfaces conversacionales en nepalí**: los desarrolladores pueden usar el demo en linea o el SDK de navegador para validar experiencias de voz en nepalí antes de contratar o entrenar modelos TTS mas grandes.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Closed-loop WER | 15,56 % | Benchmark de 32 prompts en nepalí |
| Closed-loop CER | 3,25 % | Benchmark de 32 prompts en nepalí |
| Factor de tiempo real (CPU, ONNX) | 0,020x | Inferencia en CPU |

No se han publicado resultados de benchmarks comparativos con modelos como XTTS, VITS o modelos TTS multilingues en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita; dado el tamano de los pesos (19,90 MB en FP16, 10,11 MB en INT8, 10,52 MB en Q8_0), el pico de memoria es muy bajo y cabe con holgura en cualquier GPU consumer.
- **GPU recomendadas**: ninguna GPU es estrictamente necesaria. En GPU, cualquier tarjeta consumer (por ejemplo, RTX 4090 o una RTX de gama media) es sobrada; el autor recomienda FP16 ONNX para servidor/GPU.
- **Uso en GPU consumer**: si, cabe en cualquier GPU consumer, y el autor indica ademas que el modelo esta pensado para ejecutarse en CPU y en navegador con INT8 ONNX y Q8_0 GGUF.
- **Opciones de despliegue**: ONNX Runtime (Python/C++/Node.js), ONNX Runtime Web (navegador), C++ nativo con GGUF Q8_0, WebAssembly SIMD, y el SDK `sakhiya.js` del autor.
- **Latencia y throughput**: factor de tiempo real de 0,020x en CPU segun el autor, lo que equivale a generar aproximadamente 50 segundos de audio por segundo de computo en CPU; no se detallan latencias en GPU ni throughput en servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakhiya 2 | 9,7 M | no disponible | WER 15,56 % / CER 3,25 % (32 prompts ne) | Sakhiya Preview Model License 1.0 | Hugging Face, demo web, SDK |
| Alternativas TTS de codigo abierto comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos TTS de tamano o idioma equivalente en la informacion proporcionada; la comparativa queda por tanto limitada al propio Sakhiya 2.

## Limitaciones y advertencias

- **Idioma unico**: el modelo solo soporta nepalí (`ne`); no hay versiones multilingues ni uso documentado con otros idiomas.
- **Sesgos**: no se documentan sesgos conocidos, pero el modelo esta condicionado por el corpus de entrenamiento del autor, cuyas caracteristicas (genero del hablante, clases, acento) no se detallan; la configuracion de hablante unica en `config.json` sugiere una sola voz.
- **Riesgo de alucinacion**: en TTS, el riesgo se traduce en errores de pronunciacion o articulacion; el WER del 15,56 % en el benchmark indicado supone una tasa de error apreciable que debe validarse en el dominio de produccion concreto.
- **Tamano del benchmark**: las cifras de WER/CER provienen de solo 32 prompts, una muestra pequena que reduce la robustez estadistica de los resultados.
- **Restricciones de licencia**: la Sakhiya Preview Model License 1.0 permite uso personal, educativo, de investigacion y comercial con atribucion obligatoria ("Voice by Sakhiya" mas enlace al repositorio), pero prohibe redistribuir pesos modificados, entrenar otros modelos de voz sobre las salidas o los pesos, y suplantar identidad. Cualquier uso en produccion comercial debe revisar los terminos completos en `LICENSE-MODELS.md`.
- **Distribucion**: los pesos se publican como artefactos ONNX y GGUF con checksums (`SHA256SUMS.txt`); no se ofrece un checkpoint de entrenamiento estandar en safetensors, lo que limita el reajuste fino.
- **Produccion**: al ser un modelo de 9,7 M con un unico grafo y un benchmark reducido, conviene evaluar su calidad de voz en el caso de uso real antes de desplegarlo a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-2
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Guia de integracion: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
- Licencia del modelo: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
