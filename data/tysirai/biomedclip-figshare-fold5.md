# tysirai/BiomedCLIP-Figshare-fold5

## Resumen
BiomedCLIP-Figshare-fold5 es un clasificador multiclase de imagenes medicas publicado por TysirAI bajo el formato de modelo "rebuild". Su funcion es clasificar slices de resonancia magnetica cerebral en tres tipos de tumor: meningioma, glioma y tumor pituitario. El modelo reutiliza el encoder multimodal biomedico BiomedCLIP, originalmente desarrollado por Microsoft (Zhang et al., arXiv:2303.00915), y le anade una cabeza lineal de regresion logistica entrenada sobre el conjunto de datos Figshare Brain Tumor.

La arquitectura combina un encoder de vision ViT-B/16 de 224x224 con un encoder de texto PubMedBERT configurado para 256 tokens (el componente visual es el que opera en esta tarea de clasificacion). El encoder permanece congelado y solo se entrena la cabeza, lo que hace del modelo un probe de clasificacion acotado a una tarea concreta.

Es relevante como ejemplo de validacion cruzada reproducible en el ecosistema TysirAI: el modelo corresponde al pliegue 5 de una validacion de 5 folds, con metricas reportadas y trazabilidad completa del pipeline (configuracion de receta, hiperparametros y datos). No es un modelo de proposito general, sino un artefacto experimental de clasificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiomedCLIP: encoder de vision ViT-B/16 (224x224) + encoder de texto PubMedBERT (256 tokens) congelado, con cabeza lineal de regresion logistica (scikit-learn) |
| Parametros totales | No disponible (el encoder no se aloja en el repositorio; se descarga de microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens en el encoder de texto (PubMedBERT); la entrada de inferencia es una imagen |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT para los pesos; Apache-2.0 para el codigo; datos de entrenamiento "unknown; CC-BY-4.0 (Figshare)" |
| Formato de pesos | model.safetensors (encoder descargado y verificado por SHA-256) y head.safetensors (cabeza lineal) |

## Arquitectura y entrenamiento

El modelo parte del encoder BiomedCLIP de Microsoft, preentrenado sobre 15 millones de pares imagen-texto cientificos (PMC-15M) y documentado en arXiv:2303.00915. Sobre ese encoder congelado se entrena una cabeza de clasificacion mediante regresion logistica de scikit-learn aplicada a caracteristicas estandarizadas (la estandarizacion esta integrada en la cabeza). El hiperparametro de regularizacion se fija en C = 0.01, seleccionado por balanced accuracy sobre 256 filas de un 10% de pacientes de los folds 1 a 4 (semilla 0).

El entrenamiento final usa los splits fold1, fold2, fold3 y fold4 del conjunto tysirai/Figshare-Brain-Tumor-Cls, con un total de 2421 filas. El fold 5 queda excluido y constituye el conjunto de evaluacion. No se reporta uso de RLHF, DPO ni fine-tuning del encoder; el procedimiento es un probe lineal sobre caracteristicas extraidas. Los pesos del encoder no se almacenan en el repositorio: en la primera carga se descargan desde microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 en un commit fijado, se comprueba el SHA-256 y se genera model.safetensors. Se requiere TysirAI v0.1.7 o superior.

## Capacidades
- Clasificacion multiclase de imagenes medicas: asigna a cada imagen una de tres clases de tumor cerebral (meningioma, glioma, tumor pituitario).
- Salida de logits, probabilidades y etiqueta, con tolerancias de fidelidad documentadas (atol 0.001 en logits, 0.0001 en probabilidades, 0 en etiqueta).
- Extraccion de caracteristicas visuales mediante el encoder ViT-B/16 preentrenado en PMC-15M.
- Inferencia por lotes: la interfaz admite tensores de forma (B, C).
- No soporta generacion de texto, tool calling, agentes ni capacidades conversacionales.
- No dispone de modo de razonamiento explicito ni soporte multimodal de salida.

## Casos de uso
- Clasificacion de slices de RM cerebral en investigacion: el modelo asigna cada slice a meningioma, glioma o tumor pituitario con balanced accuracy de 0,890 en el fold 5, util como baseline en estudios de clasificacion tumoral.
- Validacion de pipelines de vision medica: sirve como referencia reproducible para comprobar que un pipeline de extraccion de caracteristicas y clasificacion reproduce resultados publicados.
- Generacion de etiquetas preliminares para conjuntos de datos no etiquetados: su salida de probabilidades permite priorizar revision manual de casos dudosos en flujos de investigacion.
- Estudio de tecnicas de probe lineal: el modelo documenta de forma completa el proceso de ajuste (estandarizacion, C, seleccion de hiperparametro y splits), por lo que es util como ejemplo metodologico.
- Punto de partida para fine-tuning del encoder: aunque el encoder esta congelado en esta variante, los pesos verificados de BiomedCLIP pueden reutilizarse para tareas relacionadas, como clasificacion de otras patologias.
- Comparacion entre pliegues de validacion cruzada: junto con los otros folds del proyecto TysirAI/biomedCLIP-Figshare, permite analizar la varianza entre particiones del conjunto Figshare.
- Demostracion de despliegue en el ecosistema TysirAI: el codigo de ejemplo (`tysirai.load("hf://tysirai/BiomedCLIP-Figshare-fold5@v1")`) ilustra el uso de la interfaz de inferencia de la libreria.

## Benchmarks y rendimiento

Metricas reportadas por el autor del modelo para el fold 5 (protocolo brain/figshare-fold5@v1):

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,890 (intervalo del 95%: 0,865-0,915, mediante remuestreo de slices) |
| Accuracy | 0,904 |
| Macro F1 | 0,892 |
| Tolerancia de fidelidad en logits | atol 0,001, rtol 0 |
| Tolerancia de fidelidad en probabilidades | atol 0,0001, rtol 0 |

El autor advierte que el intervalo genera incertidumbre remuestreando slices y no pacientes; un intervalo que remuestree pacientes completos seria mas ancho. No se han publicado comparaciones de benchmarks publicos (como MMLU o HumanEval, no aplicables a esta tarea) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el modelo carga el encoder ViT-B/16 (de la familia de cientos de millones de parametros) mas una cabeza lineal de tamano reducido. La inferencia en GPU de consumo es viable con precision FP32/FP16, aunque no se cuantifica.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del encoder, GPUs de consumo como RTX 3090 o RTX 4090 deberian poder ejecutar la inferencia, sin que haya datos reportados.
- Opciones de despliegue: la libreria TysirAI (v0.1.7 o superior), que descarga el encoder de Microsoft en la primera carga y verifica su SHA-256. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito de red: la primera carga requiere descarga desde Hugging Face (microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224) con commit fijado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Figshare | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP-Figshare-fold5 | encoder BiomedCLIP + cabeza lineal | 256 tokens (texto del encoder) | Balanced accuracy 0,890 (fold 5) | MIT (pesos), Apache-2.0 (codigo) | Hugging Face, ecosistema TysirAI |
| tysirai/BiomedCLIP-Figshare (fold 1) | encoder BiomedCLIP + cabeza lineal | 256 tokens (texto del encoder) | No disponible en esta ficha | MIT (pesos) | Hugging Face, ecosistema TysirAI |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | BiomedCLIP completo (ViT-B/16 + PubMedBERT) | 256 tokens | No disponible | MIT (pesos, segun repositorio original) | Hugging Face |
| Otros pliegues de la familia tysirai/BiomedCLIP-Figshare-foldN | encoder BiomedCLIP + cabeza lineal | 256 tokens (texto del encoder) | No disponible | MIT (pesos) | Hugging Face, ecosistema TysirAI |

## Limitaciones y advertencias
- Uso exclusivamente de investigacion; el autor indica explicitamente que no es para diagnostico.
- El modelo fue entrenado sobre los folds 1 a 4 y no debe evaluarse en otros pliegues distintos del 5, ya que estos forman parte del entrenamiento (riesgo de fuga de datos).
- La validacion cruzada se aplica a nivel de slices; el propio autor advierte que los intervalos de confianza remuestreando slices son mas estrechos que los obtenidos al remuestrear pacientes completos.
- Solo cubre tres clases de tumor cerebral de un único conjunto (Figshare Brain Tumor); su generalizacion a otras patologias, modalidades de imagen o poblaciones no esta validada.
- Riesgo de alucinacion no aplicable en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea en casos limites; no se reportan curvas de calibracion.
- Sesgos conocidos: no se documentan analisis de sesgo por demografia, equipo o protocolo de adquisicion.
- Restricciones de licencia: los datos de entrenamiento Figshare se marcan como CC-BY-4.0, pero el estado del preentrenamiento PMC-15M se marca como "unknown"; conviene revisar los terminos de ambos conjuntos antes de un uso comercial.
- El repositorio no contiene los pesos del encoder; requiere acceso a la red en la primera carga y la libreria TysirAI v0.1.7 o superior.
- Repositorio de 0,0 GB segun los metadatos: sin descargar el encoder no puede ejecutarse el modelo.
- No hay informacion sobre cuantizacion, lo que limita el despliegue en entornos sin GPU.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-Figshare-fold5
- BiomedCLIP original (Microsoft): https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales del encoder: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Paper: Zhang et al., BiomedCLIP: a multimodal biomedical foundation model pretrained from fifteen million scientific image-text pairs, arXiv:2303.00915 (https://arxiv.org/abs/2303.00915)
- Dataset de entrenamiento referenciado: tysirai/Figshare-Brain-Tumor-Cls@v1 (https://huggingface.co/datasets/tysirai/Figshare-Brain-Tumor-Cls)
- Modelo del fold 1 de la misma validacion cruzada: tysirai/BiomedCLIP-Figshare (https://huggingface.co/tysirai/BiomedCLIP-Figshare)
