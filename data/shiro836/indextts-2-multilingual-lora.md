# Shiro836/IndexTTS-2-Multilingual-LoRA

## Resumen

IndexTTS-2 Multilingual LoRA v3 es un adaptador LoRA de solo pesos delta (no redistribuye los pesos base) para el modelo de síntesis de voz IndexTeam/IndexTTS-2. Lo desarrolla el usuario Shiro836 y amplía la cobertura del modelo base, originalmente centrado en inglés y chino, a 39 idiomas adicionales (41 en total cuando se enruta junto con los pesos originales de en/zh). El adaptador se distribuye como repositorio PEFT en safetensors de 0,3 GB, con 125,83 M de parámetros LoRA y 8.506 filas nuevas de embedding y cabeza de lenguaje.

La relevancia de este lanzamiento radica en que ofrece clonación de voz multilingüe sobre IndexTTS-2 sin necesidad de reentrenar el modelo base, mediante un esquema de tokens de control `<|lang:xx|>` y vectores de acento Perceiver para 39 idiomas. Está pensado para ejecutarse con el motor de servicio propio del autor, escrito en C++/CUDA puro (sin inicialización CUDA de PyTorch), con un consumo reportado de 3,4–4,2 GiB de VRAM y un rendimiento de 730–984 tokens por segundo. La arquitectura subyacente es un GPT-2 de 24 capas con dimensión 1280 y códigos semánticos w2v-bert-2.0 a 50 Hz; el adaptador aplica LoRA de rango 256 y alpha 512 sobre las 96 capas Conv1D.

El modelo acumula 0 descargas y 0 likes en el momento de la consulta y no declara licencia en la información disponible, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre GPT-2 de 24 capas del modelo base IndexTTS-2, con códigos semánticos w2v-bert-2.0 a 50 Hz y salida s2mel + BigVGAN-v2 en el motor de servicio |
| Parametros totales | 125,83 M de parámetros LoRA (r=256, alpha=512) más 8.506 filas nuevas de embedding y cabeza de lenguaje; parámetros totales del modelo base no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el motor index-tts-cuda soporta GPT en INT8 en modo FULL_CUDA |
| Idiomas soportados | 41 en total: en y zh mediante el modelo base intacto; 39 idiomas adicionales mediante el adaptador (ru, uk, be, pl, cs, sk, sl, hr, sr, bg, de, fr, es, it, pt, nl, sv, da, no, ca, ro, el, hu, fi, et, lt, lv, tr, ba, tt, kk, ja, ko, vi, th, id, hi, ar, fa) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors en FP16, new_vocab_delta.safetensors en FP32), más bpe.model, accent_vectors.npz, config.yaml y apply_lora.py |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base IndexTeam/IndexTTS-2, un GPT-2 de 24 capas con d=1280 que opera sobre códigos semánticos de w2v-bert-2.0 a 50 Hz en el pipeline de síntesis. Se han entrenado matrices LoRA de rango 256 y alpha 512 (125,83 M de parámetros) sobre las 96 capas Conv1D del modelo (c_attn, c_proj y c_fc), manteniendo congeladas las filas base del vocabulario 0..11999 de forma bit-exacta. Además, se añaden 8.506 filas nuevas (IDs 12000..20505) a text_embedding.weight, text_head.weight y text_head.bias, junto con un tokenizador SentencePiece append-only de vocabulario 20505 y 39 tokens de control `<|lang:xx|>` (IDs 20466..20504).

El entrenamiento se realizó durante 24.000 pasos con batch efectivo de 32 sobre 1.578.796 enunciados emparejados por hablante en 39 idiomas, procedentes de corpus multi-hablante a 24 kHz recortados de silencios y limitados a 0,75 h por hablante, con balanceo por raíz cuadrada limitado a 2,0×. Los tokens de idioma se entrenaron con un 15 % de dropout de etiqueta para admitir tanto síntesis forzada como texto sin etiqueta. La evaluación en el paso 24.000 reporta una caída monótona de la pérdida mel de validación de 6,6793 a 5,2381 en los 39 idiomas, 0,0 % de desbordamiento por tope de tokens y una similitud de hablante recortada de 0,8176 sobre voces no vistas en los 23 idiomas nuevos. El enrutado en tiempo de servicio hacia los pesos base intactos para en y zh evita regresiones en esos idiomas.

Como características adicionales, el repositorio incluye accent_vectors.npz con 39 vectores de acondicionamiento Perceiver (32×1280) y 39 vectores de emoción (1280) centrados en corpus y ortogonalizados por hablante, que permiten control de acento y mezcla de idiomas en el motor index-tts-cuda.

## Capacidades

- Síntesis de voz (text-to-speech) con clonación de voz en 41 idiomas: en y zh mediante el modelo base, y 39 idiomas adicionales mediante el adaptador, incluidas lenguas eslavas, romances, germánicas, nórdicas, urálicas, bálticas, túrquicas, asiáticas y del Oriente Próximo.
- Control de idioma explícito mediante tokens `<|lang:xx|>` o detección implícita con texto sin etiquetar, gracias al 15 % de dropout de etiqueta durante el entrenamiento.
- Control de acento por Perceiver: ajuste de la intensidad de acento y mezcla de acentos entre idiomas mediante accent_vectors.npz.
- Condicionamiento por emoción mediante los vectores de emoción incluidos en el mismo fichero npz.
- Clonación de voz a partir de referencias de hablante, con similitud de hablante recortada de 0,8176 en voces no vistas de 23 idiomas.
- No consta soporte de tool calling, function calling, razonamiento multi-paso ni capacidades de visión o audio de entrada; es un adaptador específico de TTS.

## Casos de uso

- Doblaje multilingüe de contenido: un único modelo con clonación de voz puede generar pistas de audio en hasta 39 idiomas adicionales manteniendo la identidad del locutor original, lo que simplifica la localización de vídeos y podcasts sin cambiar de modelo por idioma.
- Atención al cliente con voz sintética personalizada: se puede fijar una única voz de marca mediante clonación de voz y atender en idiomas europeos y asiáticos sin reentrenar el modelo, seleccionando el idioma mediante el token `<|lang:xx|>`.
- Generación de audiolibros y narración para mercados pequeños: cubre idiomas con poca oferta de TTS de calidad, como estonio, letón, lituano, búlgaro, serbio, kazajo o uzbeko-túrquicos (ba, tt, kk), que rara vez están soportados en otros modelos.
- Accesibilidad y lectores de pantalla: permite leer textos en la lengua del usuario con una voz clonada familiar, útil en aplicaciones de asistencia y sistemas embebidos con el motor C++/CUDA ligero (3,4–4,2 GiB de VRAM).
- Localización de anuncios y promociones: el control de acento Perceiver permite ajustar el acento a variantes regionales (por ejemplo, acento británico frente a americano o acento castellano) o simular mezcla de idiomas para campañas adaptadas por país.
- Generación de datos sintéticos para entrenamiento: sirve para producir corpus de voz etiquetados en muchos idiomas con hablantes controlados, útil para modelos de reconocimiento automático del habla en lenguas de recursos limitados.
- Doblaje de interfaces y avisos de producto: con el motor index-tts-cuda, la generación en streaming a 730–984 tokens por segundo hace viable la síntesis bajo demanda en sistemas de avisos y mensajes de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos disponibles son las métricas de entrenamiento reportadas:

| Metrica | Valor |
|---|---|
| Perdida mel de validacion (paso 24000) | 6,6793 → 5,2381 (descenso monotono en 39/39 idiomas) |
| Desbordamiento por tope de tokens | 0,0 % en los 39 idiomas |
| Similitud de hablante recortada (voces no vistas) | 0,8176 en 23 idiomas nuevos |
| Deriva en ingles y chino | 0 (enrutado a pesos base intactos) |
| Throughput del motor index-tts-cuda | 730–984 tokens/s |
| VRAM del motor index-tts-cuda | 3,4–4,2 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: el motor oficial index-tts-cuda reporta 3,4–4,2 GiB de VRAM en modo FULL_CUDA (GPT en INT8, s2mel y BigVGAN-v2 en CUDA puro). No se dispone de estimaciones para otros motores de inferencia.
- GPU recomendadas: cualquier GPU CUDA compatible con el motor index-tts-cuda (no se especifican modelos concretos). Para implementaciones alternativas basadas en PyTorch no se dispone de datos de VRAM的必要.
- ¿Cabe en GPU de consumo? Con 3,4–4,2 GiB de VRAM, el consumo está dentro del rango de tarjetas de consumo con más de 6 GB, como RTX 3060, RTX 4060 Ti o RTX 4090, siempre usando el motor C++/CUDA del autor; no hay datos de consumo en PyTorch.
- Opciones de despliegue: el camino soportado es Shiro836/index-tts-cuda (motor C++/CUDA propio). La fusión del LoRA sobre el modelo base se realiza con apply_lora.py antes de exportar al formato del motor. No consta soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: throughput reportado de 730–984 tokens por segundo en el motor FULL_CUDA. No se ha publicado la latencia extremo a extremo por declaración.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shiro836/IndexTTS-2-Multilingual-LoRA | LoRA sobre IndexTTS-2 | 41 (en y zh por base, 39 por adaptador) | No disponible | No disponible | 0 descargas, repo 0,3 GB |
| IndexTeam/IndexTTS-2 (base) | Modelo TTS completo | en y zh | No disponible | No disponible | Modelo oficial de referencia |
| Otras alternativas TTS multilingüe | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación se limita a lo anterior.

## Limitaciones y advertencias

- Licencia no declarada en la información disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución del adaptador. Tampoco se declara la licencia del modelo base IndexTeam/IndexTTS-2, que condiciona igualmente el uso derivado.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, con fecha de creación y actualización el mismo día (28 de diciembre de 2026); no hay evidencia de validación independiente.
- Las métricas de calidad provienen únicamente del autor y del propio proceso de entrenamiento (pérdida mel, similitud de hablante); no hay benchmarks estándar de TTS (WER, MOS, UTMOS) publicados.
- La clonación de voz conlleva riesgos de suplantación y uso indebido; no se declara en la documentación ninguna política de uso responsable ni filtro de contenido.
- El despliegue debe realizarse con el motor C++/CUDA del autor (index-tts-cuda). No hay soporte documentado para motores estándar como vLLM, llama.cpp u Ollama, lo que aumenta el riesgo de integración y mantenimiento.
- El adaptador solo contiene pesos delta y debe fusionarse con los pesos base de IndexTeam/IndexTTS-2 mediante apply_lora.py; no es un modelo autónomo.
- El cambio de vocabulario (de 12000 a 20505) exige usar el tokenizador bpe.model incluido y el config.yaml con number_text_tokens: 20505; mezclar con tokenizadores o configuraciones del modelo base puede romper la inferencia.
- El idioma de texto debe seleccionarse o detectarse correctamente: los tokens de idioma se entrenaron con dropout del 15 %, por lo que textos sin etiqueta pueden no recibir el idioma óptimo en mezclas de idiomas.
- La cobertura declarada de 41 idiomas está limitada al balanceo de datos (tope de 0,75 h por hablante y balanceo por raíz cuadrada hasta 2,0×), lo que implica menor cantidad de datos para idiomas minoritarios como ba, tt, kk, et, lv o lt.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Shiro836/IndexTTS-2-Multilingual-LoRA
- Modelo base IndexTeam/IndexTTS-2: https://huggingface.co/IndexTeam/IndexTTS-2
- Motor de servicio C++/CUDA: https://github.com/Shiro836/index-tts-cuda
