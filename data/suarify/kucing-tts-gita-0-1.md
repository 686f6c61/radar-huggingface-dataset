# Suarify/kucing-tts-gita-0.1

## Resumen

Kucing TTS — Gita es un modelo de sintesis de voz (text-to-speech) en malayo desarrollado por Suarify, publicado bajo licencia Apache-2.0. Se trata de una voz femenina suave dentro de la serie Kucing TTS, distribuida principalmente como un grafo ONNX cuantizado en int8 de tan solo 8,46 MB. El modelo resuelve el problema de generar habla en malayo con pronunciacion controlada, incorporando correcciones G2P especificas para palabras problematicas como "setengah" (sin /h/ final) y el cambio de codigo al ingles "confirmed" (pronunciado "kohn-firm").

La relevancia de este modelo radica en su extrema ligereza: con menos de 9 MB de pesos cuantizados, es viable ejecutarlo en entornos con recursos muy limitados, incluidos dispositivos de borde o navegadores. La model card menciona una demo web en Hugging Face Spaces, lo que sugiere que el modelo esta pensado para inferencia ligera en cliente.

No se dispone de informacion sobre la arquitectura interna, el numero de parametros, la longitud de contexto ni los datos de entrenamiento. El tag `style_text_to_speech_2` sugiere compatibilidad con la libreria StyleTTS 2, pero no se confirma en la documentacion. El repositorio tiene un tamano declarado de 0.0 GB (redondeado), con aproximadamente 8,7 MB incluyendo G2P, configuracion y codigo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `style_text_to_speech_2` sugiere StyleTTS 2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos cuantizados en ONNX) |
| Idiomas soportados | malayo (ms), con cambio de codigo puntual a ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 8,46 MB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la model card. El tag `style_text_to_speech_2` apunta a una posible base StyleTTS 2, un sistema TTS de dos etapas con modelo acustico y vocoder, pero no se confirma explicitamente. El modelo se distribuye como un unico grafo ONNX cuantizado a int8, lo que indica un proceso de exportacion y cuantizacion post-entrenamiento.

En cuanto al entrenamiento, no se especifican el numero de horas de audio, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o fine-tuning perceptual. La unica innovacion documentada es la incorporacion de correcciones G2P especificas para el malayo y para prestamos del ingles, que afectan a la pronunciacion de palabras concretas. No hay informacion sobre el vocoder, el encoder de texto ni el alineamiento fonetico utilizado.

## Capacidades

- Sintesis de voz (text-to-speech) en malayo a partir de texto escrito.
- Voz femenina con timbre suave (segun la descripcion del autor).
- Manejo de cambio de codigo malayo-ingles en palabras puntuales ("confirmed").
- Correcciones G2P para palabras malayas especificas ("setengah" sin /h/ final).
- Inferencia via ONNX Runtime con pesos int8.
- Integracion mediante la libreria `kucing` (`Kucing.from_pretrained(...)`).
- Demo web en navegador disponible en Hugging Face Spaces.
- No se documenta soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- **Locucion automatizada en malayo para contenido digital**: el modelo puede generar narraciones para videos, podcasts o audiolibros en malayo con una voz femenina suave, gracias a su reducido tamano que permite inferencia rapida en servidor o en cliente.
- **Asistentes de voz embebidos en dispositivos de borde**: con 8,46 MB de pesos int8, el modelo cabe en microcontroladores o moviles y puede ejecutarse via ONNX Runtime sin GPU, lo que lo hace adecuado para altavoces inteligentes o interfaces de voz offline.
- **Sintesis en navegador para accesibilidad web**: la demo en Hugging Face Spaces y el formato ONNX permiten ejecutar el modelo en el navegador (por ejemplo, con onnxruntime-web) para leer contenido en malayo a usuarios con discapacidad visual sin enviar datos a un servidor.
- **Prototipado rapido de aplicaciones TTS en malayo**: la API `Kucing.from_pretrained("Suarify/kucing-tts-gita-0.1")` permite integrar el modelo en pocas lineas de Python, lo que acelera la validacion de ideas en entornos de investigacion o hackathons.
- **Generacion de avisos y mensajes pregrabados dinamicos**: el modelo puede sintetizar mensajes de atencion al cliente o avisos de transporte publico en malayo bajo demanda, sustituyendo la grabacion manual de locuciones.
- **Investigacion en TTS de bajos recursos**: al ser un modelo pequeno y con licencia permisiva, sirve como linea base para experimentos de cuantizacion, correccion G2P o adaptacion a otras lenguas austronesias.
- **Integracion en pipelines de CI/CD para pruebas de audio**: su tamano minimo permite incluirlo en tests automatizados que verifiquen la calidad de sintesis sin consumir recursos significativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: inferior a 1 GB; el modelo int8 de 8,46 MB puede ejecutarse en CPU sin GPU dedicada.
- **GPU recomendadas**: no requiere GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier modelo consumer (GTX 1650, RTX 3050, RTX 4090) es sobredimensionado.
- **Compatibilidad con GPU consumer**: si, cabe en cualquier GPU consumer e incluso en dispositivos sin GPU.
- **Opciones de despliegue**: ONNX Runtime (CPU o GPU), onnxruntime-web para navegador, y la libreria `kucing` como wrapper de alto nivel. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- **Latencia y throughput estimados**: no disponibles. Dado el tamano del modelo, se espera latencia baja en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Kucing TTS — Gita | no disponible (8,46 MB int8) | no disponible | ms | Apache-2.0 | ONNX | Hugging Face |
| Coqui TTS (XTTS v2) | ~470M | no aplica (TTS) | multilingue (17) | Coqui Public Model License | PyTorch | Hugging Face |
| Piper TTS | variable (modelos pequenos) | no aplica (TTS) | multilingue | MIT / GPL segun voz | ONNX | GitHub / Hugging Face |
| StyleTTS 2 | ~50M (estimado) | no aplica (TTS) | ingles principalmente | MIT | PyTorch | GitHub / Hugging Face |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo de Suarify para establecer una comparacion cuantitativa. Frente a XTTS v2, Kucing TTS es orders of magnitude mas pequeno pero solo cubre malayo. Frente a Piper, comparte el enfoque ONNX ligero, aunque Piper ofrece un ecosistema mas amplio de voces. La licencia Apache-2.0 es mas permisiva que la de Coqui.

## Limitaciones y advertencias

- **Sesgos conocidos**: no documentados. Al ser una voz sintetica femenina entrenada presumiblemente con un corpus limitado, puede reflejar sesgos de prosodia o timbre del dataset original.
- **Riesgo de alucinacion**: en TTS el riesgo se traduce en pronunciaciones incorrectas o artefactos acusticos en palabras fuera del vocabulario o en textos con abundante cambio de codigo.
- **Limitaciones de contexto o idioma**: el modelo solo soporta malayo (ms) con cambios puntuales a ingles. No se garantiza calidad en otros idiomas ni en textos largos (no se especifica limite de longitud de entrada).
- **Restricciones de licencia**: Apache-2.0 permite uso comercial, pero el autor solicita atribucion a Suarify (suarify.my) y advierte que es voz sintetica, por lo que debe indicarse al usuario final.
- **Caveats para produccion**: el repositorio tiene 0 descargas significativas y 0 likes, lo que sugiere poca validacion comunitaria. No hay informacion sobre el vocoder ni sobre la calidad perceptual (MOS). La fecha de creacion (2026-11-29) es futura respecto a la fecha actual, lo que puede indicar un error de metadatos o un modelo programado. Se recomienda validar la calidad con los samples incluidos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-gita-0.1
- Demo web: https://huggingface.co/spaces/Suarify/kucing-tts-web
- Sitio del autor: https://suarify.my
- Samples: carpeta `samples/` dentro del repositorio de Hugging Face
- Paper o repositorio de StyleTTS 2: no disponible en la informacion proporcionada
