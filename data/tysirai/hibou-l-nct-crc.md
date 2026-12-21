# tysirai/Hibou-L-NCT-CRC

## Resumen

Hibou-L-NCT-CRC es un modelo de clasificacion multiclase de imagenes histopatologicas publicado por TysirAI. No es un modelo de lenguaje: se trata de un clasificador de tejidos que combina un encoder Vision Transformer preentrenado en patologia (Hibou-L, de HistAI) con una cabeza lineal de regresion logistica entrenada para distinguir las nueve clases de tejido del conjunto NCT-CRC-HE. El modelo se distribuye como un grafo "hosted" de la libreria `tysirai`, que carga los pesos del encoder desde el repositorio original `histai/hibou-L` en un commit fijo y verifica su SHA-256, de modo que el repositorio solo aloja la cabeza lineal.

El problema que resuelve es la clasificacion automatica de parches de tejido colorrectal (tejido tumoral, estroma, musculo, mucosa, tejido adiposo, etc.) en flujos de analisis digital de patologia. Su relevancia practica radica en que reutiliza un encoder fundacional de patologia ya entrenado y solo ajusta una cabeza lineal sobre 100.000 parches de NCT-CRC-HE-100K, lo que da un modelo ligero y reproducible con metricas publicadas sobre CRC-VAL-HE-7K: balanced accuracy 0,927, accuracy 0,942 y macro F1 0,922.

El modelo esta marcado explicitamente como "research use only; not for diagnosis" y no debe emplearse en decision clinica. La licencia es Apache-2.0 para codigo y pesos, con datos de entrenamiento bajo CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (encoder Hibou-L) + cabeza lineal de regresion logistica |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors (cabeza lineal en el repo; encoder cargado desde histai/hibou-L) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imagenes por parche. El backbone es el encoder Hibou-L, un Vision Transformer fundacional para patologia descrito en Nechaev et al. (arXiv:2406.05074). Sobre sus caracteristicas congeladas se ajusta una cabeza de regresion logistica de scikit-learn sobre caracteristicas estandarizadas (la estandarizacion queda plegada en la cabeza), con C = 1. El hiperparametro C se selecciono maximizando balanced accuracy sobre un 10 % de holdout de NCT-CRC-HE-100K.

El entrenamiento de la cabeza usa NCT-CRC-HE-100K (100.000 parches) y evalua sobre CRC-VAL-HE-7K bajo el protocolo `histo/crc@v1`. El encoder no se reentrena: sus pesos se cargan desde `histai/hibou-L` en el commit `31a3b9fe` con comprobacion de SHA-256. El repositorio de ese encoder esta restringido (gated), por lo que es necesario aceptar sus terminos en el Hub y configurar un token de Hugging Face. La receta de ajuste es `probe/1` (`src/tysirai/packs/histo/recipes/hibou-l-crc-v1.yaml`).

## Capacidades

- Clasificacion multiclase de parches histopatologicos en las nueve clases de tejido de NCT-CRC-HE.
- Salidas por lote: logits (`cls:logits`, tensor B x C), probabilidades opcionales (`cls:probs`) y etiqueta predicha opcional (`cls:label`, int64).
- Entrada de tipo imagen (`images`), procesada por lotes.
- Inferencia reproducible con verificacion de integridad de pesos del encoder (SHA-256).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un clasificador de vision.

## Casos de uso

- Clasificacion de parches en pipelines de patologia digital: el modelo recibe lotes de parches extraidos de laminas WSI y devuelve logits y etiquetas para las nueve clases de tejido, lo que permite construir mapas de tejido a nivel de parche.
- Preetiquetado para anotacion: usar las probabilidades (`cls:probs`) como sugerencia inicial en herramientas de anotacion, reduciendo el trabajo manual de patologos sobre grandes volumenes de parches.
- Control de calidad de datasets: clasificar parches de un conjunto nuevo para detectar clases mal etiquetadas o desbalanceadas antes de entrenar otros modelos.
- Extraccion de caracteristicas para modelos aguas abajo: aprovechar el encoder Hibou-L congelado para generar embeddings de parche que alimenten clasificadores o modelos de supervivencia.
- Investigacion en biomarcadores morfologicos: cuantificar la proporcion de tejido tumoral frente a estroma o musculo en cohortes de estudio, con metricas de balanced accuracy de referencia (0,927 en CRC-VAL-HE-7K).
- Evaluacion comparativa de encoders de patologia: servir como linea base reproducible (cabeza logistica simple sobre encoder congelado) frente a otros encoders fundacionales.
- Docencia y reproduccion de experimentos: el grafo `tysirai` y la receta `probe/1` permiten reproducir el ajuste y la evaluacion con el protocolo `histo/crc@v1`.

## Benchmarks y rendimiento

Evaluacion publicada en la model card sobre CRC-VAL-HE-7K (protocolo `histo/crc@v1`):

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,927 (IC 95 %: 0,920 a 0,933) |
| Accuracy | 0,942 |
| Macro F1 | 0,922 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano de pesos no se indica y el recuento de parametros no esta verificado).
- GPU recomendadas: no disponible en la informacion proporcionada; al ser un Vision Transformer de patologia, se espera que requiera GPU para inferencia por lotes, pero no hay datos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la via documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/Hibou-L-NCT-CRC@v1")`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput: no disponibles.
- Requisito adicional: token de Hugging Face con acceso aceptado al repositorio restringido `histai/hibou-L`.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencia estructural, el modelo se apoya en el encoder `histai/hibou-L` (Apache-2.0), pero no se han publicado metricas de alternativas en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hibou-L-NCT-CRC | no disponible | no aplica | balanced accuracy 0,927 en CRC-VAL-HE-7K | Apache-2.0 | Hub, requiere acceso a histai/hibou-L |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivo en investigacion: la model card indica "Research use only; not for diagnosis". No debe emplearse en diagnostico clinico ni en decisiones medicas.
- El encoder `histai/hibou-L` esta restringido (gated): sin aceptar sus terminos y configurar un token de Hugging Face, el grafo no puede cargar los pesos.
- El repositorio solo contiene la cabeza lineal; los pesos del encoder se descargan de otro repositorio en un commit fijo, por lo que la reproducibilidad depende de la disponibilidad de ese commit.
- Sesgos conocidos: no disponibles. Al entrenarse sobre NCT-CRC-HE-100K, el rendimiento puede degradarse en dominios de coloracion, escaneres o tejidos distintos de los del conjunto.
- Riesgo de alucinacion: no aplica como tal (es un clasificador), pero si existe riesgo de clasificaciones erroneas con confianza alta; se recomienda usar las probabilidades y umbrales de rechazo.
- Limitaciones de contexto o idioma: no aplica; no procesa texto.
- Restricciones de licencia: codigo y pesos Apache-2.0; datos de entrenamiento CC-BY-4.0, lo que exige atribucion si se redistribuyen.
- Caveat para produccion: el modelo no esta validado clinicamente y las metricas publicadas corresponden a un unico conjunto de validacion (CRC-VAL-HE-7K).

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Hibou-L-NCT-CRC
- Paper: Nechaev et al., Hibou: A Family of Foundational Vision Transformers for Pathology, arXiv:2406.05074 (https://arxiv.org/abs/2406.05074)
- Codigo original: https://github.com/HistAI/hibou
- Pesos originales del encoder: https://huggingface.co/histai/hibou-L
- Dataset de entrenamiento: tysirai/NCT-CRC-HE-Cls@v1
- Receta de ajuste: src/tysirai/packs/histo/recipes/hibou-l-crc-v1.yaml (en el repositorio de TysirAI)
