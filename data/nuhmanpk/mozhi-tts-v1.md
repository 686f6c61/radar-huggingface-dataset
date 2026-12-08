# nuhmanpk/mozhi-tts-v1

## Resumen

Mozhi TTS v1 es un modelo de síntesis de voz (text-to-speech) especializado en malabar (malayalam), desarrollado por el usuario nuhmanpk y publicado en Hugging Face. Se trata de un ajuste fino (fine-tune) del modelo Kokoro-82M de hexgrad, un modelo TTS de arquitectura ligera diseñado originalmente para inglés, que aquí se adapta al idioma malabar y a su variante romanizada conocida como manglish. El modelo está pensado para ejecutarse en dispositivo (on-device), sin conexión y sobre CPU, lo que lo hace adecuado para aplicaciones de voz en tiempo real con requisitos de hardware modestos.

Con 937.817.577 parámetros reales en safetensors y un tamaño de repositorio de 0,9 GB, el modelo se distribuye en formato ONNX, lo que facilita su despliegue en entornos de inferencia ligeros y multiplataforma. La licencia es CC-BY-SA 4.0 y el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargarlo. Su relevancia actual radica en cubrir una laguna importante: la escasez de modelos TTS abiertos de calidad para idiomas del sur de la India, y en particular para malabar, con opciones de ejecución local y sin dependencia de la nube.

El modelo se presenta como una solución para doblaje, audiolibros, asistentes de voz y accesibilidad en malabar, con un enfoque explícito en la gratuidad, el código abierto y la expresividad. No obstante, la información pública disponible sobre su entrenamiento, benchmarks y evaluación es limitada, por lo que esta ficha refleja únicamente los datos verificables proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (fine-tune de hexgrad/Kokoro-82M; el modelo base es un TTS ligero basado en transformer, aunque la arquitectura exacta no se detalla en la informacion proporcionada) |
| Parametros totales | 937.817.577 (safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (distribucion principal en ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | Malabar (ml); se menciona soporte de manglish (malabar romanizado) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | ONNX (repositorio de 0,9 GB); se etiqueta tambien como transformers |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Modelo base | hexgrad/Kokoro-82M |
| Pipeline | text-to-speech |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Kokoro-82M, un modelo TTS de hexgrad caracterizado por su tamano reducido y su orientacion a inferencia ligera. La informacion proporcionada no detalla la arquitectura interna exacta del modelo base ni del fine-tune, mas alla de que se distribuye en formato ONNX y se etiqueta con la libreria transformers. El numero de parametros reportado en safetensors (937,8 millones) es notablemente superior al del modelo base Kokoro-82M, lo que sugiere que el repositorio incluye pesos adicionales o componentes auxiliares, aunque no se especifica su composicion.

En cuanto a los datos de entrenamiento, las etiquetas del repositorio referencian dos conjuntos: nuhmanpk/mozhi-malayalam-speech y ai4bharat/Rasa. El primero parece ser un dataset propio de voz en malabar; el segundo, Rasa, es un corpus de ai4bharat ampliamente utilizado en tareas de voz para idiomas indios. No se dispone de informacion sobre el numero de tokens, horas de audio, composicion exacta del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Sintesis de voz (text-to-speech) en malabar a partir de texto escrito en ese idioma.
- Soporte de manglish, es decir, malabar escrito con caracteres latinos, segun las etiquetas del repositorio.
- Ejecucion on-device y offline, sin dependencia de servicios en la nube.
- Inferencia en CPU con orientacion a tiempo real, segun las etiquetas del modelo.
- Generacion de voz expresiva, segun la descripcion del repositorio.
- Uso para doblaje y voice-over, segun las etiquetas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada; es un modelo exclusivamente de sintesis de voz.
- Capacidades multilingues: limitadas al malabar y su variante romanizada; no se indica soporte de otros idiomas.

## Casos de uso

- Audiolibros y narracion en malabar: el modelo puede convertir texto literario en voz de forma local, lo que permite generar audiolibros sin costes de API y sin enviar contenido a servidores externos, algo relevante para editoriales y creadores independientes.
- Doblaje y voice-over de videos: al ejecutarse en CPU y en tiempo real, se puede integrar en flujos de postproduccion para generar pistas de voz en malabar de forma rapida y economica.
- Asistentes de voz para dispositivos sin conexion: su naturaleza on-device y offline lo hace adecuado para altavoces inteligentes, terminales de punto de venta o dispositivos IoT en entornos con conectividad limitada.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de textos, noticias o documentos en malabar directamente en el dispositivo del usuario, sin depender de la nube.
- Aplicaciones educativas: generacion de material de aprendizaje de malabar con pronunciacion sintetizada, util para cursos de idiomas o para la ensenanza del alfabeto malabar a traves de manglish.
- Contenido para redes sociales y medios locales: creacion de voces en off para videos cortos, podcasts o anuncios dirigidos a la comunidad malabar, con la ventaja de la licencia abierta y el coste cero de inferencia.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten validar rapidamente una experiencia de voz en malabar pueden desplegar el modelo en local con ONNX Runtime sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo orientado a CPU y distribuido en ONNX con un repositorio de 0,9 GB, es razonable esperar un consumo de memoria moderado, pero no se confirman cifras.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecucion en CPU, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU de consumo moderna, aunque la informacion no lo confirma con cifras.
- Opciones de despliegue: ONNX Runtime (formato principal), y potencialmente transformers al estar etiquetado con esa libreria; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponibles; las etiquetas mencionan "real-time" y "cpu", pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mozhi TTS v1 | 937,8 M (safetensors) | No disponible | Malabar (ml) y manglish | CC-BY-SA 4.0 | Gated en Hugging Face |
| hexgrad/Kokoro-82M (modelo base) | 82 M | No disponible | Ingles principalmente | No disponible en la informacion | Publico en Hugging Face |
| ai4bharat/Rasa | No disponible | No disponible | Idiomas indios (incluido malabar) | No disponible en la informacion | Dataset, no modelo TTS |

La comparacion con alternativas TTS especificas para malabar no puede completarse con la informacion proporcionada. El modelo base Kokoro-82M es la referencia directa, pero no se dispone de sus especificaciones completas ni de una evaluacion comparativa de calidad de sintesis.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated, por lo que es necesario aceptar condiciones en Hugging Face antes de la descarga, lo que puede limitar su uso automatizado en pipelines.
- Licencia CC-BY-SA 4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir la autoria; conviene revisar las implicaciones para productos propietarios.
- Idiomas limitados: solo se documenta malabar y manglish; no es un modelo multilingue y no debe usarse para otros idiomas sin validacion.
- Datos de entrenamiento poco documentados: se desconoce el volumen y la composicion exacta de los datos, lo que dificulta evaluar sesgos de acento, genero o registro.
- Riesgo de alucinacion en la pronunciacion: como todo modelo TTS, puede producir pronunciaciones incorrectas en palabras poco frecuentes, nombres propios o neologismos, especialmente en manglish.
- Ausencia de benchmarks publicados: no hay metricas objetivas de calidad (MOS, WER) en la informacion disponible, por lo que la evaluacion cualitativa queda a cargo del usuario.
- Sin soporte documentado de tool calling, agentes ni otras capacidades mas alla de la sintesis de voz.
- Modelo de un solo autor: el mantenimiento y las actualizaciones dependen de nuhmanpk, sin respaldo de una organizacion grande.
- Fecha de creacion futura en los metadatos (2026-10-11): conviene verificar la vigencia y el estado real del repositorio antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nuhmanpk/mozhi-tts-v1
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Dataset propio: https://huggingface.co/datasets/nuhmanpk/mozhi-malayalam-speech
- Dataset ai4bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
