# tysirai/BiomedCLIP-Figshare-fold4

## Resumen

BiomedCLIP-Figshare-fold4 es un clasificador de imagen medica derivado de BiomedCLIP, publicado por el usuario tysirai bajo el paraguas de TysirAI. No es un modelo preentrenado desde cero ni un ajuste completo de los pesos: es un *ensemble* de sonda lineal (linear probe) sobre el codificador congelado BiomedCLIP, especializado en clasificacion multiclase de tipo de tumor cerebral en tres clases (meningioma, glioma y tumor pituitario) a partir de imagenes de resonancia magnetica.

El modelo resuelve la tarea `medical/classification/multiclass` y se apoya en el codificador BiomedCLIP de Microsoft, preentrenado con PMC-15M (quince millones de pares imagen-texto cientificos), sobre el cual se ajusta una regresion logistica con estandarizacion de caracteristicas. Forma parte de una validacion cruzada de cinco particiones sobre el dataset Figshare Brain Tumor; esta ficha corresponde a la particion 4, entrenada con las particiones 1, 2, 3 y 5 (2.436 filas) y evaluada en la particion 4 no vista.

Es relevante como ejemplo de flujo de trabajo reproducible de *probing* con encoders de vision-lenguaje en el dominio biomedico: los pesos del codificador no se alojan en el repositorio, sino que se descargan y se verifican en el primer uso, lo que reduce el tamano del artefacto a practicamente nada (0,0 GB de repo) frente a los cientos de megabytes de un BiomedCLIP completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de vision ViT-B/16 (BiomedCLIP, base: ViT-B/16 con texto PubMedBERT-256) congelado mas cabecera lineal de regresion logistica |
| Parametros totales | No disponible (no se declara el recuento de parametros; el codificador es BiomedCLIP base ViT-B/16 y la cabecera es un clasificador lineal de 3 clases) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen, no de texto; el codificador multimodal de origen usa 256 tokens de texto) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en safetensors; no se documentan cuantizaciones GGUF, INT8 ni INT4) |
| Idiomas soportados | No disponible (tarea de clasificacion de imagen, sin salida de texto) |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento: desconocida y Figshare CC-BY-4.0 |
| Formato de pesos | safetensors (`model.safetensors` para el codificador y `head.safetensors` para la cabecera lineal) |

## Arquitectura y entrenamiento

El componente de vision es el codificador ViT-B/16 de BiomedCLIP (Zhang et al., arXiv:2303.00915), preentrenado de forma contrastiva imagen-texto sobre PMC-15M, un corpus de quince millones de pares de figuras y leyendas de articulos cientificos. En este repositorio el codificador se mantiene congelado y se extraen las caracteristicas `enc:embeddings`, sobre las que se ajusta una regresion logistica de scikit-learn con estandarizacion de caracteristicas incorporada en la propia cabecera.

El ajuste corresponde a la receta `probe/1` (fichero `src/tysirai/packs/brain/recipes/biomedclip-figshare-v1.yaml`) con una grilla de regularizacion C en {1e-05, 1e-4, 1e-3, 0,01, 0,1, 1, 10}, `max_iter` de 1000 y semilla 0. El valor C = 0,01 se eligio por *balanced accuracy* sobre un 10 % de las filas de entrenamiento agrupadas por paciente (244 filas, *balanced accuracy* 0,9147), y despues se reajusto con las 2.436 filas de las particiones fold1, fold2, fold3 y fold5 del dataset `tysirai/Figshare-Brain-Tumor-Cls@v1`. El entrenamiento se ejecuto en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16.

La innovacion practica del artefacto es su empaquetado: el repositorio no contiene los pesos del codificador; en la primera carga se descargan desde `microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224` en un commit fijado, se verifica su SHA-256 y se genera `model.safetensors`. Requiere TysirAI v0.1.7 o superior. El conjunto de fidelidad `fidelity` fija tolerancias de 0,0001 en probabilidades y 0,001 en logits, con coincidencia exacta en la etiqueta.

## Capacidades

- Clasificacion de imagen medica multiclase en tres etiquetas: meningioma, glioma y tumor pituitario.
- Salida en tres formatos: logits por clase (`cls:logits`, tensor B x C), probabilidades (`cls:probs`, opcional) y etiqueta entera (`cls:label`, opcional int64).
- Extraccion de caracteristicas congeladas del codificador BiomedCLIP (embeddings de vision) para reutilizacion en otras sondas.
- Entrada exclusivamente de imagen en RGB; sin entrada de texto en la interfaz declarada.
- Sin soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (no produce texto ni trabaja sobre texto en su interfaz).
- Sin modo de pensamiento, vision generativa ni audio: es una cabeza discriminativa.

## Casos de uso

- Triaje de montajes de resonancia magnetica con sospecha de tumor cerebral: clasificar cada corte en meningioma, glioma o pituitario para priorizar la cola de revision radiologica, aprovechando la precision declarada de 0,924 en la particion de test.
- Herramienta de investigacion para estudios de lesiones cerebrales: etiquetar grandes lotes de slices de resonancia magnetica de forma reproductiva, con un intervalo de confianza reportado del 0,871 al 0,925 en balanced accuracy.
- Linea base de referencia en proyectos de clasificacion medica: servir como *baseline* de sonda lineal para comparar contra modelos afinados de extremo a extremo sobre el mismo dataset Figshare.
- Composicion de pipelines de aprendizaje por transferencia: usar el codificador como extractor de embeddings en trabajos de recuperacion o agrupamiento de imagenes cerebrales, reentrenando cabeceras para nuevas clases.
- Docencia y formacion en vision medica: ejemplo reproducible de linear probing con cuantificacion de incertidumbre y verificacion de integridad de pesos mediante SHA-256.
- Validacion de despliegue ligero en entornos de investigacion: el repositorio pesa 0,0 GB y descarga el codificador solo en la primera ejecucion, lo que simplifica la distribucion de artefactos en nodos con almacenamiento limitado.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son de la propia particion de test (fold 4) y de la validacion interna de seleccion de C:

| Metrica | Valor |
|---|---|
| Balanced accuracy (fold 4, test) | 0,898 (intervalo 95 %: 0,871 a 0,925, remuestreando slices) |
| Accuracy (fold 4, test) | 0,924 |
| Macro F1 (fold 4, test) | 0,901 |
| Balanced accuracy (seleccion de C, 244 filas) | 0,9147 |
| Filas de entrenamiento | 2.436 (fold1, fold2, fold3, fold5) |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el codificador base ViT-B/16 con imagenes de 224 x 224 suele requerir del orden de 1-2 GB en FP32 y menos de 1 GB en FP16, pero son estimaciones y no datos del autor.
- GPU de entrenamiento empleada por el autor: NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130, Python 3.12.16.
- Cabe en GPU de consumo muy basicas: al ser un ViT-B/16 de 224 px, teoricamente cualquier GPU con unos pocos GB de VRAM es suficiente, aunque no hay mediciones publicadas.
- Opciones de despliegue: la libreria `tysirai` (v0.1.7 o superior) con carga `hf://tysirai/BiomedCLIP-Figshare-fold4@v1`; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP-Figshare-fold4 | No disponible (codificador ViT-B/16 congelado + cabeza lineal) | Imagen 224 px; sin contexto textual | Balanced accuracy 0,898; accuracy 0,924; macro F1 0,901 (fold 4) | MIT (pesos), Apache-2.0 (codigo) | Hugging Face, via `tysirai` |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | No disponible | Imagen + texto de 256 tokens | No disponible en esta informacion | No disponible en esta informacion | Hugging Face |
| tysirai/BiomedCLIP-Figshare (fold 1) | No disponible | Imagen 224 px | No disponible | MIT (pesos), Apache-2.0 (codigo) | Hugging Face |

La comparativa directa con otros clasificadores especificos de tumores cerebrales (por ejemplo, modelos afinados sobre Figshare con ResNet u otros ViT) no esta disponible en la informacion proporcionada. Advertencia importante de comparacion: las cinco particiones de la validacion cruzada no son intercambiables entre si; la particion de fold 1 se entreno con datos de la particion 4 y viceversa, por lo que puntuar esta ficha sobre fold 1 invalidaria la evaluacion.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente "Research use only; not for diagnosis". No es un dispositivo medico ni debe emplearse en decisiones clinicas.
- La ficha corresponde a la particion 4 de una validacion cruzada de cinco pliegues; el modelo se entreno sobre fold1, fold2, fold3 y fold5, de modo que evaluarlo en cualquier pliegue distinto de fold 4 produce fuga de datos.
- El intervalo de confianza del 0,871-0,925 se calcula remuestreando slices, no pacientes; un tablero de evaluacion que remuestree por paciente obtendra un intervalo mas ancho, por lo que la incertidumbre real es mayor que la reportada.
- Sesgos conocidos: no se detallan en la informacion disponible; al depender de PMC-15M y de Figshare, heredara los sesgos de composicion de ambos corpus (poblaciones, equipos de resonancia y protocolos de adquisicion).
- Riesgo de alucinacion: no aplica a generacion de texto, pero si existe riesgo de clasificacion erronea confiada; las salidas son logits y probabilidades, y no hay mecanismo de absteccion documentado.
- Limitacion de dominio: la tarea se restringe a tres clases de tumor cerebral; no cubre otras patologias, modalidades ni localizaciones anatomicas.
- Restricciones de licencia: el codigo es Apache-2.0, los pesos MIT, pero la licencia de los datos de entrenamiento del Figshare es CC-BY-4.0 y la del resto de datos de entrenamiento figura como "unknown", lo que introduce incertidumbre sobre el uso comercial.
- Dependencia operativa: requiere TysirAI v0.1.7 o superior y descarga de red en la primera carga del codificador desde Hugging Face, con verificacion SHA-256; en entornos sin acceso a la red no podra instanciarse.
- No se publican datos sobre cuantizacion, latencia ni comportamiento en imagenes fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-Figshare-fold4
- Codificador original: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Paper: Zhang et al., BiomedCLIP, arXiv:2303.00915 (https://arxiv.org/abs/2303.00915)
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/biomedclip-figshare-v1.yaml
- Ejemplo de uso y datos: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Modelo hermano (fold 1): https://huggingface.co/tysirai/BiomedCLIP-Figshare
