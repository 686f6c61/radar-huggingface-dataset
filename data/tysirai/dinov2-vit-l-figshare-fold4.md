# tysirai/DINOv2-ViT-L-Figshare-fold4

## Resumen

DINOv2-ViT-L-Figshare-fold4 es un clasificador multiclase de imagenes medicas publicado por tysirai en Hugging Face. Combina un codificador visual DINOv2 ViT-L congelado (ViT-Large con parches de 14x14, preentrenado de forma auto-supervisada sobre LVD-142M) con una cabeza lineal de regresion logistica que distingue tres tipos de tumor cerebral: meningioma, glioma y tumor pituitario.

No es un modelo entrenado de cero, sino un probe derivado de un proceso de validacion cruzada en cinco pliegues sobre el conjunto Figshare-Brain-Tumor-Cls. En concreto, es el pliegue 4, entrenado con los pliegues 1, 2, 3 y 5 (2436 filas) y evaluado sobre el pliegue reservado. El codificador se mantiene congelado y los pesos del mismo no se alojan en este repositorio: se cargan desde timm/vit_large_patch14_dinov2.lvd142m en un commit fijado con verificacion SHA-256.

Su relevancia es metodologica: ilustra un patron de publicacion reproducible donde la cabeza de clasificacion es ligera (logistica estandarizada con C = 0,1) y el modelo se expone mediante el runtime `tysirai` con una interfaz de un solo paso (imagen de entrada, logits, probabilidades y etiqueta de salida) y tolerancias de fidelidad explicitas. Es un modelo de investigacion, no apto para diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-Large (ViT-L, parches 14x14) congelado + cabeza lineal de regresion logistica multiclase |
| Parametros totales | no disponible (el recuento no consta en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repositorio; cuantizacion no documentada) |
| Idiomas soportados | no disponible (tarea de vision, sin componente de lenguaje) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no publicos, CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (cabeza lineal en el repositorio; el codificador se carga desde timm en un commit fijado) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de transferencia de dos etapas. La etapa de representacion utiliza el codificador DINOv2 ViT-Large de Oquab et al. (TMLR 2024), preentrenado de manera auto-supervisada sin etiquetas sobre LVD-142M (imagenes naturales), que aporta caracteristicas visuales robustas y transferibles. La etapa de clasificacion es una regresion logistica de scikit-learn sobre caracteristicas estandarizadas (la estandarizacion se integra en la propia cabeza), con regularizacion C = 0,1 elegida por balanced accuracy sobre 244 filas, un 10 % de pacientes de los pliegues 1, 2, 3 y 5 (semilla 0), y posteriormente ajustada sobre las 2436 filas de esos cuatro pliegues.

El codificador permanece congelado durante todo el procedimiento; solo se entrena la cabeza. El protocolo es una validacion cruzada de cinco pliegues sobre Figshare-Brain-Tumor-Cls, donde este repositorio corresponde al pliegue 4. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, dado que no es un modelo generativo. Las innovaciones destacables son la trazabilidad del artefacto (commit fijado y comprobacion SHA-256 del codificador, ficha generada desde YAML) y las tolerancias de fidelidad declaradas: `cls:probs` con atol 1e-4, `cls:logits` con atol 1e-3 y `cls:label` con atol 0.

## Capacidades

- Clasificacion multiclase de imagenes medicas (tres clases: meningioma, glioma y tumor pituitario).
- Salida estructurada con logits (Tensor de forma B x C), probabilidades opcionales y etiqueta entera opcional.
- Inferencia por lotes (dimension B en la interfaz).
- Carga del codificador con verificacion criptografica de integridad.
- No soporta generacion de texto, tool calling, agentes, vision-lenguaje ni capacidades multilingues: es estrictamente un clasificador de vision.
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de lotes de imagenes de resonancia magnetica en entornos de investigacion: el modelo recibe un tensor de imagenes y devuelve logits, probabilidades y etiqueta por muestra, apropiado para experimentos de evaluacion comparativa entre pliegues.
- Validacion de pipelines de transferencia congelada: sirve como referencia para medir cuanto aporta una cabeza lineal simple frente a ajuste fino completo sobre un dominio medico pequeno.
- Pruebas de integracion del runtime `tysirai`: la interfaz de carga (`tysirai.load` con URI de Hugging Face) y las tolerancias de fidelidad permiten validar conformidad en entornos de despliegue.
- Reproduccion de protocolos de validacion cruzada: al existir un repositorio hermano para el pliegue 1 y documentarse el procedimiento, permite verificar la consistencia entre pliegues sin fuga de datos.
- Filtrado preliminar en conjuntos de datos de investigacion: con un balanced accuracy de 0,922 en el pliegue reservado, puede usarse para triaje exploratorio de imagenes etiquetadas en estudios retrospectivos.
- Docencia y formacion en IA medica: ejemplo didactico de congelacion de encoder, calibracion de regularizacion y publicacion reproducible de artefactos.

## Benchmarks y rendimiento

| Metrica | Valor (pliegue 4, protocolo brain/figshare-fold4@v1) | Intervalo |
|---|---|---|
| Balanced accuracy | 0,922 | 95 %: 0,898 a 0,944 (remuestreo de cortes; un tablero que remuestrea pacientes da un intervalo mas ancho) |
| Accuracy | 0,925 | no disponible |
| Macro F1 | 0,912 | no disponible |

No se han publicado comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se expone mediante el runtime `tysirai` (`tysirai.load("hf://tysirai/DINOv2-ViT-L-Figshare-fold4@v1")`). No se documentan opciones con vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a un clasificador de vision.
- Latencia y throughput: no disponibles.
- Nota de despliegue: el codificador se descarga desde timm/vit_large_patch14_dinov2.lvd142m en el commit `4741e1cafbf45415e77074bb0cb42dba76c8684a`, por lo que el entorno necesita acceso a ese repositorio y verificacion SHA-256 en arranque.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/DINOv2-ViT-L-Figshare-fold4 | Clasificador de imagenes medicas (probe lineal sobre DINOv2 ViT-L) | no disponible | no aplica | Balanced accuracy 0,922 en pliegue 4; macro F1 0,912 | Apache-2.0 | Hugging Face (tysirai) |
| tysirai/DINOv2-ViT-L-Figshare (pliegue 1) | Mismo esquema, pliegue 1 | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (tysirai) |
| timm/vit_large_patch14_dinov2.lvd142m | Codificador visual auto-supervisado | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |
| Otros clasificadores medicos comaparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion; el autor indica explicitamente que no es apto para diagnostico.
- Es un pliegue de una validacion cruzada: fue entrenado sobre los pliegues 1, 2, 3 y 5. No debe puntuarse sobre otro pliegue, ya que forman parte de sus datos de entrenamiento. Solo el pliegue 4 es valido para evaluacion.
- El intervalo de confianza del balanced accuracy se calculo remuestreando cortes, no pacientes; un tablero que remuestree pacientes dara un intervalo mas ancho.
- Riesgo de alucinacion en el sentido de clasificaciones falsas: el modelo produce logits y etiquetas, y no expone incertidumbre calibrada mas alla de las probabilidades de la regresion logistica.
- Sesgos desconocidos: los datos de entrenamiento no son publicos y no se documentan la composicion de pacientes, los escaneres ni la distribucion por sexo, edad o centro.
- Restricciones de licencia: codigo y pesos bajo Apache-2.0, pero los datos de entrenamiento son CC-BY-4.0 (Figshare) y no publicos; conviene revisar las condiciones de atribucion de Figshare antes de redistribuir derivados.
- El codificador no esta alojado en el repositorio: depende de un commit externo de timm; un cambio de disponibilidad de ese commit rompe la carga.
- La cabeza fue ajustada con regularizacion C = 0,1 seleccionada sobre un 10 % de pacientes de cuatro pliegues (244 filas), lo que limita la precision de esa seleccion de hiperparametro.
- No hay informacion sobre cuantizacion, por lo que las mediciones de latencia y memoria en produccion deben obtenerse por experimentacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-Figshare-fold4
- Codificador de referencia (timm, commit fijado): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Repositorio de codigo original de DINOv2: https://github.com/facebookresearch/dinov2
- Paper de DINOv2: Oquab et al., DINOv2: Learning Robust Visual Features without Supervision, TMLR 2024
- Modelo hermano (pliegue 1): tysirai/DINOv2-ViT-L-Figshare
