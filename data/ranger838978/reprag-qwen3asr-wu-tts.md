# Ranger838978/reprag-qwen3asr-wu-tts

## Resumen

RepRAG knowledge pack para Qwen3-ASR-1.7B es un paquete de intervenciones recuperadas (retrieved interventions) que se acopla a un modelo ASR congelado para mejorar el reconocimiento del dialecto wu (shanghainés). No modifica los pesos del modelo base: actúa en tiempo de inferencia inyectando ediciones residuales sobre la activación de la capa 13, recuperadas de un almacén vectorial de 68.941 entradas a nivel de fotograma. Lo desarrolla Jing Zhang (repositorio HenryZ838978/RepRAG) bajo licencia Apache-2.0.

El modelo base es Qwen/Qwen3-ASR-1.7B, un ASR de 1.700 millones de parámetros, y el paquete reduce el CER en wu del 19,1% al 9,8% sobre un conjunto de comprobación de 100 enunciados, con un coste de control en mandarín (FLEURS) que pasa del 7,6% al 8,0%. Es relevante porque demuestra una vía de adaptación a dominios y dialectos sin reentrenamiento, con posibilidad de desactivación instantánea y reversibilidad bit a bit.

El paquete se distribuye como un repositorio de 0,6 GB que contiene el almacén `store.pt` en fp16 y los 900 clips sintéticos de origen, generados solo a partir de texto con VoxCPM2 y voces wu reales. Es un paquete de validación, no un modelo general de wu: sus frases son las transcripciones de la mitad de evaluación de Wu-Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3-ASR-1.7B (ASR transformer) con inyección de intervenciones recuperadas sobre activaciones de la capa 13 |
| Parametros totales | 1.700 millones (modelo base, congelado); el paquete añade un almacén de 68.941 entradas, no parámetros del modelo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el almacén se distribuye en fp16, ~565 MB) |
| Idiomas soportados | wuu (dialecto wu/shanghainés), zh (mandarín) |
| Licencia | apache-2.0 |
| Formato de pesos | `store.pt` (PyTorch, fp16) y `clips.jsonl`; el modelo base usa safetensors |

## Arquitectura y entrenamiento

El paquete implementa el método Retrieved Interventions (RepRAG): un almacén clave-valor donde la clave es la activación de la capa 13 de un fotograma de audio y el valor es δ*, la edición residual que hace que el modelo congelado emita el texto de referencia. En inferencia, un inyector recupera las k=8 entradas más próximas (τ=0,05) y aplica la edición escalada por λ=2,0 sobre la activación de la capa 13. El modelo base no se entrena ni se modifica; desactivar el inyector devuelve el comportamiento original bit a bit.

El almacén se compiló a partir de 900 clips: 300 frases de Wu-Bench por 3 voces, renderizadas solo a partir de texto con VoxCPM2 usando voces wu reales de la mitad disjunta de hablantes de Wu-Bench. No se usó audio de evaluación. Los datos proceden de WenetSpeech-Wu-Bench (Apache-2.0). El efecto depende de la dosis: con λ=−2 el CER sube al 31,8%, lo que confirma que la mejora sigue la dirección de la edición recuperada.

## Capacidades

- Reconocimiento de voz en dialecto wu (shanghainés) con reducción de CER del 19,1% al 9,8% sobre el conjunto de comprobación.
- Reconocimiento de mandarín con degradación mínima (CER 7,6% a 8,0% en FLEURS).
- Acoplamiento y desacoplamiento en caliente mediante `inj.off()`, sin recarga del modelo.
- Ajuste de recuperación configurable: número de vecinos k, escala λ y umbral τ.
- Compilación de paquetes propios para dominios específicos con `scripts/synth_multi.py` y `scripts/build_pack.py`.
- No dispone de tool calling, capacidades de agente, visión ni audio de salida: es un ASR con intervenciones.

## Casos de uso

- Transcripción de audio en shanghainés en servicios de atención al ciudadano: el paquete reduce errores en habla dialectal sin sustituir el modelo base, y puede desactivarse si aparece una deriva.
- Subtitulado de archivos audiovisuales en wu para medios locales: se acopla el paquete al ASR congelado y se procesan lotes con el inyector activo, manteniendo el mandarín con un coste de 0,4 puntos de CER.
- Evaluación de sesgos y robustez de ASR: el parámetro λ permite medir la sensibilidad del modelo a ediciones recuperadas (λ=2 mejora, λ=−2 degrada a 31,8% de CER).
- Investigación en representación e interpretabilidad: las claves son activaciones de la capa 13 y los valores ediciones residuales, lo que facilita estudiar qué información codifica esa capa en un ASR.
- Adaptación a dominios verticales: con texto propio del dominio (por ejemplo, terminología médica o legal en wu) se compila un paquete específico sin reentrenar el modelo.
- Despliegue con reversibilidad en producción: al ser un paquete externo, permite comparar A/B el sistema con y sin intervención sobre el mismo modelo congelado.

## Benchmarks y rendimiento

| Modelo | Wu-Bench CER (100 utt.) | FLEURS Mandarin CER (control) |
|---|---|---|
| Qwen3-ASR-1.7B | 19,1 | 7,6 |
| + este paquete, λ = 2 | 9,8 | 8,0 |
| + este paquete, λ = −2 | 31,8 | no disponible |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1.700 millones de parámetros ocupa aproximadamente 3,4 GB en fp16; el almacén añade unos 565 MB en fp16. Con cuantización del modelo base no disponible en la información.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo base cabe en GPU de consumo con al menos 8 GB de VRAM.
- Cabe en GPU de consumo: sí, por el tamaño del modelo base (1.700 millones de parámetros); no se especifican modelos concretos.
- Opciones de despliegue: la librería `reprag` con adaptador `reprag.adapters.qwen3asr` e inyector `reprag.inject.Injector`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER wu | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B (base) | 1.700 M | no disponible | 19,1 | apache-2.0 | ASR estándar |
| Este paquete + Qwen3-ASR-1.7B | 1.700 M (congelado) + almacén | no disponible | 9,8 | apache-2.0 | Intervenciones recuperadas |
| Modelos ASR específicos de wu | no disponible | no disponible | no disponible | no disponible | Entrenamiento específico |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un paquete de validación, no un modelo general de wu: las frases del almacén son las transcripciones de la mitad de evaluación de Wu-Bench, por lo que la mejora puede no generalizar a habla espontánea fuera de ese conjunto.
- No se usó audio de evaluación en la compilación; la síntesis se hizo solo a partir de texto con VoxCPM2, lo que puede introducir un sesgo hacia las características acústicas del sintetizador.
- El efecto depende críticamente de la dosis: λ ≈ 2 es adecuado para Qwen3-ASR, pero otros modelos requieren otras dosis; con λ=−2 el CER empeora hasta 31,8%.
- Degradación en mandarín: el CER en FLEURS sube de 7,6% a 8,0%, un coste pequeño pero no nulo.
- Sin datos de sesgos, alucinación ni latencia en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero el paquete depende de datos de WenetSpeech-Wu-Bench (Apache-2.0) y de síntesis con VoxCPM2; conviene revisar las condiciones de esos componentes para producción.
- No se documentan requisitos de hardware ni opciones de despliegue estándar (vLLM, TGI), lo que limita su integración en pipelines convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/Ranger838978/reprag-qwen3asr-wu-tts
- Repositorio RepRAG: https://github.com/HenryZ838978/RepRAG
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24672318
- Dataset WenetSpeech-Wu-Bench: https://huggingface.co/datasets/ASLP-lab/WenetSpeech-Wu-Bench
- VoxCPM (OpenBMB): https://github.com/OpenBMB/VoxCPM
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
