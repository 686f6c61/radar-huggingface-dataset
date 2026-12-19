# sunpebble/voices

## Resumen

`sunpebble/voices` es un paquete de voces de síntesis de voz (text-to-speech) en formato ONNX con cuantización int8, derivado de Pocket TTS de Kyutai y del fine-tune griego de myned-ai. Su objetivo es ofrecer TTS offline que se ejecuta en la CPU de un teléfono, sin necesidad de GPU ni conexión a internet, cubriendo cinco idiomas: griego, español, francés, alemán e italiano.

El repositorio no contiene un modelo nuevo entrenado desde cero, sino una conversión y empaquetado de pesos existentes (licencia CC BY 4.0) al formato que carga el motor Pocket TTS de sherpa-onnx 2.0.4, junto con grabaciones cortas de hablantes que el modelo utiliza como referencia de voz. Cada carpeta de idioma ocupa unos 165 MB, con el transformador principal cuantizado a int8 y un decodificador de audio a 24 kHz.

Su relevancia radica en que permite desplegar TTS multilingüe en dispositivos de recursos limitados con un stack maduro (sherpa-onnx), aunque el repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que su adopción y validación comunitaria son inexistentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 6 capas (lm_main) con cabeza de flujo (lm_flow), codificador de voz (encoder) y decodificador de audio (decoder); pipeline text-to-speech de Pocket TTS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (MatMul y Gemm) en lm_main, lm_flow y decoder; encoder y text_conditioner sin cuantizar segun la model card |
| Idiomas soportados | griego (el), español (es), francés (fr), alemán (de), italiano (it) |
| Licencia | CC BY 4.0 (pesos del modelo); grabaciones de hablantes CC0 (griego, español, francés) y CC BY 4.0 (alemán, italiano) |
| Formato de pesos | ONNX (grafos .onnx), tokenizador en vocab.json y token_scores.json, referencias de voz en WAV 24 kHz mono 16 bits |
| Tamano por idioma | 165 MB |
| Tamano del repositorio | 0.8 GB |
| Frecuencia de muestreo de salida | 24 kHz |
| Hablantes incluidos | Griego: 8 (Athina, Eleni, Giorgos, Katerina, Kostas, Nikos, Sophia, Spyros); Español: 2 (Andrea, Enrique); Francés: 2 (Estelle, Fabien); Alemán: 2 (Kim, Jonas); Italiano: 2 (Lorenzo, Chiara) |
| Motor de inferencia | sherpa-onnx 2.0.4 (motor Pocket TTS) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Pocket TTS de Kyutai: un transformador principal de 6 capas (`lm_main.int8.onnx`) que modela la secuencia de tokens de texto, una cabeza de flujo (`lm_flow.int8.onnx`) que genera las representaciones latentes, un codificador de voz (`encoder.onnx`) que convierte una grabación de hablante en un prompt de voz, y un decodificador de audio (`decoder.int8.onnx`) que sintetiza la onda a 24 kHz. El condicionamiento de texto se realiza mediante `text_conditioner.onnx`, que produce los embeddings de tokens.

No se ha entrenado ningún modelo nuevo en este repositorio. Los pesos de español, francés, alemán e italiano provienen de `kyutai/pocket-tts-without-voice-cloning` (carpetas `languages/spanish`, `languages/french`, `languages/german`, `languages/italian`), y los de griego de `myned-ai/pocket-tts-greek`, un fine-tune de Pocket TTS. El codificador de voz procede del modelo griego para todos los idiomas, con proyecciones de hablante específicas por idioma, porque la publicación de Kyutai no incluye pesos de codificador de voz. El decodificador int8 se toma del export inglés de sherpa-onnx (`sherpa-onnx-pocket-tts-int8-2026-01-26`), ajustando la media y escala latentes de cada idioma.

Los cambios técnicos aplicados son: conversión de safetensors PyTorch a ONNX con el layout de grafos de sherpa-onnx 2.0.4; cuantización int8 dinámica de pesos MatMul y Gemm con ONNX Runtime; conversión de tokenizadores SentencePiece a `vocab.json` y `token_scores.json`; y preparación de las grabaciones de hablante (recorte en pausa y relleno a tramas de 80 ms en griego, remuestreo a 24 kHz mono 16 bits en español y francés, sin cambios en alemán e italiano). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Síntesis de voz offline (text-to-speech) en cinco idiomas: griego, español, francés, alemán e italiano.
- Ejecución en CPU de dispositivo móvil, sin GPU ni conexión de red, gracias a la cuantización int8 y al formato ONNX.
- Clonación de voz guiada por referencia: el codificador de voz transforma una grabación de 10 a 15 segundos en un prompt que el modelo imita.
- Voces predefinidas incluidas por idioma (entre 2 y 8 hablantes según el idioma).
- Salida de audio a 24 kHz mono 16 bits.
- Integración con el motor Pocket TTS de sherpa-onnx 2.0.4 mediante la estructura de carpetas y archivos esperada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Lectura de notificaciones y mensajes en aplicaciones móviles sin conexión: el modelo cabe en 165 MB por idioma y corre en CPU, por lo que puede sintetizar avisos en español, francés, alemán, italiano o griego sin depender de servicios en la nube ni consumir batería de GPU.
- Asistentes de voz para dispositivos IoT o empotrados: al ser ONNX int8 y no requerir GPU, se puede desplegar en Raspberry Pi o placas similares con sherpa-onnx para respuestas habladas en varios idiomas europeos.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o aplicaciones de lectura de documentos que necesiten voces locales en los cinco idiomas cubiertos, con latencia baja al no haber llamadas de red.
- Aprendizaje de idiomas: generación de audio de pronunciación de frases en griego, español, francés, alemán o italiano usando las voces incluidas, útil en aplicaciones de práctica de vocabulario sin coste de API.
- Sistemas de megafonía o kioscos en entornos sin conectividad: anuncios pregrabados dinámicamente en comercios, transporte o museos donde no se garantiza acceso a internet y se requiere multilingüismo.
- Prototipado de pipelines de TTS multilingüe: como punto de partida para desarrolladores que quieran evaluar Pocket TTS en sherpa-onnx antes de entrenar o adaptar sus propias voces, aprovechando la estructura de carpetas ya preparada para el motor.
- Generación de audiolibros o contenido narrado con voces de referencia: usando las grabaciones de hablante incluidas (procedentes de Common Voice, Unmute Voice Donation Project, LibriVox/CML-TTS) para narrar texto largo, siempre que se respeten las restricciones de uso indicadas por los autores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso previsto (ejecución en CPU); cada idioma ocupa 165 MB en disco y el repositorio completo 0.8 GB.
- GPU recomendadas: no se especifican; el diseño está orientado a CPU de teléfono y dispositivos empotrados.
- Cabe en GPU de consumo: sí, por tamaño (165 MB por idioma), aunque no es el escenario objetivo ni se documenta soporte GPU.
- Opciones de despliegue: sherpa-onnx 2.0.4 con su motor Pocket TTS (formato de carpetas y archivos del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sunpebble/voices | TTS Pocket TTS (ONNX int8) | el, es, fr, de, it | 165 MB por idioma | ONNX | CC BY 4.0 | Hugging Face (0 descargas) |
| kyutai/pocket-tts-without-voice-cloning | TTS Pocket TTS (modelo base) | multilingüe (incluye es, fr, de, it) | no disponible | safetensors PyTorch | CC BY 4.0 | Hugging Face |
| myned-ai/pocket-tts-greek | TTS Pocket TTS fine-tune griego | el | no disponible | no disponible | CC BY 4.0 | Hugging Face |
| sherpa-onnx-pocket-tts-int8-2026-01-26 | TTS Pocket TTS export inglés | en | no disponible | ONNX int8 | CC BY 4.0 (pesos de Kyutai) | Release tts-models de k2-fsa/sherpa-onnx |

La ventaja diferencial de `sunpebble/voices` frente a los modelos base es el empaquetado listo para sherpa-onnx 2.0.4 con cuantización int8 y voces de referencia incluidas en cinco idiomas; su desventaja es la ausencia de validación comunitaria y de benchmarks publicados.

## Limitaciones y advertencias

- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de calidad o estabilidad en producción.
- No se han publicado benchmarks objetivos (MOS, WER, latencia), por lo que el rendimiento real es desconocido.
- Riesgo de alucinación y artefactos de audio propio de los modelos TTS; no hay evaluación documentada de inteligibilidad ni de naturalidad.
- El codificador de voz procede de un fine-tune griego y se reutiliza para los demás idiomas con proyecciones específicas, lo que puede introducir diferencias de calidad entre idiomas no evaluadas.
- Los pesos de español, francés, alemán e italiano provienen de la publicación de Kyutai sin codificador de voz, por lo que la clonación de voz depende de un componente de otro modelo.
- Restricciones de uso: los autores piden no usar las voces para suplantar a personas ni presentar audio generado como grabación real de personas o eventos.
- Las grabaciones de hablante de griego (Common Voice) y alemán/italiano (CML-TTS) piden que no se intente identificar a los contribuyentes; los nombres de hablante de alemán e italiano son asignados en este repositorio.
- Licencia CC BY 4.0: el uso comercial es posible con atribución; las grabaciones de hablante tienen licencias CC0 o CC BY 4.0 según el idioma, por lo que hay que respetar la atribución correspondiente.
- Dependencia de una versión concreta del motor: el layout de archivos está preparado para sherpa-onnx 2.0.4, y versiones distintas pueden no cargarlo.
- Longitud de contexto y límites de texto por inferencia no disponibles; no se documenta comportamiento con textos largos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sunpebble/voices
- Modelo base: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Fine-tune griego: https://huggingface.co/myned-ai/pocket-tts-greek
- Voces de Kyutai: https://huggingface.co/kyutai/tts-voices
- Dataset CML-TTS: https://huggingface.co/datasets/ylacombe/cml-tts
- Paper CML-TTS (arXiv:2306.10097): https://arxiv.org/abs/2306.10097
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Exportador ONNX de Pocket TTS: https://github.com/KevinAHM/pocket-tts-onnx-export
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
