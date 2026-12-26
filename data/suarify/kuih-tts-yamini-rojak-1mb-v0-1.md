# Suarify/kuih-tts-yamini-rojak-1mb-v0.1

## Resumen

Kuih TTS 1MB · Yamini v0.1 es un modelo de sintesis de voz (text-to-speech) desarrollado por Suarify, disenado para generar voces malayas capaces de pronunciar frases en Singlish, Manglish, malayo, mandarin y combinaciones de varios idiomas dentro de una misma frase. Se distribuye como un unico peso ONNX de 986.120 bytes que produce audio mono a 24 kHz, con el frontend de pronunciacion, el runtime y las dependencias de Python suministrados como codigo aparte.

La relevancia del modelo reside en su tamano extremadamente reducido (menos de 1 MB de pesos) combinado con soporte multilingue y de code-switching (cambios de idioma dentro de una oracion), lo que lo hace apto para entornos con restricciones severas de almacenamiento o memoria. La model card lo califica explicitamente como un lanzamiento experimental y compacto, y advierte de que las validaciones realizadas no establecen inteligibilidad ni naturalidad.

La arquitectura retiene el codificador de texto y el predictor de temporizacion de la familia de 2 MB, mientras que un decodificador residual de 144 canales aprende de caracteristicas de profesor alineadas. La licencia es Apache-2.0, con excepciones declaradas para fuentes upstream (por ejemplo, Wiktionary bajo CC BY-SA 4.0 o fuentes cantonenses bajo CC BY 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de texto y predictor de temporizacion de la familia de 2 MB mas decodificador residual de 144 canales; inferencia mediante ONNX |
| Parametros totales | No disponible (el peso ONNX ocupa 986.120 bytes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el peso se distribuye en formato ONNX de 986.120 bytes) |
| Idiomas soportados | Ingles (incluye Singlish y Manglish), malayo y mandarin |
| Licencia | Apache-2.0 (con excepciones upstream: CC BY-SA 4.0 y CC BY 4.0) |
| Formato de pesos | ONNX (`kuih-tts-1mb-yamini-v0.1.onnx`) |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo conserva el codificador de texto y el predictor de temporizacion de la familia de 2 MB y sustituye el decodificador por uno residual de 144 canales que se entrena a partir de caracteristicas de profesor alineadas. La salida incorpora calibracion, una correccion de sonoridad consciente de la energia y limitacion local de picos.

El modelo se distribuye como un unico archivo ONNX de 986.120 bytes; el frontend de pronunciacion, el runtime y las dependencias de Python (incluido `en_core_web_sm` de spaCy) se instalan por separado. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni el uso de RLHF o DPO. Se realizo una validacion con 60 entradas: todas produjeron salida finita, no silenciosa y por debajo de full scale, aunque el autor subraya que estas comprobaciones no demuestran inteligibilidad ni naturalidad. El control de prosodia se expone mediante parametros de velocidad, tono (en semitonos) y rango, y la velocidad por encima de 1 acorta la lectura.

## Capacidades

- Sintesis de voz (text-to-speech) a 24 kHz mono en formato ONNX.
- Pronunciacion de Singlish y Manglish, asi como de malayo y mandarin.
- Code-switching: frases mixtas que combinan ingles, malayo y mandarin en una misma oracion.
- Control de prosodia mediante los parametros `--speed`, `--pitch` (en semitonos) y `--range`.
- Ejecucion local sin token de Hugging Face, login ni acceso privado.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Aplicaciones de voz para el mercado malayo y singapurense: el modelo pronuncia frases en Singlish y Manglish, asi como en malayo y mandarin, lo que permite atender a usuarios que mezclan idiomas en una misma oracion.
- Asistentes de voz en dispositivos embebidos con almacenamiento muy limitado: el peso ONNX de 986.120 bytes cabe en sistemas donde otros modelos TTS no caben, siempre que se pueda instalar el runtime y las dependencias de Python.
- Anuncios y avisos en transporte o comercio con frases mixtas: por ejemplo, avisos que combinen malayo e ingles ("kalau boleh, I call you back later lah"), ajustando velocidad y tono segun el contexto.
- Prototipado rapido de interfaces conversacionales: la instalacion local con `synth.py` y una unica llamada por frase permite generar muestras de audio para pruebas de UX sin servicio externo.
- Generacion de audio de bajo coste en pipelines de contenido: al no requerir autenticacion ni acceso privado, puede integrarse en flujos automatizados que generen clips cortos en varios idiomas.
- Evaluacion de code-switching en investigacion de TTS: el modelo sirve como referencia compacta para estudiar cambios de idioma, tonos del mandarin y consonantes finales, tal y como sugiere el autor en la seccion de validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MOS, WER, CER ni comparativas cuantitativas) en la informacion disponible. La unica validacion reportada es que las 60 entradas de validacion produjeron salida finita, no silenciosa y por debajo de full scale, sin que ello establezca inteligibilidad ni naturalidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el peso ONNX ocupa 986.120 bytes, por lo que el consumo dominante sera el del runtime ONNX y las dependencias de Python, no los pesos.
- GPU recomendadas: no disponibles; el modelo no documenta requisitos de aceleracion.
- Cabe en GPU de consumo: si, dado el tamano del peso; no se especifican modelos concretos.
- Opciones de despliegue: runtime ONNX mediante el script `synth.py` incluido en el repositorio; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| Kuih TTS 1MB · Yamini v0.1 | Peso ONNX de 986.120 bytes | No disponible | en (Singlish, Manglish), ms, zh | Apache-2.0 | ONNX | Sin benchmarks publicados |
| Kuih TTS 2 MB (familia del mismo autor) | No disponible (referencia de 2 MB) | No disponible | No disponible | Apache-2.0 | ONNX | No disponible; se compara en `samples/Yamini_AB.wav` |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card menciona la familia de 2 MB como origen del codificador de texto y del predictor de temporizacion, y ofrece una comparacion A/B entre la voz de 2 MB y la de 1 MB, pero no aporta metricas objetivas ni identifica otros modelos comparables.

## Limitaciones y advertencias

- El autor califica explicitamente el modelo como lanzamiento experimental y compacto; las validaciones (60 entradas con salida finita y no silenciosa) no demuestran inteligibilidad ni naturalidad.
- Riesgo de artefactos en consonantes finales, tonos del mandarin y cambios de idioma dentro de una frase.
- Riesgo de alucinacion en sentido amplio: no hay datos de entrenamiento ni evaluacion publicados que permitan acotar errores de pronunciacion.
- Sesgos conocidos: no disponibles.
- Longitud de contexto: no disponible; la model card no documenta limites de longitud de entrada.
- Restricciones de licencia: Apache-2.0 permite uso comercial y no comercial, excepto donde una licencia upstream se declara en el frontmatter o en la seccion de licencias y fuentes (por ejemplo, Wiktionary o lexicons de hokkien bajo CC BY-SA 4.0, o fuentes cantonenses bajo CC BY 4.0). Los terminos completos y creditos estan en `LICENSE` y `NOTICE` del repositorio de GitHub.
- El peso ONNX no es el unico requisito: el frontend de pronunciacion, el runtime y las dependencias de Python (incluido `en_core_web_sm` de spaCy) ocupan espacio adicional.
- Repositorio sin descargas ni likes registrados en el momento de la consulta y tamano de repo de 0.0 GB segun la ficha de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestra de audio (preview 1 MB): https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.1/blob/main/samples/Yamini_1M.wav
- Comparativa A/B 2 MB frente a 1 MB: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.1/blob/main/samples/Yamini_AB.wav
- Validacion y SHA-256: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.1/blob/main/validation.json
