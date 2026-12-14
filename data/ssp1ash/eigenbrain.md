# SSp1ash/Eigenbrain

## Resumen

Eigenbrain es un paquete de inferencia congelado publicado por el usuario SSp1ash en Hugging Face que agrupa tres demostraciones independientes de decodificacion cerebral: clasificacion de senales EEG, decodificacion de lenguaje a partir de actividad neuronal y reconstruccion de imagenes fMRI a partir del dataset NSD (Natural Scenes Dataset). No se trata de un modelo entrenado desde cero, sino de un bundle de pesos y assets congelados que reproducen resultados de investigacion sin reentrenamiento ni ajuste de transformaciones de preprocesado.

El repositorio combina componentes propios (encoders de atencion temporal y por modos, capas de sujeto, proyectores, adaptadores LoRA) con modelos base publicos: `microsoft/Phi-4-mini-instruct` y `BAAI/bge-m3` en la ruta de lenguaje, y un checkpoint unCLIP de gran tamano junto con MindEye2 BrainNetwork y un prior de difusion en la ruta de imagen. El resultado es un pipeline de tres tareas que va desde senales EEG hasta texto decodificado y desde datos CIFTI-4096 de fMRI hasta imagenes PNG reconstruidas.

Su relevancia es acotada pero clara: sirve como referencia reproducible para investigadores en neurociencia computacional y decodificacion cerebral que quieran ejecutar las tres rutas sin reconstruir el entrenamiento. El tamano del repositorio (91,8 GB) y la dependencia de GPU CUDA con almacenamiento considerable lo orientan a entornos de laboratorio, no a despliegues de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal compuesto: encoder de atencion temporal/por modos (EEG), PoE + capa de sujeto + QFormer + tokens BGE + LoRA sobre Phi-4 (lenguaje), PoE anclado + MindEye2 BrainNetwork + prior de difusion + SDXL-unCLIP (imagen) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la ruta de lenguaje decodifica texto en ingles segun la model card) |
| Licencia | MIT (con advertencia sobre licencias de componentes de terceros) |
| Formato de pesos | safetensors y checkpoints PyTorch (`.ckpt`); adaptadores PEFT/LoRA |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: es un bundle de inferencia y replay. La ruta de clasificacion EEG procesa eigenmodos de SEED-V mediante un encoder con atencion temporal y por modos, seguido de una cabeza de 5 clases. La ruta de lenguaje parte de una observacion BCI y un prior, aplica product-of-experts (PoE) con una capa especifica de sujeto, un QFormer que produce tokens alineados con embeddings de BGE-M3 y un adaptador LoRA sobre Phi-4-mini-instruct para generar texto en ingles.

La ruta de imagen opera sobre datos CIFTI-4096 y modos-2000 del sujeto 1 de NSD: usa PoE anclado, la BrainNetwork de MindEye2, un prior de difusion y SDXL-unCLIP para producir reconstrucciones PNG. El checkpoint mas grande es `unclip.ckpt` (unos 18 GB). La model card no detalla el numero de tokens de entrenamiento, la composicion de los datasets ni si se aplico RLHF o DPO en las rutas propias; esos datos figuran como no disponibles.

## Capacidades

- Clasificacion de senales EEG de SEED-V en 5 clases mediante eigenmodos.
- Decodificacion de lenguaje: generacion de texto en ingles a partir de actividad neuronal con Phi-4-mini-instruct y BGE-M3 como base.
- Reconstruccion de imagenes fMRI a imagen para el sujeto 1 de NSD, con metricas a nivel de imagen y salidas cualitativas.
- Ejecucion de inferencia por tarea mediante `run_inference.py` con seleccion de dispositivo (`--device cuda`).
- Descarga orquestada de assets con `download_assets.py`, incluida la opcion `--skip-nsd` para omitir los archivos grandes de imagen.
- Verificacion de integridad mediante `demo/checkpoint_manifest.json`, que mapea nombres del Hub a ficheros locales y registra checksums.
- No se documentan tool calling, function calling, capacidades de agente, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Reproduccion de experimentos de decodificacion EEG: ejecutar la ruta de clasificacion sobre eigenmodos de SEED-V para validar pipelines de preprocesado y comparar predicciones con resultados publicados.
- Investigacion en decodificacion de lenguaje: usar la ruta de lenguaje para estudiar la alineacion entre actividad neuronal y representaciones de un LLM (Phi-4-mini) mediada por BGE-M3 y QFormer.
- Evaluacion de reconstruccion visual: correr los diez ejemplos reservados de NSD Subject-1 y revisar metricas de imagen y reconstrucciones cualitativas en `outputs/nsd_sub01/`.
- Docencia y divulgacion: demostrar de extremo a extremo las tres modalidades de decodificacion cerebral con un unico bundle reproducible y comandos documentados.
- Benchmarking de componentes: sustituir o comparar el prior de difusion, el BrainNetwork o el adaptador LoRA manteniendo el resto del pipeline congelado.
- Auditoria de reproducibilidad: verificar checksums y el mapeo de nombres del manifiesto antes de publicar resultados derivados.
- Prototipado de interfaces BCI en laboratorio: explorar la viabilidad de traducir senales EEG o fMRI a etiquetas o texto en entornos controlados de un solo sujeto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la ruta de imagen escribe metricas a nivel de imagen para diez ejemplos reservados de NSD Subject-1, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la ruta de imagen requiere una GPU CUDA con memoria sustancial y el checkpoint unCLIP pesa unos 18 GB.
- Almacenamiento: el repositorio completo ocupa 91,8 GB; la ruta de clasificacion y lenguaje puede ejecutarse sin los archivos NSD usando `--skip-nsd`.
- GPU recomendadas: no disponibles; la model card solo exige CUDA para la ruta de imagen. Por el tamano del checkpoint, se presume necesario al menos una GPU de gama alta con memoria amplia, pero no se confirma en la documentacion.
- Cabeza en GPU de consumo: no confirmado; la viabilidad en RTX 4090 u otras consumer GPU no se documenta.
- Opciones de despliegue: scripts Python propios (`run_inference.py`, `download_assets.py`) sobre PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eigenbrain (SSp1ash) | Bundle de decodificacion cerebral (EEG, lenguaje, fMRI) | no disponible | no disponible | MIT (componentes de terceros con sus propias licencias) | Hugging Face, 0 descargas |
| MindEye2 | Reconstruccion fMRI a imagen | no disponible en esta ficha | no disponible | no disponible | Referenciado como componente dentro de Eigenbrain |
| Phi-4-mini-instruct | LLM base usado en la ruta de lenguaje | no disponible en esta ficha | no disponible | no disponible | Modelo publico de Microsoft en Hugging Face |
| BGE-M3 | Modelo de embeddings usado en la ruta de lenguaje | no disponible en esta ficha | no disponible | no disponible | Modelo publico de BAAI en Hugging Face |

La comparacion directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; Eigenbrain se distingue por empaquetar tres tareas de decodificacion en un unico bundle reproducible.

## Limitaciones y advertencias

- La ruta de imagen es reconstruccion intra-sujeto para el sujeto 1 de NSD; no es un decodificador de imagenes generalizable entre sujetos.
- El bundle no entrena modelos ni ajusta transformaciones de preprocesado; cualquier cambio de dominio requiere trabajo externo.
- La licencia MIT del repositorio no cubre automaticamente los componentes de terceros: deben revisarse las condiciones de Phi-4, BGE-M3, MindEye2, SDXL-unCLIP y los datos NSD antes de redistribuir o usar comercialmente.
- El idioma de salida de la ruta de lenguaje es el ingles segun la model card; no se documenta soporte multilingue.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de robustez.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado ni resultados de benchmarks publicados; la validacion externa es practicamente inexistente.
- El tamano de 91,8 GB y la dependencia de CUDA limitan su uso a entornos con almacenamiento y GPU adecuados.
- Los pesos estan congelados y los nombres de checkpoint se mapean mediante un manifiesto; renombrar ficheros no altera los bytes ni el estado de evaluacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SSp1ash/Eigenbrain
- Repositorio companion en GitHub: no disponible como URL en la informacion proporcionada (la model card lo menciona sin enlace)
- Modelo base de lenguaje: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Modelo base de embeddings: https://huggingface.co/BAAI/bge-m3
- Dataset NSD: no disponible como URL en la informacion proporcionada
- Paper de MindEye2: no disponible como URL en la informacion proporcionada
