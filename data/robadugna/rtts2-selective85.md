# robadugna/rtts2-selective85

## Resumen

rtts2-selective85 es un checkpoint de síntesis de voz (text-to-speech) publicado por el usuario robadugna en Hugging Face, derivado del modelo IndexTTS-2 de IndexTeam. Se trata de un ajuste fino orientado a amárico, con vocabulario extendido a oromo y tigriña, que además recupera la calidad en inglés mediante una fusión selectiva de pesos entre el modelo ajustado y el modelo original. El resultado es un único checkpoint capaz de leer amárico de forma natural sin sacrificar la clonación de voz en inglés.

El modelo resuelve un problema concreto: el ajuste fino original en amárico degradaba la clonación de voz en inglés, mientras que sustituir el backbone por el original destruía el amárico porque los embeddings Ge'ez no existían en el modelo base. La solución es una fusión TIES con umbral de recorte graduado por profundidad (k de 0,60 en capas tempranas a 0,25 en capas tardías), que conserva los cambios grandes del ajuste fino y revierte la deriva difusa hacia los pesos originales.

El repositorio incluye no solo el checkpoint GPT fusionado, sino también el decodificador semantic-to-mel, el clasificador de emociones Qwen, las matrices de emoción y hablante, el tokenizador SentencePiece de 28.000 piezas y las cachés auxiliares necesarias, de modo que un clon del repositorio es autocontenido. El tamaño total del repositorio es de 12,7 GB según Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IndexTTS-2 (backbone transformer GPT + decodificador semantic-to-mel s2mel + vocoder BigVGAN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en .pth de precisión completa) |
| Idiomas soportados | am (amárico), en (inglés), om (oromo), ti (tigriña) |
| Licencia | indextts2-license (other) |
| Formato de pesos | .pth (PyTorch), safetensors en cachés auxiliares |
| Tamano del checkpoint GPT | 3,6 GB (gpt_graded.pth y gpt_selective85.pth) |
| Tamano del decodificador s2mel | 1,2 GB |
| Tamano del clasificador de emociones | 1,2 GB (qwen0.6bemo4-merge) |
| Tokenizador | SentencePiece de 28.000 piezas (bpe_28000.model) |
| Tamano total del repositorio | 12,7 GB (≈9,2 GB según la model card, sin contar duplicados) |

## Arquitectura y entrenamiento

El modelo parte de IndexTTS-2, un sistema TTS zero-shot con clonación de voz que combina un backbone transformer autorregresivo (GPT) con un decodificador semantic-to-mel y un vocoder BigVGAN. Sobre esta base se realizó un ajuste fino en amárico, tigriña y oromo, extendiendo el vocabulario de texto de 12.001 a 28.001 filas, con la escritura Ge'ez añadida al final (ids ≥ 12001). Este ajuste fino mejoró los idiomas objetivo pero degradó la clonación de voz en inglés.

La innovación técnica principal es la fusión selectiva de pesos. El delta entre el modelo ajustado y el original está muy concentrado: el coseno es 0,989 y el 20 % superior de coordenadas concentra el 68 % de la energía del delta. La fusión aplica un recorte estilo TIES que conserva solo los deltas grandes y revierte la deriva difusa hacia los pesos originales, con un umbral k que varía por profundidad: k=0,60 en capas tempranas (que portan la lectura de tokens) y k=0,25 en capas tardías (que portan prosodia y naturalidad). La versión anterior (gpt_selective85.pth) usaba una máscara de activación sobre el 85 % superior de canales activos en amárico, pero nunca vio decodificación autorregresiva y protegía lo incorrecto según la evaluación auditiva del autor. El checkpoint recomendado es gpt_graded.pth, que aplica la fusión graduada por profundidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Síntesis de voz zero-shot con clonación de voz a partir de una muestra de referencia.
- Lectura de texto en amárico con calidad natural según la evaluación del autor.
- Soporte de vocabulario para oromo y tigriña (escritura Ge'ez), aunque la model card no detalla la calidad en estos idiomas.
- Recuperación de la calidad de clonación en inglés (SECS de 0,837 frente a referencia).
- Control de emoción mediante clasificador Qwen y matrices de emoción/hablante.
- Generación de audio a 22 kHz mediante vocoder BigVGAN v2.
- Tokenizador SentencePiece de 28.000 piezas específico para este checkpoint.
- No se menciona soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- **Locución de contenidos en amárico**: el modelo puede generar narraciones en amárico con voz clonada a partir de una muestra de referencia, adecuado para audiolibros, noticias o material educativo dirigido al público etíope. La fusión graduada preserva la lectura natural de tokens Ge'ez que el backbone original no reconocía.
- **Doblaje y localización multilingüe**: al soportar amárico, inglés, oromo y tigriña en un único checkpoint, permite producir una misma pieza de contenido con varias voces e idiomas sin cambiar de modelo, simplificando pipelines de localización para el Cuerno de África.
- **Clonación de voz para preservación de idiomas**: investigadores y comunidades pueden clonar voces de hablantes nativos de oromo o tigriña para documentar y generar material en lenguas con pocos recursos digitales, usando la muestra de referencia como ancla de hablante.
- **Asistentes de voz accesibles**: integración en aplicaciones de lectura de pantalla o asistentes para personas con discapacidad visual que necesiten síntesis en amárico con una voz personalizada, aprovechando la clonación zero-shot.
- **Generación de audiolibros y pódcast**: producción de audio de larga duración con control de emoción mediante el clasificador Qwen, útil para editoriales que publican en lenguas etíopes y necesitan voces consistentes sin grabar horas de estudio.
- **Prototipado de interfaces conversacionales**: desarrolladores que construyen agentes de voz para el mercado etíope pueden usar el checkpoint como capa TTS dentro de un pipeline mayor, con el tokenizador de 28.000 piezas ya incluido para evitar desajustes de tabla de texto.
- **Investigación en fusión de modelos**: el repositorio documenta la técnica de fusión TIES graduada por profundidad con métricas concretas (SECS, dispersión de arousal), lo que lo convierte en material de referencia para estudiar merging selectivo en modelos generativos de audio.

## Benchmarks y rendimiento

La model card proporciona métricas comparativas entre los dos checkpoints incluidos, no frente a modelos externos:

| Metrica | gpt_graded.pth (recomendado) | gpt_selective85.pth (anterior) |
|---|---|---|
| SECS en amárico vs referencia | 0,851 | 0,843 |
| SECS en inglés vs referencia | 0,837 | 0,785 |
| Dispersión de arousal (SER) | 0,294 | 0,293 |
| Lectura en amárico (oído del autor) | Lee con naturalidad | Arrastra / impropio en algunas líneas |
| Regla de fusión | TIES con recorte graduado k 0,60 → 0,25 | Máscara de activación, 85 % superior protegido |

No se han publicado resultados de benchmarks estándar (MOS, WER, MMLU u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El conjunto de pesos principales (GPT 3,6 GB + s2mel 1,2 GB + clasificador Qwen 1,2 GB + cachés auxiliares de ~2,9 GB) suma aproximadamente 9 GB en precisión completa, por lo que se necesita una GPU con al menos 12-16 GB de VRAM para cargar todo el pipeline.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del conjunto, una RTX 4090 (24 GB), A100 (40/80 GB) o H100 son opciones seguras; una RTX 3090 (24 GB) también debería ser suficiente.
- ¿Cabe en GPU de consumo? Probablemente sí en tarjetas de 16 GB o más (RTX 4080, 4090, 3090), aunque no se confirma en la información disponible.
- Opciones de despliegue: el repositorio está pensado para el árbol de código fuente de IndexTTS2, que carga los .pth con PyTorch. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Clonación zero-shot | Licencia | Contexto |
|---|---|---|---|---|---|
| rtts2-selective85 | no disponible | am, en, om, ti | Sí | indextts2-license | no disponible |
| IndexTTS-2 (base) | no disponible | en (principal) | Sí | indextts2-license | no disponible |
| XTTS-v2 (Coqui) | no disponible | multilingüe (17) | Sí | Coqui Public Model License | no disponible |
| Bark (Suno) | no disponible | multilingüe | Limitada | MIT | no disponible |

La comparativa se limita a características generales porque la información proporcionada no incluye parámetros ni contextos de los modelos alternativos. rtts2-selective85 se diferencia de IndexTTS-2 por el soporte nativo de amárico, oromo y tigriña con vocabulario Ge'ez, y de XTTS-v2 por estar especializado en lenguas etíopes en lugar de un multilingüismo amplio pero sin garantías en esas lenguas.

## Limitaciones y advertencias

- La licencia indextts2-license es de tipo "other"; es imprescindible revisar el archivo LICENSE.txt del repositorio original de IndexTTS-2 antes de cualquier uso comercial.
- El modelo es un ajuste fino de un tercero (robadugna) sobre IndexTTS-2; no cuenta con el respaldo del equipo original y tiene solo 52 descargas y 0 likes, lo que indica validación comunitaria mínima.
- La calidad en oromo y tigriña no está cuantificada en la model card; solo se menciona que el vocabulario las cubre.
- El tokenizador es crítico: mezclar el checkpoint con un tokenizador de 24.000 piezas provoca desajuste de la tabla de texto. Hay que usar bpe_28000.model o el bpe.model incluido (copia del anterior).
- El checkpoint recomendado (gpt_graded.pth) se eligió por evaluación auditiva del autor y métricas SECS internas, no por benchmarks independientes; existe riesgo de sobreajuste a las ocho líneas del guion usado para la máscara de activación.
- Riesgo de alucinación y artefactos en la prosodia en textos largos o fuera de dominio, dado que la fusión revierte parte de la deriva del ajuste fino hacia el modelo original.
- No se documentan sesgos de hablante, acento o género; la clonación de voz conlleva riesgos éticos y legales de suplantación que deben gestionarse con consentimiento explícito.
- El repositorio incluye cachés auxiliares de terceros (facebook/w2v-bert-2.0, nvidia/bigvgan, amphion/MaskGCT, funasr/campplus) cuyas licencias propias también aplican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robadugna/rtts2-selective85
- Modelo base IndexTTS-2: https://huggingface.co/IndexTeam/IndexTTS-2
- Licencia de IndexTTS-2: https://huggingface.co/IndexTeam/IndexTTS-2/blob/main/LICENSE.txt
- Caché w2v-bert-2.0: https://huggingface.co/facebook/w2v-bert-2.0
- Caché BigVGAN v2: https://huggingface.co/nvidia/bigvgan_v2_22khz_80band_256x
- Caché MaskGCT: https://huggingface.co/amphion/MaskGCT
- Caché Campplus: https://huggingface.co/funasr/campplus
