# tysirai/BiomedCLIP-Figshare

## Resumen

BiomedCLIP-Figshare es un modelo de clasificación multiclase en el dominio médico, publicado por el usuario tysirai sobre Hugging Face. No se distribuye como un modelo fundacional genérico, sino como un sistema etiquetado como "hosted" en el que un encoder Tomas de BiomedCLIP preentrenado permanece congelado y sobre él se añade una cabeza lineal ajustada para clasificar tres tipos de tumor cerebral: meningioma, glioma y tumor pituitario.

El encoder se toma del trabajo original de Microsoft, BiomedCLIP (Zhang et al., arXiv:2303.00915), preentrenado con 15 millones de pares imagen-texto biomédicos de PMC-15M. La cabeza es una regresión logística de scikit-learn ajustada sobre características estandarizadas de la encapsulación tysirai/Figshare-Brain-Tumor-Cls@v1, con C=0,01 y selección por exactitud balanceada. El modelo se publica en safetensors con licencia MIT, aunque su configuración de códigos asociada emplea Apache-2.0.

La relevancia es limitada: se trata de un artefacto de experimentación (0 descargas, 0 likes, publicado en diciembre de 2026) que encapsula un protocolo concreto de evaluación sobre un pliegue de validación por pacientes. Su interés principal es técnico, como ejemplo reproducible de cómo adaptar un modelo visión-lenguaje biomédico congelado mediante una sonda lineal simple y bien documentada, no como herramienta lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de imagen ViT-B/16 con texto PubMedBERT de BiomedCLIP (congelado) más cabeza lineal de regresión logística |
| Parametros totales | 86.193.411 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen-clasificación; BiomedCLIP base usa ventana de texto de 256 tokens según la fuente original) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos); Apache-2.0 (código); datos de entrenamiento: desconocida y CC-BY-4.0 (Figshare) |
| Formato de pesos | Safetensors (modelo empaquetado en la librería tysirai) |

## Arquitectura y entrenamiento

La arquitectura combina el encoder de BiomedCLIP (ViT-B/16 para imagen y PubMedBERT para texto, preentrenado en PMC-15M con 15 millones de pares imagen-texto biomédicos según el paper citado) con una cabeza supervisada muy sencilla. El encoder se mantiene congelado y las muestras se clasifican mediante una regresión logística entrenada sobre características estandarizadas, con la estandarización incorporada a la propia cabeza. El parámetro de regularización se fijó en C=0,01, seleccionado por exactitud balanceada sobre 269 filas (10 % de los pacientes de los pliegues 2 a 5, semilla 0), y después se reentrenó sobre las 2.522 filas de los cuatro pliegues restantes.

El protocolo de evaluación se denomina brain/figshare@v1 y reparte los datos por paciente para evitar fugas. La receta de ajuste está documentada en src/tysirai/packs/brain/recipes/biomedclip-figshare-v1.yaml. Los datos de adaptación provienen de tysirai/Figshare-Brain-Tumor-Cls@v1 (repetido cuatro veces en el linaje de la model card, presumiblemente por los cuatro pliegues de entrenamiento). No se documenta fine-tuning completo del encoder, RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Clasificación multiclase de imágenes médicas en tres categorías de tumor cerebral: meningioma, glioma y tumor pituitario.
- Salida de logits por clase con forma Tensor(B, C) bajo el nombre `cls:logits`.
- Salida opcional de probabilidades (`cls:probs`) y de etiqueta entera predicha (`cls:label`, int64).
- Extracción de características de imagen a través del encoder BiomedCLIP congelado.
- No soporta generación de texto, tool calling, agentes, visión generativa ni capacidades multilingües (el encoder de texto PubMedBERT no se expone en la interfaz).
- No dispone de modo de razonamiento ni de etiquetas think en su interfaz.

## Casos de uso

- Prototipado de clasificación de resonancias magnéticas cerebrales: el modelo recibe un lote de imágenes (Tensor(B)) y devuelve la probabilidad de meningioma, glioma o tumor pituitario, lo que permite integrar en una demo un clasificador de tres clases con 0,93 de exactitud en el pliegue de validación reportado.
- Extracción de características para modelos posteriores: al mantener el encoder BiomedCLIP congelado, la salida de características puede servir como entrada de otros clasificadores o técnicas de agrupamiento sobre datos biomédicos.
- Evaluación reproducida de protocolos de validación por paciente: los pliegues y el intervalo de confianza están documentados, de modo que sirve como banco de pruebas para comparar métodos de adaptación con sonda lineal.
- Filtrado previo en conjuntos de imágenes histológicas o radiológicas de Figshare: se puede aplicar el clasificador para separar muestras sospechosas antes de una revisión manual.
- Docencia y replicación metodológica: el ejemplo de la model card (carga con tysirai.load, llamada con `model(images=images)` y recuperación de probs y label) es adecuado para explicar cómo se adapta un modelo multimodal biomédico sin reentrenar todo el encoder.
- Integración en un pipeline de etiquetado débil: las probabilidades pueden usarse como pesos de confianza para generar pseudoetiquetas sobre nuevos lotes de imágenes del mismo dominio.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud balanceada (pliegue 1) | 0,929 (IC 95 %: 0,905 a 0,950, por paciente) |
| Exactitud (pliegue 1) | 0,930 |
| F1 macro (pliegue 1) | 0,920 |
| Tamaño del conjunto de validación del pliegue 1 | 269 filas (10 % de pacientes de los pliegues 2 a 5) |
| Conjunto de entrenamiento del ajuste final | 2.522 filas (cuatro pliegues) |

No se han publicado resultados adicionales (por ejemplo, MMLU, HumanEval ni GSM8K, que no aplican a un modelo de clasificación de imagen). El resto de los datos de rendimiento no está disponible.

## Requisitos de hardware

- El modelo pesa aproximadamente 0,3 GB según el tamaño del repositorio del Hub, lo que corresponde a un encoder ViT-B/16 más una cabeza lineal muy pequeña.
- VRAM estimada para inferencia en precisión completa (fp32): en torno a 0,4 a 0,8 GB de memoria, sumando el tamaño de los pesos más las activaciones de la imagen.
- Cabe con holgura en GPU de consumo: cualquier tarjeta con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, etc.) y también en CPU.
- Despliegue mediante la librería tysirai (tysirai.load con "hf://tysirai/BiomedCLIP-Figshare@v1"), que es el único formato de inferencia documentado. No se indican recetas para vLLM, llama.cpp, Ollama ni TGI; estos motores no aplican a un clasificador de imagen con cabeza de scikit-learn.
- Latencia y throughput estimados: no disponible; dependerá del tamaño del lote y del hardware, sin cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP-Figshare (este) | 86.193.411 | No aplica (clasificación de imagen) | Exactitud 0,93 y exactitud balanceada 0,929 en el pliegue 1 | Pesos MIT; código Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | No disponible en la información (encoder base) | 256 tokens de texto en el paper original | No aplica; modelo fundacional sin cabeza de clasificación | Modelo original de Microsoft, licencia no detallada en esta ficha | Hugging Face |
| Clasificadores de tumores cerebrales específicos (no disponibles en esta búsqueda) | No disponible | No aplica | No disponible | No disponible | No disponible |

La comparativa se limita al modelo original de Microsoft, del que este reutiliza el encoder congelado. No se han identificado en la información disponible otros clasificadores comparables con los que confrontar métricas.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la propia model card indica "Research use only; not for diagnosis". No debe emplearse en contexto clínico.
- La evaluación se limita a un único protocolo y a tres clases de tumor cerebral entrenadas sobre un conjunto derivado de Figshare; la generalización a otras tareas o dominios médicos no está validada.
- El conjunto de adaptación y el conjunto de validación comparten la misma fuente (tysirai/Figshare-Brain-Tumor-Cls@v1), por lo que el rendimiento reportado no demuestra robustez ante cambio de dominio ni ante otros hospitales o equipos de imagen.
- El modelo no expone texto ni capacidades generativas, por lo que no responde a preguntas, no justifica diagnósticos y no puede auditrase mediante explicaciones textuales.
- No hay datos de sesgo ni de calibración; la salida `cls:probs` proviene de una regresión logística sobre características estandarizadas y debe tratarse con cautela.
- Riesgo de alucinación bajo en sentido generativo (no genera texto), pero persistente como riesgo de clasificación errónea en casos límite o fuera de distribución.
- La licencia de los pesos es MIT, pero la de los datos de entrenamiento no está confirmada (desconocida; CC-BY-4.0 para Figshare), lo que conviene verificar antes de cualquier uso fuera de investigación.
- La model card repite cuatro veces la misma fuente tysirai/Figshare-Brain-Tumor-Cls@v1 en el linaje de entrenamiento, lo que sugiere un registro generado automáticamente; conviene revisar la procedencia antes de citarlo.
- El modelo no tiene descargas ni likes en el Hub y fue creado a finales de 2026; no hay historial de uso ni mantenimiento verificable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-Figshare
- Paper de BiomedCLIP (Zhang et al., arXiv:2303.00915): https://arxiv.org/abs/2303.00915
- Conjunto PMC-15M: https://huggingface.co/datasets/microsoft/PMC-15M
- Repositorio original de Microsoft BiomedCLIP: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales del encoder: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Conjunto de adaptación y evaluación: https://huggingface.co/datasets/tysirai/Figshare-Brain-Tumor-Cls
- Librería de inferencia: https://huggingface.co/tysirai (paquete tysirai, sin URL de documentación específica en la información disponible)
