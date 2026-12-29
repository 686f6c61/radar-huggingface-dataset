# tysirai/Virchow

## Resumen

Virchow es un codificador de visión (encoder) para patología computacional desarrollado originalmente por Paige (paige-ai) y republicado aquí bajo el identificador `tysirai/Virchow` (v1) por TysirAI como modelo alojado ("hosted") para la tarea `medical/histopathology/embedding`. Está basado en el paper de Vorontsov et al., "A foundation model for clinical-grade computational pathology and rare cancers detection" (Nature Medicine, 2024), y se corresponde con la arquitectura ViT-H/14 con SwiGLU de 632 millones de parámetros descrita en esa publicación.

El modelo no genera texto ni clasifica por sí mismo: es un extractor de características de parches H&E (hematoxilina-eosina) de 224 x 224 píxeles. TysirAI lo publica como grafo ejecutable con una interfaz de entrada `images` (tipo imagen) y salida `features` (tensor `Tensor(B, F)`), donde el vector resultante son los 2560 valores formados por la concatenación del token de clase y la media de los tokens de parche.

Es relevante porque los codificadores fundacionales de patología permiten construir clasificadores clínicos y pipelines de análisis de imagen mediante probing lineal sobre embeddings precalculados, sin necesidad de reentrenar encoders específicos. La publicación es una capa de interoperabilidad: los pesos no se copian, se cargan desde `paige-ai/Virchow` en un commit fijo con verificación SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-H/14 con SwiGLU (vision transformer) |
| Parametros totales | 632 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (encoder de imagen con ventana fija de parche de 224 x 224 píxeles) |
| Tipos de cuantizacion | no disponible (los pesos se cargan en float32; inferencia recomendada bajo `torch.autocast` en float16) |
| Idiomas soportados | no disponible (modelo de visión, apenas guidado por lenguaje natural) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | safetensors (archivo `model.safetensors` de `paige-ai/Virchow`, cargado como peso externo con verificación SHA-256) |

## Arquitectura y entrenamiento

La información disponible describe un ViT-H/14 con bloques SwiGLU y 632 millones de parámetros, usado como encoder de parches de histopatología H&E. El preprocesado especificado es: redimensionado bicúbico, recorte central (center crop) a 224, y normalización con la media y desviación estándar de ImageNet, siguiendo las transformaciones de `timm` del README original. La salida `features` tiene 2560 valores (token de clase concatenado con la media de los tokens de parche), y la model card indica que una sonda lineal (receta `probe/1`) añade la cabeza de clasificación.

El pipeline de inferencia recomendado ejecuta el encoder con `torch.autocast` en float16 mientras los pesos permanecen en float32 (siguiendo la recomendación del README de H-optimus-0); es posible desactivar el autocast fijando el `dtype` del nodo `enc` a float32. La composición del dataset de entrenamiento está declarada como "undisclosed" (no divulgada) en la model card. En cuanto a datos de entrenamiento cuantificados, composición del corpus, tokens de imagen, o si hubo RLHF/DPO, no hay datos disponibles en la información proporcionada; se remite al paper de Nature Medicine 2024 citado como referencia.

## Capacidades

- Extracción de características de imágenes de parches histopatológicos H&E, con salida `Tensor(B, F)` de 2560 dimensiones por imagen.
- Generación de embeddings utilizables como entrada de sondas lineales (linear probing) y clasificadores clínicos.
- Procesamiento por lotes (`B` en `Tensor(B, F)`), con entrada `images` de tipo imagen.
- Ejecución bajo `torch.autocast` en float16 sobre GPU, con pesos en float32.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni soporte conversacional.
- Capacidades multilingües: no disponibles; es un modelo de visión.
- Modo thinking, visión general fuera de patología, audio: no disponibles. El entrenamiento específico indicado apunta a patología histológica.

## Casos de uso

- Investigación en patología computacional: usar `features` como entrada de una sonda lineal para entrenar clasificadores de tipo de tejido, tumor o subtipo histológico sobre un conjunto etiquetado. El vector de 2560 dimensiones fija la interfaz y permite comparar entre datasets.
- Detección de cánceres raros en pipelines de laboratorio: el modelo procede del paper "A foundation model for clinical-grade computational pathology and rare cancers detection" (Nature Medicine, 2024), orientado precisamente a la extracción de señales para casos poco representados; las características se pasan a una sonda lineal específica del centro.
- Preprocesado de datasets WSI (whole slide images): dividir la imagen completa en parches H&E de 224 x 224, extraer embeddings por lotes y almacenar la matriz de características para recuperación o similitud entre parches y casos.
- Aprendizaje activo y búsqueda de casos: indexar embeddings de miles de parches y usar la similitud vectorial para localizar parches morfológicamente parecidos a una referencia, útil en revisión de cohortes de patología.
- Benchmarking de encoders fundacionales de histología: aprovechar la fidelidad documentada (diferencias de 0.0e+00 en float32 y 1.1e-02 en float16 en 8 parches sintéticos de 224 x 224) como referencia para comparar implementaciones de `timm`, ONNX o pipelines propios.
- Integración en un sistema de gestión de laboratorio con API: desplegar el grafo (interfaz `images` → `features`) sobre GPU y exponer un endpoint que devuelva los embeddings de cada parche a un servicio de clasificación con sonda propia.
- Investigación académica reproducible: los pesos se cargan desde `paige-ai/Virchow` en el commit `19eebc84` con verificación SHA-256, lo que permite reproducir resultados fijando la versión del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única medida numérica de la ficha es la fidelidad del grafo frente a la implementación `timm` original:

| Prueba | Tolerancia | Diferencia observada |
|---|---|---|
| `features` en float32 | — | 0.0e+00 |
| `features` en float16 | — | 1.1e-02 |
| Fidelidad (8 parches sintéticos 224 x 224) | atol 0.05, rtol 0 | — |

No hay MMLU, HumanEval, GSM8K ni métricas de patología en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; con 632 millones de parámetros en float32, los pesos ocupan aproximadamente 2,5 GB, más los activos de la ventana de 224 x 224; no hay cifra oficial publicada.
- GPU recomendadas: la ficha indica que el modelo "está pensado para una GPU"; no especifica modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- Cabe en consumer GPU: no disponible de forma explícita; la model card no enumera GPUs de consumo concretas.
- Opciones de despliegue: el grafo `tysirai` con carga de pesos externos desde `paige-ai/Virchow` (requiere aceptar los términos del repositorio en el Hub y configurar un token de Hugging Face, ya que está gated), y la referencia `timm` con `hf-hub:paige-ai/Virchow`. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas.
- Latencia y throughput estimados: no disponibles. Único dato de rendimiento: en CPU, la autocast en float16 fue aproximadamente diez veces más lenta que float32 (medido con `timm ViT-B/16`, torch 2.15) y algunos kernels de precisión reducida en CPU han provocado "illegal instruction" en ciertas CPUs (issue #403 de PyTorch); en CPU se recomienda fijar `dtype` a float32.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia de la familia, la propia ficha cita las siguientes alternativas; la tabla recoge solo lo mencionado en el material:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/Virchow (grafo hosted) | 632 M (ViT-H/14 SwiGLU) | no disponible | Apache-2.0 (código y pesos); datos de entrenamiento "undisclosed" | Hub TysirAI; pesos cargados desde `paige-ai/Virchow` (gated) |
| paige-ai/Virchow (original) | 632 M | no disponible | Apache-2.0 | Hugging Face, repositorio gated; commit `19eebc84` |
| H-optimus-0 (mencionado solo por la recomendación de autocast, no comparado) | no disponible | no disponible | no disponible | no disponible |

Rendimiento comparado: no disponible.

## Limitaciones y advertencias

- Destinado únicamente a investigación; la model card advierte explícitamente "research use only; not for diagnosis". El ejemplo de la documentación es software de muestra y su salida no constituye un diagnóstico.
- Sesgos conocidos: no disponibles en la información proporcionada; el dataset de entrenamiento está declarado como "undisclosed", por lo que no se puede auditar su composición ni sus sesgos demográficos o de tipo de tejido.
- Riesgo de alucinación: no aplica como en un modelo generativo, pero los embeddings no son interpretables por sí mismos y una sonda lineal mal calibrada puede producir predicciones erróneas; el modelo no está validado para uso clínico fuera de la publicación original.
- Limitaciones de entrada: solo acepta parches H&E redimensionados con bicúbico y center crop a 224, normalizados con media y desviación estándar de ImageNet; otras tinciones o resoluciones no están soportadas en la ficha.
- Restricciones de licencia: código y pesos Apache-2.0, pero los datos de entrenamiento están declarados como "undisclosed", lo que puede afectar a políticas de uso comercial si se exigen garantías de titularidad de los datos. El repositorio de pesos está gated y requiere aceptar sus términos en el Hub.
- Caveat de despliegue: la ejecución en float16 con autocast puede fallar en CPU (kernels de precisión reducida con "illegal instruction", issue #403 de PyTorch) y es más lenta que float32 en ese entorno; conviene usar GPU o fijar `dtype: float32` en CPU.
- Caveat de reproducibilidad: los pesos no se copian en el repositorio de TysirAI, se cargan externamente por commit fijado (`19eebc84`) con verificación SHA-256; un cambio o retirada del repositorio gated rompería la ejecución. La fidelidad documentada solo se ha comprobado en 8 parches sintéticos y con una tolerancia de 0.05 en float16 en otros dispositivos.

## Enlaces

- Hugging Face (grafo hosted): https://huggingface.co/tysirai/Virchow
- Hugging Face (modelo original): https://huggingface.co/paige-ai/Virchow
- Pesos originales (commit fijado): https://huggingface.co/paige-ai/Virchow/resolve/19eebc84ae33e79f1b2d866e6ff90ae50e522f9a/model.safetensors
- Paper: Vorontsov et al., "A foundation model for clinical-grade computational pathology and rare cancers detection", Nature Medicine 2024
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/histo/colon.png
- Origen y licencia del ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Issue de PyTorch citada (#403): no disponible en la información proporcionada
