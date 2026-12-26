# Suarify/kuih-tts-yeeling-rojak-1mb-v0.1

## Resumen

Kuih TTS 1MB · Yeeling v0.1 es un modelo de texto a voz (TTS) experimental de tamano extremadamente reducido, desarrollado por Suarify y publicado en Hugging Face bajo licencia Apache-2.0. Su objetivo es sintetizar voz con acento malasio (yeeling) para frases en singlish, manglish, malayo, mandarin y mezclas de idiomas, un escenario de code-switching muy comun en Malasia y Singapur que la mayoria de los TTS multilingues convencionales no cubre bien.

El componente principal es un unico fichero ONNX de 986.120 bytes (aproximadamente 1 MB) que genera audio mono a 24 kHz. El modelo no es autocontenido en sentido estricto: necesita un frontend de pronunciacion, dependencias de Python (incluido spaCy con el modelo `en_core_web_sm`) y un runtime ONNX, que ocupan espacio adicional. La versi alterna v0.2 de la familia (2 MB) y la version de 1 MB comparten codificador de texto y predictor de temporizacion.

Es relevante ahora porque demuestra que es posible un TTS multilingue con code-switching en un presupuesto de 1 MB, lo que lo hace candidato para despliegue en dispositivos con recursos muy limitados. No obstante, el propio autor lo califica como lanzamiento experimental y advierte de que las validaciones realizadas no garantizan inteligibilidad ni naturalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz en ONNX con codificador de texto, predictor de temporizacion y decodificador residual de 144 canales; no se detalla el tipo exacto de bloque |
| Parametros totales | no disponible (peso ONNX de 986.120 bytes, sin desglose de parametros) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de texto a voz, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (se distribuye en formato ONNX; no se especifican cuantizaciones alternativas) |
| Idiomas soportados | en, ms, zh (ingles, malayo, mandarin); tags adicionales: singlish, manglish |
| Licencia | Apache-2.0 (con excepciones por licencias upstream: CC BY-SA 4.0 de Wiktionary y lexicos hokkien, CC BY 4.0 de fuentes cantonessas) |
| Formato de pesos | ONNX (`kuih-tts-1mb-yeeling-v0.1.onnx`) |

## Arquitectura y entrenamiento

La model card describe un diseno modular compuesto por un codificador de texto y un predictor de temporizacion heredados de la familia de 2 MB, junto con un decodificador residual de 144 canales que aprende a partir de caracteristicas de un modelo profesor alineadas. La salida incorpora calibracion, una correccion de sonorizacion (voicing) consciente de la energia y limitacion local de picos. No se especifica el tipo exacto de capa (transformer, SSM u otro) ni el numero de parametros desglosado.

No hay informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni detalles del proceso de destilacion del profesor. La model card unicamente menciona que el decodificador aprende de "aligned teacher features", sin cuantificar horas de audio ni tokens.

## Capacidades

- Sintesis de voz (texto a audio) mono a 24 kHz.
- Soporte de code-switching entre ingles, malayo y mandarin, con enfasis en singlish y manglish ("Already close meh? Can wait lah.", "我帮你check一下，kalau boleh, I call you back later lah.").
- Control de prosodia basico mediante parametros de velocidad (multiplicador, valores superiores a 1 acortan la lectura), tono (pitch en semitonos) y rango (amplitud del movimiento tonal).
- Manejo de pronunciacion mediante un frontend externo de pronunciacion y spaCy (`en_core_web_sm`).
- No dispone de tool calling, soporte de agentes, vision, audio de entrada ni modo de razonamiento.
- No se mencionan capacidades multilingues fuera de en, ms y zh.

## Casos de uso

- Anuncios y avisos en comercios de Malasia y Singapur: el modelo puede leer mensajes que mezclan ingles, malayo y mandarin, algo habitual en carteles y avisos locales, con la ventaja de un peso de 1 MB que permite ejecutarlo en dispositivos de bajo coste.
- Asistentes de voz en kioscos o dispositivos empotrados: al caber en 1 MB y ejecutarse via ONNX, es viable integrarlo en hardware con memoria y almacenamiento limitados, siempre que se acepte el coste adicional del frontend de pronunciacion y las dependencias de Python.
- Prototipado de interfaces conversacionales con code-switching: util para probar flujos de atencion al cliente donde el usuario alterna idiomas, aunque con la advertencia de que la naturalidad no esta validada.
- Generacion de contenido para redes sociales con acento local: creadores que quieren locuciones en manglish o singlish pueden sintetizar frases cortas con control de tono y velocidad.
- Accesibilidad y lectura de texto en pantalla: convertir avisos, correos o notificaciones en audio cuando el espacio para el modelo es critico.
- Investigacion comparativa de TTS ultraligero: sirve como linea base de 1 MB frente a versiones de 2 MB y 9,27 MB que el propio autor incluye en las muestras comparativas (A, B y C).
- Educacion de idiomas: practicar frases mixtas en malayo, ingles y mandarin con una voz consistente, siempre que se escuchen los resultados por las limitaciones en tonos del mandarin y consonantes finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es que las 60 entradas de validacion produjeron salida finita y no silenciosa por debajo del nivel maximo de escala, lo que no establece inteligibilidad ni naturalidad. El fichero `validation.json` contiene los detalles y los hashes SHA-256.

## Requisitos de hardware

- VRAM estimada: no disponible; el fichero de pesos ONNX ocupa 986.120 bytes (menos de 1 MB), por lo que la memoria para pesos es minima. El consumo total dependera del runtime ONNX, del frontend de pronunciacion y de spaCy (`en_core_web_sm`).
- GPU recomendadas: al ser un modelo de 1 MB, no necesita GPU dedicada; puede ejecutarse en CPU en hardware modesto. No se especifican modelos de GPU.
- Cabe en cualquier GPU de consumo e incluso en CPU o dispositivos empotrados, sujeto al coste del resto de dependencias.
- Opciones de despliegue: runtime ONNX (la libreria declarada es `onnx`); la model card incluye un script `synth.py` y un `requirements.txt` para ejecucion local con Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un TTS en ONNX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas / code-switching | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kuih TTS 1MB · Yeeling v0.1 | 986.120 bytes (peso ONNX) | en, ms, zh; singlish, manglish | ONNX | Apache-2.0 (con excepciones upstream) | Experimental; incluye codificador, predictor y decodificador residual de 144 canales |
| Kuih TTS 2 MB (misma familia) | 2 MB | Mismos idiomas (segun muestras) | ONNX | Aparece la misma seccion de licencias en la model card | Comparte codificador de texto y predictor con la version de 1 MB |
| Referencia A de la comparativa del autor | 9,27 MB | no disponible | no disponible | no disponible | Solo se menciona como muestras de audio A/B/C |
| Otros TTS multilingues de codigo abierto | no disponible | no disponible | no disponible | no disponible | No se aportan datos de modelos externos en la informacion disponible |

## Limitaciones y advertencias

- Lanzamiento experimental: el autor advierte explicitamente de que las pruebas realizadas no demuestran inteligibilidad ni naturalidad, y recomienda escuchar los cambios en consonantes finales, tonos del mandarin y conmutaciones de idioma.
- Posibles problemas de pronunciacion en tonos del mandarin y consonantes finales, defectos habituales en modelos TTS extremadamente comprimidos.
- Riesgo de alucinacion acustica: no se reportan evaluaciones de fidelidad fonetica ni de artefactos de audio mas alla de la comprobacion de salida no silenciosa.
- Sesgos: no se documentan sesgos demograficos ni acusticos en la model card.
- Licencia: el codigo y los pesos son Apache-2.0, pero algunas fuentes upstream (Wiktionary y lexicos hokkien bajo CC BY-SA 4.0, fuentes cantonessas bajo CC BY 4.0) imponen condiciones adicionales; los terminos completos estan en `LICENSE` y `NOTICE` del repositorio de GitHub.
- El modelo no funciona solo con el fichero ONNX: requiere el frontend de pronunciacion, spaCy y las dependencias de Python, lo que incrementa el despliegue real por encima de 1 MB.
- El repositorio aparece con 0 descargas y 0 likes y un tamano reportado de 0.0 GB en la API, lo que sugiere un proyecto muy reciente (creado el 22 de diciembre de 2026) sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-v0.1
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Validacion y hashes SHA-256: `validation.json` dentro del repositorio de Hugging Face
- Muestras de audio: `samples/Yeeling_1M.wav`, `samples/Yeeling_Rojak_ABC.wav`, `samples/Yeeling_Mandarin_ABC.wav`, `samples/Yeeling_Singlish_ABC.wav`, `samples/Yeeling_BM_ABC.wav` (incluidas en el repositorio de Hugging Face)
