# tyzhu/Ouro-2.6B-TOFU-NPO4-seed2

## Resumen

Ouro-2.6B-TOFU-NPO4-seed2 es un checkpoint de investigacion derivado de ByteDance/Ouro-2.6B, un transformer "looped" de 2.668 millones de parametros en el que los pesos se reutilizan a lo largo de varios bucles de computo. El autor (tyzhu) ha aplicado desaprendizaje automatico (*machine unlearning*) sobre el conjunto TOFU (forget10) mediante optimizacion de preferencia negativa (NPO) restringida unicamente al cuarto bucle, con 130 pasos de entrenamiento y semilla 2.

El checkpoint existe para estudiar como se distribuye el olvido en modelos con pesos compartidos entre bucles: el modelo "olvida" en el bucle 4 (conocimiento residual 0.050) mientras los bucles 1 a 3 conservan parte del conocimiento (0.394, 0.272 y 0.124). Es un artefacto de investigacion, no un modelo destinado a despliegue en produccion, y viene acompanado del articulo "Shared Weights, Uneven Forgetting: Unlearning in Looped Language Models" y del repositorio `looped-unlearning`.

Su relevancia es metodologica: demuestra que en arquitecturas con reutilizacion de pesos el olvido no es uniforme entre iteraciones, lo que abre preguntas sobre como auditar y certificar el desaprendizaje en este tipo de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos entre bucles (looped transformer), codigo personalizado de Ouro |
| Parametros totales | 2.667.974.657 (~2.67 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos almacenados en FP32; el script de ejemplo usa bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo base es ByteDance/Ouro-2.6B, un transformer en el que cada bloque (o el conjunto de bloques) se aplica repetidamente en varios bucles de computo antes de producir la salida; el checkpoint permite leer los logits en cada bucle por separado mediante la funcion `readouts` del paquete `looped-unlearning`. Esta comparticion de pesos reduce el numero de parametros unicos respecto a un transformer profundo equivalente, a costa de un grafo de computo iterativo.

El ajuste de desaprendizaje parte de Ouro-2.6B y se entrena sobre el split forget10 de `locuslab/TOFU` (autores ficticios) durante 130 pasos con NPO aplicada solo en el bucle 4 (NPO@4), semilla 2. La metrica reportada es el "conocimiento residual": fraccion de la ventaja del modelo original sobre el modelo retain que permanece en el conjunto forget. Valores menores implican mas olvido, y se considera un bucle "limpiado" cuando la media entre semillas es como maximo 0.10. Los resultados por bucle son 0.394 (bucle 1), 0.272 (bucle 2), 0.124 (bucle 3) y 0.050 (bucle 4). El checkpoint se probo con `transformers==4.57.1`. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base ni la composicion completa de su dataset.

## Capacidades

- Generacion de texto conversacional en ingles con pipeline `text-generation`.
- Lectura de logits intermedios en cada bucle (1 a 4) mediante la API `readouts` del paquete `looped-unlearning`, util para analisis de representaciones por iteracion.
- Evaluacion de propiedades de desaprendizaje: el modelo puede usarse para medir conocimiento residual en el conjunto forget y en el conjunto retain de TOFU.
- No hay datos disponibles sobre tool calling, razonamiento multi-paso, capacidades agenticas, vision o audio.
- Capacidades multilingues: solo ingles declarado.
- No dispone de modo "thinking" ni de etiquetas think documentadas.

## Casos de uso

- Estudio de desaprendizaje en modelos con pesos compartidos: comparar el conocimiento residual por bucle (0.394, 0.272, 0.124, 0.050) frente a los checkpoints hermanos (`NPO4-seed0`, `NPO4-seed1`, `LoopNPO-seed0`, `LoopNPO-seed1`) para medir la variabilidad entre semillas.
- Analisis de representaciones por iteracion: usar `readouts` para inspeccionar como cambian los logits de una misma pregunta a lo largo de los cuatro bucles antes y despues del olvido.
- Reproduccion de resultados academicos: replicar la tabla de conocimiento residual del articulo arXiv:2612.49111 con el mismo codigo y la misma configuracion de 130 pasos.
- Auditoria de metodos de unlearning: servir como linea base para evaluar si una tecnica de olvido distribuida uniformemente entre bucles (`LoopNPO`) supera a la aplicacion selectiva en un solo bucle.
- Investigacion sobre privacidad y derecho al olvido: estudiar hasta que punto un modelo olvida informacion de autores ficticios del dataset TOFU y si esa informacion sigue siendo recuperable desde bucles tempranos.
- Docencia y formacion en IA responsable: ejemplo reproducible y de bajo coste (2.67 mil millones de parametros) para ilustrar las diferencias entre olvido superficial y olvido efectivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El unico dato cuantitativo reportado es la metrica de conocimiento residual por bucle:

| Metrica | Bucle 1 | Bucle 2 | Bucle 3 | Bucle 4 |
|---|---:|---:|---:|---:|
| Conocimiento residual (TOFU forget) | 0.394 | 0.272 | 0.124 | 0.050 |

## Requisitos de hardware

- VRAM estimada: los pesos estan en FP32 (10.7 GB de repositorio), por lo que la carga en FP32 requiere aproximadamente 10.7 GB solo de pesos; en bfloat16 (opcion usada por el script de ejemplo) baja a unos 5.3 GB mas activaciones y cache de atencion.
- Cabe en GPU de consumo: una RTX 4090 (24 GB) o una RTX 3090 (24 GB) pueden cargar el modelo en bfloat16 con margen amplio; una GPU de 8 a 12 GB puede ser insuficiente en FP32.
- GPU recomendadas: A100, H100 o L40S para experimentos con lotes grandes o mediciones sistematicas; RTX 4090 suficiente para evaluacion individual.
- Opciones de despliegue: la model card solo documenta inferencia con `transformers` y `trust_remote_code=True` (probado con `transformers==4.57.1`) y el paquete `looped-unlearning`. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI, y el codigo personalizado reduce la portabilidad.
- Latencia y throughput: no disponibles. El coste computacional incluye cuatro pasadas del bucle sobre los mismos pesos, por lo que es mayor que el de un transformer convencional de igual numero de parametros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-2.6B-TOFU-NPO4-seed2 | 2.668 M | No disponible | Conocimiento residual 0.050 (bucle 4) | Apache 2.0 | Hugging Face, codigo personalizado |
| ByteDance/Ouro-2.6B | 2.668 M | No disponible | No disponible | No disponible | Hugging Face |
| tyzhu/Ouro-2.6B-TOFU-retain90 | 2.668 M | No disponible | Modelo retain de referencia | Apache 2.0 | Hugging Face |
| tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed0 | 2.668 M | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica que los checkpoints no estan destinados a despliegue en produccion.
- El olvido es parcial en los bucles tempranos (conocimiento residual 0.394 en el bucle 1), por lo que el conocimiento supuestamente eliminado puede ser recuperable segun como se lea la salida.
- Solo ingles declarado; no hay evaluacion multilingue.
- Entrenado sobre TOFU, que describe autores ficticios; no hay datos sobre sesgos ni sobre comportamiento fuera del dominio de evaluacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que implica ejecutar codigo del repositorio remoto en la carga del modelo.
- Licencia Apache 2.0 permite uso comercial del codigo y los pesos, pero el modelo base supone restricciones adicionales no detalladas en la informacion disponible.
- Los pesos estan en FP32, lo que duplica el consumo de disco y memoria respecto a un checkpoint en bfloat16.
- No se han publicado resultados de benchmarks estandar, por lo que no puede compararse su calidad generativa general con modelos de tamano similar.

## Enlaces

- Hugging Face: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed2
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B
- Articulo: https://arxiv.org/abs/2612.49111
- Codigo y mediciones: https://github.com/tongyao-zhu/looped-unlearning
- Dataset: https://huggingface.co/datasets/locuslab/TOFU
- Checkpoints hermanos:
  - https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-original
  - https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-retain90
  - https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed0
  - https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed1
  - https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed0
  - https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed1
