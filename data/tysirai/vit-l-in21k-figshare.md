# tysirai/ViT-L-IN21k-Figshare

## Resumen
`tysirai/ViT-L-IN21k-Figshare` es un clasificador multiclase de imagenes medicas publicado por Tysirai, disenado para tipificar tumores cerebrales en imagenes del conjunto Figshare Brain Tumor Cls. Combina un codificador Vision Transformer preentrenado (ViT-Large, patch 16, 224 px, preentrenamiento en ImageNet-21k y ajuste fino en ImageNet-1k segun la receta AugReg de Steiner et al.) que permanece congelado, con una cabeza lineal de tipo logistic regression.

La propuesta del repositorio no es un modelo de lenguaje sino un artefacto de vision para clasificacion. El peso del codificador no se aloja en el repositorio: se carga desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` en un commit fijado con verificacion SHA-256. La carpeta del repositorio contiene solo la cabeza lineal.

Segun la model card, el modelo reporta una balanced accuracy de 0,935 (intervalo del 95 %: 0,912 a 0,955) y un macro F1 de 0,925 en el pliegue 1 de un protocolo de validacion cruzada. El aviso explicito del autor es que el modelo es solo para investigacion y no debe usarse para diagnostico. La licencia es Apache-2.0 para codigo y pesos, con las condiciones de acceso de ImageNet y CC-BY-4.0 (Figshare) para los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large, patch 16, 224 x 224) con cabeza lineal de regresion logistica multiclase |
| Parametros totales | no disponible (el recuento no esta verificado; no se debe inferir del tamano del repo) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el input es una imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | Apache-2.0 (codigo y pesos); datos: terminos de acceso de ImageNet y CC-BY-4.0 en Figshare |
| Formato de pesos | safetensors (codificador externo en timm; cabeza lineal en el repositorio) |

## Arquitectura y entrenamiento
La arquitectura subyacente es un ViT-Large/16 a 224 px preentrenado con la receta AugReg, siguiendo el articulo de Steiner et al. sobre como entrenar ViT segun datos, aumentacion y regularizacion. El codificador se inicializa en ImageNet-21k y se ajusta en ImageNet-1k, y despues se mantiene congelado. Sobre sus caracteristicas se entrena una cabeza lineal de regresion logistica estandarizada (la estandarizacion va plegada en la cabeza), con C = 0,01 seleccionado por balanced accuracy sobre 269 filas correspondientes al 10 % de pacientes de los pliegues 2 a 5 (semilla 0) y reentrenada sobre todas las 2522 filas de esos cuatro pliegues.

Los datos de entrenamiento de la tarea son `tysirai/Figshare-Brain-Tumor-Cls@v1`. La model card no detalla el numero de imagenes del conjunto completo, la composicion exacta de las clases mas alla de su uso como problema multiclase, ni si el conjunto original aplicaba aumentacion o preprocesamiento especificos. La interfaz expone `images` como entrada de tipo imagen y devuelve `cls:logits` como tensor (B, C) junto con `cls:probs` y `cls:label` opcionales.

No se describen innovaciones tecnicas adicionales mas alla de las del articulo de referencia (AugReg); el componente nuevo es el protocolo de validacion cruzada por pacientes y la cabeza lineal, que asegura una evaluacion con resampleo a nivel de paciente en el protocolo completo, aunque el intervalo reportado se calcula resampleando slices.

## Capacidades
- Clasificacion multiclase de imagenes medicas: el modelo esta entrenado para distinguir tipos de tumor cerebral (meningioma, glioma, tumor pituitario, segun la descripcion de la cabeza en la model card).
- Inferencia por lotes: la interfaz admite un eje de batch (B) en la entrada y devuelve `cls:logits`, `cls:probs` y `cls:label` con el mismo eje.
- Proporciona probabilidades calibradas por la regresion logistica (opcionalmente expuestas como `cls:probs`) y una etiqueta entera como prediccion.
- No soporta tool calling, razonamiento multi-paso, generacion de texto ni agentes, al no ser un modelo de lenguaje.
- No tiene capacidades multilingues ni de audio: el dominio es puramente visual.

## Casos de uso
- Investigacion en clasificacion de tumores cerebrales: reutilizar el modelo como baseline reproducible en experimentos de comparacion de codificadores ViT sobre Figshare Brain Tumor, gracias al pipeline congelado y la cabeza entrenada con protocolo de validacion cruzada.
- Experimentos academicos de aprendizaje por transferencia: congelar el codificador y ajustar cabezas lineales nuevas sobre subconjuntos de Figshare o datos propios, midiendo el impacto del preentrenamiento AugReg.
- Validacion de pipelines de vision medica: servir de referencia para comprobar integraciones de inferencia por lotes (entrada `images`, salida `cls:logits`/`cls:probs`) en sistemas de investigacion.
- Analisis de sensibilidad por paciente: el protocolo de validacion cruzada entre pacientes y el reporte de balanced accuracy permiten reutilizar el modelo para estimar cuan sensible es la clasificacion al nivel de paciente frente a slice.
- Prototipado de sistemas de triaje en investigacion: usando las probabilidades (`cls:probs`) para priorizar casos en un estudio controlado, siempre bajo supervision humana y con la advertencia de no uso diagnostico.
- Segunda opinion en estudios retrospectivos de imagenes: como estimador auxiliar en analisis estadisticos de cohortes donde no se requiere validez clinica regulatoria.

## Benchmarks y rendimiento

Los unicos resultados reportados en la informacion disponible son los del protocolo de validacion cruzada sobre Figshare Brain Tumor Cls:

| Metrica | Valor |
|---|---|
| Balanced accuracy (pliegue 1) | 0,935 (IC 95 %: 0,912 a 0,955, resampleando slices) |
| Accuracy (pliegue 1) | 0,935 |
| Macro F1 (pliegue 1) | 0,925 |
| Tolerancia de fidelidad `cls:logits` | atol 0,001; rtol 0 |
| Tolerancia de fidelidad `cls:probs` | atol 0,0001; rtol 0 |
| Tolerancia de fidelidad `cls:label` | atol 0; rtol 0 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparativas frente a modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; no debe inferirse del tamano del repositorio (0,0 GB) porque el codificador se carga externamente desde timm.
- GPU recomendadas: no se especifican; el codificador ViT-Large/16 a 224 px suele requerir una GPU con memoria dedicada para inferencia por lotes, pero el repositorio no publica valores concretos.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se carga con la libreria `tysirai` (`tysirai.load("hf://tysirai/ViT-L-IN21k-Figshare@v2")`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/ViT-L-IN21k-Figshare | ViT-Large + cabeza logistica | no disponible | no aplica (imagen) | balanced accuracy 0,935 en Figshare (pliegue 1) | Apache-2.0 (datos con terminos ImageNet y CC-BY-4.0) | Hugging Face |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | ViT-Large/16 | no disponible en la informacion | no aplica | no disponible | Apache-2.0 | Hugging Face |
| Otros clasificadores de Figshare Brain Tumor | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el codificador base de timm, del que hereda los pesos. No se han encontrado en la informacion proporcionada referencias a otros modelos entrenados sobre el mismo conjunto.

## Limitaciones y advertencias
- Uso exclusivamente de investigacion: la model card indica explicitamente "Research use only; not for diagnosis". No debe usarse para diagnostico clinico ni como apoyo a decisiones medicas sin validacion regulatoria.
- Evaluacion limitada: los resultados reportados corresponden al pliegue 1 con resampleo de slices; la propia model card advierte de que un tablero que resamplee pacientes completos obtendria un intervalo mas amplio.
- Sesgos y generalizacion: no se documentan sesgos demograficos ni estudios de robustez frente a cambios de dominio, escaneres o poblaciones distintas de las del conjunto Figshare.
- Dependencia de pesos externos: el codificador no se aloja en el repositorio; un cambio o indisponibilidad en `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` en el commit fijado puede romper la carga, aunque se verifica por SHA-256.
- Restricciones de datos: los datos de entrenamiento estan sujetos a los terminos de acceso de ImageNet y a CC-BY-4.0 de Figshare; el uso comercial del modelo puede requerir revisar esos terminos.
- Cobertura de tareas: el modelo solo realiza clasificacion multiclase de imagenes; no ofrece generacion de texto, explicaciones ni otras modalidades.
- Riesgo de alucinacion en sentido estricto: no aplica por ser un clasificador; el riesgo equivalente es una clasificacion erronea con alta confianza, que debe gestionarse con umbrales y revision humana.

## Enlaces
- Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-Figshare
- Codificador externo: https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Pesos del codificador (commit fijado): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k/resolve/0930ab3308b84cb2ae091a4a80703c459412a4c7/model.safetensors
- Codigo original de ViT: https://github.com/google-research/vision_transformer
- Articulo de referencia (Steiner et al., TMLR 2022): no disponible como URL directa en la informacion proporcionada
- Conjunto de datos: no disponible como URL directa en la informacion proporcionada
