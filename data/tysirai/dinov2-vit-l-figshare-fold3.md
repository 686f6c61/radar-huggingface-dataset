# tysirai/DINOv2-ViT-L-Figshare-fold3

## Resumen

DINOv2-ViT-L-Figshare-fold3 es un modelo de clasificación multiclase de imagenes medicas publicado por TysirAI en el formato de su propia libreria (`tysirai`, etiqueta `hosted`). La tarea es la clasificacion de tipo de tumor cerebral a partir de imagenes, con tres clases: meningioma, glioma y tumor hipofisario. No es un modelo entrenado desde cero: es una sonda (probe) de clasificacion construida sobre un encoder DINOv2 ViT-L/14 congelado (`timm/vit_large_patch14_dinov2.lvd142m`) al que se le anade una cabeza lineal.

Tecnicamente, el encoder ViT-L de DINOv2 se mantiene sin cambios y no se copia en el repositorio: el grafo lo carga desde el repositorio de `timm` en un commit fijado y verifica su SHA-256. Los pesos que si aloja el repositorio son los de la cabeza: una regresion logistica de scikit-learn sobre caracteristicas estandarizadas, con C = 0.01 elegido por balanced accuracy.

El modelo forma parte de una validacion cruzada de cinco particiones: esta es la sonda correspondiente al fold 3, entrenada con los folds 1, 2, 4 y 5 (2492 filas) y evaluada en el fold 3, donde obtiene balanced accuracy 0.894, accuracy 0.897 y macro F1 0.888. Es relevante como ejemplo de reutilizacion de un representacion visual de proposito general (DINOv2) para tareas medicas de bajo coste computacional de entrenamiento, y como recordatorio de que cada sonda de una validacion cruzada solo debe evaluarse en su fold. El modelo es de investigacion y no debe usarse para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Vision Transformer (DINOv2 ViT-L/14) congelado mas cabeza lineal de regresion logistica multiclase |
| Parametros totales | no disponible (el recuento no esta verificado; el encoder ViT-L externo no se aloja en el repositorio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; la resolucion de entrada no se indica en la informacion disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: no publicos, CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (encoder externo en safetensors; la cabeza se distribuye en el repositorio de 0.0 GB) |

## Arquitectura y entrenamiento

El modelo combina dos piezas: un encoder DINOv2 ViT-L/14 (`vit_large_patch14_dinov2.lvd142m`, commit `4741e1cafbf45415e77074bb0cb42dba76c8684a`, licencia Apache-2.0) precargado desde `timm` y mantenido congelado, y una cabeza de clasificacion lineal. DINOv2 es un Vision Transformer entrenado de forma auto-supervisada sobre el dataset LVD-142M de imagenes naturales (Oquab et al., TMLR 2024), cuyo objetivo es producir representaciones visuales robustas sin supervisiion. Sobre esas representaciones, TysirAI ajusta una regresion logistica de scikit-learn con estandarizacion integrada en la cabeza y regularizacion C = 0.01, hiperparametro seleccionado por balanced accuracy sobre 249 filas (un 10 % de los pacientes de los folds 1, 2, 4 y 5, semilla 0).

El ajuste final se realiza sobre las 2492 filas de los folds 1, 2, 4 y 5 del protocolo de datos `tysirai/Figshare-Brain-Tumor-Cls@v1`. La particion de validacion es el fold 3, bajo el protocolo `brain/figshare-fold3@v1`. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas similares (no aplican a un clasificador). El repositorio no almacena los pesos del encoder: el grafo los recupera de `timm` en un commit fijado y valida su integridad mediante SHA-256. Tampoco se publica el pipeline completo de extraccion de caracteristicas ni la resolucion de imagen usada en la sonda.

## Capacidades

- Clasificacion multiclase de imagenes medicas en tres categorias: meningioma, glioma y tumor hipofisario.
- Salidas estructuradas por lote: `cls:logits` como tensor `(B, C)`, `cls:probs` opcional y `cls:label` (int64) opcional.
- Consumo de imagenes como unica entrada (`images`, tipo `image`), sin texto ni otras modalidades.
- Ejecucion a traves de la API de la libreria `tysirai` (`tysirai.load("hf://tysirai/DINOv2-ViT-L-Figshare-fold3@v1")`).
- Reutilizacion de caracteristicas visuales de DINOv2 ViT-L con congelado del encoder, lo que permite desplegar la sonda con una cabeza lineal ligera.
- No soporta tool calling, agentes, generacion de texto, razonamiento multi-paso ni capacidades multilingues: es un clasificador visual de proposito acotado.
- Garantias de fidelidad numerica declaradas: `cls:probs` atol 0.0001 / rtol 0; `cls:logits` atol 0.001 / rtol 0; `cls:label` atol 0 / rtol 0.

## Casos de uso

- Clasificacion de tipo de tumor cerebral en conjuntos de investigacion: el modelo recibe un lote de imagenes (`images`) y devuelve logits, probabilidades y etiqueta, adecuado para generar predicciones de referencia sobre el fold 3 del protocolo `brain/figshare-fold3@v1` sin reentrenar el encoder.
- Reproduccion de experimentos de validacion cruzada: al estar fijados los folds de entrenamiento (1, 2, 4 y 5) y el de evaluacion (fold 3), sirve para comprobar protocolos de evaluacion y la estabilidad entre particiones cuando se compara con las demas sondas de la serie.
- Punto de partida para sondas propias (linear probing): la cabeza es una regresion logistica con C = 0.01 sobre caracteristicas estandarizadas, por lo que es un ejemplo directo de ajuste barato de una tarea medica a partir de un encoder congelado de proposito general.
- Evaluacion de extraccion de caracteristicas: el modelo permite medir la utilidad de las representaciones de DINOv2 ViT-L/14 para imagenes medicas mediante balanced accuracy y macro F1, metricas apropiadas para clases desbalanceadas.
- Comparacion de estrategias de adaptacion: puede usarse como linea base congelada frente a alternativas de fine-tuning del encoder ViT-L completo, cuantificando la ganancia a cambio de coste de entrenamiento.
- Pruebas de interfaz y fidelidad del runtime `tysirai`: las tolerancias declaradas (`cls:probs`, `cls:logits`, `cls:label`) permiten usarlo como caso de prueba de integracion y verificacion numerica de despliegues personalizados.
- Demo de integracion en pipelines de imagen medica: el contrato de entrada (`image`) y salida (`Tensor(B, C)` mas etiqueta) facilita incorporarlo a scripts de inferencia por lotes en entornos de investigacion.

## Benchmarks y rendimiento

Resultados declarados en la model card para el fold 3 (protocolo `brain/figshare-fold3@v1`), con el encoder congelado y la cabeza ajustada sobre 2492 filas de los folds 1, 2, 4 y 5:

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0.894 (intervalo del 95 %: 0.868 a 0.919, remuestreando slices) |
| Accuracy | 0.897 |
| Macro F1 | 0.888 |

Nota de la model card: el intervalo se obtiene remuestreando slices; un board que remuestree pacientes completos obtendra un intervalo mas ancho. No se publican comparaciones con otros modelos ni resultados adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El recuento de parametros no esta verificado y el repositorio ocupa 0.0 GB porque no aloja los pesos del encoder (se descargan de `timm/vit_large_patch14_dinov2.lvd142m`). Cualquier estimacion de memoria debe medirse tras cargar el encoder real.
- GPU recomendadas: no disponible en la informacion proporcionada; al depender de un ViT-L/14 (`vit_large_patch14_dinov2.lvd142m`) mas una cabeza lineal, la carga reside en el encoder, no en la cabeza.
- Compatibilidad con GPU de consumo: no disponible; debe verificarse con el encoder real y la resolucion de entrada efectiva, que no se documenta.
- Opciones de despliegue: libreria nativa `tysirai` (`tysirai.load(...)`, entrada `images`, salidas `cls:logits`, `cls:probs`, `cls:label`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador visual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura y tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/DINOv2-ViT-L-Figshare-fold3 | Clasificacion multiclase de tipo de tumor cerebral | DINOv2 ViT-L/14 congelado mas cabeza logistica | No aplica (vision) | Balanced accuracy 0.894, accuracy 0.897, macro F1 0.888 en fold 3 | Apache-2.0 (codigo y pesos); datos CC-BY-4.0 | Hugging Face, via libreria `tysirai` |
| tysirai/DINOv2-ViT-L-Figshare (fold 1) | Misma tarea y protocolo | Mismo encoder congelado mas cabeza logistica | No aplica (vision) | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, misma libreria |
| timm/vit_large_patch14_dinov2.lvd142m | Extractor de caracteristicas visuales (sin cabeza) | ViT-L/14 de DINOv2, preentrenado en LVD-142M | No aplica (vision) | No aplica (no es clasificador de tumores) | Apache-2.0 | Hugging Face / `timm` |
| Modelos medicos comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivo en investigacion: la model card indica explicitamente que no sirve para diagnostico.
- Riesgo de evaluacion incorrecta por particion: esta sonda se entrena con los folds 1, 2, 4 y 5 y solo debe puntuarse en el fold 3. Evaluarla en cualquier otro fold invalida el resultado por fuga de datos.
- Entrenamiento limitado de la cabeza: 2492 filas y una regresion logistica; el encoder esta congelado, por lo que el modelo no adapta sus representaciones a imagenes medicas.
- Intervalos de confianza dependientes del remuestreo: el intervalo 0.868-0.919 se calculo remuestreando slices; al remuestrear pacientes completos el intervalo es mas ancho, y comparar cifras sin alinear el protocolo puede inducir a error.
- Dependencia externa en tiempo de carga: los pesos del encoder se descargan de `timm` en un commit concreto y se validan por SHA-256; si ese artefacto no esta accesible, el modelo no se puede ejecutar. El repositorio en Hugging Face no contiene los pesos del encoder.
- Ausencia de datos de sesgo: no se documentan analisis de sesgo, subgrupos demograficos ni calibracion (solo logits, probabilidades y etiqueta; la fidelidad declarada es numerica, no estadistica).
- Clases acotadas: solo meningioma, glioma y tumor hipofisario; no se modela "normal" ni otras patologias, y no se especifican tasas de error por clase ni gestion de clases fuera de dominio.
- Licencia de datos: el codigo y los pesos son Apache-2.0, pero los datos de entrenamiento no son publicos y estan bajo CC-BY-4.0 (Figshare); su reutilizacion exige cumplir la licencia de los datos de origen.
- Sin datos de contexto, idiomas ni cuantizaciones aplicables: no debe asumirse soporte textual, multimodal ni formatos GGUF.
- Ficha generada con informacion escasa: no fue posible verificar parametros, VRAM, latencia ni comparativas con otros modelos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-Figshare-fold3
- Encoder externo (timm): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Pesos del encoder (commit fijado): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m/resolve/4741e1cafbf45415e77074bb0cb42dba76c8684a/model.safetensors
- Codigo original de DINOv2: https://github.com/facebookresearch/dinov2
- Paper de DINOv2: Oquab et al., DINOv2: Learning Robust Visual Features without Supervision, TMLR 2024
- Dataset de entrenamiento: tysirai/Figshare-Brain-Tumor-Cls@v1 (referenciado en la model card)
- Otras sondas de la serie: tysirai/DINOv2-ViT-L-Figshare (fold 1)
