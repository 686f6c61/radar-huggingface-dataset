# tysirai/BiomedCLIP-NIH-CXR

## Resumen

`tysirai/BiomedCLIP-NIH-CXR` es un modelo de clasificacion multilabel de imagenes de radiografia de torax publicado por TysirAI en diciembre de 2026. No es un modelo entrenado desde cero: se trata de un "rebuild" que reutiliza el codificador de imagen-texto BiomedCLIP de Microsoft (ViT-B/16, 224 px) congelado y le anade una cabeza lineal de 14 salidas, una por cada hallazgo del conjunto NIH ChestX-ray14.

El modelo resuelve la tarea de etiquetado multiple de patologias toracicas a partir de una radiografia, devolviendo logits y probabilidades por hallazgo. Su relevancia es practica para desarrolladores: expone una interfaz estandarizada mediante la libreria `tysirai` (que descarga los pesos del codificador desde un commit fijado y verifica su SHA-256), de modo que la evaluacion reproducible de un baseline medico queda reducida a una llamada `tysirai.load()`.

El repo ocupa 0,0 GB porque no contiene los pesos del codificador, solo la cabeza lineal (`head.safetensors`) y la definicion del modelo. Requiere TysirAI v0.1.7 o superior. Esta marcado explicitamente como uso de investigacion y no para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP multimodal (codificador de imagen ViT-B/16, parche 16, 224 px; texto PubMedBERT-256) con cabeza lineal de regresion logistica por hallazgo |
| Parametros totales | no disponible (codificador ViT-B/16 de BiomedCLIP; numero exacto no publicado en la card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de imagen 224x224 px, texto auxiliar 256 tokens en el codificador |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea es de clasificacion de imagen; el codificador de texto es PubMedBERT) |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento desconocidos y sujetos a los terminos del NIH Clinical Center |
| Formato de pesos | safetensors (`head.safetensors` en el repo; el codificador se materializa como `model.safetensors` tras la descarga) |

## Arquitectura y entrenamiento

El componente de vision es el codificador de imagen de BiomedCLIP (`microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224`), un transformer de vision tipo ViT-Base con parches de 16x16 sobre entradas de 224x224, preentrenado de forma contrastiva sobre PMC-15M (quince millones de pares imagen-texto biomedicos). El modelo publicado congela ese codificador y le superpone un perceptron lineal de 14 salidas.

La cabeza se entreno con una regresion logistica de scikit-learn por cada uno de los 14 hallazgos de NIH ChestX-ray14, sobre caracteristicas estandarizadas (la estandarizacion queda plegada dentro de la cabeza) y con el hiperparametro C = 10. El entrenamiento uso el split oficial `train_val` con 86.524 imagenes; la seleccion de C se hizo maximizando el AUROC medio en un holdout del 10 % de `train_val` muestreado por pacientes completos. La receta es `src/tysirai/packs/cxr/recipes/biomedclip-nih14-v1.yaml` (protocolo `cxr/nih14@v1`). No se menciona RLHF, DPO ni ajuste fino del codificador.

## Capacidades

- Clasificacion multilabel de imagenes de radiografia de torax en los 14 hallazgos de NIH ChestX-ray14, con salida de logits y probabilidades.
- Salida en dos formatos por lote: `multilabel:logits` (`Tensor(B, K)`) y `multilabel:probs` (`Tensor(B, K)`, opcional).
- Inferencia por lotes sobre entradas de tipo imagen.
- Reutilizacion del codificador de texto de BiomedCLIP a traves de la libreria `tysirai`, aunque la interfaz expuesta en la card solo admite imagenes.
- Fidelidad numerica declarada frente al modelo de referencia: tolerancia absoluta de 0,001 en logits y 0,0001 en probabilidades, con tolerancia relativa 0.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generacion de texto libre.

## Casos de uso

- Investigacion en etiquetado asistido de radiografias: el modelo permite generar probabilidades preliminares para 14 hallazgos sobre conjuntos de radiografias de torax, acelerando la revision manual por parte de personal investigador en estudios de imagen medica.
- Reproduccion de baselines academicos: al fijar los pesos del codificador a un commit concreto y verificar el SHA-256, sirve para comparar resultados de forma reproducible frente a otros clasificadores sobre NIH ChestX-ray14 con el protocolo `cxr/nih14@v1`.
- Prototipado de herramientas de cribado en pipelines de investigacion clinica: la interfaz `images -> logits/probs` se integra directamente en scripts de Python con la libreria `tysirai` para procesar lotes de imagenes desde almacenes de datos.
- Comparacion de enfoques de aprendizaje transferido: como la cabeza es una regresion logistica entrenada sobre caracteristicas congeladas, es util como cierre rápido (ablation) cuando se quiere medir el techo de rendimiento del codificador BiomedCLIP sin ajuste fino.
- Evaluacion de recalibracion y umbralizacion: las probabilidades por hallazgo permiten estudiar umbrales operativos y curvas ROC en los 14 hallazgos, aunque con las reservas de protocolo que indica la card (intervalos recalculados por imagen, no por paciente).
- Educacion y demostraciones tecnicas: ejemplos de uso de modelos multimodal biomedicos en cursos de procesos de imagen medica, ya que la carga del modelo es sencilla y las dependencias estan fijadas.
- Muestreo y curacion de conjuntos de datos: filtrar imagenes candidatas por alta probabilidad en determinados hallazgos antes de una anotacion humana, reduciendo el volumen de revision.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| NIH ChestX-ray14 (test oficial) | AUROC medio de 14 hallazgos | 0,752 (IC 95 %: 0,748-0,757) | Protocolo `cxr/nih14@v1`; el intervalo remuestrea imagenes, no pacientes, por lo que un board por paciente daria un intervalo mas ancho |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la card. Como referencia, un codificador ViT-B/16 con cabeza lineal en fp32 ronda habitualmente 1-2 GB de VRAM, pero es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponibles. El modelo no indica requisitos especificos.
- Ajuste en GPU de consumo: no documentado; la ventana de memoria seria reducida, pero no hay datos del autor.
- Opciones de despliegue: la unica via documentada es la libreria `tysirai` (v0.1.7 o superior) con `tysirai.load("hf://tysirai/BiomedCLIP-NIH-CXR@v1")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI. La primera carga descarga el codificador desde Hugging Face y comprueba su SHA-256.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tysirai/BiomedCLIP-NIH-CXR` | no disponible (ViT-B/16 congelado mas cabeza lineal) | Imagen 224x224 px | AUROC medio 0,752 en NIH14 (test oficial) | MIT (pesos), Apache-2.0 (codigo) | Hugging Face, repo de 0,0 GB con descarga del codificador bajo demanda |
| `microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224` | no disponible | Imagen 224x224 px, texto 256 tokens | no disponible en la card | licencia del modelo original no indicada en la card | Hugging Face |
| Otros clasificadores sobre NIH ChestX-ray14 | no disponible | no disponible | no disponible en la informacion aportada | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la card indica explicitamente "Research use only; not for diagnosis". No debe emplearse en decisiones clinicas ni como dispositivo medico.
- Terminos de datos: los datos de entrenamiento tienen licencia desconocida y se rigen por los terminos del NIH Clinical Center; el autor no aclara el alcance redistributivo del split de NIH ChestX-ray14.
- Protocolo de evaluacion: el intervalo de confianza del AUROC se calcula remuestreando imagenes y no pacientes, por lo que subestima la incertidumbre real; un evaluacion agrupada por paciente daria intervalos mas amplios.
- Sesgos: no se documentan analisis de sesgo por sexo, edad, raza ni por fabricante de equipos de radiografia, a pesar de que el modelo se entrena sobre un unico conjunto estadounidense.
- Alucinacion y falsos positivos: al ser un clasificador multilabel no genera texto, pero las probabilidades pueden sobreestimar hallazgos en imagenes fuera de distribucion o de tecnicas distintas a las de NIH.
- Dependencia externa: los pesos del codificador no estan en el repositorio; requieren descarga desde un commit concreto de Microsoft, lo que introduce fragilidad si ese recurso cambia.
- Idioma y dominio: el codificador de texto esta preentrenado sobre literatura biomedica en ingles (PubMedBERT); no se declaran idiomas soportados ni cobertura multilingue.
- Versionado de la libreria: necesita TysirAI v0.1.7 o superior y el paquete `tysirai`, con riesgo de rotura de compatibilidad entre versiones.
- Sin datos de cuantizacion ni de despliegue en entornos de produccion; no se han publicado mediciones de latencia ni de consumo de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-NIH-CXR
- Codificador BiomedCLIP de Microsoft: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales del codificador: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Paper de BiomedCLIP: https://arxiv.org/abs/2303.00915
- Conjunto de datos PMC-15M: https://huggingface.co/datasets/PMC-15M
- Conjunto de datos de entrenamiento mencionado: tysirai/NIH-ChestXray14-Cls@v1
