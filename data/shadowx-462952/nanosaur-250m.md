# shadowx-462952/Nanosaur-250M

## Resumen

Nanosaur-250M es un modelo de generacion texto-a-imagen (T2I) de 250 millones de parametros especializado en ilustraciones, desarrollado por el autor de Hugging Face shadowx-462952. No es un finetune de un modelo existente, sino un entrenamiento desde cero pensado para demostrar eficiencia computacional: segun la model card, se entreno en 42 horas sobre una unica GPU. Se distribuye bajo licencia MIT y esta orientado explicitamente a investigacion, no a produccion comercial de calidad fotorrealista.

El sistema se compone de dos piezas entrenadas: un VAE denominado PS-VAE (150M parametros) que comprime la representacion de DINOv3 a un espacio latente de 96 canales con compresion espacial 16x, y DeCo, un transformer de difusion de 250M parametros con una cabeza MLP ancha por parche al estilo DDT. Como codificador de texto emplea Google Gemma 3 270M, descargado aparte desde Hugging Face.

Su relevancia es doble: por un lado, propone una receta de entrenamiento T2I de bajo coste reproducible con scripts incluidos (entrenamiento del VAE y del modelo de difusion); por otro, integra tecnicas recientes como SPRINT, x-prediction con V-loss, flow matching y perdida SIGReg de LeJEPA. El repositorio incluye una interfaz Gradio para inferencia y un informe tecnico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DeCo) con cabeza MLP ancha por parche, similar a DDT; VAE PS-VAE con encoder DINOv3; codificador de texto Gemma 3 270M |
| Parametros totales | 250M (DeCo) + 150M (PS-VAE) + 270M (codificador de texto Gemma 3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.pt` (VAE) y `.pth` (modelo de difusion) |
| Espacio latente | 96 canales, compresion espacial 16x |
| Resolucion de inferencia | 1024x1024 (segun requisitos de VRAM) |
| Tamano del repo | 1.9 GB |

## Arquitectura y entrenamiento

El modelo combina un VAE semantico y un transformer de difusion. El PS-VAE se entrena en dos etapas: primero una etapa S-VAE con encoder y decoder semanticos manteniendo congelado DINOv3, y despues un ajuste fino del modelo completo incluyendo el encoder DINOv3. El encoder se inicializa desde `timm/vit_base_patch16_dinov3.lvd1689m` y el decoder se entrena desde cero siguiendo el enfoque VA-VAE. El espacio latente resultante tiene 96 canales y compresion espacial 16x.

DeCo es un transformer de difusion con una cabeza MLP ancha por parche al estilo DDT, que incorpora SPRINT (implementacion de SpeedrunDiT), x-prediction con V-loss (de JiT) y flow matching basado en minRF. La perdida SIGReg proviene de LeJEPA. El entrenamiento completo, segun la model card, se realizo en 42 horas sobre una sola GPU, partiendo de cero. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables de forma tipica en T2I). Los scripts de entrenamiento incluidos usan AFHQ 256x256 como dataset de ejemplo, y el autor indica que debe sustituirse por un dataset de ilustracion anime para replicar el modelo.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en resolucion 1024x1024.
- Acepta prompts en formato de etiquetas (tags) o en lenguaje natural.
- Especializado en ilustraciones, no en fotorrealismo ni en imagenes de proposito general.
- Incluye una interfaz Gradio para generacion interactiva de imagenes.
- Incluye scripts reproducibles para el entrenamiento del VAE y del modelo de difusion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en eficiencia de entrenamiento T2I: sirve como referencia reproducible de un pipeline completo (VAE + difusion) entrenado en 42 horas con una sola GPU, util para estudiar recetas de bajo coste.
- Experimentacion academica con arquitecturas de difusion: permite probar variantes de DeCo, SPRINT, flow matching o x-prediction partiendo de un codigo base funcional y pesos publicados.
- Generacion de ilustraciones de prototipo: adecuado para bocetos y pruebas conceptuales donde la calidad visual no es critica y prima la velocidad de iteracion.
- Estudio del uso de DINOv3 como encoder semantico: el PS-VAE permite analizar como se preserva el contenido semantico en un latente de 96 canales con compresion 16x.
- Docencia y formacion: los scripts de entrenamiento por etapas (cache de latentes, entrenamiento del VAE, entrenamiento de difusion) sirven como material didactico para explicar pipelines T2I completos.
- Benchmarking de compresion latente: comparar el PS-VAE frente a VAEs convencionales en tareas de reconstruccion y generacion sobre datasets de ilustracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como FID, CLIP score, MMLU, HumanEval ni GSM8K (no aplicables en su mayoria a un modelo T2I). El unico dato de rendimiento reportado es el tiempo de entrenamiento: 42 horas en una GPU.

## Requisitos de hardware

- VRAM para inferencia: 8 GB para generar a 1024x1024, segun la model card.
- VRAM recomendada para entrenamiento: 24 GB.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU CUDA con al menos 8 GB para inferencia y 24 GB para entrenamiento.
- Cabe en GPU de consumo con 8 GB o mas de VRAM (por ejemplo, gama RTX 3060/4060 en adelante), condicionado a la resolucion de 1024x1024.
- Sistema operativo: Linux; Python 3.12+; gestor de dependencias UV.
- Opciones de despliegue: interfaz Gradio incluida (`inference_diffusion_model.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la informacion proporcionada. Como referencia estructural, se puede contrastar con otras familias T2I de difusion, pero sin cifras de rendimiento verificadas no es posible establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanosaur-250M | 250M (DeCo) + 150M (VAE) + 270M (text encoder) | no disponible | MIT | Hugging Face | Entrenado desde cero, orientado a investigacion |
| Alternativas T2I de difusion | no disponible | no disponible | no disponible | no disponible | Sin datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- Modelo orientado a investigacion: el autor advierte explicitamente que no es un modelo T2I de proposito general y que no debe esperarse una calidad visual comparable a la de modelos corporativos.
- Especializado en ilustraciones: su rendimiento en fotorrealismo u otros dominios no esta garantizado.
- Riesgo de sesgos: al entrenarse sobre un dataset de ilustracion (no detallado), puede heredar sesgos de estilo, composicion y representacion del corpus; no se documentan analisis de sesgo.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir imagenes incoherentes o que no respeten fielmente el prompt.
- Idiomas: no se especifican los idiomas soportados por el codificador de texto ni el comportamiento multilingue.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el codificador de texto Gemma 3 270M se rige por sus propios terminos de Google y requiere aceptarlos en Hugging Face.
- Dependencia externa: requiere descargar Gemma 3 270M por separado, lo que anade un paso de configuracion y posibles restricciones de acceso.
- Reproducibilidad: los scripts de entrenamiento usan AFHQ 256x256 como ejemplo; replicar el modelo requiere sustituirlo por un dataset de ilustracion no incluido.
- Entorno: requiere Linux, Python 3.12+ y UV; no se documenta soporte para otros sistemas operativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shadowx-462952/Nanosaur-250M
- Paper PS-VAE: https://arxiv.org/abs/2512.17909
- Paper DeCo: https://arxiv.org/abs/2511.19365
- Paper SPRINT: https://arxiv.org/abs/2510.21986
- Paper JiT (x-prediction con V-loss): https://arxiv.org/abs/2511.13720
- Encoder DINOv3 (timm): https://huggingface.co/timm/vit_base_patch16_dinov3.lvd1689m
- Codificador de texto Gemma 3 270M: https://huggingface.co/google/gemma-3-270m
- VA-VAE / LightningDiT: https://github.com/hustvl/LightningDiT
- minRF (flow matching): https://github.com/cloneofsimo/minRF
- LeJEPA (SIGReg Loss): https://github.com/rbalestr-lab/lejepa
- SpeedrunDiT (implementacion SPRINT): https://github.com/SwayStar123/SpeedrunDiT
