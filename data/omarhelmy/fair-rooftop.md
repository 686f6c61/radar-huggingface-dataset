# OmarHelmy/fair-rooftop

## Resumen

fAIr RoofTop (`base-v2`) es un modelo de clasificacion de imagenes desarrollado por OmarHelmy en el contexto del proyecto fAIr de HOTOSM (Humanitarian OpenStreetMap Team). Su tarea concreta es asignar una clase de material de cubierta (metal, hormigon, tejas, paja, chapa u otro) a un edificio cuyo contorno ya se conoce, a partir de imagenes RGB aereas o de dron capturadas en zoom 19 o 20. No detecta edificios: el footprint del edificio es una entrada obligatoria del pipeline.

El modelo se apoya en el backbone DINOv2 ViT-S/14 con registros (`timm/vit_small_patch14_reg4_dinov2.lvd142m`) y produce dos salidas (logits de clase y logits por token) que se combinan con una mascara de la cubierta para obtener la prediccion final. Se distribuye como checkpoint PyTorch (`best.pt`) para reentrenamiento y como modelo ONNX (opset 18) para inferencia, con un tamano de repositorio de 0,2 GB.

Es relevante para la comunidad humanitaria y de cartografia porque esta disenado explicitamente como modelo base para ajuste fino local: con unas 250 cubiertas etiquetadas de un barrio se mejora la precision en el resto de la ciudad. Los pesos se publican bajo CC-BY-SA-4.0, condicionada por las licencias de las imagenes de entrenamiento (16.818 cubiertas en total).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/14 con registros (DINOv2), backbone `timm/vit_small_patch14_reg4_dinov2.lvd142m` |
| Parametros totales | no disponible (backbone ViT-S/14; no se detalla el numero exacto en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX opset 18 y checkpoint PyTorch; no se listan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de imagen; no aplica idioma de texto) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | PyTorch (`best.pt`) y ONNX (`best.onnx`, opset 18) |

## Arquitectura y entrenamiento

El modelo parte del backbone DINOv2 ViT-S/14 con registros preentrenado en `timm` (pesos DINOv2 de Meta bajo Apache-2.0). Sobre ese backbone se anade una cabeza que produce dos salidas: `cls_logits` (clasificacion global de la cubierta) y `token_logits` (prediccion por token). La inferencia requiere recortar un cuadrado alrededor de una cubierta concreta y combinar ambas salidas con la mascara de la cubierta mediante el codigo de cropping y pooling del repositorio RoofTop; una llamada estandar de clasificador de imagen no reproduce los resultados.

El entrenamiento se realizo una sola vez (una semilla) con 16.818 cubiertas provenientes de imagenes de dron de Nacala (Mozambique, CC-BY-SA-4.0), KakumaAerial (Kakuma, Kenia, CC-BY-4.0) y el Open Cities AI Challenge (Kampala, Monrovia y Dar es Salaam; CC-BY-4.0 y ODbL). No se menciona el uso de RLHF, DPO ni tecnicas de alineacion; es un clasificador supervisado. El autor documenta que el modelo aprende unicamente las clases presentes en las etiquetas de entrenamiento y que un ajuste fino masivo con clases incompletas puede hacer olvidar las ausentes (por ejemplo, tras entrenar con 3.209 cubiertas sin paja, el F1 de paja cayo de 0,978 a 0,011), por lo que recomienda mezclar datos base en el ajuste fino.

## Capacidades

- Clasificacion de material de cubierta en seis clases: metal, hormigon, tejas, paja, chapa y otro.
- Entrada: recorte cuadrado de 224x224 alrededor de la cubierta, en imagenes RGB aereas o de dron a zoom 19 o 20.
- Entrada obligatoria del footprint del edificio: no detecta ni segmenta edificios.
- Salidas duales `cls_logits` y `token_logits` combinadas con mascara de la cubierta.
- Ajuste fino local recomendado con unos cientos de etiquetas (aprox. 250 cubiertas de un barrio).
- Despliegue en ONNX (opset 18) y PyTorch para reentrenamiento.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues de texto; es un clasificador de imagen.

## Casos de uso

- Mapeo humanitario de materiales de cubierta: dado un conjunto de footprints de edificios (por ejemplo, de OpenStreetMap) y ortoimagenes a zoom 19-20, el modelo asigna el material de cada cubierta para inventarios de vulnerabilidad y planes de respuesta.
- Priorizacion de intervenciones en asentamientos informales: distinguir chapa, metal y hormigon ayuda a identificar edificios con materiales mas ligeros o potencialmente peligrosos en campamentos y zonas periurbanas.
- Deteccion de amianto (clase "otro"): aunque el autor advierte que el amianto tiende a confundirse con metal, el modelo puede usarse como primer filtro para revisar manualmente cubiertas clasificadas como "otro".
- Cartografia asistida por voluntarios: integrar el modelo en flujos de HOTOSM para pre-clasificar miles de cubiertas y que los mapeadores validen solo las de baja confianza (el autor recomienda no responder por debajo de 0,50 de confianza).
- Analisis de cambio e inventario por barrios: al ser un modelo base, tras un ajuste fino con 250 cubiertas locales se obtiene un clasificador especifico para una ciudad nueva; el autor reporta mejoras en seis de seis areas evaluadas (Nairobi de 0,773 a 0,832-0,849; Stellenbosch de 0,743 a 0,799-0,847 en zoom 20).
- Estimacion de riesgo y planificacion urbana: combinar la clasificacion de material con datos de densidad de edificios para informes de resiliencia frente a lluvias, incendios o vientos.
- Docencia e investigacion en teledeteccion: servir como ejemplo reproducido y abierto (CC-BY-SA-4.0) de clasificador por edificio con backbone DINOv2 y flujo de cropping por mascara.

## Benchmarks y rendimiento

| Conjunto de prueba (zoom 19) | Cubiertas | Accuracy | macro-F1 |
|---|---:|---:|---:|
| Areas reservadas de las ciudades de entrenamiento (etiquetas verificadas) | 2.646 | 0,952 | 0,910 |
| Stellenbosch y Nairobi (no vistas en entrenamiento) | 551 | 0,744 | 0,358 |
| Accra (no vista en entrenamiento) | 3.470 | 0,857 | 0,271 |
| Dar es Salaam (5 de sus escenas en entrenamiento, etiquetas verificadas) | 3.618 | 0,714 | 0,407 |

La macro-F1 se calcula sobre las clases con al menos 20 cubiertas. Con ajuste fino de unas 250 cubiertas de un barrio (zoom 20, una semilla), la precision en otras cubiertas de la misma ciudad mejoro en seis de seis areas: Nairobi de 0,773 a 0,832-0,849 y Stellenbosch de 0,743 a 0,799-0,847.

## Requisitos de hardware

- El repositorio ocupa 0,2 GB; un ViT-S/14 en fp32 para inferencia necesita aproximadamente 100-200 MB de memoria de pesos, pero el modelo no detalla cifras oficiales de VRAM.
- Cabe previsiblemente en GPU de consumo (por ejemplo, RTX 3060, RTX 4090) y puede ejecutarse en CPU mediante ONNX Runtime para lotes pequenos; no se aportan mediciones de latencia ni throughput.
- Opciones de despliegue: ONNX Runtime con `best.onnx` (opset 18) y PyTorch con `best.pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- El pipeline requiere preprocesado de recorte por footprint y pooling por mascara desde `src/fair_rooftop` del repositorio GitHub; no es un simple `pipeline("image-classification")`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de clasificacion de material de cubierta por edificio. Como referencia podria considerarse el propio backbone DINOv2 ViT-S/14 con cabezas genericas, pero no es un modelo equivalente a la tarea.

| Modelo | Tarea | Parametros | Contexto/entrada | Licencia | Benchmarks |
|---|---|---|---|---|---|
| fAIr RoofTop (`base-v2`) | Material de cubierta por footprint | no disponible (backbone ViT-S/14) | Recorte 224x224, zoom 19-20 | CC-BY-SA-4.0 | Accuracy 0,952 en areas retenidas; 0,744-0,857 fuera de entrenamiento |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Debil en ciudades nuevas antes del ajuste fino: la macro-F1 cae a 0,271 en Accra y 0,358 en Stellenbosch/Nairobi.
- Confusion recurrente: el hormigon se lee a menudo como metal (66 de 130 cubiertas de hormigon en Stellenbosch y Nairobi) y el amianto (clase "otro") tambien se confunde con metal.
- El ajuste fino aprende solo las clases de sus etiquetas y puede hacer olvidar el resto si no se mezclan datos base (caso documentado: F1 de paja de 0,978 a 0,011 tras 3.209 cubiertas sin paja).
- "Material" se refiere a lo visible desde arriba: una cubierta de paja cubierta con plastico se clasifica como chapa.
- Entrenado una sola vez (una semilla); no hay estimacion de varianza.
- Recomendacion explicita del autor: no responder para edificios con confianza inferior a 0,50.
- Licencia CC-BY-SA-4.0: obliga a atribucion, a compartir igual cualquier obra derivada y a respetar las licencias de las imagenes subyacentes; revisar implicaciones para uso comercial.
- El modelo no detecta edificios ni funciona con una llamada estandar de clasificador: necesita el pipeline de cropping, pooling y mascara del repositorio.
- No se documentan sesgos por region, idioma ni demografia; el rendimiento varía mucho por zona geografica (ver tabla).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmarHelmy/fair-rooftop
- Repositorio RoofTop (codigo de cropping y pooling): https://github.com/OmdenaAI/HOTOSM-fAIr-RoofTop
- Backbone base: `timm/vit_small_patch14_reg4_dinov2.lvd142m`
