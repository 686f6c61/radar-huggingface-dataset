# StatsGary/siglip2-base-pets-wise-ft

## Resumen

`StatsGary/siglip2-base-pets-wise-ft` es un modelo de clasificacion de imagenes zero-shot derivado de `google/siglip2-base-patch16-224`, un modelo de vision-lenguaje SigLIP 2 con encoder de imagen ViT-B/16 y resolucion de 224 px. Lo publica StatsGary como parte de la serie de tutoriales hug-and-tune (cuaderno 18), con el objetivo de adaptar el modelo a fotos de mascotas (perros y gatos) del dataset Oxford-IIIT Pet sin perder la capacidad de clasificar razas no vistas durante el entrenamiento.

El experimento aplica WiSE-FT (weight-space ensembling) tras un ajuste fino supervisado sobre 21 razas vistas. El resultado es que el alpha optimo seleccionado es 0.0, es decir, los pesos finales son identicos a los del modelo original `google/siglip2-base-patch16-224`. El autor mantiene el repositorio como registro documentado del resultado negativo del ajuste fino (el ajuste completo degrada la precision en razas noveles de 0.951 a 0.823) y para ilustrar una metodologia de evaluacion rigurosa con separacion previa de razas.

Su relevancia es principalmente didactica y metodologica: sirve como ejemplo reproducible de por que el ajuste fino sobre clases cerradas puede perjudicar la generalizacion zero-shot, y muestra como elegir el coeficiente de mezcla WiSE-FT mediante un conjunto de validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-lenguaje dual encoder, ViT-B/16 + encoder de texto) |
| Parametros totales | 375.187.970 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen-lenguaje, no de generacion de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas en la informacion disponible) |
| Idiomas soportados | no disponible (las etiquetas son textos libres; el modelo base esta entrenado principalmente en ingles) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (via libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/siglip2-base-patch16-224`: un par de encoders de imagen y texto basados en transformers, con atencion de tipo SigLIP 2 y funcion de perdida sigmoide en lugar de softmax contrastivo. El encoder visual procesa parches de 16x16 a 224x224. El modelo base tiene 375 millones de parametros totales segun los metadatos del Hub.

El ajuste fino se realizo sobre el dataset Oxford-IIIT Pet, con una particion previa de las 37 razas en 21 vistas (entrenamiento), 6 noveles de validacion (seleccion de alpha) y 10 noveles de test jamas usadas durante el proceso. Se entrenaron ambos encoders con perdida sigmoide contra las frases de las 21 razas vistas durante 5 epocas, batch de 32, AdamW con learning rate 1e-05, weight decay 0.1, schedule coseno con 10% de warm-up, fp16, random resized crops y flips. El entrenamiento llevo 3 minutos en una Tesla T4. Posteriormente se aplico WiSE-FT, definido como la media ponderada `(1 - alpha) * pesos_originales + alpha * pesos_ajustados`, eligiendo alpha por la media armonica entre precision en razas vistas de validacion y razas noveles de validacion. El alpha elegido fue 0.0, por lo que los pesos publicados son identicos a los del modelo original.

## Capacidades

- Clasificacion de imagenes zero-shot mediante etiquetas textuales arbitrarias, sin reentrenamiento.
- Clasificacion de fotos de perros y gatos en razas definidas por el usuario, incluidas razas no vistas en el ajuste fino.
- Segmentacion implicita por similitud imagen-texto (retrieval y ranking de etiquetas candidatas).
- Compatible con el pipeline `zero-shot-image-classification` de transformers (`endpoints_compatible`).
- Plantilla de frase recomendada por el autor: `"a photo of a {}, a type of pet."`.
- No dispone de generacion de texto, tool calling, capacidades de agente ni razonamiento multi-paso.
- Capacidad multilingue no documentada; el modelo base esta orientado a texto en ingles.

## Casos de uso

- Clasificacion automatica de fotos de mascotas en aplicaciones de galeria: el modelo permite etiquetar una foto con cualquier lista de razas escrita por el usuario sin reentrenar, aprovechando su capacidad zero-shot y su plantilla de frase validada en Oxford-IIIT Pet.
- Moderacion y organizacion de contenido en plataformas de adopcion animal: se puede filtrar y agrupar imagenes por raza candidata usando etiquetas textuales dinamicas, sin necesidad de un clasificador cerrado por razas.
- Sistema de busqueda semantica en refugios o marketplaces de mascotas: cada imagen se codifica y se compara contra descripciones textuales de razas o caracteristicas, usando la similitud imagen-texto del encoder SigLIP 2.
- Prototipado rapido de clasificadores de imagen: al admitir etiquetas arbitrarias, permite montar una demo funcional con `pipeline("zero-shot-image-classification")` en minutos antes de decidir si merece la pena un ajuste fino.
- Banco de pruebas metodologico para investigadores: el repositorio documenta un experimento reproducible de WiSE-FT sobre Oxford-IIIT Pet, con particiones de razas vistas y noveles y intervalos de confianza por bootstrap, util como referencia para disenar evaluaciones de modelos zero-shot.
- Comparacion interna de modelos de vision-lenguaje: al incluir resultados de SigLIP 2 base, SigLIP 2 large, SigLIP 2 so400m y CLIP ViT-L/14 con el mismo protocolo, sirve como base para reproducir y contrastar mediciones de rendimiento zero-shot en tareas de clasificacion fina.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test de Oxford-IIIT Pet. Todas las metricas usan la frase `"a photo of a {}, a type of pet."`. Los intervalos de confianza al 95% se calculan por bootstrap sobre las fotos. H es la media armonica entre precision en razas vistas y noveles.

| Sistema | Novel (10 razas, entre 37) | IC 95% | Vistas (21, entre 37) | Todas 37 | H | Novel, 10-way |
|---|---|---|---|---|---|---|
| Azar | 0.027 | — | 0.027 | 0.027 | 0.027 | 0.100 |
| SigLIP 2 base, zero-shot (punto de partida) | 0.951 | 0.937 a 0.964 | 0.960 | 0.947 | 0.955 | 0.998 |
| Oráculo supervisado (37 razas etiquetadas) | 0.954 | 0.940 a 0.967 | 0.946 | 0.945 | 0.950 | 0.997 |
| SigLIP 2 large (256 px), zero-shot | 0.968 | 0.957 a 0.979 | 0.972 | 0.963 | 0.970 | 0.998 |
| SigLIP 2 so400m (384 px), zero-shot | 0.982 | 0.974 a 0.990 | 0.979 | 0.966 | 0.980 | 0.999 |
| CLIP ViT-L/14, zero-shot | 0.927 | 0.911 a 0.943 | 0.949 | 0.935 | 0.938 | 0.997 |
| SigLIP 2 base, fine-tuned (alpha 1) | 0.823 | 0.799 a 0.847 | 0.968 | 0.904 | 0.890 | 0.994 |
| SigLIP 2 base, WiSE-FT (alpha 0.0, este modelo) | 0.951 | 0.937 a 0.964 | 0.960 | 0.947 | 0.955 | 0.998 |

Conclusiones reportadas por el autor:

- Este modelo no supera al mejor modelo zero-shot del Hub evaluado (SigLIP 2 so400m 384 px) en razas noveles: diferencia de -0.031 (IC 95% -0.042 a -0.020).
- Frente a su punto de partida (SigLIP 2 base zero-shot), no hay diferencias claras ni en razas noveles ni en razas vistas: +0.000 en ambos casos.
- Frente al ajuste fino completo (alpha 1), mejora en razas noveles (+0.128, IC 95% +0.102 a +0.153) y no hay diferencia clara en razas vistas (-0.008, IC 95% -0.017 a +0.000).
- El oraculo supervisado no es zero-shot y se incluye solo como referencia de escala.

## Requisitos de hardware

- El repo ocupa 1.5 GB en safetensors; el modelo tiene 375 millones de parametros.
- VRAM estimada para inferencia en fp32: aproximadamente 1.5 GB de pesos mas activaciones del encoder; en fp16 aproximadamente 0.75 GB de pesos mas activaciones.
- Cabe con holgura en GPUs de consumo como RTX 3090, RTX 4080 o RTX 4090, y tambien en GPUs de gama media con 8-12 GB de VRAM.
- El entrenamiento del autor se hizo en una Tesla T4 en 3 minutos, lo que indica que el ajuste fino completo es viable en GPUs de consumo.
- Despliegue recomendado con la libreria `transformers` mediante `pipeline("zero-shot-image-classification")`; el modelo es `endpoints_compatible`, por lo que puede servirse en Hugging Face Inference Endpoints.
- No hay versiones GGUF ni cuantizaciones publicadas en la informacion disponible; no se documentan cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento novel (Oxford-IIIT Pet) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StatsGary/siglip2-base-pets-wise-ft | 375 M | 224 px, patch 16 | 0.951 (novel, 10 razas) | CC BY-SA 4.0 | Hugging Face, compatibles con transformers y endpoints |
| google/siglip2-base-patch16-224 | 375 M | 224 px, patch 16 | 0.951 (identico, alpha 0.0) | Apache 2.0 | Hugging Face |
| SigLIP 2 large (256 px), zero-shot | no disponible en la informacion | 256 px | 0.968 | Apache 2.0 (modelo base) | Hugging Face |
| SigLIP 2 so400m (384 px), zero-shot | no disponible en la informacion | 384 px | 0.982 | Apache 2.0 (modelo base) | Hugging Face |
| CLIP ViT-L/14, zero-shot | no disponible en la informacion | 224 px | 0.927 | MIT (OpenAI CLIP) | Hugging Face |

Observacion: los pesos de este repositorio son identicos a los de `google/siglip2-base-patch16-224`. La diferencia respecto al base de Google es que la licencia pasa de Apache 2.0 a CC BY-SA 4.0, lo que anade obligaciones de atribucion y share-alike.

## Limitaciones y advertencias

- Los pesos son identicos al modelo base; no hay mejora cuantitativa respecto a `google/siglip2-base-patch16-224` (alpha 0.0). Usar el modelo base directamente evita la licencia CC BY-SA 4.0 y obtiene el mismo rendimiento.
- El ajuste fino completo sobre las 21 razas vistas degrada seriamente la precision en razas noveles (0.951 a 0.823); por eso el autor descarto esa variante, pero cualquier reentrenamiento posterior debe vigilar este efecto.
- Es un modelo especifico para mascotas: en otras imagenes se comporta igual o peor que el SigLIP 2 base original.
- Dependencia fuerte de la plantilla de frase: los resultados solo son comparables con `"a photo of a {}, a type of pet."`.
- La evaluacion novel se basa en solo 10 razas, por lo que las diferencias dentro de los intervalos de confianza no son significativas.
- Los textos de las etiquetas deben estar en ingles si se quiere reproducir el rendimiento reportado; no hay datos multilingues.
- Licencia CC BY-SA 4.0: obliga a atribuir y a compartir bajo la misma licencia cualquier trabajo derivado; esto puede complicar el uso comercial en productos propietarios.
- No se han documentado sesgos especificos ni analisis de robustez fuera de Oxford-IIIT Pet.
- Riesgo de alucinacion en el sentido de etiquetas incorrectas cuando las razas candidatas son visualmente muy cercanas o las imagenes tienen baja resolucion o angulos atipicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/StatsGary/siglip2-base-pets-wise-ft
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Repositorio de la serie de tutoriales: https://github.com/StatsGary/hug-and-tune
- Dataset Oxford-IIIT Pet en timm: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Modelo relacionado del autor (SigLIP 2 so400m): https://huggingface.co/StatsGary/siglip2-so400m-pets-wise-ft
- Paper de Oxford-IIIT Pet: Parkhi, Vedaldi, Zisserman y Jawahar, "Cats and Dogs", CVPR 2012
- Paper de WiSE-FT: Wortsman et al., "Robust fine-tuning of zero-shot models", CVPR 2022
- Paper de SigLIP 2: no disponible en la informacion proporcionada
