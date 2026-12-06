# wind342/pythia-1b-append-only-capability-paths

## Resumen

El repositorio `wind342/pythia-1b-append-only-capability-paths` es el banco oficial de rutas de capacidad (capability paths) asociado al articulo *Continual Learning by Append-Only Capability Paths* de Mian Wang (2026), construido sobre el marco Training-Learning-Inference (TLI, arXiv:2611.01345). No se trata de un modelo nuevo con pesos propios: es un conjunto de transformaciones de entrada y salida indexadas por tarea que se acoplan a un backbone Pythia completamente congelado (160M, 410M o 1B) para resolver tareas de clasificacion sin modificar un solo parametro del modelo base.

La propuesta central es convertir el aprendizaje continuo en una construccion de rutas de capacidad desconectables. Cada tarea recibe una ruta ultraligera (1.028 parametros entrenables, unos 4 KB a escala 1B) que envuelve la computacion congelada mediante una proyeccion de entrada y una lectura funcional de salida. Al mantener el backbone intacto (Δθ = 0), se elimina el olvido catastrofico: los logits de tareas anteriores y la generacion nativa de texto permanecen identicos bit a bit tras anadir o retirar rutas.

El modelo es relevante ahora porque ofrece una alternativa empirica al fine-tuning completo y al LoRA interno secuencial, que degradan entre un 16 % y un 26 % la retencion de generacion nativa del modelo. Las rutas comprimidas superan ademas al LoRA secuencial en exactitud en las tres tareas evaluadas (AG News, SST-2, QNLI) con dos ordenes de magnitud menos de parametros entrenables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer decoder-only (Pythia) congelado + rutas de capacidad append-only (proyeccion de entrada P y lectura funcional H) |
| Parametros totales | Backbone Pythia-1B: 1.011.781.632; rutas comprimidas: 1.028 por tarea (3.084 en total para tres tareas); rutas completas P+H: 36.904 para tres tareas |
| Parametros activos | No aplica (no es MoE); entrenables por ruta: 1.028 (comprimida) o ~12.298 (ruta completa P+H) |
| Longitud de contexto | No disponible (heredada del backbone Pythia; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch `.pt` (rutas) cargados via `capability_bank.py`; backbone en safetensors de Hugging Face |

## Arquitectura y entrenamiento

La arquitectura se articula en torno a la ecuacion Y_k(x) = H_ψk(F_θ(P_φk(x))), donde F_θ es la computacion preentrenada de Pythia, mantenida 100 % congelada, P_φk es una proyeccion de entrada especifica de tarea y H_ψk es una lectura funcional de salida que decide el limite de capacidad sobre la representacion continua. La capacidad no se almacena en bloques de pesos, sino que se define como una decision de frontera sobre la lectura de una computacion completa. El repositorio incluye rutas para Pythia-160M, Pythia-410M y Pythia-1B, ademas de un backbone GPT-2 como referencia.

El entrenamiento se realiza por tarea de forma incremental: cada ruta se entrena sobre el backbone congelado y se anade al banco sin tocar las rutas previas ni el backbone. Los datasets empleados son AG News, SST-2, QNLI (GLUE) y CoLA como cuarta tarea para validar el hot-plug. Se publican tres semillas (101, 202, 303) para las rutas comprimidas y completas. La innovacion tecnica principal es la verificacion de invariancia: el SHA-256 del backbone y los logits por ejemplo de tareas anteriores permanecen identicos bit a bit tras acoplar o desacoplar rutas, lo que permite una desinstalacion sin residuo.

## Capacidades

- Clasificacion de texto en tareas especificas: analisis de sentimiento (SST-2), inferencia de lenguaje natural (QNLI), clasificacion de noticias (AG News) y aceptabilidad gramatical (CoLA).
- Aprendizaje continuo sin olvido catastrofico: anadir nuevas rutas no altera el rendimiento en tareas previas.
- Hot-plug y desinstalacion sin residuo: las rutas se acoplan y desacoplan en tiempo de ejecucion con invariancia SHA-256 del backbone.
- Preservacion de la generacion nativa: la retencion de next-token del modelo base se mantiene exacta (128/128 predicciones identicas en la evaluacion reportada).
- Escalado por eje de tamano: rutas disponibles para Pythia-160M, 410M y 1B con el mismo protocolo.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking: es un banco de rutas de clasificacion, no un modelo conversacional.

## Casos de uso

- Clasificacion de noticias en produccion: la ruta de AG News (1.028 parametros) permite etiquetar titulares por categoria sobre un Pythia-1B congelado, con la ventaja de que actualizar el clasificador no degrada ninguna otra capacidad del modelo base.
- Moderacion de opiniones y sentimiento: la ruta SST-2 clasifica polaridad en resenas o comentarios; al ser desconectable, se puede retirar si cambia la politica de moderacion sin dejar rastro en el backbone.
- Filtrado de pares pregunta-respuesta: la ruta QNLI evalua si una frase responde a una pregunta, util en pipelines de RAG para descartar pasajes irrelevantes antes de la generacion.
- Correccion gramatical previa a generacion: la ruta CoLA actua como filtro de aceptabilidad sobre textos de entrada, integrandose como preprocesado sin modificar el modelo generativo.
- Investigacion en aprendizaje continuo: el banco sirve como referencia reproducible (tres semillas, checkpoints completos) para comparar metodos de mitigacion del olvido catastrofico frente a LoRA secuencial o fine-tuning completo.
- Despliegue multi-tenant con aislamiento: en un servicio que atiende varias tareas con un unico backbone congelado, cada cliente recibe su ruta; retirar un cliente equivale a un `detach_path` con invariancia verificable del resto del sistema.
- Auditoria de linaje de modelos: la verificacion SHA-256 del backbone permite demostrar que un clasificador desplegado no ha alterado el modelo base, requisito util en entornos regulados.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre EleutherAI/pythia-1b (tres tareas: AG News, SST-2, QNLI):

| Sistema | Parametros de tarea | AG News | SST-2 | QNLI | Deriva de logits en tareas previas | Retencion next-token nativa |
|---|---:|---:|---:|---:|:---:|:---:|
| Zero-shot Pythia-1B congelado | 0 | 0,6055 | 0,6602 | 0,5195 | 0 | 1,0000 |
| LoRA interno secuencial compartido | 262.144 | 0,8203 | 0,7852 | 0,5898 | No nula | 0,7422–0,8438 (16–26 % corrupto) |
| Rutas completas append-only (P+H) | 36.904 | 0,8750 | 0,8945 | 0,5977 | 0,0 (exacta) | 1,0000 (128/128 exactas) |
| Rutas comprimidas append-only | 3.084 | 0,8281 | 0,9062 | 0,6211 | 0,0 (exacta) | 1,0000 (128/128 exactas) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con modelos de la misma categoria distintos de los citados.

## Requisitos de hardware

- VRAM estimada para inferencia: dominada por el backbone Pythia-1B (aproximadamente 2 GB en fp16, 4 GB en fp32); las rutas anaden unos 4 KB por tarea, por lo que el coste adicional es despreciable.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Pythia-1B en fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes. Para Pythia-160M basta con CPU o GPUs de gama baja.
- Cabe en GPU de consumo: si, tanto Pythia-160M como Pythia-410M y Pythia-1B en cuantizacion fp16 en tarjetas consumer modernas.
- Opciones de despliegue: el repositorio proporciona `capability_bank.py` (PyTorch + Transformers) y `demo_quickstart.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Append-only capability paths (este repo) | 1.028 por tarea sobre backbone de 1B congelado | No disponible | Rutas desconectables, backbone intacto | Apache 2.0 | Hugging Face |
| LoRA interno secuencial (referencia del paper) | 262.144 por conjunto de tareas | No disponible | Adaptadores de bajo rango sobre pesos compartidos | Segun implementacion | No incluido en este repo |
| Fine-tuning completo de Pythia-1B | 1.011.781.632 | No disponible | Modificacion total de pesos | Apache 2.0 (Pythia) | Hugging Face (EleutherAI) |

La comparativa se limita a las alternativas evaluadas en la propia model card; no se dispone de datos de otros metodos de aprendizaje continuo en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito restringido: el banco cubre exclusivamente tareas de clasificacion (AG News, SST-2, QNLI, CoLA); no es un modelo generativo ni conversacional por si mismo.
- Solo ingles: los datasets y las rutas estan entrenados en ingles; no hay soporte multilingue documentado.
- Dependencia del backbone: el rendimiento esta acotado por la calidad de Pythia-1B congelado; las rutas no mejoran capacidades que el backbone no posea.
- Resultados de un unico preprint: las cifras provienen de la model card del autor y del articulo arXiv:2611.01345, sin replicacion independiente conocida en la informacion disponible.
- Sin datos de cuantizacion ni de latencia: no se documenta comportamiento en fp8, int8 ni int4, ni throughput en produccion.
- Riesgo de alucinacion: no aplica a la clasificacion, pero el backbone subyacente conserva los sesgos y riesgos de Pythia si se usa para generacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del backbone Pythia y de los datasets (AG News, GLUE) por separado.
- Repositorio de 0,0 GB y sin descargas ni likes en el momento de la consulta: ecosistema de validacion practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wind342/pythia-1b-append-only-capability-paths
- Dataset de reproducibilidad y checkpoints: https://huggingface.co/datasets/wind342/append-only-capability-paths-evidence
- Preprint (arXiv): https://arxiv.org/abs/2611.01345
- Backbone Pythia-1B: https://huggingface.co/EleutherAI/pythia-1b
- Backbone Pythia-410M: https://huggingface.co/EleutherAI/pythia-410m
- Backbone Pythia-160M: https://huggingface.co/EleutherAI/pythia-160m
- Backbone GPT-2: https://huggingface.co/openai-community/gpt2
