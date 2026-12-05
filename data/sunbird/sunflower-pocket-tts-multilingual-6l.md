# Sunbird/sunflower-pocket-tts-multilingual-6l

## Resumen

Sunflower Pocket TTS Multilingual 6L es un modelo de síntesis de voz (text-to-speech) desarrollado por Sunbird, una empresa ugandesa especializada en tecnologías de lenguaje para lenguas africanas. Se trata de un ajuste fino (finetune) del modelo base Sunbird/sunflower-pocket-tts-multilingual, con una arquitectura compacta de 6 capas y aproximadamente 109,5 millones de parámetros, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU y dispositivos de borde.

El modelo aborda un problema específico y poco cubierto por los TTS comerciales: la síntesis de voz natural en lenguas africanas de bajos recursos. Cubre 21 idiomas, entre ellos suajili (sw), yoruba (yo), hausa (ha), igbo (ig), afrikáans (af), amhárico (ach), xhosa (xh), zulú (st), así como inglés (en). Esta cobertura multilingüe con énfasis en África subsahariana es su principal valor diferencial frente a modelos como XTTS o Bark, centrados en lenguas europeas y asiáticas.

La relevancia actual del modelo radica en su tamaño reducido (109 M de parámetros, 18,9 GB de repo por los múltiples checkpoints y artefactos) combinado con soporte multilingüe amplio, lo que permite desplegarlo en entornos con recursos limitados. El acceso está restringido (gated) en Hugging Face y requiere aceptar condiciones, y la licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 6 capas (pocket-tts) |
| Parametros totales | 109.502.146 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ach, af, en, ee, ff, ha, ig, ki, rw, lgg, ln, lg, luo, nyn, st, sw, teo, tn, xh, yo (21 idiomas) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Libreria | pocket-tts |
| Tamano del repositorio | 18,9 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Sunbird/sunflower-pocket-tts-multilingual, que a su vez se apoya en la arquitectura pocket-tts, un diseño de TTS compacto orientado a inferencia eficiente. La variante "6L" indica una profundidad de 6 capas, coherente con los 109,5 millones de parámetros reportados en safetensors. No se dispone de información detallada sobre el mecanismo de síntesis (si es autoregresivo, no autoregresivo o basado en difusión), el vocoder asociado ni la composición exacta del dataset de entrenamiento.

Respecto a los datos de entrenamiento, no se han publicado en la información disponible el número de horas de audio, la procedencia de los corpus por idioma, ni si se aplicaron técnicas de RLHF, DPO o ajuste por preferencias. La condición de finetune sobre un modelo multilingüe base sugiere que el entrenamiento se centró en ampliar o reforzar la cobertura de las 21 lenguas listadas, pero no hay cifras oficiales al respecto. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa, atención lineal o destilación.

## Capacidades

- Síntesis de voz multilingüe en 21 idiomas, con foco en lenguas africanas (suajili, yoruba, hausa, igbo, xhosa, zulú, amhárico, etc.) e inglés.
- Generación de audio a partir de texto (pipeline text-to-speech).
- Modelo ligero de 6 capas y 109,5 M de parámetros, adecuado para inferencia de baja latencia.
- No se documenta soporte de clonación de voz, control de emociones ni prosodia avanzada en la información disponible.
- No se documenta soporte de tool calling ni function calling (no aplica a un modelo TTS).
- No se documenta capacidad de agentes ni razonamiento multi-paso (no aplica).
- No se documenta modo thinking, visión ni audio de entrada (es un modelo de salida de audio).

## Casos de uso

- **Accesibilidad y lectura de contenido en lenguas africanas**: el modelo puede convertir artículos, noticias o documentos en audio para hablantes de suajili, yoruba o hausa, cubriendo idiomas que los TTS comerciales rara vez soportan. Su tamaño de 109 M permite ejecutarlo en servidores modestos.
- **Asistentes de voz para atención al cliente local**: empresas en África oriental y occidental pueden integrar el modelo en IVR o chatbots de voz para responder en la lengua del usuario, reduciendo la dependencia de proveedores cloud con cobertura limitada.
- **Generación de audiolibros y material educativo**: con la licencia CC-BY-4.0, editoriales y ONG pueden sintetizar contenido educativo en lenguas locales para regiones con baja alfabetización o acceso limitado a materiales impresos.
- **Locución para medios y radio comunitaria**: estaciones de radio pueden generar cuñas y boletines en múltiples idiomas a partir de texto, usando el modelo en local para evitar costes recurrentes de API.
- **Integración en aplicaciones móviles offline**: al ser un modelo de 109 M de parámetros, es candidato a despliegue en dispositivos de borde o en servidores de baja capacidad, útil en zonas con conectividad intermitente.
- **Investigación en TTS de bajos recursos**: sirve como línea base reproducible (pesos safetensors, licencia abierta) para estudiar síntesis en lenguas africanas y comparar con modelos mayores.
- **Subtitulado y doblaje automatizado**: combinado con un pipeline ASR-TTS, permite doblar vídeos al suajili o al afrikáans manteniendo el texto sincronizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: con 109,5 M de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 0,44 GB de pesos; en fp16 alrededor de 0,22 GB. La VRAM real dependerá del vocoder y de los buffers de inferencia, no documentados.
- **GPU recomendadas**: cualquier GPU con al menos 2-4 GB de VRAM es suficiente en principio (GTX 1650, RTX 3050, RTX 4090, A100, H100). El modelo también es candidato a inferencia en CPU.
- **Consumer GPU**: sí, cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en iGPU con suficiente memoria compartida.
- **Opciones de despliegue**: la librería indicada es `pocket-tts`; no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI (son frameworks orientados a LLM, no a TTS). Se recomienda usar el runtime propio de pocket-tts.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Sunflower Pocket TTS Multilingual 6L | 109,5 M | 21 (foco africano) | CC-BY-4.0 | Gated | Modelo ligero, TTS multilingüe |
| XTTS v2 (Coqui) | ~467 M | 17 | Coqui Public Model License (no comercial) | Abierto | Clonación de voz, sin lenguas africanas |
| Bark (Suno) | ~1,2 B (aprox.) | ~13 | MIT | Abierto | Generación de audio y música, no enfocado a África |
| MMS-TTS (Meta) | variable por idioma | >1.100 | CC-BY-NC-4.0 | Abierto | Cobertura amplia pero licencia no comercial |

La comparativa se basa en datos públicos de cada modelo; para Sunflower no se dispone de métricas de calidad (MOS, WER) que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- **Acceso restringido**: el modelo es gated en Hugging Face; es necesario aceptar las condiciones del autor antes de descargarlo, lo que puede retrasar su adopción en producción.
- **Licencia CC-BY-4.0**: permite uso comercial, pero exige atribución a Sunbird. Conviene revisar los términos exactos del gate por si añaden restricciones adicionales.
- **Sesgos**: al entrenarse sobre corpus de lenguas africanas de bajos recursos, puede presentar sesgos de género, dialecto o registro, y calidad desigual entre los 21 idiomas.
- **Riesgo de alucinación acústica**: como todo TTS, puede generar pronunciaciones incorrectas, artefactos o prosodia antinatural en textos con nombres propios, siglas o préstamos.
- **Cobertura desigual**: no hay datos públicos sobre el rendimiento por idioma; es probable que lenguas con menos datos (p. ej. luo, teo, nyn) tengan peor calidad que suajili o inglés.
- **Falta de documentación técnica**: no se publican detalles sobre el vocoder, el dataset, la longitud de contexto ni los benchmarks, lo que dificulta evaluar su idoneidad en producción.
- **Repo de 18,9 GB**: el tamaño del repositorio (probablemente por múltiples checkpoints y artefactos) exige espacio de almacenamiento considerable frente a los 0,44 GB de pesos del modelo.
- **Sin garantías de soporte**: con 0 descargas y 0 likes en el momento de la consulta, el ecosistema y la comunidad en torno al modelo son inexistentes; el soporte depende del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sunbird/sunflower-pocket-tts-multilingual-6l
- Modelo base: https://huggingface.co/Sunbird/sunflower-pocket-tts-multilingual
- Organización Sunbird en Hugging Face: https://huggingface.co/Sunbird
