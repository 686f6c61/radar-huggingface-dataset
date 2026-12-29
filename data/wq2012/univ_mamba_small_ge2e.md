# wq2012/univ_mamba_small_ge2e

## Resumen

`univ_mamba_small_ge2e` es un modelo de extracción de embeddings de voz (speaker embeddings) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementación en JAX/Flax de algoritmos de verificación de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo recibe audio a 16 kHz y produce representaciones vectoriales de 192 dimensiones que permiten verificar o identificar al hablante mediante similitud coseno.

Se trata de un backbone basado en Mamba de variante `small`, con 1.028.674 parámetros de inferencia (encoder y cabeza de scoring, excluyendo los pesos del clasificador usado solo en entrenamiento) y entrenado con el objetivo GE2E softmax. El repositorio lo describe explícitamente como un checkpoint de ablación ("Tier 1 Controlled Zoo") entrenado sobre un subconjunto controlado de 9.447 uttarencias de 381 hablantes procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1, no como un modelo de producción.

Su relevancia ahora es doble: por un lado, ofrece una base reproducible y de código abierto (Apache 2.0) para experimentos controlados de speaker recognition sin depender de corpus industriales; por otro, sirve como referencia para comparar arquitecturas de estado espacio-temporal (Mamba) frente a modelos de atención en tareas de verificación biométrica con presupuestos de parámetros muy reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (variante `small`), implementada en JAX/Flax, con pooling temporal `asp` (attentive temporal pooling) |
| Parametros totales | 1.028.674 (encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como ventana de contexto de texto; entrenamiento con recortes variables de 90 a 180 frames |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de hablante, no de idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

El modelo usa un backbone Mamba, una arquitectura de espacio de estados selectivo que sustituye la atención por recurrencias lineales y ofrece coste lineal respecto a la longitud de secuencia. El frontend de audio es un extractor propio (`flaxspeaker.AudioFrontend`, no un `AutoFeatureExtractor` de Hugging Face) que calcula 80 características Mel en escala logarítmico natural a 16 kHz, aplica detección de actividad vocal (VAD) a nivel de frame por energía y normalización CMVN. Sobre el encoder se aplica un pooling temporal atentivo (`asp`, adoptado del paper de ATP) que produce un vector de 192 dimensiones, y una cabeza de scoring con similitud coseno. El entrenamiento emplea la pérdida GE2E softmax con centroides leave-one-out exactos (Wan et al. 2018, Eq. 6).

El checkpoint se entrenó durante 4.600 pasos de gradiente con lotes de 32 uttarencias (8 hablantes x 4 uttarencias), lo que equivale a unas 15,58 épocas sobre un corpus controlado de 9.447 uttarencias y 381 hablantes (LibriSpeech + CN-Celeb2 + VoxCeleb1), con semilla 42 y en una estación de trabajo CPU. Se aplicaron recortes variables de longitud entre 90 y 180 frames con máscara de validez, y se registró una huella de pérdida en el paso 0 de 2,1628. La EER agrupada pasó de 26,36 % (1 utt) a 19,57 % en el paso final, con una desviación estándar entre semillas 0-2 de 0,08-0,41 % absoluto.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz.
- Verificación de hablante (1:1) mediante similitud coseno entre embeddings.
- Identificación de hablante (1:N) por comparación de embeddings contra una base de referencia.
- Reconocimiento robusto a nivel de segmento corto: métricas reportadas para configuraciones de 1 utt y 3 utt.
- Funciona como modelo de extracción de características (`pipeline: feature-extraction`).
- Compatibilidad con pesos en `safetensors` y en formato nativo de Flax (`msgpack`).
- No soporta tool calling, razonamiento multi-paso ni generación de texto.

## Casos de uso

- **Control de acceso biométrico por voz**: el modelo genera un embedding de 192 dimensiones del locutor que se compara por coseno contra la plantilla registrada, lo que permite autenticar al usuario con segmentos de 1 a 3 uttarencias y sin depender de palabras clave específicas.
- **Bloqueo de hablantes en reuniones y transcripciones**: en pipelines de diarización, los embeddings permiten agrupar fragmentos de audio por hablante y etiquetar quién dice qué, gracias a la ligereza de 1 M de parámetros que permite ejecutar el modelo por segmento a coste muy bajo.
- **Clasificación de llamadas en contact center**: permite separar llamadas de clientes, agentes y buzones de voz para enrutar o filtrar registros, usando la similitud coseno contra plantillas precalculadas de cada perfil.
- **Detección de fraude y suplantación**: se pueden detectar cambios de locutor dentro de una misma llamada monitorizando la deriva del embedding a lo largo de la conversación.
- **Anonimización y control de privacidad**: acotar qué hablantes aparecen en un corpus (por ejemplo, comprobar presencia o ausencia de un locutor concreto) antes de publicar datos, usando solo embeddings y sin almacenar audio.
- **Benchmark educativo o de investigación**: sirve como línea base reproducible para comparar variantes de backbone (Mamba frente a atención, o cambios en pooling y pérdida) dentro de un zoo de ablaciones controlado, con EER medible en el mismo conjunto.
- **Integración en pipelines de vigilancia de calidad de locutor**: alertar cuando la voz procesada se aleja de la plantilla del hablante registrado en un sistema de locución sintética o de grabación periodística.

## Benchmarks y rendimiento

El único resultado numérico proporcionado en la model card es la evolución del EER agrupado ("Universal Pooled EER") durante el entrenamiento del modelo base:

| Paso | EER 1-utt | EER 3-utt |
|---|---|---|
| 400 | 26,36 % | 23,50 % |
| 4000 (knee) | 19,94 % | 16,33 % |
| 4600 (final) | 19,57 % | 16,57 % |

Contexto de referencia que cita la propia model card (no son resultados de este modelo): sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O (Desplanques et al., 2020), y sistemas con menos de 1 M de parámetros de Wang et al. (2022) alcanzan ~2 % EER. El modelo descrito en esta ficha no compite con esas cifras porque se entrenó sobre 381 hablantes, no sobre 5.994 hablantes de VoxCeleb2-dev.

No se han publicado resultados de benchmarks adicionales (ROC-AUC, min-DCF, etc.) en la información disponible, pese a que el tag declara las métricas `eer`, `min_dcf` y `roc_auc`.

## Requisitos de hardware

- El modelo tiene 1.028.674 parámetros en fp32, por lo que la VRAM estimada es de menos de 10 MB para los pesos; la memoria real la determina el tamaño del batch y de las secuencias de audio procesadas en paralelo.
- Cabe holgadamente en cualquier GPU consumer (RTX 3050, RTX 4090), en Apple Silicon vía JAX Metal y en CPU; de hecho, el propio checkpoint se entrenó en una estación de trabajo CPU.
- Despliegue: JAX/Flax con la librería `flaxspeaker` (referencia oficial). No se anuncia soporte de formatos GGUF/Ollama/vLLM ni de motores de inferencia de ONNX runtime en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. El coste por segmento de 90-180 frames debería ser del orden de milisegundos en GPU y de decenas de milisegundos en CPU, política que no se confirma con datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Entrenamiento | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| univ_mamba_small_ge2e | 1.028.674 (inferencia) | 381 hablantes, 9.447 uttarencias | 19,57 % (1-utt) / 16,57 % (3-utt) sobre conjunto propio | apache-2.0 | HF (`wq2012/univ_mamba_small_ge2e`) |
| ECAPA-TDNN (Desplanques et al. 2020) | ~20 M | VoxCeleb2-dev (5.994 hablantes, ~1,1 M uttarencias) | ~0,9 % en VoxCeleb1-O | Disponible bajo licencias de código abierto (no especificada) | Varios repositorios públicos |
| EfficientTDNN (Wang et al. 2022) | < 1 M | VoxCeleb2-dev | ~2 % | No disponible en la información | Publicación y repositorio del autor |
| Otras arquitecturas del FlaxSpeaker Ablation Zoo | Variable (55 checkpoints) | Mismos tres corpus controlados | Desde ~16 % hasta > 20 % (según variante) | Apache 2.0 | Colección HF `wq2012/flaxspeaker-ablation-zoo` |

La comparativa no es directamente equitativa: los resultados de ECAPA-TDNN y EfficientTDNN se miden en el conjunto distribuido VoxCeleb1-O, mientras que los de este modelo se miden sobre su pequeño conjunto de 381 hablantes. Sirve como orientación del orden de magnitud esperado, no como comparación de rendimiento.

## Limitaciones y advertencias

- **No es un modelo de producción**: la propia model card lo declara "paper ablation checkpoint", entrenado sobre un subconjunto controlado de 381 hablantes, no sobre VoxCeleb2-dev. El autor recomienda usar los "6 flagships" de la colección principal de FlaxSpeaker para uso real.
- **EER elevada**: 19,57 % en 1-utt y 16,57 % en 3-utt es muy superior a los sistemas de referencia (~0,9 %-2 %). No usar como sistema biométrico único sin validación en dominio.
- **Limitación de diversidad de hablantes**: los hablantes de entrenamiento son como máximo 25 uttarencias por hablante, lo que acota severamente la generalización a acentos, idiomas, estilos y grabaciones no vistas.
- **Riesgo de degradación en audio fuera de dominio**: el frontend Mel de 80 cotas, la VAD por energía y la CMVN se han calibrado sobre 16 kHz y sobre las tres fuentes de entrenamiento; audio con ruido de fondo fuerte, canales telefónicos o frecuencias de muestreo distintas puede degradar el embedding.
- **Contexto limitado por longitud de segmento**: el modelo se entrenó con recortes de 90 a 180 frames (en torno a 0,6-1,2 s a 10 ms por frame). Segmentos muy cortos o muy largos no están cubiertos de forma oficial.
- **Semilla y reproducibilidad**: los resultados dependen del seed 42; la varianza entre semillas es de 0,08-0,41 % absoluto, y la semifranja de confianza bootstrap con 8.000 ensayos es de ~0,8 %, por lo que diferencias por debajo del 1 % no son estadísticamente fiables.
- **Licencia**: Apache 2.0 permite uso comercial, pero la model card incluye el descargo "no es un producto oficial de Google" y el checkpoint es una reimplementación desde los papers, sin código ni datos propietarios.
- **Alucinación**: el término no aplica en sentido habitual, pero sí el riesgo de falsos positivos/negativos en la verificación cuando el audio se parece a un hablante de la plantilla; usar umbrales de similitud coseno calibrados y validación cruzada.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_mamba_small_ge2e
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (pooling adoptado): https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
