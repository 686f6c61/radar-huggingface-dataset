# tysirai/DINOv2-ViT-L-IDRiD-DME

## Resumen

DINOv2-ViT-L-IDRiD-DME es un clasificador multiclase de imagenes de retina para la deteccion del riesgo de edema macular diabetico (DME) en tres grados (0 a 2), publicado por TysirAI bajo el identificador `tysirai/DINOv2-ViT-L-IDRiD-DME`. No entrena un modelo desde cero: combina un encoder ViT-Large de DINOv2 congelado (pesos de `timm/vit_large_patch14_dinov2.lvd142m`, cargados en tiempo de ejecucion desde su repositorio original) con una cabeza lineal de regresion logistica entrenada sobre las 413 imagenes del split oficial de entrenamiento del dataset IDRiD.

El modelo resuelve una tarea muy concreta del ambito oftalmologico: clasificar el riesgo de DME a partir de fotografias del fondo de ojo. Su relevancia practica radica en que usa la representacion visual de DINOv2 sin ajuste fino del encoder, lo que reduce el coste de entrenamiento a un ajuste sobre caracteristicas extraidas y permite reproducir el pipeline con recursos modestos (el autor lo ajusto en una GPU NVIDIA L4).

Los resultados declarados en el split de test de IDRiD son quadratic kappa 0,74, accuracy 78,64 %, balanced accuracy 68,75 % y F1 macro 68,08 %. La licencia es Apache-2.0 en codigo y pesos, pero el autor restringe explicitamente el uso a investigacion y advierte de que no es una herramienta de diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Large de DINOv2 congelado (encoder de caracteristicas) mas cabeza lineal de regresion logistica multiclase |
| Parametros totales | No disponible en la informacion proporcionada (el repo solo aloja la cabeza lineal; el encoder se carga desde `timm/vit_large_patch14_dinov2.lvd142m`) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No aplica (modelo de vision, clasificacion de imagenes) |
| Tipos de cuantizacion | No se documentan cuantizaciones especificas; los pesos se publican en safetensors |
| Idiomas soportados | No disponibles (tarea exclusivamente visual) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: no publicos, IDRiD bajo CC-BY-4.0 |
| Formato de pesos | safetensors; la cabeza se aloja en el repo y el encoder se referencia externamente con verificacion SHA-256 |

## Arquitectura y entrenamiento

El modelo emplea como encoder de caracteristicas el Vision Transformer de DINOv2, referencia `timm/vit_large_patch14_dinov2.lvd142m` en el commit `4741e1cafbf45415e77074bb0cb42dba76c8684a`, cargado a partir de su repositorio original y verificado por SHA-256; sus pesos no se copian al repo. Sobre las caracteristicas extraidas por el encoder congelado se ha ajustado una cabeza de regresion logistica multiclase con scikit-learn, con C = 0,1 (seleccionado entre 1e-05, 0,0001, 0,001, 0,01, 0,1, 1 y 10), normalizacion estandarizada integrada en la cabeza y semilla 0.

El ajuste se realizo sobre las 413 imagenes del split oficial de entrenamiento de `tysirai/IDRiD-Cls@v1`, tarea de clasificacion de riesgo de DME en 3 clases (0 a 2). Como el split oficial no tiene parte de validacion, C se eligio sobre un 10 % de las filas de entrenamiento (41 imagenes), obteniendo quadratic kappa 0,7873. La receta utilizada es `probe/1` (fichero `src/tysirai/packs/retina/recipes/dinov2-vitl-idrid-dme-v1.yaml`). El entrenamiento se ejecuto en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. No se aplican tecnicas de RLHF, DPO ni ajuste fino del encoder.

## Capacidades

- Clasificacion de imagenes de fondo de ojo en tres grados de riesgo de edema macular diabetico (0, 1 y 2).
- Extraccion de caracteristicas visuales densas mediante el encoder DINOv2 ViT-Large (salida `enc:features`).
- Inferencia por lotes: la interfaz declara `images` como entrada de tipo `image` y salidas `cls:logits` (`Tensor(B, C)`), `cls:probs` (`Tensor(B, C)`) y `cls:label` (`Tensor(B) int64`).
- Salida de logits crudos y probabilidades normalizadas para el analisis posterior de umbrales.
- No dispone de tool calling, generacion de texto, razonamiento multiescalon ni capacidades multimodales adicionales.
- No se documenta soporte multilingue ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en cribado de retinopatia diabetica: como apoyo en estudios comparativos sobre fotografias del fondo de ojo, el modelo permite clasificar imagenes en los tres niveles de riesgo de DME usando la representacion de DINOv2 sin necesidad de reentrenar el encoder.
- Evaluacion de pipelines de vision medica: permite comparar una cabeza lineal simple sobre caracteristicas congeladas frente a modelos ajustados de extremo a extremo, sirviendo de linea base reproducible (receta, semilla y entorno documentados).
- Prototipado rapido en hospitales o grupos de investigacion: la congelacion del encoder reduce el coste de entrenamiento a minutos en una GPU L4, por lo que es adecuado para experimentar con nuevos splits o datasets de retina bajo la misma arquitectura.
- Benchmarking en tablas comparativas de retina: los resultados oficiales (quadratic kappa 0,74, accuracy 78,64 %) permiten incorporar el modelo al tablero `Retina-IDRiD-DME-Leaderboard-results` y comparar frente a otras aproximaciones.
- Educacion y formacion tecnica: el ejemplo publicado en la model card (`tysirai.load("hf://tysirai/DINOv2-ViT-L-IDRiD-DME@v1")` sobre una imagen de muestra) sirve para ilustrar el ciclo completo de carga de un modelo hosted con encoder externo verificado.
- Analisis de caracteristicas para estudios de interpretabilidad: al exponer `cls:logits`, `cls:probs` y `cls:label` por lote, el modelo facilita el calculo de curvas ROC, matrices de confusion y analisis de calibracion por clase.
- Validacion de infraestructura de modelos hosted: la carga con verificacion SHA-256 del encoder externo lo convierte en un caso practico para probar flujos de despliegue con dependencias remotas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de IDRiD, protocolo `retina/idrid-dme@v1`:

| Metrica | Valor | Intervalo / nota |
|---|---|---|
| Quadratic kappa | 0,74 | 95 %: 0,605 a 0,845 |
| Accuracy | 78,64 % | — |
| Balanced accuracy | 68,75 % | — |
| F1 macro | 68,08 % | — |

Los mismos valores se reportan para el agregado `retina/idrid-dme@v1 average` en el tablero `Retina-IDRiD-DME-Leaderboard-results` (revision 2026.1, ejecucion `324de2554a8bb8dd`). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor documento el ajuste de la cabeza sobre una GPU NVIDIA L4, y el encoder ViT-Large de DINOv2 se ejecuta en inferencia en configuraciones de GPU con decenas de GB de memoria segun el tamano de lote, aunque la info exacta no consta en la ficha.
- GPU recomendadas: cualquier GPU compatible con PyTorch 2.x; el entorno de entrenamiento documentado usa NVIDIA L4 con CUDA 13.0. No se citan A100, H100 ni RTX 4090 en la informacion disponible.
- Cabeza lineal: el repo contiene unicamente la cabeza, por lo que el coste de memoria del clasificador es despreciable; la mayor parte del uso corresponde al encoder DINOv2.
- Opciones de despliegue: el modelo se publica como `hosted` y se carga mediante la libreria `tysirai` (`tysirai.load("hf://tysirai/DINOv2-ViT-L-IDRiD-DME@v1")`). No se documentan opciones vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tolerancias de fidelidad declaradas: `cls:logits` con atol 0,01 y rtol 0; `cls:probs` con atol 0,001 y rtol 0.

## Comparativa con modelos similares

| Modelo | Tipo | Datos / tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv2-ViT-L-IDRiD-DME (este) | ViT-Large congelado + regresion logistica | IDRiD DME, 3 clases | No aplica | Apache-2.0 (codigo y pesos); datos IDRiD CC-BY-4.0 | Hugging Face (`tysirai`) |
| `timm/vit_large_patch14_dinov2.lvd142m` | Encoder ViT-Large DINOv2 sin cabeza | LVD-142M, caracteristicas generales | No aplica | Apache-2.0 | Hugging Face (`timm`) |
| Otros clasificadores de IDRiD | No disponible | IDRiD DR/DME | No disponible | No disponible | No disponible |

Alternativas de la misma tarea o tamano: no disponible mas alla del propio encoder DINOv2 base, que no resuelve la clasificacion de DME sin una cabeza entrenada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el autor indica explicitamente "Research use only; not for diagnosis". No debe emplearse como herramienta de diagnostico clinico.
- Dataset de entrenamiento muy pequeno (413 imagenes) y sin split de validacion independiente; C se selecciono sobre 41 imagenes, con quadratic kappa 0,7873 en ese subconjunto frente a 0,736 en test.
- Metrica desequilibrada: accuracy 78,64 % frente a balanced accuracy 68,75 % y F1 macro 68,08 %, lo que indica bajo rendimiento relativo en clases minoritarias.
- Alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea con falsos negativos en niveles de riesgo clinicamente relevantes.
- Datos de entrenamiento (`IDRiD`) no publicos: limitan la trazabilidad completa del ajuste.
- La cabeza lineal se publica sin el encoder; el uso requiere descargar `model.safetensors` de `timm/vit_large_patch14_dinov2.lvd142m` en el commit indicado y verificar su SHA-256.
- La receta de ajuste no registra un commit que contenga su codigo, lo que reduce la reproducibilidad exacta.
- Licencias: Apache-2.0 en codigo y pesos, IDRiD bajo CC-BY-4.0; la restriccion de uso "research use only" debe revisarse antes de cualquier integracion en producto.
- Sin resultados de benchmarks verificados por terceros: los datos del model-index aparecen con `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-IDRiD-DME
- Encoder original (DINOv2 ViT-Large en timm): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Pesos del encoder en commit fijo: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m/resolve/4741e1cafbf45415e77074bb0cb42dba76c8684a/model.safetensors
- Codigo original de DINOv2: https://github.com/facebookresearch/dinov2
- Dataset de entrenamiento referenciado: `tysirai/IDRiD-Cls@v1`
- Tablero de resultados: https://huggingface.co/datasets/tysirai/Retina-IDRiD-DME-Leaderboard-results/tree/2026.1
- Receta de ajuste: https://github.com/tysirai/tysirai/blob/3597db0bee40d5711dae50bff8b0a9d1a791afef/src/tysirai/packs/retina/recipes/dinov2-vitl-idrid-dme-v1.yaml
- Imagen de ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/retina/diabetic-retinopathy.jpg
- Paper de DINOv2: Oquab et al., DINOv2: Learning Robust Visual Features without Supervision, TMLR 2024
