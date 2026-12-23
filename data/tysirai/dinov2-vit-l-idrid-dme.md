# tysirai/DINOv2-ViT-L-IDRiD-DME

## Resumen

DINOv2-ViT-L-IDRiD-DME es un modelo de clasificacion de imagenes medicas publicado por TysirAI en Hugging Face. Se trata de un clasificador de tres clases (grado 0 a 2) para evaluar el riesgo de edema macular diabetico (DME) a partir de imagenes de fondo de ojo del conjunto IDRiD. El modelo combina un encoder DINOv2 ViT-Large preentrenado y congelado (cargado desde `timm/vit_large_patch14_dinov2.lvd142m`) con una cabeza lineal de regresion logistica ajustada sobre las 413 imagenes del split oficial de entrenamiento de IDRiD.

Es relevante como ejemplo de flujo de trabajo de "probe" sobre representaciones congeladas: no se reentrena el encoder, sino que se ajusta una cabeza ligera sobre caracteristicas estandarizadas, lo que reduce coste computacional y riesgo de sobreajuste en un dominio con pocos datos etiquetados. El modelo se distribuye como un grafo de inferencia gestionado por la libreria `tysirai`, con pesos del encoder referenciados externamente por commit y verificados por SHA-256, y solo la cabeza lineal almacenada en el repositorio.

El modelo tiene una finalidad exclusivamente de investigacion y no esta destinado a diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 ViT-Large, patch 14) con cabeza lineal de regresion logistica multiclase |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; el encoder ViT-L no se aloja en el repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no aplica contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de vision, sin entrada de texto) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no publicos, CC-BY-4.0 (IDRiD) |
| Formato de pesos | safetensors (solo la cabeza lineal; el encoder se carga desde `timm/vit_large_patch14_dinov2.lvd142m` en el commit `4741e1ca`) |

## Arquitectura y entrenamiento

El encoder es un DINOv2 ViT-Large con parches de 14x14, preentrenado de forma auto-supervisada sobre el conjunto LVD-142M de imagenes naturales (Oquab et al., TMLR 2024). Sobre ese encoder congelado se ajusta una cabeza de clasificacion multiclase implementada como regresion logistica de scikit-learn sobre caracteristicas estandarizadas (la estandarizacion se pliega dentro de la cabeza), con hiperparametro C = 0,1.

El ajuste se realizo sobre las 413 imagenes del split oficial de entrenamiento de IDRiD. Como el split oficial no incluye particion de validacion, la seleccion de C se hizo mediante quadratic kappa sobre 41 de esas imagenes con semilla 0. El modelo forma parte de la receta `probe/1` de TysirAI (`src/tysirai/packs/retina/recipes/dinov2-vitl-idrid-dme-v1.yaml`). No se aplico RLHF, DPO ni tecnicas de ajuste por refuerzo; el procedimiento es un probe lineal clasico sobre representaciones congeladas.

## Capacidades

- Clasificacion multiclase de imagenes de fondo de ojo en tres grados de riesgo de edema macular diabetico (0 a 2).
- Salida de logits (`cls:logits`), probabilidades (`cls:probs`, opcional) y etiqueta predicha (`cls:label`, opcional).
- Inferencia por lotes sobre tensores de imagen: entrada `images` de tipo imagen, salida `Tensor(B, C)` con B muestras y C clases.
- Integracion con la libreria `tysirai` mediante `tysirai.load("hf://tysirai/DINOv2-ViT-L-IDRiD-DME@v1")`.
- Verificacion de integridad del encoder externo mediante SHA-256 en tiempo de carga.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues: es un clasificador de vision puro.

## Casos de uso

- Triaje asistido en investigacion oftalmologica: el modelo asigna un grado de riesgo de DME a cada imagen de fondo de ojo y permite priorizar revisiones en estudios retrospectivos con grandes volumenes de retinografias, usando `cls:probs` para ordenar por confianza.
- Validacion de pipelines de clasificacion medica: sirve como baseline reproducible (quadratic kappa 0,736 en el split de test de IDRiD) contra el que comparar modelos de segmentacion o clasificacion propios.
- Extraccion de caracteristicas para tareas derivadas: al emplear un encoder DINOv2 ViT-L congelado, las representaciones intermedias pueden reutilizarse para otras tareas de retina (deteccion de microaneurismas, clasificacion de retinopatia diabetica) ajustando nuevas cabezas.
- Docencia y prototipado de "linear probing": el modelo ilustra el flujo completo de congelar un backbone auto-supervisado y ajustar una cabeza ligera con scikit-learn, incluida la seleccion de hiperparametros con quadratic kappa.
- Auditoria de modelos medicos: la trazabilidad de pesos (commit fijado y SHA-256 del encoder) y la separacion entre pesos del encoder y de la cabeza facilitan la reproducibilidad en entornos de investigacion regulada.
- Integracion en cuadernos de investigacion con la API de `tysirai`: carga directa desde Hugging Face y ejecucion sobre lotes de imagenes sin necesidad de descargar manualmente el encoder.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de IDRiD (protocolo `retina/idrid-dme@v1`):

| Metrica | Valor |
|---|---|
| Quadratic kappa | 0,736 (intervalo de confianza del 95 %: 0,605 a 0,845) |
| Accuracy | 0,786 |
| Balanced accuracy | 0,688 |
| Macro F1 | 0,681 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El encoder es un ViT-Large (DINOv2, patch 14), por lo que se requiere GPU con memoria suficiente para procesar lotes de imagenes; el dato concreto de VRAM no esta publicado.
- GPU recomendadas: no disponible. Al tratarse de un ViT-Large, se espera que requiera GPU de gama alta o profesional, pero no se especifican modelos concretos en la informacion disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la via documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/DINOv2-ViT-L-IDRiD-DME@v1")`), que carga el grafo y descarga el encoder desde `timm/vit_large_patch14_dinov2.lvd142m`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia de categoria, el propio modelo se apoya en el encoder DINOv2 ViT-Large de `timm/vit_large_patch14_dinov2.lvd142m` (Apache-2.0), pero no se aportan metricas de otros clasificadores de DME sobre IDRiD para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion; el propio autor indica explicitamente "not for diagnosis". No debe emplearse en decisiones clinicas.
- Entrenado con solo 413 imagenes del split oficial de IDRiD; el riesgo de sobreajuste y de baja generalizacion a otras poblaciones o equipos de retinografia es alto.
- La seleccion de hiperparametros (C) se hizo sobre 41 imagenes del propio conjunto de entrenamiento, al no existir split de validacion oficial, lo que introduce un sesgo optimista en la estimacion.
- El intervalo de confianza del quadratic kappa (0,605 a 0,845) es amplio, lo que refleja la incertidumbre asociada al tamano reducido del conjunto de test.
- El encoder no se aloja en el repositorio del modelo: la inferencia depende de la disponibilidad y del commit exacto (`4741e1ca`) de `timm/vit_large_patch14_dinov2.lvd142m`; un cambio en ese repositorio o su retirada romperia la carga.
- Los datos de entrenamiento no son publicos; la licencia de los datos de IDRiD es CC-BY-4.0, lo que impone obligaciones de atribucion en trabajos derivados.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos en la clasificacion, especialmente en las clases minoritarias (balanced accuracy 0,688 frente a accuracy 0,786).
- No se documentan sesgos demograficos ni analisis de subgrupos; se desconoce el comportamiento del modelo en poblaciones distintas a la de IDRiD.
- La libreria `tysirai` es especifica del ecosistema del autor; la portabilidad a otros frameworks no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-IDRiD-DME
- Encoder DINOv2 ViT-Large en timm: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Paper DINOv2 (Oquab et al., TMLR 2024): no disponible como enlace directo en la informacion proporcionada
- Codigo original de DINOv2: https://github.com/facebookresearch/dinov2
- Pesos originales del encoder: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m/resolve/4741e1cafbf45415e77074bb0cb42dba76c8684a/model.safetensors
- Conjunto de datos IDRiD: no disponible como enlace directo en la informacion proporcionada
