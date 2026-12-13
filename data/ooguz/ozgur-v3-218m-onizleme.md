# ooguz/ozgur-v3-218m-onizleme

## Resumen

Özgür Yapay Zeka v3 es un modelo de lenguaje de tipo GPT de 220,4 millones de parámetros (218M nominales) entrenado desde cero por el desarrollador independiente ooguz. Forma parte del proyecto Özgür Yapay Zeka, cuyo objetivo es publicar de forma abierta el código, los datos y el proceso de entrenamiento completos, de modo que el modelo pueda reproducirse bit a bit con el mismo código y la misma semilla. Se distribuye como versión de vista previa (önizleme) y está orientado principalmente al turco, con soporte secundario de inglés.

La arquitectura es un transformer decoder-only clásico con una innovación concreta: normalización QK (cada vector q y k pasa por una LayerNorm independiente por cabeza dentro de cada bloque de atención). Tiene 16 capas, dimensión de modelo 1024, 16 cabezas de atención, contexto de 2048 tokens y un vocabulario de 16.384 tokens mediante BPE a nivel de bytes. El entrenamiento consumió aproximadamente 10.000 millones de tokens sobre un corpus de 21.540 millones disponible.

Es relevante ahora porque ejemplifica una tendencia de modelos pequeños, totalmente reproducibles y auditables, pensados para investigación y para despliegue en hardware muy modesto. La etiqueta de vista previa se debe a que dos fuentes pequeñas de su corpus tienen licencia discutible, y el autor anuncia una versión v3.1 sin esas fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT con QK-norm (LayerNorm por cabeza sobre q y k en cada bloque de atencion) |
| Parametros totales | 220.420.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible; pesos publicados en float32; no hay GGUF porque llama.cpp aun no soporta QK-norm |
| Idiomas soportados | turco (principal), ingles |
| Licencia | CC BY-SA 4.0 (pesos); codigo GPL-3.0-or-later; datos con sus licencias propias |
| Formato de pesos | safetensors (model.safetensors, float32); checkpoint original en PyTorch (.pt) |

Otros datos tecnicos: 16 capas, d_model 1024, 16 cabezas, vocabulario de 16.384 tokens (tokenizer BPE a nivel de bytes, `bpe16k_v3_tr6`), entrenamiento en bf16 con estado de AdamW en fp32 y atención SDPA flash en ruta determinista. Tamano del repositorio: 0,9 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only autorregresivo de 16 capas con dimensión 1024 y 16 cabezas de atención, sin mezcla de expertos. La innovación técnica destacable es la QK-norm: en cada bloque de atención, los vectores de query y key se normalizan con una LayerNorm independiente por cabeza antes del producto escalar, lo que estabiliza el entrenamiento. El autor verifica que, con `qk_norm` desactivado, el código produce resultados idénticos bit a bit a la versión v2, lo que permite aislar el efecto de esta técnica. La implementación es una clase `GPT` propia en PyTorch, no el formato estándar de `transformers`.

El entrenamiento se realizó durante 76.294 pasos con un tamaño de lote de 131.072 tokens, lo que suma aproximadamente 10.000 millones de tokens. Se usó AdamW (beta 0,9 y 0,95), weight decay 0,1, gradient clipping 1,0, learning rate máximo 2e-4 con decaimiento coseno hasta 2e-5 y 2.000 pasos de calentamiento, con semilla 1234. El corpus (veri-v3-tr6) contiene 21.540 millones de tokens e incluye libros de dominio público, legislación, código de Debian filtrado por licencias permisivas (3.600.324 de 7.880.669 archivos) y turco sobrerrepresentado por un factor de 6. La pérdida final de entrenamiento fue 2,1288 y la de validación 2,3672. La reproducibilidad está documentada: una segunda ejecución con la misma configuración y semilla (1234b) produjo pesos idénticos bit a bit. La plataforma de referencia fue una NVIDIA DGX Spark (GPU GB10, aarch64) con PyTorch 2.14.1+cu130. No se menciona RLHF ni DPO; es un modelo base preentrenado.

## Capacidades

- Generación de texto autorregresiva en turco e inglés, con decodificación greedy determinista en la misma plataforma.
- Modelo base sin ajuste de instrucciones: no sigue instrucciones ni mantiene formato conversacional de forma fiable.
- Capacidad limitada de modelado de código, reflejada en la pérdida de validación de código (1,6168), la más baja de las ventanas evaluadas.
- Razonamiento y conocimiento factual limitados por tamaño y por volumen de entrenamiento; el autor advierte explícitamente que no es fiable en datos factuales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a turco e inglés.
- Capacidad especial: ninguna (sin modo thinking, visión ni audio).
- El repositorio incluye un servidor compatible con la API de OpenAI (`araclar/sunucu.py`) y un script de muestreo (`uret.py`).

## Casos de uso

- Investigación sobre reproducibilidad en entrenamiento de LLM: el modelo sirve como banco de pruebas verificable, ya que el autor demuestra que dos ejecuciones con la misma semilla producen pesos idénticos bit a bit.
- Estudio del efecto de la QK-norm: al poder desactivar la normalización y obtener un comportamiento idéntico a v2, permite experimentos controlados sobre estabilidad del entrenamiento en transformers pequeños.
- Generación de texto en turco para tareas de completado y continuaciones literarias o periodísticas, aprovechando que el turco está sobrerrepresentado seis veces en el corpus.
- Prototipado y docencia: con 220M parámetros y pesos en float32 (menos de 1 GB), se puede cargar en CPU o en una GPU de consumo para demostrar pipelines completos de tokenización, inferencia y evaluación.
- Generación y autocompletado de código en contextos acotados, dado que la pérdida de validación sobre código es la más baja del conjunto evaluado, aunque sin garantías de corrección.
- Base para fine-tuning posterior: al ser un modelo base pequeño y con licencia CC BY-SA 4.0, es adecuado como punto de partida para ajustes supervisados en dominios concretos del turco.
- Evaluación de infraestructura de inferencia determinista: el script `kullan.py` produce siempre la misma salida en la misma plataforma, lo que facilita pruebas de regresión y comparación de versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta pérdidas de validación sobre ventanas fijas de 256 tokens en CPU y fp32:

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento final | 2,1288 |
| Perdida de validacion (20 x 8 x 2048) | 2,3672 |
| Perdida en ventana de entrenamiento | 2,6177 |
| Perdida en ventana turca | 2,2852 |
| Perdida en ventana inglesa | 2,7580 |
| Perdida en ventana de codigo | 1,6168 |
| Perdida media (tr+en)/2 | 2,5216 |

El autor advierte que estas cifras no son directamente comparables con las de v2 porque el tokenizer es distinto.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 0,88 GB (881.766.461 bytes en el checkpoint original); en bf16 o fp16 bajaría a unos 0,44 GB, aunque no se publican pesos en esos formatos.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en CPU.
- GPU de referencia usada por el autor para el entrenamiento: NVIDIA GB10 (DGX Spark); para entrenamiento completo se requiere hardware de gama alta por el volumen de cómputo, no por el tamaño del modelo.
- Opciones de despliegue: el modelo no usa el formato de `transformers`, por lo que no es compatible directamente con vLLM, TGI ni Ollama; se ejecuta con el código propio del repositorio (`kullan.py`, `uret.py`) y con el servidor compatible con OpenAI incluido (`araclar/sunucu.py`). No hay GGUF porque llama.cpp no soporta QK-norm.
- Latencia y throughput estimados: no disponibles; el autor solo indica que la decodificación greedy es determinista en la misma plataforma.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparación de rendimiento con alternativas. A continuación se comparan únicamente características estructurales con modelos pequeños de la misma categoría, marcando como no disponible lo que no se ha verificado en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato / ecosistema |
|---|---|---|---|---|
| Özgür Yapay Zeka v3 218M | 220,4M | 2048 | CC BY-SA 4.0 (pesos), GPL-3.0-or-later (codigo) | safetensors float32, codigo propio, no compatible con transformers |
| GPT-2 small | 124M | 1024 | MIT (pesos) | transformers, amplio ecosistema |
| SmolLM2 135M | 135M | 2048 | Apache 2.0 | transformers, GGUF, vLLM, Ollama |
| Qwen2.5 0.5B | 494M | 32.768 | Apache 2.0 | transformers, GGUF, vLLM, Ollama |

Rendimiento comparado: no disponible. La diferencia principal frente a estas alternativas no es el rendimiento, sino la reproducibilidad bit a bit documentada, el enfoque en turco y el uso de QK-norm.

## Limitaciones y advertencias

- Estado de vista previa: dos fuentes del corpus (pares de traducción de Bianet vía OPUS y 72,8 MB de textos del Boletín Oficial y del Tribunal Constitucional turcos) tienen licencia discutible, lo que compromete el requisito de datos libres del proyecto; se anuncia una v3.1 sin ellas.
- El modelo es base, no ajustado a instrucciones: no sigue instrucciones ni mantiene diálogos multi-turno de forma fiable.
- No es factualmente fiable; el propio autor lo advierte. Riesgo alto de alucinación en preguntas de conocimiento.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idiomas limitados a turco e inglés; el rendimiento en inglés es notablemente peor (pérdida 2,7580 frente a 2,2852 en turco).
- Licencia CC BY-SA 4.0 en los pesos: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a dar atribución; el código está bajo GPL-3.0-or-later, con obligaciones de copyleft.
- Sin soporte en el ecosistema estándar: no hay GGUF ni integración con transformers, vLLM, TGI u Ollama, lo que complica el despliegue en producción.
- No se han publicado evaluaciones de sesgo; dado el corpus (legislación, código, libros de dominio público y turco sobrerrepresentado), es previsible un sesgo hacia registros formales y hacia el turco.
- Las pérdidas reportadas no son comparables con las de v2 por el cambio de tokenizer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ooguz/ozgur-v3-218m-onizleme
- Repositorio del proyecto: https://github.com/ooguz/ozgur-yz
- Script de muestreo: https://github.com/ooguz/ozgur-yz/blob/main/uret.py
- Servidor compatible con OpenAI: https://github.com/ooguz/ozgur-yz/blob/main/araclar/sunucu.py
- Release del checkpoint v3-218m-1234: https://github.com/ooguz/ozgur-yz/releases/tag/v3-218m-1234
- Dataset de entrenamiento: https://huggingface.co/datasets/ooguz/ozgur-yz-veri
