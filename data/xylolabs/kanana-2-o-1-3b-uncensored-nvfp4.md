# Xylolabs/kanana-2-o-1.3b-Uncensored-NVFP4

## Resumen

kanana-2-o-1.3b-Uncensored-NVFP4 es una cuantizacion en NVFP4 del modelo multimodal kanana-2-o-1.3b de Kakao Corp., publicada por el usuario Xylolabs en Hugging Face. El modelo base es un modelo omni-modal de 1.3 millones de parametros (segun la nomenclatura del propio identificador) orientado a la generacion de texto a partir de imagenes y texto, con soporte para los idiomas coreano e ingles.

La version publicada aplica cuantizacion NVFP4 mediante la libreria compressed-tensors, lo que reduce el tamano del repositorio a 1.4 GB y permite su despliegue en hardware con requisitos de memoria reducidos. La variante se presenta como "Uncensored", lo que sugiere una modificacion de los filtros de contenido del modelo original, aunque no se documentan los detalles de dicho ajuste en la informacion disponible.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones de uso en Hugging Face antes de poder descargar los pesos. La licencia declarada es kanana-open-license, una licencia propia del ecosistema Kanana de Kakao, con condiciones especificas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.3b (segun identificador; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits), modelos cuantizados mediante compressed-tensors; el repo se etiqueta como 8-bit |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura concreta del modelo base kanana-2-o-1.3b no se detalla en la informacion proporcionada. El pipeline declarado es image-text-to-text y el tag "omnimodal" indica capacidad para procesar multiples modalidades de entrada, con salida en texto. El tag "kanana2_o" sugiere una variante "omnimodal" dentro de la familia Kanana 2 de Kakao Corp.

La version publicada por Xylolabs es una cuantizacion NVFP4 generada con la libreria compressed-tensors, orientada a reducir la huella de memoria para inferencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni de innovaciones tecnicas especificas del modelo base.

## Capacidades

- Generacion de texto a partir de imagenes y texto (image-text-to-text).
- Modelo conversacional: soporta turnos multi-turno.
- Capacidad multimodal: procesamiento de imagenes combinadas con texto.
- Soporte multilingue limitado a coreano e ingles.
- Variante "Uncensored": se presenta sin los filtros de contenido del modelo original, aunque no se documentan los detalles.
- No se dispone de informacion sobre soporte de tool calling, function calling, razonamiento multi-paso ni modo de razonamiento explicito.

## Casos de uso

- Descripcion y etiquetado de imagenes en aplicaciones de vision por computador: el modelo puede generar descripciones textuales de imagenes en coreano o ingles, util para pipelines de indexacion y moderacion.
- Asistentes conversacionales en coreano: el soporte nativo de coreano permite desplegar chatbots orientados a usuarios coreanohablantes con requisitos de memoria reducidos gracias a la cuantizacion NVFP4.
- Procesamiento de documentos con imagenes en entornos con recursos limitados: la cuantizacion de 4 bits reduce el consumo de VRAM, lo que permite ejecutar el modelo en GPUs consumer para tareas de extraccion de informacion visual.
- Prototipado de aplicaciones multimodales en investigacion: el modelo puede servir como base para experimentos de vision-lenguaje en entornos academicos con hardware modesto.
- Generacion de contenido visual asistida: el modelo puede producir texto descriptivo o creativo a partir de imagenes de entrada, util en aplicaciones de contenido sin restricciones de filtrado.
- Evaluacion de modelos cuantizados: la publicacion proporciona un punto de referencia para comparar el impacto de la cuantizacion NVFP4 frente al modelo base en tareas de vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El tamano del repositorio es de 1.4 GB, lo que da una cota superior del espacio en disco necesario para los pesos cuantizados.
- La cuantizacion NVFP4 reduce los requisitos de VRAM frente al modelo base, aunque no se dispone de mediciones concretas de VRAM en inferencia.
- No se especifican GPUs recomendadas en la informacion proporcionada.
- Las arquitecturas NVIDIA Blackwell (por ejemplo, B100/B200) son las que soportan nativamente el formato NVFP4; no se confirma compatibilidad con GPUs Ampere o Ada en la informacion disponible.
- No se detallan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni estimaciones de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-NVFP4 | 1.3b (sin verificar) | no disponible | Si (image-text-to-text) | kanana-open-license | Gated |
| kakaocorp/kanana-2-o-1.3b (base) | 1.3b | no disponible | Si | kanana-open-license | No disponible en la informacion |
| Otros modelos similares | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "Uncensored" puede generar contenido no filtrado, incluido contenido sensible, lo que implica riesgos para despliegues en produccion sin moderacion adicional.
- No se documentan los sesgos del modelo ni la metodologia de la modificacion "Uncensored".
- Riesgo de alucinacion inherente a modelos de lenguaje de esta escala, no cuantificado en la informacion disponible.
- El soporte de idiomas se limita a coreano e ingles, segun los tags del repositorio.
- La licencia kanana-open-license puede imponer condiciones para uso comercial; es necesario revisar los terminos completos antes de un despliegue en produccion.
- El acceso al modelo esta restringido (gated): requiere aceptar condiciones en Hugging Face.
- La cuantizacion NVFP4 puede degradar la calidad de las salidas respecto al modelo base; no se proporcionan mediciones de dicha degradacion.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano real de los pesos ni los requisitos de VRAM.
- La etiqueta "8-bit" en el repositorio es contradictoria con la cuantizacion NVFP4 (4 bits) indicada en los tags; no se aclara la discrepancia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-Uncensored-NVFP4
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Licencia: kanana-open-license (disponible en el repositorio de Hugging Face)
