# tysirai/BiomedCLIP

## Resumen
tysirai/BiomedCLIP es un modelo de extraccion de caracteristicas de imagen biomedica publicado por TysirAI en diciembre de 2026. Se trata de una reconstruccion (kind: rebuild) que no almacena los pesos originales: en la primera carga descarga los pesos de BiomedCLIP desde Hugging Face y reconstruye un model.safetensors con el mismo SHA-256. Su tarea declarada es medical/brain/embedding y produce un vector de 512 dimensiones L2-normalizado a partir de una imagen, emitiendo la salida `features` de forma Tensor(B, D).

El modelo es el codificador de imagen de BiomedCLIP, la propuesta de Zhang et al. (arXiv:2303.00915) preentrenada sobre PMC-15M, quince millones de pares imagen-texto procedentes de articulos de PubMed Central. En esta variante de TysirAI se expone unicamente el encoder de imagen, sin la cabeza de prompt, para tareas de extraccion de caracteristicas y clasificacion mediante sonda lineal. Es relevante para desarrolladores que necesitan incrustar imagenes de resonancia magnetica cerebral y construir clasificadores o sistemas de recuperacion sin reentrenar el backbone.

La ficha se limita a lo declarado en la model card: no hay datos publicados de parametros totales, benchmarks ni idiomas; el tamaño del repositorio es de 0,3 GB y la licencia declarada es MIT para los pesos y Apache-2.0 para el codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagen tipo ViT (arquitectura de BiomedCLIP; detalles concretos de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 224 x 224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modalidad principal: imagen) |
| Licencia | MIT (pesos); Apache-2.0 (codigo); datos de entrenamiento: unknown |
| Formato de pesos | model.safetensors (reconstruido en la primera carga a partir de open_clip_pytorch_model.bin) |
| Dimension de embedding | 512 (L2-normalizado) |
| Entrada | Imagen redimensionada a 224 x 224 (bicubica) y normalizada con media y desviacion tipica de open_clip |
| Salida | Tensor(B, D) `features` |
| Libreria | tysirai |
| Pipeline | image-feature-extraction |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura de BiomedCLIP descrita en Zhang et al. (arXiv:2303.00915). En esta distribucion de TysirAI solo se expone el codificador de imagen, que acepta imagenes normalizadas de 224 x 224 con la media y desviacion tipica de open_clip y devuelve un embedding de 512 valores L2-normalizado. No se incluye la cabeza de prompt ni el codificador de texto en la interfaz publicada.

El preentrenamiento original se realizo sobre PMC-15M, un corpus de pares figura-titulo extraidos de articulos de PubMed Central. La model card indica que no se conoce si imagenes del conjunto de prueba de TysirAI forman parte de esos datos. En cuanto a metodos de ajuste (RLHF, DPO, etc.), no aplican a este tipo de modelo y no se declaran. La reconstruccion v2 no copia los pesos: la primera carga descarga el archivo open_clip_pytorch_model.bin desde Hugging Face y genera el mismo model.safetensors, requiriendo una version de TysirAI posterior a v0.1.6.

## Capacidades
- Extraccion de caracteristicas de imagen biomedica: genera un embedding de 512 dimensiones L2-normalizado a partir de una imagen de 224 x 224.
- Soporte de procesamiento por lotes: la salida Tensor(B, D) admite lotes de imagenes.
- Compatibilidad con clasificacion por sonda lineal: la model card indica que una receta de probe/1 anade el clasificador sobre las features.
- Integracion con el ecosistema TysirAI mediante la libreria `tysirai` y la URI `hf://tysirai/BiomedCLIP@v2`.
- Ejemplo incluido para clasificacion de imagenes cerebrales (meningioma) como muestra de uso.
- Capacidades de generacion de texto, tool calling, agentes, razonamiento multilingue o vision generativa: no disponibles (es un encoder de imagen).
- Fidelidad declarada: en 8 imagenes sinteticas las features igualan las vis:embeddings de tysirai/BiomedCLIP-ZeroShot-CXR@v2, con tolerancia atol=0,0001 y rtol=0.

## Casos de uso
- Clasificacion de oncologia cerebral en investigacion: usar las features de 512 dimensiones como entrada a una sonda lineal para distinguir tipos de tumores (meningioma, glioma, etc.) en conjuntos de RM, tal y como sugiere el ejemplo de la model card.
- Recuperacion de imagenes medicas por similitud: indexar embeddings y emplear busqueda vectorial coseno (al estar L2-normalizados) para localizar casos similares en bases de datos de resonancia magnetica.
- Construccion de bancos de caracteristicas para estudios academicos: extraer embeddings de grandes lotes de imagenes para entrenar posteriormente modelos supervisados o clústeres no supervisados.
- Pipelines de preprocesado multimodal: integrar el encoder como componente de extraccion en sistemas que combinen imagenes con metadatos clinicos o informes textuales.
- Evaluacion de calidad y duplicados en repositorios de imagenes: detectar imagenes casi identicas mediante distancia entre embeddings.
- Prototipado rapido de aplicaciones de investigacion en TysirAI: la carga desde `hf://tysirai/BiomedCLIP@v2` permite ejecutar el codificador sin gestionar manualmente el archivo de pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,3 GB, pero el modelo descarga los pesos originales en la primera carga desde Hugging Face, por lo que el requisito real de memoria debe comprobarse con el archivo original (no se infiere a partir del recuento de parametros ni del tamaño del repo).
- GPU recomendadas: no disponible en la informacion proporcionada. Al ser un encoder de vision de tamaño base, es probable que quepa en GPUs de consumo, pero no se dispone de datos confirmados.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: la model card solo documenta la libreria `tysirai` (carga via URI `hf://tysirai/BiomedCLIP@v2`). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP | no disponible | no aplica (entrada 224x224) | sin benchmarks publicados | MIT (pesos), Apache-2.0 (codigo) | Hugging Face (este repo) |
| tysirai/BiomedCLIP-ZeroShot-CXR@v2 | no disponible | no aplica | sin datos | no disponible | Hugging Face (referenciado en la card) |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | no disponible | no aplica | sin datos en esta ficha | no disponible | Hugging Face (modelo original) |

## Limitaciones y advertencias
- Solo para investigacion: la model card indica explicitamente "Research use only; not for diagnosis". No debe emplearse como herramienta diagnostica clinica.
- Sesgos conocidos: no disponible; el corpus PMC-15M puede reflejar sesgos de la literatura biomedica publicada, pero la card no detalla analisis de sesgos.
- Riesgo de alucinacion: no aplica en el sentido generativo (no produce texto), pero si puede generar falsos positivos o falsos negativos en tareas de clasificacion derivadas.
- Limitacion de dominio: el modelo esta orientado a imagenes biomedicas y en concreto a la tarea medical/brain/embedding; su uso fuera de ese dominio no esta documentado.
- Restricciones de licencia: pesos bajo MIT, codigo bajo Apache-2.0, pero los datos de entrenamiento figuran como "unknown", lo que puede afectar al uso comercial del modelo preentrenado.
- Dependencia externa: v2 no contiene los pesos; la primera ejecucion descarga open_clip_pytorch_model.bin desde Hugging Face y requiere una version de TysirAI posterior a v0.1.6; versiones anteriores cargan v1.
- Preprocesado especifico: solo funciona correctamente con el redimensionado bicubico a 224x224 y la normalizacion open_clip; otros preprocesados pueden degradar los embeddings.
- Desconocimiento sobre el conjunto de prueba: no se sabe si las imagenes de evaluacion de TysirAI estan incluidas en PMC-15M, lo que afecta a la validez de cualquier medida de generalizacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tysirai/BiomedCLIP
- Paper de BiomedCLIP: arXiv:2303.00915 (Zhang et al., BiomedCLIP) https://arxiv.org/abs/2303.00915
- Modelo original de Microsoft BiomedCLIP: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Ejemplo de imagen (meningioma): https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
- Licencia del ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
