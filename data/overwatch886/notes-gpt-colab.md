# Overwatch886/notes-gpt-colab

## Resumen

`notes-gpt-colab` es un modelo de lenguaje de tipo GPT-2 decoder-only, implementado con la arquitectura nanoGPT, desarrollado por el usuario Overwatch886 y publicado en Hugging Face. Se trata de un modelo experimental muy pequeno (5,85 millones de parametros unicos, 6,90 millones contando los embeddings de entrada y salida atados) entrenado sobre un corpus personal de apuntes de estudio de aproximadamente 710.000 tokens, tokenizado con un BPE byte-level personalizado de 4.096 entradas.

El modelo resuelve un problema muy acotado: la generacion de texto y autocompletado dentro del dominio especifico de esos apuntes, no la conversacion general ni tareas de razonamiento. Su relevancia es fundamentalmente didactica: sirve como ejemplo reproducible de un pipeline completo de entrenamiento (tokenizador propio, configuracion de entrenamiento, checkpoint de nanoGPT) ejecutado en una Tesla T4 de Google Colab en 86 segundos para 3.000 iteraciones.

Con una longitud de contexto de solo 256 tokens y un corpus de entrenamiento de 0,71 millones de tokens, el modelo debe entenderse como una pieza de experimentacion local y no como una alternativa a modelos de produccion. La licencia MIT facilita su reutilizacion y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (nanoGPT `model.py`) |
| Parametros totales | 5,85 M unicos (6,90 M contando embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp32 en `ckpt.pt`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`ckpt.pt`, dict con `model`, `model_args`, `iter_num`, `best_val_loss`) |

Datos adicionales de arquitectura: 6 capas, 8 cabezas de atencion, dimension de embedding 256, vocabulario de 4.096 tokens (BPE byte-level personalizado), dropout 0,1 durante entrenamiento.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nanoGPT estandar: un transformer decoder-only con atencion causal, 6 capas, 8 cabezas y dimension de embedding 256. Los embeddings de entrada y salida estan atados, lo que explica la diferencia entre los 5,85 M de parametros unicos y los 6,90 M efectivos. El tokenizador es un BPE byte-level propio con vocabulario de 4.096 entradas, entrenado sobre el mismo corpus de apuntes.

El entrenamiento se realizo sobre el dataset `notes_custom_bpe`, con 710.297 tokens de entrenamiento y 58.457 de validacion. Se ejecuto en una Tesla T4 de Google Colab con autocast en fp16, 3.000 iteraciones en 86 segundos (aproximadamente 21 ms por iteracion). El tamano de batch fue de 16 con block size de 256, es decir, 4.096 tokens por paso, acumulando 12,29 millones de tokens vistos (unas 17,3 epocas sobre el split de entrenamiento). El optimizador fue AdamW con learning rate 1e-3 y decaimiento coseno hasta 1e-4, 100 pasos de warmup, betas (0,9, 0,99), weight decay 0,1, grad clip 1,0 y dropout 0,1. Las perdidas finales fueron 2,2679 en entrenamiento y 3,8959 en validacion (mejor checkpoint en el paso 3.000). No se menciona RLHF, DPO ni ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles, limitada al dominio de los apuntes de estudio con los que fue entrenado.
- Autocompletado local de fragmentos de texto (la model card incluye un ejemplo con el prefijo "The derivative of").
- Muestreo configurable con temperatura y top-k (el ejemplo usa temperatura 0,8 y top-k 50).
- Tokenizacion propia mediante `ByteLevelBPE` sobre `tokenizer.json`.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles declarado en los metadatos.

## Casos de uso

- Experimentacion educativa con nanoGPT: el repositorio incluye `model.py`, `configurator.py`, `bpe_tok.py`, `sample.py` y las configuraciones de entrenamiento, lo que permite reproducir el pipeline completo en una T4 de Colab en menos de dos minutos y estudiar el efecto de hiperparametros sobre la perdida de validacion.
- Autocompletado de apuntes personales en local: con 256 tokens de contexto y pesos fp32 de unos pocos megabytes, el modelo puede cargarse en CPU y generar continuaciones de frases dentro del dominio de los apuntes, sin dependencias de red ni GPU.
- Pruebas de tokenizadores BPE personalizados: el par `tokenizer.json` y `meta.pkl` sirve como caso de estudio de un BPE byte-level de 4.096 entradas entrenado sobre un corpus pequeno, util para comparar decisiones de vocabulario.
- Docencia sobre overfitting en modelos pequenos: la brecha entre perdida de entrenamiento (2,2679) y de validacion (3,8959) tras 17,3 epocas es un ejemplo claro de sobreajuste sobre un corpus reducido, aprovechable en clases de aprendizaje profundo.
- Prototipado de interfaces de generacion: el script `sample.py` y `sample_notes_dml.py` permiten montar demos minimas de generacion con temperatura y top-k para validar tuberias de inferencia antes de escalar a modelos mayores.
- Referencia de despliegue en Colab: la configuracion `config/train_notes_colab.py` documenta un entrenamiento completo en T4 con fp16 autocast, util como plantilla para proyectos de nanoGPT con presupuesto de computo minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida del entrenamiento: 2,2679 en entrenamiento y 3,8959 en validacion en el paso 3.000.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (6,90 M de parametros a 4 bytes por parametro, mas activaciones con contexto de 256 tokens); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o incluso CPU; el entrenamiento de referencia se ejecuto en una Tesla T4 de Google Colab.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, y tambien en CPU.
- Opciones de despliegue: carga directa con PyTorch mediante `torch.load("ckpt.pt")` y la clase `GPT` del repositorio; no se proporcionan pesos en GGUF ni integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; el unico dato de rendimiento es el tiempo de entrenamiento (86 s para 3.000 iteraciones, aproximadamente 21 ms por iteracion en T4 con fp16 autocast).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| notes-gpt-colab | 5,85 M unicos (6,90 M con embeddings atados) | 256 tokens | MIT | Hugging Face, checkpoint PyTorch | Entrenado en 0,71 M tokens de apuntes en ingles |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Hugging Face, safetensors y multiples formatos | Modelo de referencia de la familia GPT-2 |
| nanoGPT (reproduccion de Shakespeare) | ~10 M (configuracion tipica) | 256 tokens | MIT | Repositorio de Karpathy | Referencia habitual para experimentos nanoGPT |
| Modelos comparables de dominio especifico | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al estar entrenado sobre apuntes personales en ingles el modelo hereda el sesgo y las omisiones de ese corpus.
- Riesgo de alucinacion: alto en cualquier dominio fuera de los apuntes; la perdida de validacion de 3,8959 frente a 2,2679 en entrenamiento indica sobreajuste y una generalizacion limitada.
- Limitaciones de contexto: ventana de solo 256 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Limitaciones de idioma: solo ingles; no hay evidencia de capacidad en castellano ni en otros idiomas.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Caveats para produccion: la propia model card indica que es un modelo diminuto entrenado sobre un corpus de aproximadamente 0,71 M tokens, pensado para experimentacion y autocompletado local, no para chat de proposito general. No se ofrecen pesos en formatos de despliegue estandar (GGUF, safetensors) ni integracion con servidores de inferencia, por lo que su uso en produccion requeriria trabajo adicional de empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/Overwatch886/notes-gpt-colab
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
