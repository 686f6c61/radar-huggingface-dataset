# prasannareddyp/SPM

## Resumen

SPM (Shuffle PatchMix) es el conjunto de modelos fuente publicado por Prasanna Pulakurthi (usuario `prasannareddyp` en Hugging Face) para el articulo de ICIP 2025 titulado "Shuffle PatchMix Augmentation with Confidence-Margin Weighted Pseudo-Labels for Enhanced Source-Free Domain Adaptation". No es un modelo de lenguaje ni un modelo fundacional generativo, sino una coleccion de clasificadores de imagen preentrenados en dominios fuente sobre los que se aplica la metodologia de adaptacion de dominio sin acceso a datos fuente (source-free domain adaptation, SFDA).

El repositorio (1,6 GB) contiene los checkpoints fuente de las arquitecturas ResNet empleadas en el articulo, una por benchmark: ResNet-18 para PACS, ResNet-101 para VisDA-C y ResNet-50 para DomainNet-126, Office-31 y Office-Home. El pipeline declarado es `image-classification` y la libreria es PyTorch.

Su relevancia es practica y reproducible: el codigo del articulo espera los modelos fuente en una ruta concreta (`output/<dataset>/source/`) y los descarga automaticamente si faltan; este repositorio los pone a disposicion publica bajo licencia MIT para que otros investigadores reproduzcan los experimentos de SFDA sin reentrenar logisticamente los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales ResNet (ResNet-18, ResNet-50, ResNet-101 segun dataset) |
| Parametros totales | No disponible (ResNet-18 ~11,7 M; ResNet-50 ~25,6 M; ResNet-101 ~44,5 M como referencia estandar de la arquitectura, no confirmado en el repo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica: no es un modelo de lenguaje; la entrada es una imagen |
| Tipos de cuantizacion | No disponible (el repo publica checkpoints PyTorch; no se documentan versiones GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | No disponible (no es multilingue textual; clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | Checkpoints de PyTorch (`pytorch`, `state_dict`/`torch.save`); libreria declarada `pytorch` |

Informacion adicional disponible: el repositorio ocupa 1,6 GB y se descarga con `hf download prasannareddyp/SPM --local-dir output`, con destino `output/<dataset>/source/`. La correspondencia dataset-backbone es PACS (ResNet-18), VisDA-C (ResNet-101), DomainNet-126 (ResNet-50), Office-31 (ResNet-50) y Office-Home (ResNet-50). No se indican epochs, metricas ni precision (FP32/BF16) de los checkpoints.

## Arquitectura y entrenamiento

SPM se apoya en clasificadores convolucionales ResNet preentrenados sobre los dominios fuente de los cinco benchmarks de clasificacion de imagenes citados. La innovacion del articulo no reside en la arquitectura base, sino en el procedimiento de adaptacion sin acceso a datos fuente: una aumentacion de datos llamada Shuffle PatchMix, combinada con pseudo-etiquetas ponderadas por confianza y margen (confidence-margin weighted pseudo-labels) y aprendizaje contrastivo.

El flujo tipico de SFDA toma un modelo fuente preentrenado (los checkpoints de este repositorio), un dominio objetivo sin etiquetar y genera pseudo-etiquetas en el dominio objetivo para reentrenar o afinar el modelo, mejorando la transferencia entre dominios sin necesidad de conservar los datos del dominio fuente por restricciones de privacidad o almacenamiento. El repositorio en Hugging Face solo distribuye los modelos fuente empaquetados para ese flujo; no publica el codigo de entrenamiento (esta en GitHub) ni los resultados del procedimiento de adaptacion.

No se proporciona en la model card informacion sobre el numero de imagenes de entrenamiento, composicion del dataset, uso de RLHF/DPO (no aplica a clasificadores), optimizador, learning rate ni duracion del entrenamiento de los modelos fuente. Tampoco se documenta ningun mecanismo tecnico adicional (decodificacion especulativa, atencion lineal, adaptadores, etc.).

## Capacidades

- Clasificacion de imagenes en los dominios fuente de PACS, VisDA-C, DomainNet-126, Office-31 y Office-Home.
- Extraccion de representaciones visuales mediante ResNet (utilizable como backbone congelado o ajustable).
- Punto de partida para pipelines de source-free domain adaptation (SFDA) que aplican Shuffle PatchMix, pseudo-etiquetado ponderado por margen y aprendizaje contrastivo.
- Base para experimentos de adaptacion unsupervised domain adaptation (UDA/SFDA) con benchmarks estandar.
- Integracion con PyTorch (`torchvision`/`timm` para cargar los `state_dict` de los ResNet).
- No soporta generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, agentes, modo thinking ni capacidades multimodales mas alla de clasificacion de imagen.
- Soporte multilingue: no aplica; no hay interfaz de lenguaje natural.

## Casos de uso

- Reproduccion de resultados de ICIP 2025: cargar los checkpoints de `output/<dataset>/source/` y ejecutar el procedimiento del repositorio de GitHub para obtener metricas de accuracy en el dominio objetivo y compararlas con otros metodos de SFDA.
- Investigacion en privacidad y transferencia de dominio: cuando no se pueden compartir los datos fuente por politica de datos, estos checkpoints actuan como unico punto de partida para adaptarse a un dominio objetivo nuevo.
- Evaluacion comparativa de tecnicas de aumentacion: usar los mismos modelos fuente para medir el impacto de Shuffle PatchMix frente a otras aumentaciones (CutMix, MixUp, Copy-Paste) en un benchmark controlado.
- Base para aprendizaje contrastivo en vision: reutilizar las representaciones ResNet para entrenar cabezas contrastivas o de clasificacion en dominios objetivo con pseudo-etiquetas.
- Prototipado academico de pseudo-etiquetado: probar heuristicas de ponderacion por margen de confianza sobre pseudo-etiquetas generadas por estos ResNet y medir la ganancia respecto a un umbral fijo.
- Investigacion en clasificacion de imagen: usar los modelos como clasificadores ResNet preentrenados en PACS, Office-Home o DomainNet-126 para experimentos de transferencia y evaluacion de robustez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye metricas de accuracy en PACS, VisDA-C, DomainNet-126, Office-31 u Office-Home, ni resultados tras la adaptacion SFDA. El articulo en arXiv (2505.24216) contiene los numeros originales, pero no han sido incorporados a la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del backbone. ResNet-18 (~11,7 M de parametros) requiere menos de 1 GB en FP32 a lote 1; ResNet-50 (~25,6 M) y ResNet-101 (~44,5 M) requieren aproximadamente 1-2 GB en FP32 a lote 1. Estas cifras son estimaciones de referencia, no datos publicados en el repositorio.
- GPU recomendadas: cualquier GPU CUDA capaz de ejecutar PyTorch; para entrenamiento o adaptacion con lotes medios, A100, H100 o RTX 4090 son opciones tipicas. Para inferencia aislada, una GTX/RTX de gama media es suficiente.
- Cabe en GPU consumer: si. ResNet-50 y ResNet-101 entran holgadamente en GPUs de 8 GB, 12 GB o 16 GB con lotes moderados. ResNet-18 cabe incluso en GPUs de 4 GB.
- Opciones de despliegue: PyTorch nativo (`torch.load` + `torch.nn.Module`), TorchScript/ONNX (no se distribuye conversion oficial, hay que generarla), y `torchvision.models`/`timm` para la arquitectura. No se publican versiones vLLM, llama.cpp, Ollama ni TGI (no aplican al modelo).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se especifican en el repositorio modelos comparables de SFDA con checkpoints publicados en Hugging Face ni metricas que permitan comparativa directa. Como referencia de categoria (no de rendimiento), otros trabajos de SFDA publican modelos fuente ResNet sobre los mismos benchmarks (PACS, Office-Home, VisDA-C), pero la informacion disponible no permite extraer comparaciones con datos.

| Modelo | Backbone | Datasets | Contexto/imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPM (`prasannareddyp/SPM`) | ResNet-18/50/101 | PACS, VisDA-C, DomainNet-126, Office-31, Office-Home | No aplica | MIT | HF + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no sirve para generacion de texto, agentes ni tool calling. El uso de este modelo esta restringido a clasificacion de imagenes y adaptacion de dominio.
- Los checkpoints son modelos fuente; su rendimiento en un dominio objetivo sin adaptar sera degradado (domain shift) hasta aplicar el procedimiento SFDA del repositorio de GitHub.
- Sesgos conocidos: no se documentan sesgos concretos, pero cualquier sesgo heredado de los datasets PACS, VisDA-C, DomainNet, Office-31 y Office-Home se traslada al modelo. Las clases y dominios son de investigacion, no cubren aplicaciones reales.
- Riesgo de alucinacion: no aplica como tal (clasificacion), pero las pseudo-etiquetas generadas en SFDA pueden ser incorrectas en clases confundibles; la ponderacion por margen de confianza del articulo es precisamente una mitigacion.
- Restricciones de licencia: MIT, permite uso comercial y modificacion con atribucion. No obstante, los datasets de origen (PACS, VisDA-C, DomainNet, Office-31, Office-Home) tienen licencias propias; verificar antes de distribuir derivados.
- Caveat de produccion: no se han publicado metricas de rendimiento ni de robustez en la info disponible; no usar en produccion sin evaluar en el dominio destino.
- Idiomas: no aplica para texto; las clases y etiquetas provienen de los benchmarks en ingles.
- Tamano del repo: 1,6 GB por los checkpoints de los cinco dominios; descargar solo el dataset necesario si se usa `hf download` selectivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prasannareddyp/SPM
- Articulo en arXiv: https://arxiv.org/abs/2505.24216
- Codigo en GitHub: https://github.com/PrasannaPulakurthi/SPM
