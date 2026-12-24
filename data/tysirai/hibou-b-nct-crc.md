# tysirai/Hibou-B-NCT-CRC

## Resumen

Hibou-B-NCT-CRC es un clasificador multclase de imagenes histopatologicas de cancer colorrectal publicado por TysirAI sobre el backbone Hibou-B, un ViT-B/16 fundacional de patologia desarrollado por HistAI (paper de Nechaev et al., arXiv:2406.05074). El modelo resuelve la tarea `medical/classification/multiclass` sobre parches de tejido de NCT-CRC-HE, discriminando entre las nueve clases de tejido del conjunto (tejido adiposo, fondo, debris, linfocitos, moco, musculo liso, epitelio normal, estroma y tumor).

Tecnicamente no es un modelo entrenado de cero: combina el encoder Hibou-B congelado (`histai/hibou-b`, commit `7fdc8cce`) con una cabeza lineal de regresion logistica ajustada mediante el recetario `probe/1` de TysirAI sobre los 100.000 parches de NCT-CRC-HE-100K, con `C = 0.1` elegido por balanced accuracy en un holdout del 10 %. Es relevante porque despliega un flujo de evaluacion reproducible (protocolo `histo/crc@v1`, board `2026.2`) con pesos bajo Apache-2.0 y datos de entrenamiento CC-BY-4.0, lo que facilita comparar clasificadores de patologia colorrectal en igualdad de condiciones.

El paquete se distribuye como modelo `hosted` de la libreria `tysirai` con interfaz de entrada `image` y salidas `cls:logits`, `cls:probs` y `cls:label`. El repositorio de Hugging Face ocupa 0,0 GB porque solo aloja la cabeza lineal; el encoder se carga en tiempo de ejecucion desde su propio repositorio con verificacion SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (Hibou-B, encoder congelado) + cabeza lineal de regresion logistica multiclase (9 clases) |
| Parametros totales | no disponible (no se declara el recuento; el encoder ViT-B/16 de referencia ronda los 86 M, dato no confirmado en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision sobre parches de imagen; no se declara tamano de parche ni resolucion) |
| Tipos de cuantizacion | no disponible; la model card menciona ejecucion en float16 con autocast y float32 en CPU |
| Idiomas soportados | no disponible (no aplica a una tarea de clasificacion de imagenes) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors (cabeza lineal en el repo; encoder externo `model.safetensors` de `histai/hibou-b`) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de *linear probing* sobre un transformer de vision: el encoder Hibou-B (ViT-B/16) procesa cada parche histopatologico y produce un vector de caracteristicas estandarizado que alimenta una regresion logistica multiclase implementada con scikit-learn. La estandarizacion de caracteristicas esta plegada dentro de la propia cabeza. El encoder permanece congelado durante todo el ajuste; solo se entrena la cabeza lineal.

El entrenamiento de la cabeza usa los 100.000 parches de NCT-CRC-HE-100K, con la hiperparametro `C = 0.1` seleccionada por balanced accuracy sobre un holdout del 10 % de ese conjunto. El modelo base Hibou-B fue preentrenado por HistAI sobre laminas histopatologicas no divulgadas (*undisclosed pretraining slides*). No se reporta en la informacion disponible el numero de tokens, la composicion del dataset de preentrenamiento ni si hubo etapas de RLHF o DPO, algo esperable dado que no es un modelo generativo de lenguaje.

Como innovacion practica destacable, el paquete incluye una verificacion de integridad del encoder externo mediante SHA-256 sobre el commit `7fdc8cce365ebfd9e7e60ee6ee9a8d4d59388f3c`, y un conjunto de fidelidad (`fidelity`) que fija tolerancias numericas para las salidas (`cls:logits` atol 0.05, rtol 0; `cls:probs` atol 0.01, rtol 0), lo que permite comprobar reproducibilidad de la inferencia.

## Capacidades

- Clasificacion multclase de parches histopatologicos de cancer colorrectal en nueve clases de tejido.
- Inferencia por lotes: la salida `cls:logits` tiene forma `(B, C)`, con `B` tamano de lote y `C` numero de clases.
- Salidas opcionales de probabilidad normalizada (`cls:probs`) y etiqueta predicha (`cls:label`, int64).
- Encapsulamiento en un grafo `tysirai` con slots tipados de entrada (`images`, tipo `image`) y salida, lo que facilita su integracion en pipelines.
- Ejecucion en GPU o CPU; en CPU debe forzarse `dtype` float32 en el nodo `enc`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision puro.

## Casos de uso

- Clasificacion automatica de parches de tejido en investigacion oncolo­gica: dado un conjunto de parches de una lamina, el modelo devuelve probabilidades por clase de tejido, lo que permite cuantificar la proporcion de tumor, estroma o linfocitos en una muestra sin anotacion manual.
- Construccion de mapas de tejido sobre laminas completas: aplicando el modelo parche a parche sobre una WSI se obtienen mapas de calor con la clase dominante en cada region, utiles para seleccionar areas de interes (por ejemplo, regiones tumorales) antes de revision manual.
- Benchmarking reproducible de clasificadores de patologia colorrectal: el protocolo `histo/crc@v1` y el board `2026.2` fijan metricas (accuracy, balanced accuracy, F1 macro) sobre CRC-VAL-HE-7K, de modo que un equipo puede situar su propia variante del encoder o de la cabeza en la misma tabla.
- Filtrado previo de conjuntos de datos histologicos: el clasificador puede servir para descartar parches de fondo o debris y quedarse solo con parches informativos en fases de curaduria de datos, reduciendo el coste de anotacion.
- Docencia y validacion de pipelines: al separar explicitamente encoder congelado y cabeza lineal, resulta util como ejemplo de referencia de *feature extraction* + *linear probing* en patologia digital.
- Integracion en herramientas de soporte a la investigacion traslacional: como API de inferencia dentro de un flujo que ya use la libreria `tysirai`, permite obtener `cls:probs` de forma consistente y verificable numericamente contra el conjunto de fidelidad.
- Deteccion de desviaciones de dominio en datos de otro centro: comparando la distribucion de probabilidades frente a los valores de referencia del protocolo `histo/crc@v1` se puede detectar deriva de dominio entre laboratorios.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre el split de test de CRC-VAL-HE-7K, protocolo `histo/crc@v1`, board `TysirAI histo-crc board 2026.2`, ejecucion `2e340f93f8b5be43`:

| Metrica | Valor | Verificado |
|---|---|---|
| Accuracy | 95,11 | no |
| Balanced accuracy | 93,69 | no |
| F1 macro | 93,46 | no |

Los mismos valores aparecen promediados para `histo/crc@v1 average` (revision `2026.2`): accuracy 95,11; balanced accuracy 93,69; F1 macro 93,46. La model card redondea en el texto a 0,951 de accuracy, 0,937 de balanced accuracy y 0,935 de F1 macro, e indica un intervalo del 95 % para balanced accuracy de 0,930 a 0,943.

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos sobre el mismo conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; al apoyarse en un ViT-B/16 con lote de parches, el consumo dependera del tamano de lote y de la resolucion de entrada, datos que no se declaran. El repositorio ocupa 0,0 GB porque solo contiene la cabeza lineal.
- GPU recomendadas: no se especifican. La model card indica que el modelo esta pensado para GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por arquitectura ViT-B/16 cabria esperar que funciones en tarjetas de consumo recientes, pero no hay datos publicados que lo respalden.
- Comportamiento en CPU: la model card advierte que, en CPU, el autocast a float16 fue unas diez veces mas lento que float32 (timm ViT-B/16, torch 2.15) y que los kernels de CPU de precision reducida de torch han provocado fallos por instruccion ilegal en algunas CPU (#403). En CPU debe configurarse el nodo `enc` con `dtype` float32.
- Opciones de despliegue: cargador de la libreria `tysirai` (`tysirai.load("hf://tysirai/Hibou-B-NCT-CRC@v1")`), con el encoder descargado desde `histai/hibou-b` en el commit fijado. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han facilitado en la informacion disponible datos comparativos de otros clasificadores de tejido colorrectal (parametros, contexto, rendimiento, licencia) frente a Hibou-B-NCT-CRC. La unica referencia interna es el propio board `TysirAI histo-crc board 2026.2`, que recoge la ejecucion `2e340f93f8b5be43`, sin listar el resto de entradas en los datos disponibles.

| Modelo | Parametros | Contexto | Accuracy (CRC-VAL-HE-7K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hibou-B-NCT-CRC (TysirAI) | no disponible | no aplica | 95,11 (no verificado) | Apache-2.0 (pesos y codigo), CC-BY-4.0 (datos) | Hub de Hugging Face, encoder externo con acceso restringido |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion; la propia model card indica que no es apto para diagnostico clinico.
- Los resultados de los benchmarks estan declarados por el autor y marcados como no verificados; conviene reproducirlos antes de usarlos como referencia en produccion.
- Solo clasifica parches de tejido de cancer colorrectal en las nueve clases de NCT-CRC-HE; no es un modelo generalista de imagen ni de texto.
- No hay informacion sobre sesgos del conjunto de entrenamiento ni sobre el dominio de las laminas de preentrenamiento (no divulgadas), lo que limita la evaluacion de generalizacion a otros centros o tecnicas de tincion.
- El head se ajusto sobre 100.000 parches con un holdout del 10 %; la eleccion de `C = 0.1` por balanced accuracy en ese holdout implica que el hiperparametro optimiza la metrica balanceada, no accuracy ni F1 macro.
- El encoder no esta alojado en el repo del modelo: `histai/hibou-b` es un repositorio con acceso restringido, requiere aceptar sus terminos en el Hub y configurar un token de Hugging Face. Sin ese acceso, el modelo no se puede cargar.
- En CPU hay riesgo de fallo por instruccion ilegal con kernels de precision reducida (#403) y degradacion severa con autocast float16; obligado usar float32.
- Las tolerancias del conjunto de fidelidad (`cls:logits` atol 0.05; `cls:probs` atol 0.01) permiten pequenas diferencias numericas entre entornos; no asumir igualdad bit a bit.
- Restricciones de licencia: codigo y pesos Apache-2.0; los datos de entrenamiento (NCT-CRC-HE-Cls v1 y el preentrenamiento de Hibou-B) se declaran CC-BY-4.0 o no divulgados, segun el caso; revisar atribucion si se redistribuyen derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Hibou-B-NCT-CRC
- Encoder Hibou-B: https://huggingface.co/histai/hibou-b
- Pesos del encoder (commit fijado): https://huggingface.co/histai/hibou-b/resolve/7fdc8cce365ebfd9e7e60ee6ee9a8d4d59388f3c/model.safetensors
- Paper: Nechaev et al., Hibou: A Family of Foundational Vision Transformers for Pathology, arXiv:2406.05074 — https://arxiv.org/abs/2406.05074
- Codigo original: https://github.com/HistAI/hibou
- Dataset de resultados del board: https://huggingface.co/datasets/tysirai/Histopathology-CRC-Leaderboard-results/tree/2026.2
- Dataset de clasificacion NCT-CRC-HE: https://huggingface.co/datasets/tysirai/NCT-CRC-HE-Cls
