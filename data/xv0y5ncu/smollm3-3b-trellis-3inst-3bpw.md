# xv0y5ncu/SmolLM3-3B-trellis-3inst-3bpw

## Resumen

SmolLM3-3B-trellis-3inst-3bpw es una cuantizacion a 3,0 bits por peso (bpw) del modelo SmolLM3-3B de HuggingFaceTB, publicada por el usuario xv0y5ncu mediante el metodo GLQ. El checkpoint mantiene los pesos comprimidos en memoria (formato safetensors) y los decodifica al vuelo con un kernel CUDA fusionado, de modo que el repositorio ocupa 1,6 GB frente a los aproximadamente 6 GB que ocuparia el modelo base en bfloat16. La cuantizacion aplica trellis-coded quantization (variante TCQ de QTIP, configuracion `3inst`), una transformada de Hadamard aleatorizada (RHT) y LDLQ sobre 252 capas calibradas con 128 muestras de 2048 tokens de WikiText-2.

La relevancia practica de esta ficha es que demuestra un punto de operacion poco habitual: 3,0 bpw uniformes sin apilamiento de residuales, con una perdida de perplejidad acotada (9,5901 frente a 9,1071 en bf16 en WikiText-2, n=128) y un decodificador que no requiere tablas de busqueda por grupo. El modelo hereda la licencia Apache 2.0 y el soporte multilingue de su base (en, fr, es, it, pt, zh, ar, ru), y se integra con Transformers y vLLM a traves del plugin `glq >= 0.7.0`.

Conviene tratar la ficha con cautela: se trata de un checkpoint comunitario con 42 descargas y 0 likes, publicado en agosto de 2026 y actualizado en diciembre de 2026, con mediciones de benchmark de una sola ejecucion y n pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B); pesos cuantizados con TCQ `3inst` + RHT + LDLQ |
| Parametros totales | 792.009.728 (metadatos del Hub para los pesos del checkpoint); el modelo base SmolLM3-3B declara 3B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de vLLM usa `max_model_len=4096` |
| Tipos de cuantizacion | GLQ a 3,0 bpw uniformes (trellis rate nativo, una pasada de decodificacion); KV cache opcional en E8 (`e8_relaxed:2` ~4 bits, `:1` ~2 bits, `:3` ~6 bits) |
| Idiomas soportados | en, fr, es, it, pt, zh, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (trellis almacenado en layout de fragmento MMA para los kernels CUDA 3INST) |

## Arquitectura y entrenamiento

El checkpoint no se ha entrenado desde cero: es una cuantizacion post-entrenamiento del modelo base HuggingFaceTB/SmolLM3-3B, que conserva la arquitectura transformer decoder-only y los pesos de atencion y MLP originales en su estructura. La compresion se aplica a 252 capas mediante un proceso en tres etapas. Primero, una transformada de Hadamard aleatorizada (un cambio de signo fijo mas una rotacion de Hadamard a cada lado) vuelve incoherentes los pesos y la Hessiana de calibracion, repartiendo los valores atipicos para que se cuantifiquen mejor. Despues, LDLQ redondea los pesos con retroalimentacion del error a lo largo de las dimensiones de entrada restantes usando la factorizacion LDL de la Hessiana. Por ultimo, cada tile de pesos de 16x16 se codifica como una secuencia de Viterbi tail-biting sobre un codigo trellis de dimension 256 (TCQ, procedente de QTIP), lo que alcanza una dimension de cuantizacion efectiva superior a la de un reticulo de 8 dimensiones a la misma tasa de bits.

La decodificacion consiste en una pequena busqueda mas unas pocas operaciones aritmeticas por peso, ejecutadas dentro de un kernel CUDA fusionado que mantiene los pesos comprimidos en VRAM. La calibracion se realizo con 128 muestras de 2048 tokens de WikiText-2 y el resultado es un SQNR medio de pesos de 16,19 dB sobre las 252 capas cuantizadas. No se documentan en la informacion disponible datos sobre el corpus de preentrenamiento del modelo base, el numero de tokens vistos ni si hubo etapas de RLHF o DPO; el tag `arxiv:2406.11235` corresponde al articulo de QTIP, no a un informe de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ocho idiomas (en, fr, es, it, pt, zh, ar, ru), con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento y generacion de codigo heredados de SmolLM3-3B, con la degradacion propia de una cuantizacion a 3 bpw.
- Servido como endpoint compatible con OpenAI via `vllm serve`, lo que habilita su uso desde agentes de codigo como pi-code y opencode, segun la model card.
- Integracion con Transformers mediante el registro del metodo de cuantizacion (`import glq.hf_integration`) y con vLLM mediante el plugin de `glq`.
- Gestion de contexto largo en la misma VRAM gracias al KV cache cuantizado en E8 opcional (hasta ~4x mas pequeno que fp16).
- Ejecucion solo en GPU con kernels CUDA: no se documenta soporte de CPU, GGUF ni llama.cpp.

## Casos de uso

- Inferencia local en GPU de consumo: con 1,6 GB de pesos, el modelo cabe en tarjetas de 6-8 GB de VRAM junto con un KV cache razonable, lo que permite desplegar un asistente de chat en un portatil con GPU.
- Servidor de agentes de codigo en local: la model card documenta configuracion para pi-code y opencode apuntando a `http://localhost:8000/v1`; el modelo actua como backend de completado para tareas de edicion y generacion de codigo sin salida a la nube.
- Atencion al cliente multilingue: el soporte de ocho idiomas y la plantilla de chat permiten atender consultas en castellano, frances, italiano, portugues, chino, arabe y ruso desde un unico despliegue pequeno.
- Prototipado de pipelines de generacion de texto en CI: la carga rapida y el footprint reducido hacen viable levantar el modelo en runners con GPU para pruebas de regresion de prompts.
- Evaluacion de tecnicas de cuantizacion extrema: util como referencia reproducible para comparar TCQ `3inst` frente a otras cuantizaciones a 3-4 bpw sobre una misma base, usando la perplejidad de WikiText-2 como metrica.
- Despliegue en entornos con VRAM compartida: al mantener los pesos comprimidos en memoria y decodificarlos al vuelo, deja mas VRAM libre para el KV cache o para modelos auxiliares en la misma tarjeta.
- Experimentos de contexto largo: activando el KV cache E8 (`e8_relaxed:2` o `:1`) se reduce el coste del cache hasta 4x, lo que permite ventanas mas largas con el mismo presupuesto de memoria.

## Benchmarks y rendimiento

| Benchmark | Metrica | GLQ 3bpw | bf16 (base) |
|---|---|---|---|
| wikitext2_ppl | perplejidad (n=128) | 9,5901 | 9,1071 |

Mediciones de una sola ejecucion; segun la propia model card, los resultados con n pequeno son estimaciones ruidosas. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas agente.

## Requisitos de hardware

- VRAM estimada: 1,6 GB para los pesos en disco y en memoria; a ello hay que sumar el KV cache, que depende de la longitud de contexto (no se proporciona el valor exacto de VRAM en inferencia).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el modelo es lo bastante pequeno para tarjetas de 6-8 GB, y tambien se puede ejecutar en A100, H100 o RTX 4090 con holgura.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6 GB o mas de VRAM, siempre que se use `dtype="bfloat16"` y una longitud de contexto moderada.
- Opciones de despliegue: vLLM (recomendado por el autor, con `quantization="glq"`) y Transformers mediante el plugin `glq.hf_integration`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Requiere `glq >= 0.7.0`, porque el checkpoint guarda el trellis en el layout de fragmento MMA que consumen los kernels CUDA 3INST.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de ejecucion: al lanzar vLLM como script de Python es obligatorio el guard `if __name__ == "__main__":`, ya que vLLM cambia al metodo de arranque `spawn` tras inicializar CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B-trellis-3inst-3bpw | 792M en metadatos del checkpoint (base 3B) | no disponible | GLQ 3,0 bpw + KV E8 opcional | Apache 2.0 | Hugging Face, repo de 1,6 GB |
| HuggingFaceTB/SmolLM3-3B (base) | 3B | no disponible | bf16/fp16 | Apache 2.0 | Hugging Face, oficial |
| Qt-SmolLM3-3B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Llama-3.2-3B | 3B | no disponible | bf16 y GGUF de terceros | Llama 3.2 Community License | Hugging Face, oficial |

Solo se dispone de datos verificables para las dos primeras filas: este checkpoint frente a su base oficial. No hay en la informacion proporcionada resultados de benchmarks comparativos con otras cuantizaciones del mismo modelo ni con modelos de 3B de otros autores.

## Limitaciones y advertencias

- Los beneficios de GLQ estan documentados para el rango de 2-4 bpw; fuera de ese rango el autor recomienda otras aproximaciones, y en este checkpoint concreto no hay evaluacion de tareas mas alla de la perplejidad.
- La perplejidad medida (9,5901 frente a 9,1071 en bf16) indica una degradacion no nula; el impacto en tareas de codigo, matematicas o razonamiento no esta medido.
- Las cifras de benchmark proceden de una sola ejecucion con n=128, por lo que su variabilidad es alta.
- El checkpoint es de un autor individual (xv0y5ncu), con 42 descargas y 0 likes; no hay validacion independiente de la calidad ni del procedimiento de cuantizacion.
- Dependencia fuerte de software: requiere `glq >= 0.7.0` y kernels CUDA; sin ellos el checkpoint no es utilizable, y no hay ruta CPU ni GGUF.
- El KV cache E8 se describe como aproximadamente equivalente a nivel de bits en 4 bits, pero es una opcion experimental activada por variables de entorno, con riesgo de regresiones no documentadas.
- Riesgo de alucinacion y sesgos inherentes a SmolLM3-3B: la informacion proporcionada no incluye evaluaciones de sesgo ni de seguridad del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias `glq` antes de desplegar en produccion.
- No hay datos publicados sobre longitud de contexto efectiva tras la cuantizacion, rendimiento bajo carga concurrente ni estabilidad en servido prolongado.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/xv0y5ncu/SmolLM3-3B-trellis-3inst-3bpw
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repositorio de GLQ: https://github.com/cnygaard/glq
- Articulo de QTIP (referencia TCQ): https://arxiv.org/abs/2406.11235
