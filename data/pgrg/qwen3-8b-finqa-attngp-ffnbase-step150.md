# PGRG/Qwen3-8B-FinQA-AttnGp-FFNBase-step150

## Resumen

Qwen3-8B-FinQA-AttnGp-FFNBase-step150 es un checkpoint de analisis publicado por el usuario PGRG que combina tensores BF16 de dos modelos distintos: las proyecciones de atencion (Q, K, V, O y las normas de Q/K) provienen del checkpoint afinado PGRG/Qwen3-8B-FinQA-Gp-step150 (commit `53f45d65`), mientras que las proyecciones FFN (gate, up y down) y el resto de parametros (embeddings, layer norms, LM head, tokenizer y configuracion) se copian literalmente de Qwen/Qwen3-8B (commit `b968826d`).

No es un modelo entrenado de forma independiente: el autor indica explicitamente que se ensamblo copiando tensores completos y que su proposito es el estudio de atribucion de modulos (que parte de la red —atencion o FFN— es responsable de la mejora introducida por el ajuste fino FinQA). Por tanto, su interes es metodologico y de investigacion, no de despliegue en produccion. El repo ocupa 16,4 GB en safetensors BF16 y tiene 8.190.735.360 parametros.

Al estar construido sobre Qwen3-8B, hereda la arquitectura transformer densa de esa familia, con licencia Apache 2.0 y compatibilidad con `transformers` y `text-generation-inference`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (heredados de Qwen3-8B, no declarados en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El checkpoint es un ensamblaje quirurgico de tensores, no un entrenamiento. Las capas de atencion (proyecciones Q, K, V y O, junto con las normas de Q y K) se copian integras desde `PGRG/Qwen3-8B-FinQA-Gp-step150` en el commit `53f45d655bd485df339ccc3d3926b7267f4229d1`. Las proyecciones FFN (gate, up y down) se copian integras desde el Qwen3-8B original en el commit `b968826d9c46dd6066d109eabc6255188de91218`. Los embeddings, layer norms, LM head, tokenizer y `config.json` tambien proceden de Qwen3-8B en ese mismo commit.

No se ha realizado ningun tipo de RLHF, DPO ni ajuste posterior sobre este ensamblaje: el impacto de la sustitucion de modulos se limita a la diferencia entre las atenciones del checkpoint afinado en FinQA y las del modelo base. La tecnica subyacente es un experimento de atribucion por bloques (estilo intercambio de modulos o *module swapping*), habitual en estudios de mecanistica interpretativa para aislar donde reside una capacidad adquirida durante el ajuste fino. No se documentan cambios en atencion lineal, decodificacion especulativa ni otras innovaciones arquitectonicas.

## Capacidades

- Generacion de texto y conversacion en el mismo formato que Qwen3-8B (pipeline `text-generation`, `conversational`).
- Hereda el tokenizer y la configuracion del Qwen3-8B original, por lo que el formato de chat y el prompt del modelo base deberian seguir siendo aplicables.
- Razonamiento de multiples pasos y modo de pensamiento solo en la medida en que lo provea la configuracion heredada de Qwen3-8B; no se documenta en esta ficha si el checkpoint afinado anula o conserva dichas capacidades.
- Soporte de tool calling y function calling no verificado en este checkpoint; depende del comportamiento de la atencion sustituida.
- Capacidades multilingues no declaradas en la informacion disponible.
- Capacidades de vision o audio: no disponibles (Qwen3-8B es un modelo de texto).
- Capacidad distintiva: aislamiento de la contribucion de las capas de atencion frente a las FFN para estudios de atribucion.

## Casos de uso

- Estudio de atribucion de modulos: comparar las salidas de este checkpoint con las de Qwen3-8B y con `PGRG/Qwen3-8B-FinQA-Gp-step150` sobre el mismo conjunto de evaluacion permite medir cuanto de la mejora FinQA proviene de la atencion y cuanto de la FFN.
- Analisis de mecanistica interpretativa: al mantener las FFN intactas del modelo base, es posible examinar como las representaciones intermedias difieren unicamente por las proyecciones Q/K/V/O.
- Validacion de metodologias de intercambio de tensores: sirve como caso controlado para comprobar que la carga de pesos hifenados con `transformers` reproduce el comportamiento esperado.
- Reproduccion de experimentos de ablation: combinado con el checkpoint inverso (FFN afinada + atencion base), permite construir tablas de doble disociacion.
- Investigacion academica sobre ajuste fino en tareas financieras (FinQA): permite entender si la mejora se concentra en la mezcla de contexto (atencion) o en la transformacion no lineal (FFN).
- Referencia negativa en pipelines de evaluacion: util como control para detectar si un benchmark mide realmente lo que se pretende al comparar checkpoints parcialmente modificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~16,4 GB de pesos (coincide con el tamano del repo), mas overhead de KV cache y activaciones; en la practica se recomienda al menos 24 GB para contexto moderado.
- En cuantizacion de 8 bits: ~8-9 GB de pesos; en 4 bits: ~4,5-5 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 6000 Ada; en consumer, RTX 4090 (24 GB) permite BF16 con contexto corto y RTX 3090/4080 con cuantizacion.
- Cabe en consumer GPU: si, en GPUs de 16-24 GB con cuantizacion o en 24 GB en BF16 con contexto reducido.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`); vLLM, llama.cpp u Ollama no estan verificados para este checkpoint concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-FinQA-AttnGp-FFNBase-step150 | 8,19 B | no disponible | Estudio de atribucion (atencion FinQA + FFN base) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-8B | ~8 B | no disponible en esta ficha | Modelo base generalista | Apache 2.0 | Hugging Face |
| PGRG/Qwen3-8B-FinQA-Gp-step150 | no disponible | no disponible | Checkpoint afinado en FinQA | Apache 2.0 (heredada) | Hugging Face |

El checkpoint analizado se diferencia de Qwen3-8B unicamente en las proyecciones de atencion, y de `PGRG/Qwen3-8B-FinQA-Gp-step150` en las proyecciones FFN; frente a ambos, su valor no es el rendimiento sino la comparabilidad experimental.

## Limitaciones y advertencias

- No ha sido entrenado de forma independiente: es un ensamblaje de tensores y puede presentar comportamiento degradado respecto a ambos modelos fuente, ya que mezcla representaciones entrenadas conjuntamente.
- Riesgo de alucinacion y sesgos: heredados de Qwen3-8B y del checkpoint afinado, sin evaluacion especifica publicada.
- No hay datos de contexto maximo ni de idiomas declarados en la ficha; asumir el contexto de Qwen3-8B es una suposicion no verificada en esta informacion.
- Licencia Apache 2.0 permite uso comercial, pero el checkpoint no esta pensado para produccion y no tiene validacion de calidad.
- Cero descargas y cero likes en el momento de la ficha: sin evidencia externa de funcionamiento ni de reproducibilidad.
- No se publican cuantizaciones, ni resultados de evaluacion, ni instrucciones de carga mas alla de la libreria `transformers`.
- Al mezclar modulos de dos checkpoints, cualquier metrica obtenida debe compararse con los modelos originales en identico pipeline y prompt antes de extraer conclusiones.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-FinQA-AttnGp-FFNBase-step150
- Checkpoint de atencion (FinQA): https://huggingface.co/PGRG/Qwen3-8B-FinQA-Gp-step150/tree/53f45d655bd485df339ccc3d3926b7267f4229d1
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
