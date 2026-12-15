# Tiyatrotist/kaan-orta

## Resumen

Kaan-orta v0.4 es un modelo de lenguaje en turco de 537 millones de parámetros, desarrollado desde cero por el usuario Tiyatrotist y publicado en Hugging Face. Forma parte de la familia Kaan, compartiendo arquitectura con Kaan-küçük (GPT de tipo decoder con RoPE, SwiGLU y RMSNorm), aunque emplea un tokenizador Unigram distinto de 48 000 piezas entrenado específicamente para turco. El modelo se distribuye en una versión cuantizada dinámicamente en int8 mixto y está orientado a generación de texto en turco.

Se trata de una versión candidata (aday sürüm) que, según el propio autor, no ha sido desplegada en la aplicación de chat de Kaan ni sometida a una evaluación exhaustiva. El proyecto está congelado y no hay planes de nuevas versiones. Su relevancia es limitada pero interesante como ejemplo de modelo lingüístico turco entrenado desde cero con recursos modestos, publicado con pesos de solo inferencia y una licencia que mezcla código MIT con notas sobre los datos de entrenamiento.

La información disponible es escasa: no se publican resultados de benchmarks, ni detalles sobre el número de tokens de entrenamiento, ni datos de contexto máximo. Todo lo que sigue refleja únicamente lo indicado en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT de tipo decoder con RoPE, SwiGLU y RMSNorm (misma familia que Kaan-küçük) |
| Parametros totales | 537 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 mixto (`torch.ao.quantization.quantize_dynamic`); bloques 10, 12, 13 y 22 junto con embeddings y capa de salida en fp32 |
| Idiomas soportados | turco (tr) |
| Licencia | `mit-kod-ve-veri-notu` (código MIT con nota sobre datos de entrenamiento; etiquetada como "other" en Hugging Face) |
| Formato de pesos | `model.pt` (PyTorch, solo inferencia, sin optimizador) |
| Tokenizador | SentencePiece Unigram turco de 48 000 piezas (distinto del de Kaan-küçük) |
| Tamano del repositorio | 1,0 GB |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Kaan: un transformer decoder de tipo GPT con embeddings rotatorios (RoPE), activación SwiGLU y normalización RMSNorm. Con 537 millones de parámetros, se sitúa en la gama de modelos pequeños capaces de ejecutarse en CPU. El tokenizador es un Unigram de SentencePiece con 48 000 piezas, entrenado específicamente para turco y diferente del utilizado en Kaan-küçük, lo que implica que los pesos no son intercambiables entre ambos modelos.

El entrenamiento parte de preentrenamiento sobre textos web y enciclopédicos en turco (Wikipedia y Wikcionario bajo CC BY-SA, FineWeb-2 bajo ODC-By), seguido de un ajuste fino conversacional denominado SFT-3. El autor no confirma si esta versión concreta incluyó las porciones de TDK y Belleten (TTK) que sí estaban presentes en el preentrenamiento de Kaan-küçük. No se indica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La cuantización int8 dinámica se aplicó tras el ajuste fino, con una pérdida medida de aproximadamente el 1,5 % respecto a fp32 y una velocidad de unos 9,8 tokens por segundo en CPU.

## Capacidades

- Generación de texto en turco, único idioma declarado.
- Ajuste fino conversacional (SFT-3), orientado a diálogo de un solo turno o multi-turno básico.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso; el autor advierte explícitamente de debilidad en razonamiento y cálculo.
- No se documenta capacidad multimodal (visión, audio) ni modo de razonamiento extendido.
- Inferencia en CPU viable gracias a la cuantización int8 mixta.

## Casos de uso

- Generación de texto turco en entornos con recursos limitados: el modelo cabe en CPU y produce unos 9,8 tokens por segundo, lo que permite prototipos de generación de texto sin GPU.
- Experimentación académica con modelos desde cero en lenguas de recursos medios: sirve como referencia reproducible de un transformer de 537 M entrenado en turco con tokenizador propio.
- Pruebas de pipelines de cuantización: al incluir una versión int8 mixta con pérdida medida del 1,5 %, es útil para comparar técnicas de compresión en modelos pequeños.
- Chat conversacional de baja exigencia: el ajuste SFT-3 permite diálogos simples, aunque el autor desaconseja usarlo para información factual sin verificación.
- Generación de borradores de texto en turco (descripciones, resúmenes breves) en herramientas internas donde la calidad no sea crítica.
- Evaluación comparativa de tokenizadores turcos: al usar un Unigram de 48 000 piezas distinto del de Kaan-küçük, permite estudiar el impacto del tokenizador en la calidad de generación.
- Base para ajuste fino posterior en tareas específicas de turco, siempre que se acepten las restricciones de licencia sobre los datos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es la velocidad de inferencia en CPU: aproximadamente 9,8 tokens por segundo con la cuantización int8 mixta, y una pérdida de calidad estimada del 1,5 % respecto a fp32.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 537 M de parámetros en int8 mixto, el peso ronda los 0,5-1 GB, por lo que la inferencia cabe en memoria de CPU o en GPU con 2-4 GB.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060) sería suficiente, aunque el autor solo reporta rendimiento en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: el autor proporciona un script propio (`baslat.py`) desde el repositorio `kaan-lm` en GitHub; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~9,8 tokens/s en CPU con int8 mixto (dato del autor). No hay datos de GPU.
- Nota del autor: la carga de los pesos cuantizados no se probó de extremo a extremo en el paquete abierto; el cargador reconoce la marca `"nicemleme": "karma_int8"`. Si falla, recomienda usar Kaan-küçük.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kaan-orta v0.4 | 537 M | no disponible | turco | mit-kod-ve-veri-notu | Hugging Face (repo 1 GB) |
| Kaan-küçük | no disponible | no disponible | turco | no disponible | mismo proyecto (kaan-lm) |
| Otros modelos turcos de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa se limita a la relación con Kaan-küçük, del que solo se sabe que comparte arquitectura pero no tokenizador.

## Limitaciones y advertencias

- El autor declara que el modelo es "olgusal olarak güvenilmez" (poco fiable en datos factuales) y débil en razonamiento y cálculo; no debe usarse como fuente de información sin verificación externa.
- Es una versión candidata no evaluada de forma exhaustiva y no desplegada en producción por el propio autor.
- La cuantización int8 introduce una pérdida de calidad de aproximadamente el 1,5 % respecto a fp32.
- Solo soporta turco; no hay capacidades multilingües documentadas.
- La licencia `mit-kod-ve-veri-notu` combina código MIT con una nota sobre los datos de entrenamiento (Wikipedia/Vikcionario CC BY-SA, FineWeb-2 ODC-By, posiblemente TDK y Belleten/TTK). El autor recomienda obtener asesoramiento legal antes de usar los pesos con fines comerciales.
- El proyecto está congelado y no habrá nuevas versiones.
- La carga de los pesos cuantizados no se probó de extremo a extremo en el paquete abierto; puede fallar en algunos entornos.
- No se documenta longitud de contexto máxima, número de tokens de entrenamiento ni composición exacta del dataset de esta versión.

## Enlaces

- Hugging Face: https://huggingface.co/Tiyatrotist/kaan-orta
- Repositorio de código: https://github.com/Tiyatrotist/kaan-lm
