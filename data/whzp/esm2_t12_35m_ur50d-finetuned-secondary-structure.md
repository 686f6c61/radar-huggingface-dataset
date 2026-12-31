# whzp/esm2_t12_35M_UR50D-finetuned-secondary-structure

## Resumen

`whzp/esm2_t12_35M_UR50D-finetuned-secondary-structure` es un modelo de lenguaje de proteinas derivado de ESM-2 (Evolutionary Scale Modeling 2), la familia de modelos de Meta AI para representacion y prediccion de secuencias de aminoacidos. En concreto se parte del checkpoint `esm2_t12_35M_UR50D` (12 capas, 35 millones de parametros, entrenado sobre secuencias de UniRef50) y se ajusta fino para la tarea de prediccion de estructura secundaria de proteinas.

El modelo pertenece a la categoria de protein language models (pLM) y su interes radica en que permite clasificar cada residuo de una secuencia como helice, lamina o bucle (y en algunos esquemas, hasta ocho estados DSSP) sin necesidad de alineamientos multiples ni de estructuras experimentales. Con 33.270.976 parametros y un repo de 0,8 GB, es lo bastante pequeno para ejecutarse en CPU o en una GPU de gama media, lo que lo hace util como bloque base en pipelines bioinformaticos.

Se trata de un modelo de subida comunitaria (autor `whzp`), con 1 like y 0 descargas en el momento de la consulta, sin model card publica, sin licencia declarada y sin pipeline asignado en el Hub. Toda la informacion disponible procede de los metadatos del Hub y del checkpoint original de ESM-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT/ESM-2 (encoder, 12 capas, atencion con bias relativo posicional) |
| Parametros totales | 33.270.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el checkpoint base ESM-2 t12 admite secuencias de hasta 512 residuos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (secuencias de aminoacidos, no lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde al encoder transformer de ESM-2, con 12 capas y representacion de tokens a nivel de residuo (vocabulario de aminoacidos de UniProt mas tokens especiales). El checkpoint base `esm2_t12_35M_UR50D` se entrena de forma auto-supervisada con el objetivo de masked language modeling sobre secuencias de UniRef50, lo que le permite capturar dependencias evolutivas y estructurales sin etiquetas.

Sobre ese checkpoint se aplica un ajuste fino supervisado para la tarea de estructura secundaria, lo que anade una cabeza de clasificacion por residuo (o se reutiliza la cabeza de tokens para predecir la etiqueta de estructura secundaria). No se dispone de informacion sobre el dataset de ajuste fino, el numero de epocas, la funcion de perdida, el esquema de etiquetas (3 estados o 8 estados DSSP) ni si se congelaron capas durante el fine-tuning. Tampoco hay datos sobre el numero total de tokens vistos ni sobre tecnicas adicionales como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Prediccion de estructura secundaria por residuo sobre secuencias de proteinas (el proposito declarado en el nombre del checkpoint).
- Extraccion de embeddings por residuo y por secuencia, utiles para tareas aguas abajo como prediccion de contacto, localizacion subcelular o clasificacion funcional.
- Inferencia sobre secuencias individuales de aminoacidos sin necesidad de alineamientos multiples.
- No es un modelo generativo de texto ni de secuencias: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues en el sentido de lenguaje natural; su "alfabeto" son los 20 aminoacidos estandar y caracteres ambiguos.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Anotacion automatica de estructura secundaria en pipelines de genomica estructural: dada una secuencia de aminoacidos, el modelo clasifica cada residuo y genera un fichero de anotacion reutilizable en visores moleculares o en bases de datos internas.
- Filtrado rapido de candidatos en diseno de proteinas: antes de lanzar predicciones estructurales completas con AlphaFold o ESMFold, se usa el modelo para descartar secuencias con plegamientos secundarios inverosimiles.
- Extraccion de embeddings para modelos aguas abajo: los estados ocultos de las 12 capas sirven como caracteristicas para clasificadores de funcion proteica, prediccion de sitios de union o deteccion de mutaciones patogenicas.
- Analisis de variantes y mutaciones: comparar la prediccion de estructura secundaria entre secuencia wild-type y variante para localizar cambios en helices o laminas que puedan explicar perdida de funcion.
- Docencia y prototipado bioinformatico: al ser un modelo de 33 millones de parametros y 0,8 GB de repo, se puede ejecutar en portatiles o en entornos sin GPU para demostrar conceptos de protein language models.
- Integracion en servicios de anotacion a gran escala: con un throughput alto en CPU, se puede procesar un proteoma completo por lotes para generar anotaciones preliminares de estructura secundaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,13 GB solo para pesos (33,27 M de parametros), mas activaciones; en la practica cabe holgadamente en cualquier GPU.
- VRAM estimada en fp16/bf16: aproximadamente 0,07 GB para pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es sobrada para inferencia interactiva.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con al menos 1-2 GB de VRAM disponible.
- Opciones de despliegue: `transformers` con `AutoModel`/`AutoModelForTokenClassification` y `safetensors`; tambien es compatible con el paquete `fair-esm` de Meta si se convierte el checkpoint. No se ha confirmado soporte en vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos de texto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (33 M de parametros) se espera inferencia en decenas de milisegundos por secuencia en CPU moderna, pero es una estimacion, no un dato publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `whzp/esm2_t12_35M_UR50D-finetuned-secondary-structure` | 33,27 M | No disponible (base: 512 residuos) | Estructura secundaria | No disponible | Hugging Face (repo comunitario) |
| `facebook/esm2_t12_35M_UR50D` | 35 M | 512 residuos | Representacion general (MLM) | MIT (repositorio de Meta AI) | Hugging Face |
| `facebook/esm2_t6_8M_UR50D` | 8 M | 512 residuos | Representacion general (MLM) | MIT (repositorio de Meta AI) | Hugging Face |
| `facebook/esm2_t33_650M_UR50D` | 650 M | 512 residuos | Representacion general (MLM) | MIT (repositorio de Meta AI) | Hugging Face |

La comparativa se limita al checkpoint base de ESM-2 porque no se dispone de informacion sobre otros modelos especificamente ajustados para estructura secundaria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no tiene model card publica: se desconoce el dataset de ajuste fino, el esquema de etiquetas y la metodologia de evaluacion, lo que impide validar su calidad de forma independiente.
- Licencia no disponible: no se puede asumir uso comercial sin consultar con el autor del repositorio. El checkpoint base de ESM-2 se distribuye bajo licencia MIT, pero el fine-tuning comunitario no declara terminos propios.
- Riesgo de alucinacion en sentido estricto no aplica (no es generativo), pero si existe riesgo de predicciones erroneas en secuencias fuera de la distribucion de UniRef50, como proteinas disenadas de novo o con aminoacidos no canonicos.
- La longitud maxima de secuencia no esta confirmada en la informacion disponible; se hereda del checkpoint base (512 residuos), por lo que proteinas largas requeriran troceado o estrategias de ventana deslizante.
- El modelo predice estructura secundaria, no terciaria: no sustituye a AlphaFold, ESMFold ni a metodos experimentales.
- Con 0 descargas y 1 like, no hay evidencia de uso en produccion ni de validacion por la comunidad.
- No se ha verificado el pipeline en el Hub, por lo que la integracion con `transformers` puede requerir especificar manualmente la clase de modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/whzp/esm2_t12_35M_UR50D-finetuned-secondary-structure
- Checkpoint base ESM-2 t12 35M: https://huggingface.co/facebook/esm2_t12_35M_UR50D
- Repositorio de ESM en GitHub (Meta AI): https://github.com/facebookresearch/esm
- Paper de ESM-2 (Lin et al., 2022): https://www.biorxiv.org/content/10.1101/2022.07.20.500902v1
