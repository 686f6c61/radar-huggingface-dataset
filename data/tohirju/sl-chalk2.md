# Tohirju/sl-chalk2

## Resumen

`Tohirju/sl-chalk2` es un modelo de lenguaje publicado en Hugging Face por el usuario Tohirju, con un total de 8.953.803.264 parametros almacenados en formato safetensors y un tamano de repositorio de 17,9 GB. El tag de arquitectura `qwen3_5_text` indica que se trata de un modelo derivado o ajustado sobre la familia Qwen 3.5 en su variante exclusivamente de texto, es decir, sin torre de vision. No se dispone de model card publica con detalles de entrenamiento, composicion del dataset ni resultados de evaluacion.

El modelo es relevante por dos motivos practicos. Primero, su tamano cercano a los 9.000 millones de parametros lo situa en la franja de modelos que caben en GPU de consumo con cuantizacion agresiva y en GPU profesionales de 24 GB o mas con cuantizaciones de 8 bits. Segundo, el acceso esta restringido (gated), lo que exige aceptar condiciones en la plataforma antes de descargar los pesos, un patron habitual en lanzamientos con licencia `other` que no es plenamente abierta.

La informacion disponible es muy limitada: cero descargas, cero likes, sin pipeline declarado, sin idiomas declarados y sin documentacion tecnica accesible. Todo lo que sigue distingue explicitamente entre datos verificados en el repositorio y estimaciones derivadas del tamano y del tag de arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer decoder-only de la familia Qwen 3.5, variante solo texto, segun tag del repositorio) |
| Parametros totales | 8.953.803.264 (8,95 mil millones) |
| Parametros activos | no disponible (no hay indicios de que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio; al ser safetensors, admite conversion a GGUF/AWQ/GPTQ por herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no especificados en la informacion disponible) |
| Formato de pesos | safetensors |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 17,9 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El tag `qwen3_5_text` apunta a una arquitectura transformer decoder-only con atencion por causalidad, propia de la familia Qwen 3.5. Al tratarse de la variante `text`, el modelo prescinde de los componentes multimodales que pudieran existir en la familia base y expone unicamente el stack de lenguaje. El recuento real de parametros en safetensors, 8.953.803.264, es coherente con un modelo denso de aproximadamente 9B, no con una configuracion de mezcla de expertos, ya que un MoE de esa cifra total tendria un numero de parametros activos muy inferior y el repositorio no incluye metadatos que lo indiquen.

No hay informacion publica sobre el numero de tokens de entrenamiento, la composicion del corpus, la existencia de fases de RLHF, DPO o RLVR, ni sobre innovaciones tecnicas concretas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. El nombre `sl-chalk2` sugiere un ajuste fino o una variante interna del autor, pero no se documenta su procedencia. Cualquier afirmacion sobre el proceso de entrenamiento seria especulativa y no se incluye aqui.

## Capacidades

- Generacion de texto en modo decoder-only: continuacion, resumen, reescritura y respuesta a instrucciones, asumiendo un ajuste instructivo del que no hay constancia documental.
- Razonamiento y matematicas: capacidad esperable por herencia de la familia Qwen, sin verificacion publicada para este checkpoint concreto.
- Generacion de codigo: plausible por la base Qwen 3.5, pero no confirmada en la informacion disponible.
- Tool calling / function calling: no disponible; no se documenta plantilla de chat ni soporte de llamadas a herramientas.
- Agentes y razonamiento multi-paso: no disponible; sin evidencia de modo thinking ni de etiquetas think en la model card.
- Multilingue: no disponible; el repositorio no declara idiomas.
- Vision y audio: no soportados por el tag `text`.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Despliegue self-hosted de un asistente de texto en infraestructura propia: con 8,95B de parametros, el modelo se puede servir en una unica GPU de 24 GB con cuantizacion de 8 bits, lo que permite mantener los datos dentro de la organizacion sin depender de APIs externas.
- Prototipado de pipelines de generacion aumentada por recuperacion (RAG): el modelo puede actuar como generador final sobre fragmentos recuperados, y su tamano moderado abarata las pruebas iterativas de prompts y plantillas antes de escalar a un modelo mayor.
- Evaluacion comparativa de ajustes finos: al ser un checkpoint derivado de Qwen 3.5, sirve como punto de control para medir el efecto de un fine-tuning concreto frente a la base, siempre que se disponga de acceso a ambos.
- Generacion de codigo en entornos con requisitos de residencia de datos: si el ajuste conserva las capacidades de la base, puede integrarse en asistentes de IDE o revisiones automatizadas ejecutadas en servidores propios.
- Clasificacion y etiquetado de texto a escala: tareas de extraccion de entidades, categorizacion de tickets o moderacion asistida, donde el coste por token en inferencia local es determinante frente a la precision absoluta.
- Investigacion sobre ajuste fino y alineamiento: el modelo sirve como sujeto de experimentos de DPO, RLHF o destilacion, con la ventaja de que su tamano permite entrenar en una sola maquina con tecnicas de memoria eficiente (LoRA, QLoRA, DeepSpeed ZeRO).
- Experimentacion educativa: reproducible en laboratorios docentes con una GPU de gama alta de consumo, util para ilustrar el ciclo completo de descarga, cuantizacion y servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tabla de evaluacion, no declara pipeline y no cuenta con descargas ni discusion publica que permita contrastar cifras de MMLU, HumanEval, GSM8K u otras. No se ofrecen numeros estimados para no inducir a error.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere 24 GB o mas, con margen segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB de pesos, lo que deja espacio para cache KV en GPU de 16-24 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 5-6 GB de pesos, viable en GPU de consumo de 8-12 GB con contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para servicio en precision completa y lotes grandes; RTX 4090 (24 GB) para FP16 con contexto limitado o 8 bits con contexto amplio; RTX 4080/4070 Ti Super y similares para 4 bits.
- Cabe en GPU de consumo: si, en cuantizaciones de 4 y 8 bits; en FP16 cabe en RTX 4090 y RTX 3090 con contexto recortado.
- Opciones de despliegue: vLLM y TGI para servicio de alto throughput en precision completa o FP8; llama.cpp y Ollama tras convertir los pesos a GGUF; transformers con accelerate para prototipado. La conversion a GGUF es necesaria porque el repositorio solo publica safetensors.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la cuantizacion y la longitud de contexto, y no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Tohirju/sl-chalk2 | 8,95B | no disponible | other | gated | Sin benchmarks ni model card publica |
| Qwen 3.5 base (variante text de ~9B) | ~9B | no disponible en esta ficha | segun publicacion de Qwen | presumiblemente abierto | Referencia arquitectonica del tag declarado |
| Llama 3.1 8B Instruct | 8,03B | 128K | Llama 3.1 Community License | abierto | Ampliamente evaluado y con ecosistema maduro |
| Gemma 2 9B Instruct | 9,24B | 8K | Gemma Terms of Use | abierto | Buen rendimiento en razonamiento para su tamano |

La comparacion con Llama 3.1 8B y Gemma 2 9B se ofrece solo como referencia de categoria por tamano; no implica equivalencia de rendimiento, ya que no existen evaluaciones publicadas de `sl-chalk2`. Frente a la base Qwen 3.5, la diferencia principal es la ausencia de documentacion sobre el ajuste aplicado y la restriccion de acceso.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, idiomas, contexto ni proceso de alineamiento, lo que impide evaluar riesgos de sesgo de forma fundamentada.
- Riesgo de alucinacion no cuantificado: sin benchmarks ni evaluaciones de fidelidad, no hay base para estimar la tasa de fabricacion de hechos en produccion.
- Licencia `other` sin terminos visibles en la informacion disponible: es imprescindible revisar las condiciones exactas antes de cualquier uso comercial, ya que podrian imponer restricciones de atribucion, uso o redistribucion.
- Acceso restringido (gated): la descarga requiere aceptar condiciones en Hugging Face, lo que anade friccion a pipelines automatizados y a la reproducibilidad de experimentos.
- Contexto desconocido: no se puede planificar un caso de uso con documentos largos sin verificar experimentalmente la ventana efectiva y su degradacion.
- Idiomas desconocidos: el rendimiento en castellano no esta garantizado ni medido; habria que evaluarlo con un conjunto propio antes de desplegar en produccion.
- Cero adopcion publica: sin descargas, likes ni issues, no existe comunidad que haya reportado fallos, sesgos o comportamientos anomalos.
- Posible infraajuste o sobreajuste al estilo del autor: el nombre `sl-chalk2` sugiere un ajuste especifico cuyo alcance se desconoce; conviene comparar contra la base antes de confiar en el checkpoint.
- Sin garantia de soporte de plantilla de chat: si no se aplica la plantilla correcta, las respuestas pueden degradarse de forma significativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tohirju/sl-chalk2
- Perfil del autor: https://huggingface.co/Tohirju
- No se han encontrado papers, blogs, repositorios de codigo ni demos asociados a este modelo en la informacion disponible.
