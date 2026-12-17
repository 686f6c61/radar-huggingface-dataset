# solitude6060/mmqa-inkling-2-mini-zh-tw-lora

## Resumen

mmqa-inkling-2-mini-zh-tw-lora es un adaptador LoRA de rango 16 desarrollado por el usuario solitude6060 sobre el modelo multimodal Inkling-2-Mini en su variante cuantizada a 4 bits (unsloth/Inkling-2-Mini-unsloth-bnb-4bit). Su proposito concreto es responder preguntas en chino tradicional sobre un documento de Wikipedia proporcionado, ya sea su texto, su imagen o ambos, con respuestas fundamentadas exclusivamente en ese documento. Se entrena sobre el conjunto ysh1257/multimodal-ir-zh-tw-qa y se selecciona en el paso 1095 del optimizador por minima perdida de desarrollo (0.5113).

El adaptador no modifica la torre de vision, el proyector, los embeddings ni la cabeza de salida: solo entrena proyecciones del modelo de lenguaje, con lo que el repo ocupa 1,6 GB y el entrenamiento cupo en una unica RTX 4090. La relevancia practica esta en el salto medido sobre el modelo base en tareas de QA documental multimodal en chino tradicional: en el split de test oficial, el Token F1 pasa de 0.551 a 0.740 y la tasa de respuestas juzgadas como incorrectas cae de 0.135 a 0.019, manteniendo un impacto minimo en benchmarks generales (TMMLU+ -0.32 pp, VisTW-MCQ -1.15 pp).

La ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face; los parametros totales del modelo base y la longitud de contexto nativa no figuran en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base multimodal image-text-to-text; rango 16, alpha 32, dropout 0, aplicado a proyecciones del modelo de lenguaje |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no detalla su numero de parametros en la informacion proporcionada) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | Presupuesto de entrada de 4.096 tokens durante el entrenamiento; longitud nativa del modelo base no disponible |
| Tipos de cuantizacion | Base en 4-bit NormalFloat con doble cuantizacion (BNB, via Unsloth); computo en BF16; adaptador en safetensors |
| Idiomas soportados | Chino (zh), con enfasis en chino tradicional |
| Licencia | CC-BY-SA-4.0 (modelo base Apache-2.0; datos de entrenamiento CC-BY-SA-4.0) |
| Formato de pesos | safetensors (adapter_model.safetensors, SHA-256 27d7870ebe5ea2dcf36a01c799b85bc9c451b1598ce7f351ee3325e8568604e4) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA: los pesos del modelo base se cargan en 4-bit NormalFloat con doble cuantizacion, el computo se hace en BF16 y se usa la carga de Unsloth junto con el Trainer de Transformers. El LoRA tiene rango 16, alpha 32 y dropout 0, y se aplica unicamente a las proyecciones del modelo de lenguaje listadas en adapter_config.json; la torre de vision, el proyector, los embeddings y la cabeza de salida permanecen congelados. La perdida se calcula solo sobre los tokens de respuesta y el fin de turno.

El entrenamiento usa 8.752 filas de ajuste del split oficial de train y reserva 989 filas de 178 documentos no vistos para desarrollo (split a nivel de documento, semilla 42). Se ejecutan 2 epocas, 2.188 actualizaciones del optimizador, 8 ejemplos por actualizacion mediante acumulacion de gradiente, tasa de aprendizaje maxima 1e-4, warm-up lineal de 219 pasos y decaimiento coseno hasta 0, con norma maxima de gradiente 1.0. La seleccion del checkpoint se hace por perdida de desarrollo cada 219 pasos. La entrada admite un presupuesto de contexto de 4.096 tokens y las imagenes se redimensionan a un maximo de 280 tokens visuales. Todo el entrenamiento se ejecuto en una sola NVIDIA RTX 4090. Los splits oficiales de test y held_out no se usaron para el ajuste ni para la seleccion del checkpoint.

## Capacidades

- Respuesta a preguntas en chino tradicional fundamentada en un documento proporcionado (texto, imagen o ambos).
- Procesamiento de entradas multimodales image-text-to-text: acepta una imagen antes del texto de la pregunta para ejemplos visuales.
- Manejo de preguntas sin respuesta en el documento: el adaptador aprende a rechazar explicitamente (Refusal F1 de 0.988 en desarrollo y 0.997 en test oficial).
- Formato de chat multimodal nativo del modelo base, con un mensaje de sistema especifico que instruye a responder solo con la informacion aportada.
- Generacion de respuestas cortas y largas (hasta 512 tokens nuevos con decodificacion greedy en las evaluaciones).
- Capacidades generales heredadas del modelo base en chino tradicional (evaluadas con TMMLU+ y VisTW-MCQ), aunque ligeramente degradadas.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explicito ni capacidades de audio en la informacion disponible.

## Casos de uso

- Atencion al cliente sobre documentacion corporativa: el adaptador responde preguntas de usuarios en chino tradicional citando solo el documento aportado (politicas, manuales, fichas de producto), con rechazo explicito cuando la respuesta no esta en el texto, gracias al Refusal F1 de 0.997 en test oficial.
- QA sobre articulos de Wikipedia en chino tradicional: el caso de uso original del dataset; el modelo responde preguntas sobre el texto del articulo y sobre las imagenes incluidas, con Token F1 de 0.740 en el test oficial.
- Asistencia a la lectura de documentos con imagenes: preguntas sobre diagramas, fotografias o ilustraciones de un documento junto con su texto, aprovechando la entrada multimodal con hasta 280 tokens visuales por imagen.
- Verificacion documental en flujos de compliance: dado un contrato o normativa y una pregunta concreta, el modelo devuelve una respuesta extractiva o un rechazo justificado, lo que reduce el riesgo de respuestas inventadas (tasa de respuestas juzgadas incorrectas del 1.9% en test).
- Extraccion de respuestas cortas para pipelines de indexacion: la metrica de short-answer token F1 (0.345 en test oficial) indica que el adaptador puede alimentar sistemas de respuesta breve sobre campos concretos, aunque con margen de mejora.
- Prototipado de asistentes de estudio o consulta para usuarios de chino tradicional: el modelo cabe en una GPU de consumo y puede desplegarse en local para experimentar con QA documental multimodal sin infraestructura de datacenter.
- Evaluacion comparativa de tecnicas LoRA/QLoRA: el adaptador y su configuracion reproducible (rango 16, alpha 32, 2 epocas, 1e-4) sirven como referencia para investigar ajuste fino eficiente de modelos multimodales.

## Benchmarks y rendimiento

Resultados de QA documental con el documento fuente oro proporcionado, decodificacion greedy y un maximo de 512 tokens nuevos, comparando el mismo checkpoint base con el adaptador desactivado y activado:

| Split | Version | Token F1 | Character F1 | Short-answer token F1 | LLM judge: correcto | LLM judge: incorrecto | Refusal F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Desarrollo (989 preguntas) | Base, adaptador off | 0.514 | 0.517 | 0.222 | 0.649 | 0.179 | 0.631 |
| Desarrollo (989 preguntas) | Este adaptador | 0.676 | 0.680 | 0.347 | 0.722 | 0.037 | 0.988 |
| Test oficial (734 preguntas) | Base, adaptador off | 0.551 | 0.561 | 0.250 | 0.711 | 0.135 | 0.702 |
| Test oficial (734 preguntas) | Este adaptador | 0.740 | 0.746 | 0.345 | 0.838 | 0.019 | 0.997 |
| Held_out oficial (1.000 preguntas) | Base, adaptador off | 0.508 | 0.516 | 0.222 | 0.619 | 0.158 | 0.567 |
| Held_out oficial (1.000 preguntas) | Este adaptador | 0.678 | 0.684 | 0.334 | 0.706 | 0.034 | 0.980 |

Validacion publica en benchmarks de opcion multiple, mismo checkpoint base con adaptador desactivado y activado:

| Benchmark | Preguntas | Base | Este adaptador | Cambio (pp) | Incorrecto -> correcto | Correcto -> incorrecto | Error estandar emparejado (pp) | Cambio macro por materia (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| TMMLU+ | 2202 | 66.98% | 66.67% | -0.32 | 104 | 111 | 0.67 | -0.76 |
| VisTW-MCQ | 869 | 64.44% | 63.29% | -1.15 | 59 | 69 | 1.3 | -0.55 |

Notas de evaluacion segun la model card: Token F1 usa segmentacion mixta como en CMRC 2018 (cada caracter Han es un token, cada secuencia latina o de digitos es un token) y F1 de bolsa de tokens frente a la respuesta de referencia completa; Character F1 es el F1 de solapamiento de caracteres del scorer del proyecto; Short-answer token F1 se calcula frente al campo answer_short y excluye preguntas sin respuesta; el juez LLM es Claude Haiku 5.5 con rubrica de tres niveles (correcto, parcialmente correcto, incorrecto); Refusal F1 mide la decision de rechazo en preguntas sin respuesta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo del adaptador ocupa 1,6 GB; el modelo base cuantizado a 4 bits debe cargarse adicionalmente segun la revision exacta enlazada (unsloth/Inkling-2-Mini-unsloth-bnb-4bit).
- GPU recomendadas para inferencia: no disponibles en la informacion proporcionada; el entrenamiento se realizo en una unica NVIDIA RTX 4090, lo que indica que el ajuste cupo en 24 GB de VRAM con cuantizacion 4-bit.
- Cabe en GPU de consumo: si, el entrenamiento completo se ejecuto en una RTX 4090; no se documentan pruebas en GPUs de menor VRAM.
- Opciones de despliegue: la model card solo describe el uso via PEFT junto al checkpoint base de 4 bits; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El formato safetensors del adaptador es compatible con el ecosistema Transformers/PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros adaptadores o modelos comparables en la informacion proporcionada. Como referencia interna, la model card compara el adaptador frente a su propio modelo base (mismo checkpoint, adaptador desactivado): en test oficial, Token F1 0.740 frente a 0.551, LLM judge correcto 0.838 frente a 0.711, y Refusal F1 0.997 frente a 0.702, con una degradacion de -0.32 pp en TMMLU+ y -1.15 pp en VisTW-MCQ.

## Limitaciones y advertencias

- Todas las puntuaciones se obtuvieron con el documento fuente oro proporcionado; no se evaluo el comportamiento del adaptador sobre documentos recuperados por un sistema de retrieval.
- Un unico entrenamiento con una sola semilla; no se reportan intervalos de confianza en la model card (los intervalos bootstrap por documento para Character F1 estan en el repositorio del proyecto).
- Las preguntas y respuestas de referencia fueron generadas y filtradas por modelos de lenguaje sobre documentos de Wikipedia; las metricas miden acuerdo con esas referencias, no con anotaciones humanas.
- El juez LLM es un unico modelo ejecutado sin calibracion humana.
- La validacion publica en TMMLU+ y VisTW-MCQ muestra pequenas caidas (-0.32 pp y -1.15 pp) y, segun el autor, no establece retencion en otras tareas.
- Licencia CC-BY-SA-4.0: el uso comercial es posible pero exige atribucion y compartir bajo la misma licencia las obras derivadas; el texto e imagenes de Wikipedia del dataset tienen sus propios terminos de atribucion.
- El modelo esta orientado exclusivamente al chino tradicional; no se documenta rendimiento en otros idiomas.
- El presupuesto de contexto usado en entrenamiento es de 4.096 tokens y las imagenes se limitan a 280 tokens visuales; entradas mas largas o imagenes de mayor resolucion quedan fuera de las condiciones evaluadas.
- No se documentan mitigaciones de sesgo ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/solitude6060/mmqa-inkling-2-mini-zh-tw-lora
- Modelo base (revision 4-bit): https://huggingface.co/unsloth/Inkling-2-Mini-unsloth-bnb-4bit/tree/22035f8bf3fd71a588d78591f8b3ec45c0994524
- Dataset de entrenamiento: https://huggingface.co/datasets/ysh1257/multimodal-ir-zh-tw-qa/tree/37dc3a69f2daab2f2b2fecebf5a9f97080f7ba5a
- No se proporcionan otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
