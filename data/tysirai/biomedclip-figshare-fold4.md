# tysirai/BiomedCLIP-Figshare-fold4

## Resumen

BiomedCLIP-Figshare-fold4 es un modelo de clasificación multiclase de imágenes médicas publicado por tysirai sobre la arquitectura BiomedCLIP. Concretamente, es un clasificador de tipo de tumor cerebral (meningioma, glioma y tumor pituitario) obtenido a partir del codificador de imagen-texto BiomedCLIP original de Microsoft, congelado, al que se le añade una cabeza lineal entrenada sobre el conjunto de datos Figshare Brain Tumor.

El modelo se enmarca en un protocolo de validación cruzada de cinco particiones: esta versión corresponde a la partición 4, entrenada con las particiones 1, 2, 3 y 5, y evaluada sobre la partición 4. El repositorio no contiene los pesos del codificador (se descargan en la primera carga desde el repositorio oficial de Microsoft, con verificación SHA-256), sino únicamente la cabeza lineal en `head.safetensors`. El tamaño del repositorio es de 0,0 GB.

Su relevancia práctica es acotada: se trata de un artefacto de investigación reproducible (receta `probe/1` de TysirAI) que ilustra cómo adaptar un modelo multimodal biomédico preentrenado con PMC-15M a una tarea de clasificación concreta mediante *probing* lineal. No está destinado a diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagen ViT-B/16 (224 px de resolución) del marco BiomedCLIP, congelado, más cabeza de regresión logística lineal sobre características estandarizadas |
| Parametros totales | no disponible (los pesos del codificador no se incluyen en el repo; dependen de BiomedCLIP-PubMedBERT_256-vit_base_patch16_224) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión y clasificación; el texto del codificador acepta secuencias de hasta 256 tokens, según el nombre del modelo original) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT para los pesos del repositorio; código Apache-2.0; datos de entrenamiento: desconocida y CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (`head.safetensors` para la cabeza; `model.safetensors` para el codificador, generado en la primera carga) |

## Arquitectura y entrenamiento

El modelo reutiliza sin modificar el codificador BiomedCLIP de Microsoft (ViT-B/16 con codificador de texto PubMedBERT), preentrenado sobre PMC-15M, un corpus de quince millones de pares imagen-texto de artículos científicos. Sobre las características extraídas por el codificador congelado se ajusta una regresión logística de scikit-learn con estandarización de características incorporada en la cabeza, regularización C = 0,01 y una selección de hiperparámetros guiada por precisión balanceada sobre 244 filas (10 % de los pacientes de las particiones 1, 2, 3 y 5, semilla 0).

El ajuste final se realizó sobre 2436 filas de las particiones 1, 2, 3 y 5 del conjunto `tysirai/Figshare-Brain-Tumor-Cls@v1`. La receta de entrenamiento es `src/tysirai/packs/brain/recipes/biomedclip-figshare-v1.yaml`. El autor advierte explícitamente que este modelo no debe evaluarse sobre otras particiones distintas de la 4, ya que fue entrenado con ellas. La interfaz del modelo recibe imágenes y devuelve logits (`cls:logits`), probabilidades (`cls:probs`, opcional) y etiqueta (`cls:label`, opcional) por instancia del lote.

## Capacidades

- Clasificación multiclase de imágenes médicas en tres categorías de tumor cerebral: meningioma, glioma y tumor pituitario.
- Salida de logits por clase, probabilidades normalizadas y etiqueta predicha por imagen.
- Procesamiento por lotes de imágenes (`Tensor(B, C)` en las salidas).
- Uso de un codificador biomédico preentrenado con pares imagen-texto de PMC-15M como extractor de características fijo.
- No dispone de generación de texto, razonamiento conversacional, tool calling, ni capacidades de agente.
- No se documentan capacidades multilingües ni modos especiales de razonamiento.

## Casos de uso

- Investigación en clasificación de tumores cerebrales: el modelo sirve como referencia reproducible de *linear probing* sobre BiomedCLIP para comparar con otras arquitecturas o estrategias de ajuste en la tarea Figshare.
- Validación de pipelines de aprendizaje profundo biomédico: al tratarse de una de cinco particiones de una validación cruzada, permite reproducir protocolos de evaluación y estudiar la variabilidad entre particiones.
- Prototipado de sistemas de triaje asistido: en un entorno de investigación, puede preclasificar imágenes de resonancia magnética en las tres categorías antes de una revisión humana, siempre sin uso diagnóstico.
- Docencia y formación en modelos multimodal biomédicos: el código de carga (`tysirai.load`) y la receta de entrenamiento permiten ilustrar el flujo completo desde un codificador preentrenado hasta un clasificador específico.
- Integración en la librería TysirAI: el modelo expone una interfaz tipada (`images` → `cls:logits`, `cls:probs`, `cls:label`) que facilita su uso en aplicaciones construidas sobre esa librería (requiere TysirAI v0.1.7 o superior).
- Comparación de estrategias de adaptación: la combinación de codificador congelado y regresión logística con C = 0,01 actúa como línea base frente a *fine-tuning* completo u otras cabezas de clasificación.

## Benchmarks y rendimiento

Métricas declaradas por el autor sobre la partición de validación (fold 4, protocolo `brain/figshare-fold4@v1`):

| Metrica | Valor |
|---|---|
| Precision balanceada | 0,898 (intervalo del 95 %: 0,871 a 0,925, remuestreando cortes; el intervalo por pacientes sería más ancho) |
| Exactitud (accuracy) | 0,924 |
| F1 macro | 0,901 |

No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; depende del codificador ViT-B/16 de BiomedCLIP (aproximadamente cientos de MB de pesos, carga estándar de ViT-B/16 en GPU).
- GPU recomendadas: no especificadas por el autor; por el tamaño del codificador, cualquier GPU con al menos unos pocos GB de VRAM es suficiente en inferencia.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas tipo RTX 3060, RTX 4090 o similares, aunque el dato no está publicado.
- Opciones de despliegue: librería TysirAI (v0.1.7 o superior) mediante `tysirai.load("hf://tysirai/BiomedCLIP-Figshare-fold4@v1")`; requiere descarga previa del codificador desde `microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224` en la primera carga, con verificación SHA-256. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BiomedCLIP-Figshare-fold4 | Clasificador lineal sobre BiomedCLIP ViT-B/16 | Codificador no incluido en el repo; cabeza lineal mínima | no aplica (visión) | Precision balanceada 0,898; F1 macro 0,901 en fold 4 | MIT (pesos), Apache-2.0 (código) | Hugging Face (tysirai) |
| BiomedCLIP original (microsoft) | Modelo multimodal imagen-texto | ViT-B/16 + PubMedBERT | 256 tokens de texto | no evaluado en Figshare en la información disponible | MIT (según el repo original; consultar la model card) | Hugging Face (microsoft) |
| tysirai/BiomedCLIP-Figshare (fold 1) | Mismo protocolo, otro fold | Igual | no aplica | no disponible | MIT (pesos) | Hugging Face (tysirai) |

## Limitaciones y advertencias

- Uso exclusivamente de investigación; el propio autor indica que no es apto para diagnóstico.
- Solo debe evaluarse sobre la partición fold 4 del protocolo; fue entrenado con las particiones 1, 2, 3 y 5, por lo que puntuarlo en otras particiones produce resultados inválidos.
- El intervalo de confianza de la precisión balanceada al remuestrear cortes (0,871–0,925) es más estrecho que el que se obtendría remuestreando pacientes completos, según el propio autor.
- No incluye los pesos del codificador en el repositorio; la primera carga depende de un repositorio externo de Microsoft y de la disponibilidad de red.
- La licencia de los datos de entrenamiento es parcialmente desconocida (PMC-15M) y CC-BY-4.0 (Figshare), lo que puede condicionar usos comerciales.
- Riesgo de alucinación no aplica directamente por ser un clasificador, pero existe riesgo de clasificación errónea en imágenes atípicas o fuera de distribución; no hay evaluación documentada de sesgos.
- Tamaño del repositorio de 0,0 GB: no contiene el codificador, lo que puede confundir a quien espere un modelo autocontenido.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-Figshare-fold4
- Repositorio original de Microsoft BiomedCLIP: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales del codificador: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Paper: Zhang et al., BiomedCLIP, arXiv:2303.00915 (https://arxiv.org/abs/2303.00915)
- Dataset Figshare Brain Tumor Cls: https://huggingface.co/datasets/tysirai/Figshare-Brain-Tumor-Cls
- Dataset PMC-15M: https://huggingface.co/datasets/PMC-15M (según referencia de la model card)
