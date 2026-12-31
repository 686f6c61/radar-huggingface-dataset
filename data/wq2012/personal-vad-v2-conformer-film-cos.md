# wq2012/personal-vad-v2-conformer-film-cos

## Resumen
`wq2012/personal-vad-v2-conformer-film-cos` es un modelo de deteccion de actividad de voz personal (Personal VAD) publicado por el usuario wq2012 en Hugging Face. Su objetivo es distinguir, en una senal de audio, cuando habla el locutor objetivo (target speaker) frente a otros hablantes o silencio, condicionando la prediccion mediante un vector de locutor. Se trata de una reproduccion independiente y abierta de los articulos Personal VAD 1.0 (Ding et al., Odyssey 2020) y Personal VAD 2.0 (Ding et al., INTERSPEECH 2022), segun indica la propia model card.

La arquitectura combina un Conformer causal de 4 capas y dimension 64 para el backbone acustico con una red pre-neta (Speaker Pre-Net) Conformer de 2 capas y acondicionamiento FiLM sobre similitud coseno. El modelo tiene 1.058.499 parametros entrenables y un tamano de repo practicamente nulo (0.0 GB), lo que facilita su despliegue en dispositivos.

Es relevante porque propone un pipeline 100% autocontenido en TensorFlow/NumPy: incluye su propio extractor de embeddings de locutor no neuronal basado en un subespacio LDA+WCCN+PCA de 256 dimensiones, eliminando dependencias de modelos propietarios de verificacion de locutor. El checkpoint principal se distribuye en safetensors, HDF5, TFLite FP32 y TFLite cuantizado a 8 bits, orientado a inferencia en streaming causal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer causal de 4 capas y dimension 64 + Speaker Pre-Net Conformer de 2 capas + acondicionamiento FiLM sobre similitud coseno |
| Parametros totales | 1.058.499 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa audio en streaming causal con margenes de 0.12 s y recorte de hasta 1.45 s por utterance en entrenamiento/evaluacion |
| Tipos de cuantizacion | FP32 TFLite y cuantizacion dinamica de rango de 8 bits en TFLite |
| Idiomas soportados | no disponible a nivel de modelo; el conjunto de entrenamiento (MLS) incluye de, en, es, fr, it, nl, pl y pt |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, Keras HDF5 (`model.weights.h5`), TFLite FP32 (`model_fp32.tflite`), TFLite cuantizado (`model_quantized.tflite`), NumPy `.npz` para subespacio de locutor |

## Arquitectura y entrenamiento
El backbone acustico es un Conformer causal de 4 capas con dimension de modelo 64, disenado para funcionar en streaming con estado persistente en TFLite (`state_in` -> `(probs, state_out)`). Sobre la salida acustica se aplica una Speaker Pre-Net Conformer de 2 capas que condiciona las representaciones mediante FiLM (Feature-wise Linear Modulation) a partir de la similitud coseno entre el embedding del locutor objetivo y las representaciones internas. La perdida de entrenamiento es cross-entropy por frame.

El entrenamiento se realizo desde cero con la libreria `personal-vad` sobre un benchmark MLS de 8 idiomas (98 locutores de entrenamiento con 1.159 utterances, 16 de desarrollo con 192 utterances y 40 de test con 480 utterances). No hay informacion sobre numero total de tokens ni sobre uso de RLHF/DPO, dado que no es un modelo de lenguaje natural. Se utilizo un plan de optimizacion con Adam, lr 2.5e-3 y 8 epocas, con una inicializacion de warm-start mediante proyecciones lineales ridge (`w_x_v1`, `w_x_v2`, `w_e_32`) para las capas de acondicionamiento de locutor.

Un elemento destacable es la ausencia de un encoder neuronal de locutor externo. En su lugar, el modelo incorpora un extractor de subespacio de locutor de 256 dimensiones basado en LDA regularizado, WCCN y PCA, entrenado sobre los 98 locutores de entrenamiento y serializado en `speaker_subspace.npz`. Este subespacio alcanza un ROC-AUC de verificacion de locutor open-set de 0.9579 en desarrollo y 0.9449 en test, con similitud coseno media de 0.5424 en pares positivos frente a -0.0166 en negativos.

## Capacidades
- Deteccion de actividad de voz personalizada (personal VAD): clasifica frames de audio como habla del locutor objetivo frente a otras fuentes.
- Acondicionamiento por locutor mediante embeddings de 256 dimensiones normalizados L2, ya sea con el subespacio incorporado o con d-vectors neuronales externos.
- Inferencia causal en streaming con estado (`state_in`, `state_out`).
- Extraccion de embeddings de locutor open-set con el subespacio LDA/WCCN/PCA incluido.
- Despliegue en dispositivos mediante TFLite FP32 y cuantizado a 8 bits.
- Compatibilidad con imagenes de audio mono/multicanal (multilingual LibriSpeech y datos propios de 8 idiomas).
- No dispone de capacidades de generacion de texto, razonamiento, tool calling ni vision.

## Casos de uso
- Deteccion de voz en sistemas de asistencia por voz con wake word: el modelo permite separar la voz del usuario objetivo del ruido o conversaciones de fondo, condicionando por su embedding de locutor y manteniendo un coste de 1.06M parametros para ejecutarse en dispositivos.
- Reuniones multiparticipante con diarizacion ligera: permitir activar la captura solo cuando habla un participante concreto en videoconferencias o grabaciones, reduciendo el volumen de datos procesados posteriormente.
- Preprocesado en pipelines de ASR: segmentar audio bruto y descartar segmentos que no correspondan al locutor objetivo antes de enviar a un reconocedor de voz.
- Dispositivos de IO en el borde (edge): ejecutar la inferencia con el flatbuffer TFLite cuantizado a 8 bits en microcontroladores o SoCs de baja potencia para activacion de grabacion, con coste reducido de memoria (1333.38 KB).
- Transcripcion de llamadas con identificacion de hablante: en grabaciones de atencion al cliente, marcar los segmentos donde interviene el agente o el cliente usando el embedding de locutor y los scores de similitud.
- Sistemas de habitacion inteligente con multiples usuarios: mantener un perfil de locutor por residente y filtrar activaciones de voz segun la persona reconocida, evitando respuestas a conversaciones ajenas.
- Investigacion y evaluacion de Personal VAD: usar las metricas publicadas (`evaluation_metrics.json`), los 40 locutores de test y las variables de topologia para reproducir resultados y comparar variantes de arquitectura o de cuantizacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| micro-mAP en conjunto de test concatenado (40 locutores no vistos) | 0.8788 |
| Exactitud de frame global (overall frame accuracy) | 0.7799 |
| ROC-AUC verificacion de locutor (16 locutores desarrollo) | 0.9579 |
| ROC-AUC verificacion de locutor (40 locutores test) | 0.9449 |
| Similitud coseno media (positivos / negativos) | 0.5424 / -0.0166 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros), dado que el modelo no es un LLM. No hay datos publicados sobre comparativas frente a otros modelos de Personal VAD en la informacion disponible.

## Requisitos de hardware
- Inferencia: el checkpoint cabe en memoria muy reducida; el peso FP32 de TFLite es de 4262.86 KB y el cuantizado de 1333.38 KB. Se puede ejecutar en CPU, moviles y embebidos sin necesidad de GPU.
- GPU recomendada: no necesaria. Cualquier CPU moderna (ARM, x86) o NPU integrada es suficiente. No hay requisitos de A100, H100 ni RTX.
- Cabe en cualquier consumer GPU y tambien en dispositivos de borde sin GPU.
- Opciones de despliegue: TFLite (recomendado, con version FP32 y cuantizada), TensorFlow/Keras (via `model.weights.h5`), safetensors con la libreria `personal-vad`. No se indica soporte de llama.cpp, Ollama, vLLM ni TGI, dado que no es un LLM.
- Latencia y throughput: no disponibles. El modelo esta disenado para streaming causal con estado, pero no se publican numeros de latencia o throughput.

## Comparativa con modelos similares
No se dispone de comparativas publicadas frente a otros modelos de Personal VAD de codigo abierto en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/personal-vad-v2-conformer-film-cos` | 1.058.499 | streaming causal | Apache 2.0 | micro-mAP 0.8788 (test) | Hugging Face |
| Personal VAD 2.0 (Ding et al., 2022) | no disponible en la informacion | no disponible | no disponible | no disponible | investigacion (Google) |
| Personal VAD 1.0 (Ding et al., 2020) | no disponible en la informacion | no disponible | no disponible | no disponible | investigacion (Google) |

## Limitaciones y advertencias
- El modelo solo ha sido evaluado sobre un benchmark MLS de 8 idiomas con 98 locutores de entrenamiento; su generalizacion a otras condiciones acusticas (ruido, reverberacion, canales telefonicos) no esta cuantificada.
- El extractor de locutor incluido es un subespacio estadistico (LDA/WCCN/PCA), no una red neuronal entrenada con GE2E; su ROC-AUC en test es 0.9449, inferior a un verificador de locutor neuronal entrenado a gran escala, y su robustez fuera del dominio MLS no se ha medido.
- Los embebings externos neuronales estan soportados, pero no se aportan resultados de rendimiento con ellos.
- La model card indica expresamente: "This is not an officially supported Google product." No hay garantias de mantenimiento ni soporte oficial.
- El modelo produce etiquetas binarias (habla/no habla) para un locutor objetivo; no genera transcripciones ni realiza diarizacion completa.
- La licencia Apache 2.0 permite uso comercial, con las obligaciones habituales de atribucion y aviso de cambios.
- La generacion de etiquetas de referencia de VAD se hizo con umbrales de energia y varianza espectral con hang-over morfologico, no con alineamiento forzado de ASR, por lo que las etiquetas y metricas dependen de esa aproximacion.
- No se recomienda su uso directo en anomalias de seguridad, biometria o identificacion sensible sin validacion adicional.

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/personal-vad-v2-conformer-film-cos
- Repositorio de la libreria `personal-vad`: https://github.com/wq2012/personal_vad
- Paper Personal VAD 1.0 (Odyssey 2020): https://arxiv.org/abs/1908.04284
- Paper Personal VAD 2.0 (INTERSPEECH 2022): https://arxiv.org/abs/2204.03793
- Dataset MLS: https://huggingface.co/datasets/facebook/multilingual_librispeech
