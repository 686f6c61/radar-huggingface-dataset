# ToiTenBao/vib-probe-ours-coco-llava15-13b

## Resumen

VIB-Probe es una sonda de detección de alucinaciones de objetos (object hallucination probe) entrenada sobre el corpus COCO de LLaVA-1.5-13B. No se trata de un modelo generativo autónomo, sino de un artefacto de clasificación que se acopla a las activaciones internas del modelo base `llava-hf/llava-1.5-13b-hf` para determinar si un objeto mencionado en una respuesta del modelo está realmente presente en la imagen. El autor es ToiTenBao y el repositorio ocupa 40,1 GB, principalmente por los checkpoints y las cachés de características.

La relevancia de este trabajo es que aborda uno de los problemas más persistentes de los modelos visión-lenguaje: la alucinación de objetos, es decir, afirmar que hay un objeto en la imagen cuando no lo hay. La sonda se entrena con tres semillas independientes (0, 42, 1337) y publica resultados en COCO, AMBER y POPE-Adversarial, lo que permite evaluar la generalización fuera de dominio. El autor advierte explícitamente que estos artefactos no son intercambiables con la versión de 7B: las características, la geometría y los umbrales son específicos de cada modelo.

El modelo base es LLaVA-1.5-13B, un transformer multimodal con 40 capas de decodificador, dimensión oculta 5120, 40 cabezas de atención y una rejilla de parches visuales de 24 x 24. La sonda opera sobre las capas 10, 15, 20, 25 y 30, con la capa 20 designada como capa TruthPrInt. No se dispone de información sobre la licencia, los idiomas soportados ni el pipeline de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sonda de clasificación sobre activaciones de LLaVA-1.5-13B (transformer multimodal) |
| Parámetros totales | No disponible (el modelo base LLaVA-1.5-13B tiene 13B; la sonda es un cabezal auxiliar) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoints por semilla y cachés de características (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La sonda se construye sobre el modelo base LLaVA-1.5-13B, que combina un codificador visual con un decodificador de lenguaje de 40 capas, dimensión oculta 5120 y 40 cabezas de atención. La rejilla de parches visuales es de 24 x 24. La sonda extrae características de las capas 10, 15, 20, 25 y 30 del decodificador y las utiliza para clasificar si un objeto mencionado en la respuesta está presente en la imagen. La capa 20 se identifica como capa TruthPrInt, probablemente la más informativa para la tarea.

El entrenamiento utiliza un corpus de 10.000 imágenes de COCO train2014, divididas 80/20 por imagen: 8.000 imágenes de entrenamiento con 54.253 spans de objetos y 2.000 imágenes de retención con 13.789 spans. Las leyendas del corpus son generadas por el propio modelo de 13B, por lo que el corpus no es el mismo que el de la versión de 7B. Se entrenan tres semillas independientes (0, 42, 1337) que no deben combinarse en ensemble. Los umbrales se seleccionan por mejor F1 en la división de validación de COCO y luego se congelan; no se ajusta nada sobre el conjunto de test, AMBER ni POPE.

## Capacidades

- Detección de alucinaciones de objetos: clasifica si un objeto mencionado por LLaVA-1.5-13B está presente en la imagen, usando activaciones internas del modelo.
- Evaluación zero-shot fuera de dominio: los umbrales congelados en COCO se aplican directamente a AMBER y POPE-Adversarial sin reajuste.
- Soporte multi-semilla: tres checkpoints independientes permiten estimar la varianza del rendimiento.
- Cachés de características precomputadas para COCO (train y holdout), AMBER y POPE-Adversarial.
- Metadatos de perfil de modelo y umbrales por semilla para verificar la compatibilidad de las cachés.
- No es un modelo generativo: no produce texto, código, matemáticas ni visión por sí mismo; depende del modelo base LLaVA-1.5-13B.
- No se documenta soporte de tool calling, agentes, multilingüismo ni modos de razonamiento.

## Casos de uso

- Auditoría de respuestas de LLaVA-1.5-13B en producción: la sonda permite marcar afirmaciones sobre objetos que el modelo base podría haber alucinado, usando las activaciones de las capas 10 a 30 para emitir una puntuación por mención.
- Evaluación de sistemas VLM en investigación: sirve como métrica auxiliar para comparar la fidelidad visual de distintas configuraciones de LLaVA-1.5-13B sin depender solo de métricas de generación.
- Filtrado de datasets sintéticos: dado un corpus de leyendas generadas por el modelo, la sonda puede identificar menciones de objetos no respaldadas por la imagen y descartar o corregir esas muestras.
- Monitorización de deriva en despliegues: al comparar `metadata/model_profile.json` con el perfil del modelo en uso, se detecta si las cachés siguen siendo válidas tras un cambio de checkpoint.
- Investigación sobre interpretabilidad: el uso de capas específicas (10, 15, 20, 25, 30) y de la capa TruthPrInt permite estudiar en qué profundidad del decodificador se codifica la fidelidad visual.
- Validación cruzada de benchmarks: los umbrales congelados en COCO y evaluados en AMBER y POPE-Adversarial permiten medir la transferibilidad de la sonda a distribuciones distintas sin reentrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card, media +/- desviación estándar sobre las tres semillas.

| Conjunto | n | Positivos | AUROC | AUPRC | ACC | F1 |
|---|---|---|---|---|---|---|
| COCO test holdout (mention view) | 13.787 | 16,19% | 0,9405 +/- 0,0016 | 0,7651 +/- 0,0115 | 0,8981 +/- 0,0031 | 0,7056 +/- 0,0063 |
| AMBER (zero-shot estricto) | 2.367 filas / 977 imágenes | 5,37% | 0,8544 +/- 0,0181 | 0,2587 +/- 0,0301 | 0,8851 +/- 0,0169 | 0,3647 +/- 0,0434 |
| POPE-Adversarial (zero-shot) | 3.000 | 18,9% | 0,6663 +/- 0,0114 | 0,3152 +/- 0,0187 | No disponible | No disponible |

En AMBER, el universo de objetos es el conjunto `(imagen, sustantivo)` etiquetado por humanos; los sustantivos que el modelo de 13B menciona pero que no tienen etiqueta AMBER no se puntúan (2.367 de 3.350 pares candidatos coinciden). Umbrales de mejor F1 en validación por semilla: -0,56099 (semilla 0), -0,16638 (semilla 42) y -0,66744 (semilla 1337).

## Requisitos de hardware

- El repositorio ocupa 40,1 GB, por lo que se necesita espacio en disco suficiente para checkpoints y cachés de características.
- Para usar la sonda es necesario ejecutar el modelo base LLaVA-1.5-13B, lo que implica cargar 13B parámetros en memoria; en FP16 se estiman unos 26 GB de VRAM solo para los pesos del modelo base, más el coste de las activaciones.
- GPU recomendadas: A100 40/80 GB, H100 o GPUs con al menos 24-32 GB de VRAM para el modelo base en cuantización; no se documentan requisitos específicos para la sonda.
- No se dispone de información sobre si la sonda cabe en GPU de consumo por separado, ya que depende del modelo base.
- Opciones de despliegue: no se especifican (vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card solo compara implícitamente con la versión de 7B de la misma sonda, señalando que no son intercambiables. No se han publicado datos de otras sondas de alucinación en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VIB-Probe (13B, COCO) | Sonda sobre LLaVA-1.5-13B | No disponible | AUROC 0,9405 en COCO holdout | No disponible | Hugging Face |
| VIB-Probe 7B | Sonda sobre LLaVA-1.5-7B | No disponible | No disponible | No disponible | No disponible en la información |
| Otras sondas de alucinación | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La sonda no es un modelo generativo: requiere el modelo base LLaVA-1.5-13B y no funciona de forma autónoma.
- No es intercambiable con la versión de 7B: las características, la geometría y los umbrales son específicos del modelo de 13B.
- Las tres semillas son independientes y no deben combinarse en ensemble, según indica el autor.
- El rendimiento cae fuera de dominio: AUROC 0,8544 en AMBER y 0,6663 en POPE-Adversarial frente a 0,9405 en COCO.
- En AMBER solo se puntúan los pares con etiqueta humana; los sustantivos sin etiqueta no se evalúan, lo que limita la cobertura.
- El corpus de entrenamiento está generado por el propio modelo de 13B, lo que puede introducir sesgos correlacionados con sus patrones de error.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos de la sonda.
- Antes de usar los artefactos hay que comparar `metadata/model_profile.json` con `model_workflow.sh show-profile`; una discrepancia obliga a reconstruir la caché.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ToiTenBao/vib-probe-ours-coco-llava15-13b
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-13b-hf
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web proporcionada.
