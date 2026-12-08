# ragunath-ravi/Kokoro-82M-Tamil

## Resumen

Kokoro-82M-Tamil es un modelo de síntesis de voz (text-to-speech) para tamil, desarrollado por el usuario de Hugging Face ragunath-ravi mediante ajuste fino del modelo base hexgrad/Kokoro-82M. Se trata de un modelo de 82 millones de parámetros con arquitectura StyleTTS2 e ISTFTNet como vocoder, que genera audio a 24 kHz. Su propósito es cubrir la síntesis de voz en tamil, un idioma con escasa representación en modelos TTS de código abierto, partiendo de un modelo base entrenado principalmente en inglés.

El ajuste fino se realizó sobre aproximadamente 50 horas de audio en tamil del subconjunto tamil del dataset ai4bharat/Rasa (30.879 enunciados, 49,67 horas tras filtrado), con voces masculina y femenina. El modelo incluye dos voicepacks preextraídos (ta_female y ta_male) y emplea espeak-ng para la conversión grafema-a-IPA, con normalización de dos símbolos IPA que quedan fuera del vocabulario de 178 tokens del modelo base.

Es relevante porque demuestra que un modelo TTS compacto y de licencia Apache 2.0 puede adaptarse a un idioma de bajos recursos con un pipeline de ajuste fino en dos etapas sobre una única GPU, ofreciendo una alternativa ligera para aplicaciones de accesibilidad y síntesis de voz en tamil sin depender de servicios propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 con vocoder ISTFTNet (transformer + decodificador acústico) |
| Parametros totales | 82 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto; vocabulario IPA de 178 tokens, utterances de 5 a 510 tokens) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch .pth) |
| Idiomas soportados | tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | .pth (PyTorch); voicepacks en .pt; config en JSON |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS2 del modelo base Kokoro-82M, con un codificador de texto, un codificador de estilo, un alineador monotónico de texto, un predictor de prosodia (duración, F0 y energía), un codificador BERT (PL-BERT) y un decodificador con vocoder ISTFTNet que produce audio a 24 kHz. El vocabulario es de 178 tokens IPA.

El entrenamiento se realizó en dos etapas sobre una NVIDIA RTX PRO 6000 Blackwell (95 GB de VRAM) con batch_size 16. La etapa 1 (10 épocas, acústica y alineamiento monotónico) adaptó el decodificador acústico, el codificador de texto, el codificador de estilo y el alineador, alcanzando una pérdida de validación de 0,2093 en la época 9. La etapa 2 (10 épocas, prosodia, duración y adversarial con WavLM) ajustó PL-BERT, bert_encoder, ProsodyPredictor, predictor_encoder y decodificador con entrenamiento adversarial usando microsoft/wavlm-base-plus (joint_epoch 3, slmadv_params.iter 10, diff_epoch 999); las métricas finales en la época 9 fueron pérdida de validación 0,3059, pérdida de duración 0,464 y pérdida de F0 1,987. El preprocesado resampleó el audio a 24 kHz PCM-16, eliminó etiquetas [noise], filtró duraciones entre 1,5 s y 30,0 s y longitudes de 5 a 510 tokens, y aplicó G2P con espeak-ng (language="ta") normalizando ɭ → l y ʉ → u. El split fue 98 % entrenamiento / 2 % validación.

## Capacidades

- Síntesis de voz en tamil a partir de texto, con salida de audio a 24 kHz.
- Dos voces preentrenadas: ta_female y ta_male, extraídas de 200 enunciados de referencia cada una (tensor de forma (510, 1, 256)).
- Control de velocidad de habla mediante el parámetro speed en la generación.
- Generación por fragmentos (chunks) de audio concatenables para textos largos.
- Conversión grafema-a-IPA mediante espeak-ng con normalización de símbolos fuera de vocabulario.
- No soporta tool calling, function calling, agentes, razonamiento multi-step, visión ni audio de entrada; es exclusivamente TTS.
- Capacidad multilingüe limitada al tamil; no se documenta soporte de code-switching ni de otros idiomas.

## Casos de uso

- Accesibilidad para personas con discapacidad visual: lectura en voz alta de contenido en tamil (noticias, documentos, interfaces) con las voces ta_female o ta_male, generando audio a 24 kHz de calidad aceptable para escucha continua.
- Asistentes de voz en tamil: integración en pipelines de atención al cliente o asistentes conversacionales que necesiten respuestas habladas en tamil, usando la generación por chunks para frases largas.
- Audiolibros y narración de contenido: síntesis de textos extensos divididos en fragmentos, concatenando la salida de audio y ajustando speed para controlar el ritmo de narración.
- Sistemas de anuncios y megafonía: generación de mensajes pregrabados en tamil para transporte público, comercios o servicios públicos, con despliegue en CPU o GPU de gama baja por el reducido tamaño del modelo.
- Localización de aplicaciones y videojuegos: doblaje de textos de interfaz o diálogos en tamil, usando los dos voicepacks disponibles para alternar personajes masculinos y femeninos.
- Investigación en TTS para lenguas de bajos recursos: base para experimentos de ajuste fino adicional, evaluación de G2P en tamil o comparación de pipelines StyleTTS2 en idiomas índicos.
- Prototipado de productos de voz: dado su tamaño de 82 M de parámetros y licencia Apache 2.0, permite iterar rápidamente en demos y pruebas de concepto sin costes de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento (pérdidas de validación, duración y F0), no evaluaciones comparativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: reducida; el modelo de 82 M de parámetros ocupa aproximadamente 312 MB en pesos de inferencia, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el entrenamiento se realizó en una NVIDIA RTX PRO 6000 Blackwell (95 GB), pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o inferiores con VRAM suficiente; también puede ejecutarse en CPU.
- Opciones de despliegue: librería kokoro (KModel, KPipeline) con PyTorch; requiere espeak-ng instalado en el sistema para el G2P en tamil.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M-Tamil | 82 M | texto con vocabulario IPA de 178 tokens | tamil | Apache 2.0 | Hugging Face |
| hexgrad/Kokoro-82M (base) | 82 M | texto con vocabulario IPA de 178 tokens | principalmente inglés | Apache 2.0 | Hugging Face |
| Otros TTS índicos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas específicas de TTS en tamil no está disponible en la información proporcionada; el único comparable documentado es el modelo base Kokoro-82M, del que este deriva y del que difiere por el ajuste fino en tamil y la inclusión de voicepacks específicos.

## Limitaciones y advertencias

- El front-end G2P depende de espeak-ng para tamil; palabras prestadas poco frecuentes, code-switching con inglés o límites de sandhi complejos pueden pronunciarse de forma rígida o incorrecta.
- Solo incluye dos voicepacks promediados (ta_female y ta_male) derivados de los hablantes del subconjunto tamil de ai4bharat/Rasa; no hay control fino de identidad de hablante más allá de estas dos voces.
- La cobertura lingüística se limita al tamil; no se documenta soporte de otros idiomas ni de mezcla de idiomas.
- Riesgo de alucinación acústica o artefactos en entradas atípicas (textos muy cortos, símbolos no cubiertos, puntuación compleja) por el filtrado aplicado durante el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del dataset ai4bharat/Rasa y del modelo base para cumplir sus condiciones.
- El uso previsto declarado es investigación, accesibilidad y síntesis de voz en tamil; no se documentan evaluaciones formales de calidad (MOS) ni de robustez en producción.
- El repositorio no incluye cuantizaciones ni formatos alternativos (GGUF, ONNX), lo que limita el despliegue fuera del ecosistema PyTorch/kokoro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ragunath-ravi/Kokoro-82M-Tamil
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Dataset ai4bharat/Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Pipeline de ajuste fino kikiri-tts: https://github.com/semidark/kikiri-tts
- StyleTTS2: https://github.com/yl4579/StyleTTS2
- WavLM base plus: https://huggingface.co/microsoft/wavlm-base-plus
