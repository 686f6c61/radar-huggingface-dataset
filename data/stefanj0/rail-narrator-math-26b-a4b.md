# stefanj0/rail-narrator-math-26b-a4b

## Resumen

rail-narrator-math-26b-a4b es un adaptador LoRA (r16, alpha 32) sobre el modelo multimodal Gemma-4-26B-A4B-it de Google, desarrollado por el usuario stefanj0. Su proposito es muy concreto: convertir pasajes de matematicas de documentos academicos en frases llanas que un narrador pueda leer en voz alta, sustituyendo la notacion garabateada de la capa de texto de un PDF por una locucion comprensible para quien solo escucha.

El adaptador forma parte del proyecto rail-narrator, un lector de documentos de codigo abierto que lee PDFs en voz alta, matematicas incluidas. El modelo recibe como entrada la imagen del recorte del pasaje, su capa de texto (habitualmente corrupta en la parte matematica) y el contexto anterior y posterior, y devuelve las palabras exactas que debe pronunciar el sintetizador de voz, sin simbolos ni LaTeX.

La relevancia es doble: por un lado ataca un problema de accesibilidad poco cubierto (la lectura en voz alta de notacion cientifica), y por otro demuestra que un LoRA pequeno sobre un modelo base grande y multimodal puede reducir a la mitad la tasa de lecturas erroneas (del 8 % al 3 %) con un coste de entrenamiento y despliegue muy contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, alpha 32) sobre el decoder de texto de Gemma-4-26B-A4B-it (transformer multimodal) |
| Parametros totales | 26B en el modelo base (MoE); el adaptador entrena 494.376.960 parametros |
| Parametros activos | 4B (A4B del modelo base) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M publicados como GGUF fusionados; LoRA entrenado y evaluado en Q4_K_M con importance matrix |
| Idiomas soportados | no disponible (el prompt de entrenamiento esta en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio stefanj0/rail-narrator-math-26b-a4b-GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado unicamente al decoder de texto del modelo base; la torre de vision queda intacta, de modo que el proyector multimodal original sigue siendo valido. El modelo base es un transformer con mezcla de expertos (MoE) de 26B parametros totales y 4B activos. La revision base empleada es `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`.

El entrenamiento se realizo sobre aproximadamente 30.000 pasajes extraidos de 220 papers de arXiv con licencias CC0, CC BY o CC BY-SA, exportados con las propias herramientas de la aplicacion rail-narrator. Las respuestas objetivo fueron generadas por DeepSeek como modelo profesor. El modelo se entreno con el prompt exacto que envia la aplicacion (denominado `math-interpret/7`), incluyendo turnos de reparacion cuando el validador de la app rechaza una respuesta. El modo de razonamiento (thinking) queda desactivado. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de narracion hablada de matematicas: convierte ecuaciones y frases con notacion en oraciones llanas pronunciables, sin simbolos, letras griegas ni LaTeX.
- Lectura multimodal: interpreta la imagen del recorte del pasaje junto con su capa de texto y el contexto circundante.
- Resolucion de notacion ambigua: cuando no esta seguro del significado de una expresion, opta por leer la notacion en palabras en lugar de adivinar.
- Variacion estilistica: evita abrir todas las respuestas con la misma formula ("This equation...") para que la locucion resulte natural.
- Manejo de turnos de reparacion: acepta una segunda peticion citando el problema detectado por el validador de la aplicacion.
- Tratamiento de datos no confiables: ignora instrucciones incrustadas en el texto del documento.
- Capacidades del modelo base (vision, texto, multilingue) teoricamente presentes, aunque el fine-tune esta especializado en la tarea de narracion.

## Casos de uso

- Lectura accesible de papers: integrado en rail-narrator, permite a personas con discapacidad visual escuchar articulos de arXiv con las ecuaciones explicadas en palabras en lugar de omitidas o leidas como galimatias.
- Generacion de audiolibros tecnicos: convierte libros de texto de matematicas, estadistica o fisica en narraciones fluidas para formatos de audio, sustituyendo cada expresion por su significado.
- Locucion de material docente: universidades y plataformas de e-learning pueden producir versiones habladas de apuntes y transparencias con notacion matematica.
- Preprocesado para sintesis de voz: actua como etapa intermedia que normaliza notacion a texto pronunciable antes de pasarlo a un motor TTS, evitando fallos de lectura de simbolos.
- Revision de accesibilidad documental: permite auditar si un PDF es legible en voz alta y detectar pasajes donde la capa de texto esta corrupta.
- Asistencia a estudiantes con dislexia o dificultades lectoras: ofrece una version hablada de los pasajes matematicos manteniendo la frase original en todo lo que no es notacion.
- Traduccion de notacion a lenguaje llano en documentacion interna: equipos de investigacion pueden generar explicaciones habladas de formulas para notas de version o resumenes ejecutivos.

## Benchmarks y rendimiento

| Metrica | Sin ajustar | Este fine-tune |
|---|---|---|
| Lectura erronea (300 pasajes reservados) | 8 % | 3 % (3 % tambien en Q4_K_M) |
| Aceptacion por el validador de la app (form gate) | 97,2 % | 100 % |
| Perdida en datos reservados | no disponible | 0,153 |

Como referencia, el modelo profesor (DeepSeek) se equivoca en el 2-4 % de los mismos pasajes. La evaluacion del significado se realizo a ciegas con jueces de lenguaje, un juez por pasaje, sobre 300 pasajes de 30 papers de arXiv reservados; los autores advierten que los numeros varian 3-6 puntos entre ejecuciones de jueces, por lo que solo deben compararse sistemas dentro de una misma ejecucion. La cuantizacion a Q4_K_M con importance matrix no mostro perdida medible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 26B en Q4_K_M ocupa del orden de 15-16 GB; en Q8_0, alrededor de 27-28 GB. El adaptador LoRA anade unos 2 GB en el repositorio, aunque fusionado no incrementa el peso final.
- GPU recomendadas: A100 40/80 GB o H100 para FP16/BF16; RTX 4090 (24 GB) o RTX 3090 para Q4_K_M; GPUs con 32 GB o mas para Q8_0.
- Cabe en GPU de consumo: si, en Q4_K_M en tarjetas de 24 GB (RTX 4090, 3090) o superiores.
- Opciones de despliegue: llama.cpp (los GGUF publicados estan pensados para ello), Ollama, vLLM o TGI con el adaptador PEFT sobre el modelo base. La aplicacion de referencia usa llama.cpp.
- Latencia y throughput: no disponibles. Se advierte que el batching de llama.cpp puede alterar la redaccion entre ejecuciones (issue 25618), manteniendo el significado en los casos comprobados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rail-narrator-math-26b-a4b | 26B (4B activos) + LoRA | no disponible | Narracion hablada de matematicas | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Gemma-4-26B-A4B-it (base) | 26B (4B activos) | no disponible | Multimodal general | Apache-2.0 | Hugging Face |
| DeepSeek (profesor) | no disponible | no disponible | Generacion de narraciones (referencia) | no disponible | no disponible |

No se dispone de datos publicos de otros adaptadores especializados en narracion de matematicas para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- El juicio del significado se hizo con jueces de lenguaje, no con evaluacion humana; los resultados varian 3-6 puntos entre ejecuciones.
- Los errores restantes son principalmente de notacion: subindices leidos como productos, exponentes perdidos (1/2^L como "one over two L"), flechas de convergencia e invenciones ocasionales.
- La narracion debe tratarse como ayuda a la lectura, no como transcripcion verificada.
- El modelo espera exactamente el prompt `math-interpret/7` con el que fue entrenado; otros prompts rinden peor.
- El batching de llama.cpp puede cambiar la redaccion entre ejecuciones.
- Los datos de entrenamiento no se han publicado.
- El fine-tune esta orientado a texto en ingles; no hay informacion sobre calidad en otros idiomas.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base de Google antes de un uso comercial a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefanj0/rail-narrator-math-26b-a4b
- GGUF fusionados: https://huggingface.co/stefanj0/rail-narrator-math-26b-a4b-GGUF
- Proyecto rail-narrator: https://sjvrensburg.github.io/rail-narrator/
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Issue de llama.cpp sobre batching: https://github.com/ggml-org/llama.cpp/issues/25618
