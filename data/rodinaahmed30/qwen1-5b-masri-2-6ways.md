# rodinaahmed30/qwen1.5b-masri-2-6ways

## Resumen

qwen1.5b-masri-2-6ways es un adaptador LoRA (PEFT) publicado por el usuario rodinaahmed30 sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. No se trata de un modelo entrenado desde cero, sino de un ajuste fino supervisado (SFT) realizado con LLaMA-Factory sobre un conjunto de datos propio denominado masri_mt_train, presumiblemente orientado al dialecto arabe masri (egipcio). El resultado es un adaptador que debe cargarse junto al modelo base para su uso, no un checkpoint independiente.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con aproximadamente 1.540 millones de parametros totales y una ventana de contexto de 32.768 tokens segun las especificaciones del modelo base. El entrenamiento se realizo durante 2 epocas con un batch total de 32, learning rate de 2e-4, scheduler coseno y precision mixta nativa, alcanzando una perdida de validacion final de 0,7265 sobre el conjunto de evaluacion.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo tipico de adaptacion linguistica de bajo coste sobre un modelo pequeno, con cero descargas y cero likes en el momento de la consulta, y una model card generada automaticamente que no documenta el dataset, los usos previstos ni las limitaciones. Es util como referencia de como NO documentar un adaptador, y como caso practico de fine-tuning de un Qwen2.5-1.5B para una variedad dialectal concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre atencion y proyecciones lineales |
| Parametros totales | ~1.540 millones (modelo base Qwen2.5-1.5B-Instruct); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct; no verificada en la model card del adaptador) |
| Tipos de cuantizacion | No disponible en la model card; el modelo base admite cuantizacion a 8 bits, 4 bits (GPTQ, AWQ) y GGUF en el ecosistema Qwen |
| Idiomas soportados | No disponible; el dataset se denomina masri_mt_train, lo que sugiere arabe egipcio (masri), pero no se documenta |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo base fue preentrenado por Alibaba Qwen con un corpus multilingue no detallado publicamente en la model card del adaptador, y posteriormente alineado mediante instrucciones. El adaptador LoRA congela los pesos del modelo base e inserta matrices de baja rango en las capas de atencion y proyecciones, lo que reduce drastamente el numero de parametros entrenables.

El entrenamiento se realizo con LLaMA-Factory (PEFT 0.18.1, Transformers 5.6.0, PyTorch 2.11.0+cu130) sobre el dataset masri_mt_train, del cual no se aporta composicion, tamano ni procedencia. Se usaron 2 GPUs, batch efectivo de 32 (batch 4 x acumulacion 4 x 2 dispositivos), optimizador AdamW fused con betas (0,9; 0,999), learning rate 2e-4 con scheduler coseno y warmup del 5 %, y 2 epocas completas (5.322 pasos). La perdida de validacion descendio de 1,1137 en el paso 400 a 0,7265 en el paso 5.322, sin signos evidentes de sobreajuste en la curva reportada, aunque la ausencia de datos de test independientes impide confirmarlo. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en el idioma del dataset de ajuste (presumiblemente arabe egipcio), heredando las capacidades generales del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 1.5B parametros del modelo base.
- Generacion de codigo y matematicas a nivel basico, heredado del modelo base, aunque el ajuste fino sobre un dataset dialectal puede degradar estas capacidades.
- Soporte de tool calling y function calling heredado del modelo base Qwen2.5, no verificado tras el ajuste.
- Capacidades multilingues del modelo base (chino, ingles y otros idiomas), potencialmente afectadas por el ajuste dialectal.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en el adaptador.

## Casos de uso

- Prototipado de asistentes conversacionales en arabe egipcio: el adaptador puede emplearse para experimentar con respuestas en dialecto masri sobre el modelo base, aunque la falta de documentacion del dataset impide garantizar calidad o cobertura.
- Investigacion sobre adaptacion dialectal de bajo coste: sirve como ejemplo reproducible de fine-tuning LoRA con LLaMA-Factory sobre un modelo de 1.5B, util para comparar hiperparametros y curvas de perdida.
- Evaluacion de degradacion de capacidades tras SFT: permite estudiar como un ajuste dialectal de 2 epocas afecta al razonamiento, codigo y matematicas del modelo base.
- Generacion de datos sinteticos en dialecto: el adaptador puede usarse para producir texto de entrenamiento en masri que luego se filtre y revise manualmente.
- Docencia y demostraciones de PEFT: por su tamano reducido y su licencia Apache 2.0, es adecuado para talleres sobre adaptadores LoRA y despliegue con Transformers.
- Pruebas de integracion en pipelines de Hugging Face: valido para verificar la carga de adaptadores PEFT con la version 0.18.1 y su combinacion con el modelo base en entornos de CI.

## Benchmarks y rendimiento

La model card declara un model-index sin resultados (`results: []`). El unico dato numerico publicado es la perdida de validacion final de 0,7265, junto con la curva de entrenamiento:

| Paso | Epoca | Perdida de entrenamiento | Perdida de validacion |
|---|---|---|---|
| 400 | 0,1503 | 1,1792 | 1,1137 |
| 1200 | 0,4510 | 0,9531 | 0,9039 |
| 2000 | 0,7517 | 0,8541 | 0,8217 |
| 2800 | 1,0522 | 0,5984 | 0,7831 |
| 3600 | 1,3529 | 0,5929 | 0,7510 |
| 4400 | 1,6536 | 0,5782 | 0,7311 |
| 5322 | 2,0 | 0,5682 | 0,7265 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para los pesos del modelo base, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantizacion 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, en torno a 0,8-1 GB de pesos, con overhead adicional.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) para fp16 con contexto corto; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 6-8 GB de VRAM, e incluso en CPU mediante llama.cpp si se convierte el modelo base a GGUF.
- Opciones de despliegue: Transformers con PEFT para cargar el adaptador, vLLM (previa fusion del adaptador con el modelo base), llama.cpp u Ollama (requiere fusion y conversion a GGUF), TGI (previa fusion).
- Latencia y throughput estimados: no disponibles; para un modelo de 1.5B en una RTX 4090 se espera un throughput del orden de varios cientos de tokens por segundo, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen1.5b-masri-2-6ways | ~1.540 M (base) + LoRA | 32.768 (base) | Apache 2.0 | Hugging Face, 0 descargas | Adaptador dialectal sin benchmarks publicados |
| Qwen/Qwen2.5-1.5B-Instruct | ~1.540 M | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base, con benchmarks publicados por el autor |
| meta-llama/Llama-3.2-1B-Instruct | ~1.240 M | 128.000 | Llama 3.2 Community License | Hugging Face, muy usado | Alternativa de tamano similar con contexto mayor y licencia mas restrictiva |
| google/gemma-2-2b-it | ~2.600 M | 8.192 | Gemma Terms of Use | Hugging Face, muy usado | Mayor tamano y contexto menor; licencia no Apache |

La comparativa se limita a parametros, contexto y licencia porque el adaptador no publica resultados de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta el dataset, los usos previstos ni las limitaciones; la seccion "Intended uses & limitations" contiene literalmente "More information needed".
- No se especifican los idiomas soportados ni la composicion del dataset masri_mt_train, por lo que no puede garantizarse la calidad del ajuste dialectal.
- Riesgo de alucinacion y de degradacion de capacidades generales (codigo, matematicas, razonamiento) tras el SFT, especialmente con solo 2 epocas y sin datos de evaluacion independientes.
- La perdida de validacion de 0,7265 no es comparable con benchmarks estandar y no permite afirmar calidad alguna.
- El adaptador requiere cargar el modelo base Qwen2.5-1.5B-Instruct por separado; no es un checkpoint autonomo.
- Aunque la licencia es Apache 2.0, el uso comercial del adaptador deberia acompanarse de una evaluacion propia, dado que el autor no documenta el origen de los datos de entrenamiento ni posibles sesgos.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- Las versiones de framework declaradas (Transformers 5.6.0, PyTorch 2.11.0) son posteriores a las disponibles en el momento de redaccion de muchas guias, lo que puede dificultar la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rodinaahmed30/qwen1.5b-masri-2-6ways
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- No se han encontrado papers, blogs, repositorios ni demos adicionales asociados a este adaptador en la informacion disponible.
