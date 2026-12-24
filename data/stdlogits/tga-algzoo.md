# stdlogits/tga-algzoo

## Resumen

El repositorio `stdlogits/tga-algzoo` reúne un conjunto de 116 modelos pequenos entrenados especificamente para investigacion en interpretabilidad mecanica y razonamiento algoritmico. Son los gemelos ("twins") de ancho alineado de los modelos que el Alignment Research Center (ARC) publica en su AlgZoo, una coleccion de redes diminutas que resuelven tareas algoritmicas como `2nd_argmax`, `argmedian`, `median` y `longest_cycle` sobre un grid de tamano de capa oculta (`h`) por longitud de secuencia (`n`).

Los gemelos emplean dos arquitecturas: **bTGA** (Bilinear Triply Gated Attention), usada para `longest_cycle`, y **hybrid** (bGDN en la capa 0 mas bTGA causal NoPE en la capa 1), usada para las familias de RNN de ARC (`2nd_argmax`, `argmedian`, `median`). Cada celda del grid se entrena con 5 semillas y se publica la mejor, junto con listados desensamblados `etaoin` en su marco canonico exacto y su version simplificada mecanicamente, ademas de circuitos por unidad (`k -> q -> ov -> mlp`).

Su relevancia radica en que las no linealidades, normalizaciones y puertas actuan canal a canal, de modo que las unidades Q, K, OV, MLP SwiGLU y los controles `alpha`/`beta` de bGDN viven en una base privilegiada. Esto permite simplificar el modelo preservando fidelidad (>= 98,5 % de acuerdo sobre entradas de calibracion, KL medio <= 0,05 nats) y trazar circuitos atribuidos directamente sobre el listado simplificado, algo poco habitual en arquitecturas con atencion estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bTGA (Bilinear Triply Gated Attention) o hibrida bGDN + bTGA causal NoPE |
| Parametros totales | Entre 148 y ~305 parametros por celda segun `d_model` (h) y `n` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Igual a `n` del grid; valores observados: 2, 3, 4, 5, 6, 8, 10 |
| Tipos de cuantizacion | No disponible (los modelos son float32; el listado reconstruye los pesos a precision float32) |
| Idiomas soportados | No disponible (tareas simbolicas, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria PyTorch); listados `.etaoin` (canonico y simplificado) y `circuit.json` |

**Notas de estructura del grid:** `d_model = h`, `mlp_dim = 2h`, `n_heads = 2` para `h` par y `>= 4`, y `n_heads = 1` en caso contrario. Cada celda se publica con 5 semillas y el gemelo seleccionado es la de mayor exactitud (o menor RMSE en `median`). El repo pesa ~1,3 GB en total.

## Arquitectura y entrenamiento

En **bTGA**, las queries y las keys pasan por SiLU y RMSNorm antes de aplicarse una matriz de enrutamiento bilinear por cabeza `B_h` que mezcla Q sobre K; una puerta sigmoidal de salida multiplica la salida de valor de cada cabeza. En **bGDN** (Gated DeltaNet con autovalores negativos), una convolucion depthwise con SiLU y Q/K normalizadas en L2 alimentan una recurrencia de Gated DeltaNet, tambien con enrutamiento `B_h`. La atencion en la capa 1 de los gemelos hibridos es causal y sin codificacion posicional (NoPE), y la lectura se realiza en el ultimo token, imitando a los modelos de ARC.

Cada gemelo se entrena sobre 20,5 M de secuencias (10.000 pasos x 2.048 de batch), frente a las 2^30 secuencias que utilizan los modelos de ARC; el entrenamiento no esta igualado en datos. Las mejoras reportadas en la model card: en todas las celdas de `2nd_argmax` (56/56), `argmedian` (20/20) y `longest_cycle` (20/20) el gemelo iguala o supera a ARC; en `median` ocurre en 13/20. La proporcion mediana de unidades simplificadas respecto al total es del 90 % en `2nd_argmax`, `longest_cycle` y `argmedian`, y del 86 % en `median`.

La simplificacion usa poda determinista por orden RelP, snapping, fusion de cabezas y unidades, reencuadre canonico de slots y redondeo, con umbral de fidelidad por defecto: >= 98,5 % de acuerdo, KL medio <= 0,05 nats y cola del peor 1 % <= 0,25 nats. El circuito por unidad se traza con atribucion RelP de una sola pasada estilo `neuron-lens`: escrituras directas al residual (`w_write · w_read` ponderadas por gradientes de preactivacion), enrutamiento bilinear `K -> Q` (`B_h`) y cuotas de enrutamiento de primer orden `Q / alpha / beta -> OV` dentro de la cabeza.

## Capacidades

- Ejecucion exacta de tareas algoritmicas discretas: `2nd_argmax` (segundo mayor argumento), `argmedian`, `median` y `longest_cycle` (longitud del ciclo mas largo).
- Razonamiento simbolico de secuencia fija: los modelos operan sobre ventanas de longitud `n` exactamente conocida, no sobre texto libre.
- Interoperabilidad con listados `.etaoin`: cada seed trae su desensamblado canonico (que reconstruye los pesos a redondeo float32) y su version simplificada con comentarios de escritores y lectores por slot.
- Trazabilidad de circuitos: `circuit.json` y `circuit.png` contienen la atribucion por unidad, con activacion media por grupo de tokens y por respuesta de la red.
- Inspeccion de la base privilegiada: Q, K, OV, MLP SwiGLU y controles `alpha`/`beta` de bGDN quedan accesibles como unidades individuales.
- No dispone de tool calling, funcion calling, modo thinking, vision, audio ni procesamiento de lenguaje natural.

## Casos de uso

- **Investigacion en interpretabilidad mecanica de atencion con puertas**: el modelo permite estudiar como el enrutamiento bilinear `B_h` (K -> Q) contribuye a la prediccion, porque las unidades Q y K quedan aisladas y su atribucion se calcula de forma cerrada sobre el listado simplificado.
- **Trazado automatico de circuitos en modelos pequenos**: sirve como banco de pruebas para validar metodologias tipo `neuron-lens` o atribucion RelP, con fidelidad medida (>= 98,5 % de acuerdo, KL <= 0,05 nats) y sin necesidad de infraestructura GPU intensiva.
- **Estudio comparativo de recurrencias bGDN frente a atencion NoPE**: los gemelos hibridos (bGDN + bTGA) permiten aislar el efecto de la recurrencia en las tareas de ARC frente a la atencion pura, manteniendo identica anchura `d_model = h` y `mlp_dim = 2h`.
- **Analisis de escalado por celda del grid**: con 56 celdas en `2nd_argmax` y 20 en cada una de las otras tareas, se puede trazar la curva exactitud vs. `h` y `n` (por ejemplo, `h=2, n=2` da 100,0 % y `h=2, n=10` cae al 29,4 %), lo que permite estudiar transiciones de fase del aprendizaje algoritmico.
- **Auditoria de la base privilegiada tras simplificacion**: el listado simplificado (86-90 % mediano de unidades conservadas) permite verificar que las operaciones aprendidas coinciden con el algoritmo nominativo de ARC antes de extraer conclusiones.
- **Validacion de pipelines de desensamblado**: el par `model.etaoin` / `simplified.etaoin` sirve como test de regresion para herramientas propias de desensamblado o de poda, dado que el listado canonico reconstruye los pesos a error de redondeo float32.
- **Monitorizacion de la variabilidad entre semillas**: con 5 semillas por celda se publican rangos como 96,6 %–99,8 % en `zoo_2nd_argmax_h2_n3`, utiles para estudiar la reproducibilidad del entrenamiento en regimenes de datos no igualados.

## Benchmarks y rendimiento

Los resultados disponibles en la model card se refieren solo a las tareas de ARC y comparan el gemelo (mejor semilla) con el modelo de ARC. Se muestran celdas representativas; los valores de ARC se leen de las etiquetas de sus graficos (redondeados como aparecen) y el entrenamiento no esta igualado en datos (20,5 M frente a 2^30 secuencias).

| Celda | Tarea | d_model | n | Params gemelo | Gemelo (mejor seed) | Rango de semillas | ARC | Unidades simplificadas |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `zoo_2nd_argmax_h2_n2` | 2nd_argmax | 2 | 2 | 148 | 100,0 % (seed 1) | 100,0 %–100,0 % | 100,0 % | 4 de 20 |
| `zoo_2nd_argmax_h2_n3` | 2nd_argmax | 2 | 3 | 150 | 99,8 % (seed 4) | 96,6 %–99,8 % | 41,0 % | 18 de 20 |
| `zoo_2nd_argmax_h2_n4` | 2nd_argmax | 2 | 4 | 152 | 80,3 % (seed 2) | 48,3 %–80,3 % | 32,8 % | 18 de 20 |
| `zoo_2nd_argmax_h2_n5` | 2nd_argmax | 2 | 5 | 154 | 55,9 % (seed 0) | 38,5 %–55,9 % | 30,6 % | 19 de 20 |
| `zoo_2nd_argmax_h2_n6` | 2nd_argmax | 2 | 6 | 156 | 44,7 % (seed 4) | 32,2 %–44,7 % | 26,9 % | 19 de 20 |
| `zoo_2nd_argmax_h2_n8` | 2nd_argmax | 2 | 8 | 160 | 30,4 % (seed 4) | 24,2 %–30,4 % | 21,4 % | 20 de 20 |
| `zoo_2nd_argmax_h2_n10` | 2nd_argmax | 2 | 10 | 164 | 29,4 % (seed 4) | 19,2 %–29,4 % | 20,2 % | 20 de 20 |
| `zoo_2nd_argmax_h3_n2` | 2nd_argmax | 3 | 2 | 293 | 100,0 % (seed 1) | 100,0 %–100,0 % | 100,0 % | 4 de 30 |
| `zoo_2nd_argmax_h3_n3` | 2nd_argmax | 3 | 3 | 296 | 100,0 % (seed 1) | 99,8 %–100,0 % | 90,8 % | 19 de 30 |
| `zoo_2nd_argmax_h3_n4` | 2nd_argmax | 3 | 4 | 299 | 98,6 % (seed 4) | 93,3 %–98,6 % | 43,3 % | 27 de 30 |
| `zoo_2nd_argmax_h3_n5` | 2nd_argmax | 3 | 5 | 302 | 87,3 % (seed 4) | 58,7 %–87,3 % | 37,5 % | 32 de 30 |
| `zoo_2nd_argmax_h3_n6` | 2nd_argmax | 3 | 6 | 305 | 61,2 % (seed 0) | 49,3 %–61,2 % | 34,1 % | 31 de 30 |

Resumen agregado del repositorio:

| Tarea | Arquitectura | Celdas | Gemelo >= ARC | Mediana de unidades simplificadas |
|---|---|---:|---:|---:|
| `2nd_argmax` | hybrid | 56 | 56 / 56 | 90 % |
| `argmedian` | hybrid | 20 | 20 / 20 | 90 % |
| `median` | hybrid | 20 | 13 / 20 | 86 % |
| `longest_cycle` | btga | 20 | 20 / 20 | 90 % |

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible, y no tendria sentido medirlos: los modelos son de escala simbolica, con 148-305 parametros.

## Requisitos de hardware

- **VRAM para inferencia**: practicamente despreciable. Con 148-305 parametros por modelo y float32, cada seed ocupa del orden de kilobytes; el peso del repo (~1,3 GB) se debe al conjunto de 116 modelos, sus multiples semillas, listados y figuras.
- **GPU recomendadas**: no requiere GPU. Cualquier CPU moderna evalua un modelo de este tamano en microsegundos por lote; incluso un portatil sin aceleracion es suficiente.
- **GPU de consumo**: caben en cualquier tarjeta consumer, incluida una GTX 1050 o una iGPU. No se justifica el uso de A100, H100 ni RTX 4090 salvo para reentrenar el grid completo (10.000 pasos x 2.048 secuencias por seed y celda).
- **Opciones de despliegue**: PyTorch a secas es la via natural. No tiene sentido usar vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es un LLM y no dispone de tokenizador ni de interfaz conversacional. El codigo de referencia esta en el repo `stdlogits/tga-algzoo-experiment`.
- **Latencia y throughput**: no se publican cifras. Dado el tamano, la latencia dependera del overhed de frameworks, no de la inferencia en si; para atribucion de circuitos, el coste dominante es el analisis (RelP y trazado), no la pasada hacia delante.

## Comparativa con modelos similares

| Modelo | Params por modelo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `stdlogits/tga-algzoo` (gemelos bTGA / hybrid) | 148-305 | n de 2 a 10 | Iguala o supera a ARC en 109 de 116 celdas | MIT | Repo de HF y codigo en GitHub |
| ARC AlgZoo (ReLU RNN y transformers de 2 capas attention-only) | Escala comparable, no detallada | Mismo grid h x n | Referencia comparable al gemelo (ver tabla) | No disponible en la informacion | GitHub de ARC |
| Modelos LLM pequenos de proposito general (p. ej., 70M-1B) | 10^8-10^9 | 2K-8K tokens | No aplica: tareas distintas | Variable | Variable |

La comparacion relevante es frente a ARC AlgZoo: mismo grid, misma tarea y lectura en el ultimo token. La diferencia estructural es la arquitectura: ARC usa RNN con ReLU en tres tareas y un transformer attention-only de dos capas en `longest_cycle`, mientras que este repo usa bGDN + bTGA o bTGA pura, con puertas canal a canal que habilitan la base privilegiada. Ademas, el gemelo ve 20,5 M de secuencias frente a 2^30 de ARC, lo que convierte la igualdad o superioridad reportada en un resultado notable. No hay otras alternativas de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- **Alcance extremadamente reducido**: los modelos solo resuelven cuatro tareas algoritmicas sobre entradas de longitud exactamente igual a `n`. No generalizan a longitudes no vistas, no procesan texto ni admiten prompts en lenguaje natural.
- **Tamano simbolico**: con 148-305 parametros, un modelo de este tipo no es un asistente; cualquier uso fuera de interpretabilidad o docencia seria un mal uso.
- **Entrenamiento no igualado en datos**: los gemelos ven 20,5 M de secuencias frente a 2^30 de ARC, por lo que las comparaciones no son estrictamente de presupuesto equivalente pese a que la model card las presenta como favorables.
- **Valores de ARC aproximados**: segun la propia model card, los numeros de ARC se leen de las etiquetas de los graficos de su repositorio y se redondean como aparecen, lo que introduce margen de error en la tabla comparativa.
- **Variabilidad entre semillas no trivial**: rangos como 48,3 %–80,3 % (`h=2, n=4`) o 193 %–44,7 % en celdas mayores indican que la metrica del mejor seed sobrestima el comportamiento tipico; en tareas de `median` solo 13 de 20 celdas igualan a ARC.
- **Dependencia del listado simplificado**: las unidades conservadas superan en ocasiones el 100 % del total listado (`h=3, n=5` reporta 32 de 30), lo que refleja el criterio de conteo y no una tasa de compresion neta; conviene revisar la metodologia antes de citar esas cifras.
- **Licencia MIT**: sin restricciones de uso comercial, pero los modelos no tienen un caso de uso comercial realista; la atribucion al autor original es recomendable.
- **Sin informacion sobre sesgos**: al no operar sobre lenguaje natural, los sesgos sociales tipicos no son el riesgo principal; el principal riesgo es interpretar mal la fidelidad de la simplificacion o extrapolar capacidades que el modelo no tiene.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/tga-algzoo
- Codigo del experimento: https://github.com/stdlogits/tga-algzoo-experiment
- Documentacion del formato echosine: https://github.com/stdlogits/tga-algzoo-experiment/blob/main/docs/etaoin.md
- AlgZoo de ARC: https://github.com/alignment-research-center/alg-zoo
