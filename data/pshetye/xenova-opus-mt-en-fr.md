# pshetye/Xenova-opus-mt-en-fr

## Resumen

`pshetye/Xenova-opus-mt-en-fr` es una copia espejo (mirror) sin modificaciones del modelo `Xenova/opus-mt-en-fr`, un modelo de traduccion automatica ingles-frances basado en la arquitectura Marian (transformer encoder-decoder) y distribuido originalmente en formato ONNX cuantizado. El modelo es una conversion a ONNX del conocido `Helsinki-NLP/opus-mt-en-fr`, parte del proyecto OPUS-MT de la Universidad de Helsinki, que entrena sistemas de traduccion neuronal sobre corpus paralelos multilingues del proyecto OPUS.

La relevancia de esta ficha concreta es limitada: se trata de un artefacto de infraestructura creado para que la plataforma TinyBench.Tools pueda descargar los pesos de forma fiable, verificando integridad mediante SHA-256. No introduce mejoras, fine-tuning ni cambios respecto al original; todos los creditos corresponden a los autores originales. El repositorio ocupa aproximadamente 0,1 GB e incluye unicamente los archivos ONNX cuantizados, el tokenizer y la configuracion.

Arquitectura Marian, licencia Apache-2.0, tarea de traduccion en/fr, sin datos publicados de parametros exactos ni de contexto en la informacion disponible. Es un modelo pequeno y ligero, pensado para inferencia en navegador o en entornos con recursos limitados mediante ONNX Runtime / Transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (int8, segun nombres de archivo `*_quantized.onnx`) |
| Idiomas soportados | ingles y frances (par en-fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer seq2seq con encoder y decoder, disenado especificamente para traduccion automatica neuronal. La version aqui alojada es una conversion a ONNX realizada por Xenova (proyecto Transformers.js) a partir del modelo original `Helsinki-NLP/opus-mt-en-fr`, que a su vez fue entrenado por el grupo Language Technology de la Universidad de Helsinki sobre corpus paralelos del proyecto OPUS (incluyendo datos como OpenSubtitles, EUbookshop, entre otros, segun la receta estandar de OPUS-MT).

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El decoder se distribuye como `decoder_model_merged_quantized.onnx`, un grafo fusionado que combina las fases de prefill y decodificacion para simplificar la inferencia en ONNX Runtime. La cuantizacion a int8 reduce el peso del encoder a unos 50 MB y el del decoder a unos 57 MB.

## Capacidades

- Traduccion automatica de texto de ingles a frances.
- Traduccion de frases y parrafos individuales; no esta documentado el soporte de documentos largos.
- Inferencia ligera en CPU y en navegador mediante ONNX Runtime / Transformers.js.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al par en-fr.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Traduccion en el navegador: al estar en ONNX cuantizado, puede ejecutarse del lado del cliente con Transformers.js, traduciendo texto en/fr sin enviar datos a un servidor.
- Preprocesado multilingue en pipelines de datos: traducir contenido en ingles a frances antes de indexarlo en un buscador o base de conocimiento.
- Localizacion de interfaces y documentacion: traduccion de cadenas cortas de UI o fragmentos de ayuda en flujos de CI que generen artefactos localizados.
- Prototipado rapido de sistemas de traduccion: modelo de referencia ligero para validar una arquitectura de servicio antes de escalar a modelos mayores.
- Traduccion en dispositivos con recursos limitados (edge): su tamano reducido (unos 107 MB en ONNX cuantizado) permite desplegarlo en entornos sin GPU.
- Generacion de pares paralelos sinteticos: usar el modelo para aumentar datasets de entrenamiento en/fr con filtrado posterior por calidad.
- Verificacion de integridad en pipelines: gracias a los hashes SHA-256 publicados, sirve como dependencia reproducible en pruebas automatizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo cuantizado ocupa aproximadamente 107 MB en disco (50 MB encoder + 57 MB decoder) y puede ejecutarse en CPU con huella de memoria del orden de cientos de MB.
- GPU recomendadas: no necesarias; cualquier GPU moderna (RTX 3060 o superior) aceleraria la inferencia pero no es requisito.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU (CPU, navegador, movil).
- Opciones de despliegue: ONNX Runtime, Transformers.js, y potencialmente conversion a otros runtimes ONNX; no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| pshetye/Xenova-opus-mt-en-fr (este) | no disponible | no disponible | Apache-2.0 | ONNX cuantizado | Mirror de Xenova/opus-mt-en-fr |
| Xenova/opus-mt-en-fr | no disponible | no disponible | Apache-2.0 | ONNX | Original del que deriva este mirror |
| Helsinki-NLP/opus-mt-en-fr | no disponible | no disponible | Apache-2.0 | safetensors/PyTorch | Modelo fuente original de OPUS-MT |

## Limitaciones y advertencias

- Es un mirror sin modificaciones: no incorpora mejoras respecto al original; cualquier incidencia debe reportarse al modelo fuente.
- Modelo de traduccion especializado: no es un modelo de proposito general y no debe usarse para generacion libre, razonamiento o codigo.
- Par de idiomas unico (en-fr): no soporta otras direcciones ni idiomas adicionales.
- Riesgo de alucinacion y errores de traduccion en dominios especializados (tecnico, legal, medico) sin validacion humana.
- Sesgos heredados del corpus OPUS original (posibles sesgos de genero, registro y dominio).
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar los avisos de atribucion del proyecto original.
- No se documentan limites de longitud de contexto; conviene validar el comportamiento con entradas largas antes de usarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion comunitaria independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pshetye/Xenova-opus-mt-en-fr
- Modelo original (mirror): https://huggingface.co/Xenova/opus-mt-en-fr/tree/28726206f80896b90035bd99cccd5cc1e151f916
- Modelo fuente OPUS-MT: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
- TinyBench.Tools: https://tinybench.tools
- Proyecto OPUS: https://opus.nlpl.eu
