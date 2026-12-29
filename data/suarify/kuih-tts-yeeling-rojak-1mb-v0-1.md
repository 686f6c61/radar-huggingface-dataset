# Suarify/kuih-tts-yeeling-rojak-1mb-v0.1

## Resumen

Kuih TTS 1MB · Yeeling v0.1 es un modelo de sintesis de voz (text-to-speech) experimental desarrollado por Suarify, orientado a pronunciar frases en Singlish, Manglish, malayo, mandarin y mezclas de estos idiomas en una misma frase ("rojak"). Se distribuye en formato ONNX con un unico peso de 986.120 bytes (menos de 1 MB) que genera audio mono a 24 kHz.

El problema que resuelve es el despliegue de TTS multilingue en entornos con recursos muy limitados: el peso cabe en menos de un megabyte, aunque el frontend de pronunciacion, el runtime y las dependencias de Python ocupan espacio adicional. Es relevante ahora por su licencia Apache-2.0 sin friccion de acceso y por tratarse de una release compacta de la familia Kuih TTS (la version de 2 MB es la de referencia).

La arquitectura, el numero de parametros totales y la longitud de contexto no se detallan en la informacion disponible; la model card solo indica que la version de 1 MB conserva el codificador de texto y el predictor de tiempos de la familia de 2 MB, con un decodificador residual de 144 canales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card indica codificador de texto y predictor de tiempos heredados de la familia de 2 MB, mas decodificador residual de 144 canales; tipo de arquitectura no especificado) |
| Parametros totales | No disponible (peso ONNX de 986.120 bytes; numero de parametros no declarado) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible (modelo text-to-speech; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible (un unico artefacto ONNX de 986.120 bytes) |
| Idiomas soportados | Ingles (Singlish/Manglish), malayo (Bahasa Malaysia), mandarin; frases mezcladas entre ellos |
| Licencia | Apache-2.0 (con excepciones para fuentes upstream: CC BY-SA 4.0 para Wiktionary y lexicos Hokkien, CC BY 4.0 para fuentes de cantonés) |
| Formato de pesos | ONNX (`kuih-tts-1mb-yeeling-v0.1.onnx`) |

## Arquitectura y entrenamiento

La model card describe un diseno en dos bloques: un codificador de texto y un predictor de tiempos que se conservan de la familia de 2 MB, y un decodificador residual de 144 canales que "aprende de caracteristicas de profesor alineadas" (teacher features). El pipeline incluye calibracion de salida, una correccion de voicing consciente de la energia y limitacion de picos local. No se especifica el tipo de arquitectura base (transformer, difusion, VITS, flow-matching, etc.), ni el numero de tokens de entrenamiento, ni la composicion del dataset.

En cuanto a validacion, la card indica que las 60 entradas de validacion produjeron salida finita y no silenciosa por debajo del fondo de escala, pero advierte explicitamente de que estas comprobaciones no establecen inteligibilidad ni naturalidad. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles con acento malayo (Singlish/Manglish), malayo estandar y mandarin.
- Manejo de frases mezcladas entre idiomas dentro de una misma oracion (ejemplo de la card: "我帮你check一下, kalau boleh, I call you back later lah.").
- Salida de audio mono a 24 kHz.
- Control de prosodia en tiempo de sintesis: velocidad (`--speed`, valores > 1 acortan la lectura), tono (`--pitch`, en semitonos) y rango de movimiento de tono (`--range`).
- Frontend de pronunciacion con dependencia de spaCy (`en_core_web_sm`).
- No se declaran capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es un modelo puramente text-to-speech.

## Casos de uso

- Prototipado de asistentes de voz en contextos malasios o singapurenses: el modelo permite generar audios de prueba con code-switching malayo-ingles-mandarín sin salir de un entorno local y sin GPU dedicada, gracias a su peso de menos de 1 MB.
- Aplicaciones embebidas o edge con almacenamiento muy restringido: el artefacto ONNX de 986.120 bytes se puede empaquetar junto a otros recursos en dispositivos con poca flash; el frontend y las dependencias de Python siguen siendo el coste dominante.
- Generacion de avisos o locuciones cortas en malayo y mandarín: util para menus telefonicos, notificaciones o anuncios de transporte donde se necesita audio sintetico multilingue.
- Evaluacion comparativa de modelos TTS compactos: la card incluye muestras de comparacion A (9,27 MB), B (2 MB) y C (1 MB) en `samples/`, lo que sirve como banco de escucha para medir el coste de comprimir el modelo.
- Investigacion en destilacion y decodificacion residual: el esquema de decodificador de 144 canales entrenado sobre caracteristicas de profesor es un punto de partida para estudiar trade-offs entre tamano y calidad de voz.
- Pruebas locales de prosodia: los parametros `--speed`, `--pitch` y `--range` permiten generar variantes de una misma frase para experimentar con entonacion sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es cualitativa/sanity: las 60 entradas de validacion produjeron salida finita y no silenciosa por debajo del fondo de escala, sin mediciones de inteligibilidad (WER/CER) ni de naturalidad (MOS).

## Requisitos de hardware

- VRAM estimada: no disponible. El peso ONNX ocupa 986.120 bytes, por lo que el modelo cabe en memoria muy reducida; el coste real lo marcan el runtime ONNX y las dependencias de Python (spaCy, `en_core_web_sm`).
- GPU recomendadas: no se especifica; al ser un modelo de menos de 1 MB es viable en CPU. No se indica soporte CUDA ni requisitos de acelerador.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer o incluso sin GPU; no hay datos oficiales de latencia.
- Opciones de despliegue: ejecucion local con ONNX Runtime mediante el script `synth.py` del repositorio (`python synth.py "texto" salida.wav`), tras `pip install -r requirements.txt` y `python -m spacy download en_core_web_sm`. No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM y no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Peso / tamano | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kuih TTS 1MB · Yeeling v0.1 | 986.120 bytes (ONNX) | en (Singlish/Manglish), ms, zh | ONNX | Apache-2.0 | Release experimental; decodificador residual de 144 canales |
| Kuih TTS 2MB (misma familia) | 2 MB | en, ms, zh | No disponible | No disponible | Referencia de la que hereda codificador y predictor de tiempos; muestras comparativas en `samples/` |
| Kuih TTS 9,27 MB (muestra A) | 9,27 MB | en, ms, zh | No disponible | No disponible | Muestra de comparacion de nivel superior en la card |
| Alternativas TTS multilingues de otro autor | No disponible | No disponible | No disponible | No disponible | No se han encontrado en la informacion proporcionada modelos comparables de terceros |

## Limitaciones y advertencias

- Release experimental: la propia card advierte de que la validacion no establece inteligibilidad ni naturalidad; hay que escuchar cambios en consonantes finales, tonos del mandarín y cambios de idioma.
- Riesgo de alucinacion o artefactos acusticos: no se reportan metricas de fidelidad; una salida "finita y no silenciosa" no garantiza que la pronunciacion sea correcta.
- Sesgos linguisticos: el modelo esta centrado en variantes malasias/singapurenses de ingles y malayo y en mandarín; no se declara cobertura de otros dialectos del chino, de lenguas indigenas de Malasia ni de variedades del ingles fuera de ese contexto.
- Licencia: el codigo y los pesos son Apache-2.0, pero hay fuentes upstream con otras licencias (CC BY-SA 4.0 para Wiktionary y lexicos Hokkien, CC BY 4.0 para fuentes de cantonés); es necesario revisar `LICENSE` y `NOTICE` en el repositorio de GitHub antes de uso comercial.
- Sin garantia: el modelo y sus salidas se ofrecen "AS IS", sin garantia de ningun tipo ni responsabilidad de Suarify.
- Dependencias externas: el frontend requiere spaCy y el modelo `en_core_web_sm`; el tamano total del despliegue es muy superior a 1 MB aunque el peso del modelo sea minimo.
- Licencia y acceso: el repositorio no requiere token ni inicio de sesion en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio en el repo (rutas citadas en la card): `samples/Yeeling_1M.wav`, `samples/Yeeling_Rojak_ABC.wav`, `samples/Yeeling_Mandarin_ABC.wav`, `samples/Yeeling_Singlish_ABC.wav`, `samples/Yeeling_BM_ABC.wav`
- Validacion y SHA-256: `validation.json` en el repositorio de Hugging Face
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
