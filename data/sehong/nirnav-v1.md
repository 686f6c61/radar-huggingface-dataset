# Sehong/nirnav-v1

## Resumen

NIRNav v1 es un checkpoint de investigación privado desarrollado por Sehong que adapta la arquitectura JanusVLN (un modelo de navegación visión-lenguaje) a la base Qwen3.5-4B para operar en escenas interiores con iluminación normal y a oscuras. Su particularidad es que consume pares de imágenes RGB y de infrarrojo cercano (NIR, 850 nm) capturadas desde una cámara co-localizada con un iluminador IR activo, junto con una instrucción en inglés, y emite una única acción discreta entre `MOVE_FORWARD`, `TURN_LEFT`, `TURN_RIGHT` y `STOP`.

El modelo resuelve el problema de la navegación visual en entornos sin luz, donde una cámara RGB convencional no aporta información útil. Para ello combina los tokens del ViT de Qwen3.5 con características de un StreamVGGT congelado (ponderadas por 0,2) y aplica LoRA (rango 64, alpha 128) sobre el LLM, sin añadir parámetros ni pérdidas auxiliares respecto al modelo RGB original. El checkpoint tiene 6.193.435.142 parámetros totales, un repositorio de 12,4 GB y se distribuye con los pesos LoRA ya fusionados y los pesos de StreamVGGT incluidos en el mismo archivo.

Es relevante porque demuestra una vía concreta para extender modelos visión-lenguaje a robótica encarnada con sensores adicionales (NIR) sin reentrenar el backbone visual, aunque su naturaleza de checkpoint privado y con resultados provisionales no publicados limita su uso fuera del entorno de investigación del autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JanusVLN portado a Qwen3.5-4B (ViT de Qwen + StreamVGGT congelado + LLM con LoRA) |
| Parametros totales | 6.193.435.142 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de hasta 9 pares RGB+NIR por paso; 192 tokens de imagen por imagen, 384 por par) |
| Tipos de cuantizacion | no disponible (carga en bfloat16, unos 12 GB de pesos) |
| Idiomas soportados | no disponible (instrucciones en inglés según la model card) |
| Licencia | other (checkpoint privado de investigación, no redistribuir) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un port de JanusVLN a Qwen3.5-4B. Cada fotograma se convierte en dos imágenes (RGB y NIR) que pasan por el mismo ViT congelado de Qwen3.5 y el mismo preprocesado (512 x 384, 192 tokens de imagen por imagen, 384 por par). Además, una vez por paso se ejecuta StreamVGGT sobre el par actual `[RGB, NIR]` con una caché de streaming a lo largo del episodio, y las características del último fotograma (el NIR actual) se suman con factor 0,2 a los tokens de imagen, replicando el esquema del modelo RGB. Sobre el LLM se aplica LoRA con rango 64 y alpha 128; el ViT permanece congelado y NIRNav no añade parámetros ni pérdidas auxiliares: solo entropía cruzada sobre la acción.

El entrenamiento se realizó en el simulador OpticalNav del autor, con escenas interiores renderizadas por path tracing usando una cámara RGB + NIR y un iluminador IR de 850 nm. El conjunto contiene 122.573 poses de fotograma y 367.632 muestras, con una época equivalente a 5.744 pasos. La conversión del NIR a 8 bits se hace por fotograma con `nir_tonemap.py` (exposición = percentil 99,5 de los píxeles positivos, curva sRGB, recorte, eliminación de ruido y uint8). Con las luces apagadas, el RGB de entrenamiento es un fotograma totalmente negro. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Navegación visión-lenguaje en interiores con instrucciones en inglés: dado un historial de hasta 8 observaciones pasadas más la actual (máximo 9 pares RGB + NIR), predice una acción discreta entre `MOVE_FORWARD`, `TURN_LEFT`, `TURN_RIGHT` y `STOP`.
- Percepción en condiciones de oscuridad total mediante el canal NIR con iluminador IR activo a 850 nm.
- Razonamiento multi-paso dentro de un episodio: la caché de streaming de StreamVGGT y el historial de observaciones permiten inferir el progreso hacia el objetivo.
- Decodificación greedy con un máximo de 24 tokens nuevos; cualquier respuesta fuera de las cuatro acciones se trata como `STOP`.
- No se documentan capacidades de tool calling, function calling, visión general fuera de la tarea de navegación, audio ni modo de razonamiento explícito.

## Casos de uso

- Navegación de robots móviles en almacenes o pasillos con luces apagadas: el modelo usa el par RGB + NIR para decidir el siguiente movimiento en cada paso, manteniendo el historial de hasta 9 observaciones para no perder el rumbo.
- Inspección nocturna de instalaciones industriales: un robot equipado con cámara RGB, cámara NIR de 850 nm e iluminador IR puede recorrer rutas guiadas por instrucciones en inglés sin depender de la iluminación ambiental.
- Investigación en navegación encarnada: el repositorio incluye el código de inferencia (`eval_worker.py`, `nirnav_eval_worker.py`), el ejemplo cerrado (`example.py`) y los módulos de tonemapping NIR, lo que facilita reproducir la evaluación en un simulador propio.
- Prototipado de políticas de acción discreta: al emitir solo cuatro acciones y usar decodificación greedy con 24 tokens, la integración en un bucle de control es directa y con latencia acotada.
- Estudio de fusión de sensores en modelos visión-lenguaje: sirve como referencia de cómo añadir un canal NIR a un backbone congelado sin reentrenar el ViT ni añadir parámetros.
- Evaluación comparativa RGB frente a RGB + NIR: el mismo checkpoint y el mismo código permiten ejecutar la ruta RGB (`eval_worker.py`) y la ruta RGB + NIR (`nirnav_eval_worker.py`) para medir la ganancia del canal infrarrojo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados son provisionales y no publicados.

## Requisitos de hardware

- GPU CUDA obligatoria: el código exige los kernels de flash-attention (se instala el wheel `flash_attn-2.8.3+cu12torch2.8cxx11abiTRUE` para Python 3.12 y torch 2.8).
- VRAM estimada: unos 12 GB solo para los pesos en bfloat16, más el estado de la caché de StreamVGGT y las activaciones; no se especifica una cifra total.
- GPU recomendadas: no disponible en la información proporcionada; por el requisito de flash-attention y los 12 GB de pesos, encaja en GPUs de gama alta con al menos 16-24 GB, pero el autor no da modelos concretos.
- No se documenta compatibilidad con llama.cpp, Ollama ni TGI; el despliegue previsto es el código propio del repositorio con `transformers` y el repositorio JanusVLN clonado en el commit `8cfe3129f7af4ca276bd5e38f1fae7e5367a09ec`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NIRNav v1 | 6.193.435.142 | no disponible (hasta 9 pares RGB+NIR por paso) | RGB + NIR + instrucción | other (privado, no redistribuir) | Hugging Face, checkpoint privado |
| JanusVLN (RGB) | no disponible | no disponible | RGB + instrucción | no disponible | Repositorio GitHub MIV-XJTU |
| Qwen3.5-4B (base) | no disponible | no disponible | texto (y visión en el ViT) | no disponible | no disponible |

No se dispone de datos de rendimiento de NIRNav v1 ni de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, modalidad de entrada, licencia y disponibilidad.

## Limitaciones y advertencias

- Checkpoint privado de investigación: la model card prohíbe explícitamente redistribuirlo y los resultados son provisionales y no publicados.
- Requiere hardware específico: cámara RGB y cámara NIR de 850 nm en la misma posición y orientación, con iluminador IR activo junto a ellas, y fotogramas alineados a nivel de píxel de 512 x 384.
- Depende de las intrínsecas de cámara, la altura de cámara y los tamaños de paso del simulador del autor; no se documenta generalización a otras configuraciones.
- El canal NIR debe convertirse con el procedimiento exacto de `nir_tonemap.py`; desviaciones en la exposición o en la curva cambian la distribución de entrada respecto al entrenamiento.
- Sesgos conocidos: no disponibles; el entrenamiento se limita a escenas interiores renderizadas por path tracing del simulador OpticalNav.
- Riesgo de alucinación: cualquier salida fuera de las cuatro acciones se trata como `STOP`, lo que puede provocar paradas prematuras si el modelo genera texto no esperado.
- Idiomas: solo se documentan instrucciones en inglés; no hay información sobre otros idiomas.
- Restricciones de licencia: licencia "other" sin texto de licencia en la información disponible; el uso comercial no está autorizado de forma explícita y la redistribución está prohibida.
- En producción hay que reiniciar `past_key_values_vggt` y la caché al inicio de cada episodio y mantener los mismos objetos PIL entre pasos, ya que el preprocesado se memoiza por objeto.

## Enlaces

- Hugging Face: https://huggingface.co/Sehong/nirnav-v1
- Repositorio JanusVLN (código VGGT, importado en modo solo lectura): https://github.com/MIV-XJTU/JanusVLN
- Wheel de flash-attention v2.8.3 para cu12/torch 2.8/Python 3.12: https://github.com/Dao-AILab/flash-attention/releases/download/v2.8.3/flash_attn-2.8.3%2Bcu12torch2.8cxx11abiTRUE-cp312-cp312-linux_x86_64.whl
