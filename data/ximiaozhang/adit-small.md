# XimiaoZhang/ADiT-Small

## Resumen

ADiT-Small es un backbone Transformer ligero desarrollado por XimiaoZhang (vinculado al proyecto cnulab/ADiT) especificamente disenado para deteccion visual de anomalias (visual anomaly detection). A diferencia de los ViT de proposito general, ADiT se destila a partir de un modelo profesor para producir caracteristicas que son directamente utiles en tareas de deteccion de anomalias, tanto en enfoques basados en retrieval como en reconstruccion. El modelo forma parte de una familia de tres tamanos (Small, Base, Large).

Con solo 3,12 millones de parametros, 144 canales de caracteristica y un patch size de 16, ADiT-Small es un modelo extremadamente compacto pensado para extraccion de caracteristicas de imagen, no para generacion de texto. Genera un token CLS global (vector de 144 dimensiones) y tokens de patch densos (1024 x 144 para una entrada de 512x512), que despues se usan como referencia para detectar anomalias en imagenes industriales o de inspeccion.

La relevancia del modelo reside en su eficiencia: al ser tan pequeno, puede desplegarse en hardware modesto y ejecutarse en pipelines de inspeccion en tiempo real. El paper asociado (arXiv:2508.12931) describe la tecnica de destilacion de anomalias que da nombre al modelo. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) ligero con destilacion de anomalias (ADiT) |
| Parametros totales | 3.128.988 (3,12 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 512x512 en el ejemplo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (modelo de vision; la model card declara "en" como idioma de documentacion) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `model_with_heads.safetensors`) |

## Arquitectura y entrenamiento

ADiT-Small es un Vision Transformer compacto con patch size de 16 y 144 canales de caracteristica. La innovacion principal, segun el titulo del paper ("Anomaly-Distilled Lightweight Transformers for Visual Anomaly Detection"), es la destilacion de un modelo profesor de mayor capacidad hacia un backbone ligero, de modo que las representaciones internas queden alineadas con las necesidades de la deteccion de anomalias en lugar de con tareas genericas de clasificacion. El modelo expone dos salidas: `x_norm_clstoken` (caracteristica global, [1, 144]) y `x_norm_patchtokens` (caracteristicas densas por patch, [1, 1024, 144] para 512x512).

El repositorio incluye dos ficheros de pesos: `model.safetensors` (solo backbone, suficiente para extraccion de caracteristicas) y `model_with_heads.safetensors` (backbone mas cabezas de proyeccion, para fine-tuning continuado). La conversion preserva nombres, formas, dtypes y valores de los tensores, con hashes SHA-256 verificables en `weights_manifest.json`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF/DPO (no aplicable en vision). El checkpoint de entrenamiento no incluye estado de optimizador ni scheduler.

## Capacidades

- Extraccion de caracteristicas globales de imagen (token CLS de 144 dimensiones).
- Extraccion de caracteristicas densas por patch (1024 tokens de 144 dimensiones para 512x512).
- Soporte para deteccion de anomalias basada en retrieval (comparacion contra caracteristicas de referencia normales).
- Soporte para deteccion de anomalias basada en reconstruccion (mediante modulos de reconstruccion entrenados aparte).
- Fine-tuning con cabezas de proyeccion incluidas en `model_with_heads.safetensors`.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- No es un modelo de vision-lenguaje: no procesa prompts ni genera descripciones.

## Casos de uso

- Inspeccion industrial en linea de produccion: el modelo extrae caracteristicas de cada pieza y un detector de retrieval las compara contra un banco de referencia de piezas correctas; su tamano (3,12 M de parametros) permite ejecutarlo en GPUs de gama baja o incluso CPU dentro de la linea.
- Deteccion de defectos en superficies (MVTec-AD y similares): usando las caracteristicas densas por patch, se localizan regiones anomalas comparando cada patch contra la distribucion de patches normales.
- Control de calidad en fabricacion electronica: inspeccion de PCB, chips o conectores donde las anomalias son raras y no hay ejemplos etiquetados de defecto; el enfoque no supervisado de ADiT encaja con este escenario.
- Deteccion de anomalias en imagenes medicas o cientificas: al no requerir ejemplos de defecto, se puede usar como extractor de caracteristicas para identificar regiones fuera de la distribucion normal en radiografias o micrografias.
- Preprocesado en pipelines de vision por computador: como extractor de features ligero para tareas downstream (clasificacion, segmentacion) cuando el presupuesto computacional es limitado.
- Fine-tuning sobre dominios especificos: con `model_with_heads.safetensors` y el script de restauracion, se puede adaptar el backbone a un nuevo dominio industrial con pocas imagenes normales.
- Prototipado e investigacion en deteccion de anomalias: al ser Apache-2.0 y muy pequeno, sirve como baseline reproducible para comparar metodos de deteccion.

## Benchmarks y rendimiento

Resultados reportados por el proyecto en MVTec-AD con deteccion multi-clase basada en retrieval (porcentajes). Son resultados declarados por el autor, no una evaluacion independiente.

| Metrica | Valor |
|---|---|
| I-AUC | 98,9 |
| P-AP | 74,1 |
| PRO | 96,2 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni desglose por categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 3,12 M de parametros en fp32 los pesos ocupan aproximadamente 12,5 MB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con CUDA (RTX 3060, RTX 4090, A100, H100); el modelo no necesita GPU de gama alta.
- Cabe en GPU consumer: si, en practicamente todas; tambien es viable en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch nativo (el repositorio usa `get_model("adit/adit_small")` del proyecto cnulab/ADiT); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparativa rigurosa con otros backbones de deteccion de anomalias (por ejemplo, variantes de ViT de proposito general o modelos especializados como PatchCore con backbones ResNet). Se indica "no disponible".

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ADiT-Small | 3,12 M | imagen 512x512 | Apache-2.0 | Hugging Face |
| ADiT-Base | no disponible | no disponible | Apache-2.0 | Hugging Face |
| ADiT-Large | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado en vision: no genera texto, no soporta prompts, tool calling ni razonamiento multi-paso.
- No es un detector de anomalias por si solo: requiere caracteristicas de referencia normales o modulos de reconstruccion entrenados; el repositorio solo aporta el backbone.
- Los resultados de MVTec-AD son reportados por el autor y no han sido verificados de forma independiente.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de los datasets de deteccion de anomalias.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos/negativos en la deteccion segun el umbral y la calidad de las referencias normales.
- La licencia Apache-2.0 permite uso comercial, pero el autor remite a la declaracion del README del proyecto fuente; conviene verificar la licencia del codigo de entrenamiento en cnulab/ADiT.
- `config.json` es metadata descriptiva, no una integracion con Transformers AutoModel; hay que usar el codigo del proyecto ADiT.
- El checkpoint no incluye estado de optimizador ni scheduler, lo que limita reanudar entrenamientos exactamente donde se dejaron.

## Enlaces

- Hugging Face: https://huggingface.co/XimiaoZhang/ADiT-Small
- Modelo Base: https://huggingface.co/XimiaoZhang/ADiT-Base
- Modelo Large: https://huggingface.co/XimiaoZhang/ADiT-Large
- Paper: https://arxiv.org/abs/2508.12931
- Codigo: https://github.com/cnulab/ADiT
