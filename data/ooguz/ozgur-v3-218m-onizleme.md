# ooguz/ozgur-v3-218m-onizleme

## Resumen

Özgür Yapay Zeka v3 (Önizleme) es un modelo de lenguaje de 220,4 millones de parámetros desarrollado por el autor independiente ooguz dentro del proyecto Özgür Yapay Zeka, cuyo objetivo es publicar de forma abierta el código, los datos y el proceso de entrenamiento para que el modelo sea reproducible bit a bit. Se trata de un GPT decoder-only entrenado desde cero sobre un corpus predominantemente en turco (con inglés y código), con una arquitectura que incorpora QK-norm en cada bloque de atención.

El modelo es relevante como ejemplo de entrenamiento reproducible y auditable a pequeña escala: el autor documenta hashes de pesos, semillas, configuraciones exactas y una segunda ejecución de control que reproduce el mismo resultado bit a bit. Su ventana de contexto es de 2048 tokens, con un vocabulario BPE de 16.384 tokens y pesos en float32.

Se publica como vista previa porque dos fuentes pequeñas del corpus de entrenamiento tienen licencia discutible (traducciones de Bianet vía OPUS y 72,8 MB de textos del Boletín Oficial y del Tribunal Constitucional turco). El autor prevé publicar una v3.1 sin esas fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT decoder-only con QK-norm (LayerNorm por cabeza sobre q y k en cada bloque de atención) |
| Parametros totales | 220.420.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (no hay GGUF; el autor indica que llama.cpp aún no soporta QK-norm) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | CC BY-SA 4.0 para los pesos; GPL-3.0-or-later para el codigo; datos de entrenamiento con sus licencias originales |
| Formato de pesos | safetensors (float32); el checkpoint original en PyTorch es `agirlik_son.pt` |

## Arquitectura y entrenamiento

El modelo sigue un diseño GPT clásico: 16 capas, dimension de modelo 1024, 16 cabezas de atención y contexto de 2048 tokens. La innovación respecto a la versión v2 es la QK-norm, que aplica una LayerNorm por cabeza a las proyecciones de query y key en cada bloque de atención; con `qk_norm` desactivado, el código produce resultados idénticos bit a bit a v2. El entrenamiento se realizó en bf16 con estado de AdamW en fp32, usando SDPA flash en ruta determinista, sobre una plataforma NVIDIA DGX Spark (GPU GB10, aarch64, Python 3.12.3, PyTorch 2.14.1+cu130).

Se entrenó durante 76.294 pasos con lotes de 131.072 tokens, aproximadamente 10.000 millones de tokens en total, con tasa de aprendizaje máxima de 2e-4, decaimiento coseno hasta 2e-5, 2.000 pasos de calentamiento, AdamW con betas (0,9, 0,95), decaimiento de pesos 0,1, recorte de gradiente 1,0 y semilla 1234. El corpus, denominado veri-v3-tr6, tiene 21,54 mil millones de tokens e incluye libros de dominio público, legislación, código de Debian (solo licencias no copyleft: 3.600.324 de 7.880.669 archivos) y turco repetido seis veces. La pérdida final de entrenamiento fue de 2,1288 y la de validación de 2,3672. Una segunda ejecución de control (semilla 1234b) reprodujo el mismo resultado bit a bit.

## Capacidades

- Generación de texto autoregresiva en turco e inglés (el tokenizador es BPE a nivel de byte, `bpe16k_v3_tr6`).
- Modelado de lenguaje de dominio general con énfasis en turco, incluyendo textos legales y administrativos del corpus.
- Generación de código: el corpus incluye archivos de Debian y la pérdida de validación sobre código es la más baja (1,6168).
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento multi-paso ni etiquetas think.
- No soporta visión, audio ni modalidades adicionales.
- No está alineado con instrucciones: el autor indica explícitamente que el modelo no sigue instrucciones.

## Casos de uso

- Experimentación académica en entrenamiento reproducible: el modelo sirve como referencia para validar pipelines de entrenamiento desde cero, ya que el autor publica hashes de pesos, configuración, semilla y una ejecución de control que reproduce el resultado bit a bit.
- Evaluación de QK-norm a pequeña escala: permite estudiar el efecto de la normalización QK por cabeza en modelos de 220 millones de parámetros comparando con la versión v2 del mismo proyecto.
- Investigación en modelado de lenguaje para turco: con una pérdida de validación de 2,2852 en turco y un vocabulario BPE específico, es útil como línea base para estudios sobre recursos limitados en turco.
- Generación de texto en entornos de bajos recursos: con 220 millones de parámetros en float32 (aproximadamente 0,9 GB de pesos) puede ejecutarse en CPU o GPU de consumo para tareas de completado de texto sin requisitos de instrucciones.
- Análisis de corpus y perplejidad: el checkpoint permite calcular perplejidad sobre ventanas fijas de 256 tokens en CPU fp32, útil para comparar tokenizadores y datasets.
- Docencia en arquitecturas transformer: el código abierto en GPL-3.0-or-later y la documentación detallada de entrenamiento lo hacen adecuado para explicar el ciclo completo de un GPT decoder-only con QK-norm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta pérdidas de validación sobre ventanas fijas de 256 tokens en CPU fp32:

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento (final) | 2,1288 |
| Perdida de validacion (20 x 8 x 2048) | 2,3672 |
| Perdida en ventana de entrenamiento | 2,6177 |
| Perdida en ventana turco | 2,2852 |
| Perdida en ventana ingles | 2,7580 |
| Perdida en ventana codigo | 1,6168 |
| Perdida media (turco + ingles) / 2 | 2,5216 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB para los pesos en float32; en bf16 o fp16 bajaría a unos 0,45 GB.
- GPU recomendadas: no se especifican; el autor entrenó en NVIDIA DGX Spark (GPU GB10). Cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia en fp32.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: el autor proporciona `kullan.py` (carga y generación greedy), `uret.py` (muestreo) y `araclar/sunucu.py` (servidor compatible con OpenAI) en el repositorio de GitHub. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, y no existe GGUF porque llama.cpp aún no soporta QK-norm.
- Latencia y throughput: no disponibles. El autor indica que la generación greedy es determinista en la misma plataforma.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia interna del mismo proyecto, la versión v2 de 24 millones de parámetros existe, pero el autor advierte que las cifras de ventana fija no son directamente comparables con v3 por usar tokenizadores distintos.

## Limitaciones y advertencias

- Estado de vista previa: dos fuentes del corpus de entrenamiento tienen licencia discutible (traducciones de Bianet vía OPUS y 72,8 MB de textos del Boletín Oficial y del Tribunal Constitucional turco), lo que compromete el requisito del proyecto de datos con licencia libre.
- No es fiable a nivel factual y no sigue instrucciones; no debe usarse en producción para tareas que requieran exactitud o alineación.
- Riesgo de alucinación elevado por el tamaño del modelo y la ausencia de ajuste por instrucciones o RLHF.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura lingüística restringida a turco e inglés; el rendimiento en inglés es notablemente peor que en turco (pérdida 2,7580 frente a 2,2852).
- Licencia CC BY-SA 4.0 en los pesos: permite uso comercial pero exige atribución y compartir derivados bajo la misma licencia; el código está bajo GPL-3.0-or-later.
- No hay soporte de cuantización ni de GGUF, lo que limita el despliegue en herramientas estándar de inferencia.
- La arquitectura no sigue el formato de Hugging Face `transformers`; requiere el código del repositorio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ooguz/ozgur-v3-218m-onizleme
- Repositorio del proyecto: https://github.com/ooguz/ozgur-yz
- Script de muestreo: https://github.com/ooguz/ozgur-yz/blob/main/uret.py
- Servidor compatible con OpenAI: https://github.com/ooguz/ozgur-yz/blob/main/araclar/sunucu.py
- Release v3-218m-1234: https://github.com/ooguz/ozgur-yz/releases/tag/v3-218m-1234
- Dataset: ooguz/ozgur-yz-veri
