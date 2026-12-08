# XimiaoZhang/ADiT-Large

## Resumen

ADiT-Large es un backbone Transformer ligero disenado especificamente para deteccion visual de anomalias (visual anomaly detection). Lo desarrolla XimiaoZhang y forma parte de la familia ADiT (Anomaly-Distilled Lightweight Transformers), que incluye las variantes Small, Base y Large. El modelo no es un generador de texto ni un modelo de lenguaje: es un extractor de caracteristicas visuales que produce tanto un vector global de imagen como un mapa denso de caracteristicas por parche, pensado para alimentar detectores de anomalias basados en recuperacion (retrieval) o en reconstruccion.

Con 9,68 millones de parametros y un unico fichero de pesos de aproximadamente 0,1 GB, ADiT-Large es extremadamente compacto en comparacion con los backbones de vision habituales (ViT, DINOv2), lo que lo hace apto para despliegue en entornos con recursos limitados o en inferencia de alta frecuencia. Su relevancia actual radica en que propone una alternativa destilada y ligera a los backbones pesados que dominan la deteccion de anomalias industrial, manteniendo resultados competitivos en MVTec-AD.

La arquitectura es un Vision Transformer con tamano de parche 16 y 256 canales de caracteristica. El modelo se publica bajo licencia Apache-2.0 y esta asociado al paper "Anomaly-Distilled Lightweight Transformers for Visual Anomaly Detection" (arXiv:2508.12931) y al repositorio de codigo cnulab/ADiT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) ligero, destilado para deteccion de anomalias |
| Parametros totales | 9.691.408 (9,68 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen, no secuencia de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma de la model card; el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, model_with_heads.safetensors) |
| Canales de caracteristica | 256 |
| Tamano de parche | 16 |
| Resolucion de ejemplo | 512 x 512 (segun script de extraccion) |
| Salidas | x_norm_clstoken [1, 256], x_norm_patchtokens [1, 1024, 256] |

## Arquitectura y entrenamiento

ADiT-Large es un Vision Transformer de tipo backbone con atencion global sobre parches de 16x16 pixeles y 256 canales de embedding. Genera dos salidas: un token CLS normalizado (vector global de 256 dimensiones) y tokens de parche normalizados (mapa denso de 1024 posiciones x 256 dimensiones para una entrada de 512x512). El modelo sigue el esquema de "anomaly distillation" descrito en el paper: se entrena destilando conocimiento desde un modelo profesor hacia un Transformer ligero, de modo que el backbone aprende representaciones utiles para discriminar regiones normales frente a anomalas.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de vision). El repositorio incluye dos ficheros de pesos: `model.safetensors` con solo el backbone para extraccion de caracteristicas, y `model_with_heads.safetensors` con el backbone mas las cabezas de proyeccion para fine-tuning continuado. La conversion preserva nombres, formas, dtypes y valores de los tensores, con hashes SHA-256 en `weights_manifest.json`. El fichero `config.json` es metadata descriptiva, no una integracion con Transformers AutoModel.

## Capacidades

- Extraccion de caracteristicas globales de imagen (token CLS de 256 dimensiones).
- Extraccion de caracteristicas densas por parche (1024 tokens de 256 dimensiones para 512x512).
- Soporte para deteccion de anomalias basada en recuperacion (retrieval) usando caracteristicas de referencia normales.
- Soporte para deteccion de anomalias basada en reconstruccion (requiere modulos de reconstruccion entrenados aparte).
- Fine-tuning personalizado con cabezas de proyeccion incluidas en `model_with_heads.safetensors`.
- Procesamiento de imagenes RGB con normalizacion ImageNet estandar.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No soporta vision-lenguaje ni audio.

## Casos de uso

- Inspeccion industrial de defectos: el modelo extrae caracteristicas de parche que un detector de retrieval compara contra un banco de imagenes normales de linea de produccion; su tamano de 9,68 M permite ejecutarlo en cada estacion de inspeccion sin GPU dedicada.
- Control de calidad en fabricacion de semiconductores: las caracteristicas densas de 1024 posiciones permiten localizar anomalias a nivel de region sobre obleas o componentes, alimentando un modulo de segmentacion de defectos.
- Deteccion de anomalias en imagenes medicas: con fine-tuning sobre un dataset de referencia normal, el backbone sirve para marcar regiones atipicas en radiografias o imagenes de tejido, aprovechando su bajo coste computacional para procesar lotes grandes.
- Monitorizacion visual en video vigilancia: al ser un extractor ligero, puede ejecutarse a alta frecuencia sobre frames para detectar objetos o comportamientos fuera de lo normal, con caracteristicas de parche que localizan la region anomala.
- Preprocesado para pipelines de reconstruccion: las caracteristicas del backbone alimentan un autoencoder o un modelo generativo que reconstruye la imagen y mide el error de reconstruccion como senal de anomalia.
- Investigacion en deteccion de anomalias: sirve como backbone de referencia ligero para comparar metodos de retrieval frente a metodos de reconstruccion sobre MVTec-AD u otros datasets, con la ventaja de requerir solo 0,1 GB de pesos.
- Despliegue en dispositivos edge: con 9,68 M de parametros y pesos safetensors, cabe en memoria de dispositivos embebidos o en CPU para inferencia por lotes en entornos sin GPU.

## Benchmarks y rendimiento

Resultados reportados por el proyecto en MVTec-AD con deteccion multi-clase basada en retrieval (porcentaje). Son resultados del proyecto, no una evaluacion de benchmark nueva:

| Metrica | ADiT-Large |
|---|---|
| I-AUC | 99,3 |
| P-AP | 75,8 |
| PRO | 96,6 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales (por ejemplo, en otros datasets).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el backbone en precision FP32 (9,68 M de parametros, ~39 MB de pesos); el pico de memoria depende del tamano de lote y la resolucion de entrada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch nativo (el repositorio usa `get_model("adit/adit_large")` y `load_file` de safetensors); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks de modelos comparables de la misma categoria (backbones ligeros para deteccion de anomalias) que permitan una comparacion cuantitativa fiable. La model card solo referencia las variantes de la propia familia ADiT:

| Modelo | Parametros | Familia | Licencia |
|---|---|---|---|
| ADiT-Small | no disponible | ADiT | Apache-2.0 |
| ADiT-Base | no disponible | ADiT | Apache-2.0 |
| ADiT-Large | 9,68 M | ADiT | Apache-2.0 |

Para el resto de alternativas (por ejemplo, backbones ViT o DINOv2 usados en deteccion de anomalias), no hay datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- El modelo es un extractor de caracteristicas, no un detector de anomalias completo: requiere caracteristicas de referencia normales o modulos de reconstruccion entrenados para producir una prediccion de anomalia.
- No procesa texto ni soporta tool calling, agentes ni razonamiento multi-paso; no debe evaluarse como modelo de lenguaje.
- La model card solo declara idioma "en", aunque el modelo no opera sobre texto; la etiqueta es meramente administrativa.
- Riesgo de alucinacion no aplicable en el sentido de generacion de texto, pero las caracteristicas extraidas pueden no generalizar a dominios visuales muy distintos de los datos de entrenamiento, lo que degradaria la deteccion.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que limita la evaluacion de robustez y equidad.
- La licencia Apache-2.0 permite uso comercial, pero el autor indica que la licencia la declara el README del proyecto fuente; conviene verificar el repositorio cnulab/ADiT antes de un despliegue comercial.
- `config.json` no es una integracion con Transformers AutoModel; el uso requiere el codigo del repositorio ADiT.
- Los resultados de MVTec-AD son reportados por el proyecto y no han sido replicados de forma independiente en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/XimiaoZhang/ADiT-Large
- Paper: https://arxiv.org/abs/2508.12931
- Codigo: https://github.com/cnulab/ADiT
- Variante Small: https://huggingface.co/XimiaoZhang/ADiT-Small
- Variante Base: https://huggingface.co/XimiaoZhang/ADiT-Base
