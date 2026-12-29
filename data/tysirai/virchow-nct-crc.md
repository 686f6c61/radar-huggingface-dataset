# tysirai/Virchow-NCT-CRC

## Resumen
Virchow-NCT-CRC es un clasificador de imagen (parches histopatológicos de colon) publicado por TysirAI bajo el identificador `tysirai/Virchow-NCT-CRC`. No es un modelo entrenado de cero: consiste en el codificador Virchow de Paige AI (`paige-ai/Virchow`) congelado al que se le ha añadido una cabeza lineal (regresión logística de scikit-learn) para distinguir las nueve clases de tejido del conjunto NCT-CRC-HE.

El problema que resuelve es la clasificación automática de parches de tejido colorrectal en un contexto de investigación en patología computacional. Su relevancia práctica reside en que demuestra un flujo de trabajo reproducible de tipo «linear probing» sobre un modelo fundacional de patología publicado en Nature Medicine (Vorontsov et al., 2024), con métricas declaradas en el conjunto de validación externo CRC-VAL-HE-7K.

El artefacto alojado en el Hub contiene únicamente la cabeza lineal; los pesos del codificador no se copian y se cargan desde el repositorio original `paige-ai/Virchow` en un commit fijado, previa verificación de su SHA-256. El tamaño del repositorio es de 0,0 GB, coherente con ese diseño.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Virchow congelado (paige-ai/Virchow) + cabeza lineal (regresión logística sobre características estandarizadas) |
| Parametros totales | no disponible (el recuento de parámetros del codificador no se declara en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen; la entrada es un parche de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión, sin texto) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors (cabeza lineal); el codificador se carga desde `paige-ai/Virchow` en el commit `19eebc84ae33e79f1b2d866e6ff90ae50e522f9a` |

## Arquitectura y entrenamiento
El modelo es un pipeline de visión de dos etapas. La primera es el codificador Virchow, que permanece congelado y cuya salida es la ranura `enc:features`. La segunda es una regresión logística multiclase de nueve clases entrenada sobre esas características, con la estandarización plegada dentro de la propia cabeza. La regularización es C = 0,1, seleccionada de la rejilla {0,001; 0,01; 0,1; 1; 10} maximizando balanced accuracy sobre un holdout del 10 % (10.000 filas) del conjunto de entrenamiento; `max_iter` = 1000, semilla 0 y tamaño de lote 64.

El entrenamiento de la cabeza se realizó sobre `tysirai/NCT-CRC-HE-Cls@v1` (split train, 100.000 filas) y se ejecutó en una GPU AMD Radeon RX 7900 XTX con PyTorch 2.9.1+rocm7.2.1 y Python 3.12.0, según la receta `probe/1`. No hay datos de preentrenamiento del codificador más allá de la referencia a los «undisclosed pretraining slides» de `paige-ai/Virchow`. La información disponible no indica uso de RLHF ni de DPO.

## Capacidades
- Clasificación multiclase de parches de imagen histopatológica de colon en las nueve clases de tejido de NCT-CRC-HE.
- Salida de logits (`cls:logits`), probabilidades opcionales (`cls:probs`) y etiqueta opcional (`cls:label`).
- Procesamiento por lotes: la interfaz declara tensores con forma `(B, C)` y entrada de imagen `(1, 3, H, W)`.
- Integración mediante la librería `tysirai` con carga por referencia `hf://tysirai/Virchow-NCT-CRC@v1`.
- Reutilización del codificador Virchow congelado como extractor de características para otras tareas de patología.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.

## Casos de uso
- Clasificación de parches histológicos en investigación: se pasa un parche RGB de colon por el modelo y se obtiene la clase de tejido prevista con su probabilidad, usando `cls:label` y `cls:probs` para filtrar casos de baja confianza.
- Construcción de un conjunto de anotaciones preliminares: aplicar el modelo sobre miles de parches de una WSI troceada para preetiquetar tejido y revisar manualmente solo los casos dudosos, aprovechando el accuracy declarado del 97,08 % en CRC-VAL-HE-7K.
- Extracción de características para modelos aguas abajo: tomar `enc:features` del codificador congelado y entrenar clasificadores propios (por ejemplo, subtipos moleculares) con presupuesto de cómputo limitado, ya que no requiere ajustar el codificador.
- Referencia de línea base en benchmarks internos: comparar nuevas aproximaciones contra la métrica publicada (balanced accuracy 0,959, accuracy 0,971, macro F1 0,956) siguiendo el protocolo `histo/crc@v1` y el split de test CRC-VAL-HE-7K.
- Reproducibilidad y auditoría de pipelines de IA médica: el modelo fija los commits del codificador y verifica su SHA-256, lo que permite auditar exactamente qué pesos se ejecutaron en un experimento.
- Prototipado docente en patología computacional: ilustrar el paradigma de sonda lineal sobre modelos fundacionales con un ejemplo de código mínimo y un conjunto de datos público de nueve clases.
- Control de calidad de datos de entrenamiento: detectar parches mal etiquetados o con artefactos comparando la etiqueta declarada con la predicción del modelo en conjuntos propios.

## Benchmarks y rendimiento
Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Conjunto | Tarea | Metrica | Valor |
|---|---|---|---|
| CRC-VAL-HE-7K (split test, revision v1) | medical/classification/multiclass | accuracy | 97,08 |
| CRC-VAL-HE-7K (split test, revision v1) | medical/classification/multiclass | balanced_accuracy | 95,94 |
| CRC-VAL-HE-7K (split test, revision v1) | medical/classification/multiclass | f1_macro | 95,57 |
| histo/crc@v1 average (revision 2026.2) | medical/classification/multiclass | accuracy | 97,08 |
| histo/crc@v1 average (revision 2026.2) | medical/classification/multiclass | balanced_accuracy | 95,94 |
| histo/crc@v1 average (revision 2026.2) | medical/classification/multiclass | f1_macro | 95,57 |

La model card añade el intervalo del 95 % para balanced accuracy en CRC-VAL-HE-7K: 0,954 a 0,965. En la selección de C sobre el holdout del 10 % del conjunto de entrenamiento se obtuvo una balanced accuracy de 0,9981. Origen de los resultados: «TysirAI histo-crc board 2026.2, run 385cc0b39b6e6126».

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada; el tamaño del repositorio es de 0,0 GB porque solo contiene la cabeza lineal, pero el codificador Virchow debe cargarse adicionalmente desde `paige-ai/Virchow`.
- GPU recomendadas: no disponible. El autor declara que el entrenamiento de la cabeza se ejecutó en una AMD Radeon RX 7900 XTX, pero no se especifican requisitos de inferencia.
- Cabeza lineal en CPU: viable en principio por su naturaleza (regresión logística sobre características precalculadas), si bien la información disponible no lo confirma explícitamente.
- Opciones de despliegue: la única ruta documentada es la librería `tysirai` (`tysirai.load("hf://tysirai/Virchow-NCT-CRC@v1")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador de imagen.
- Requisito de acceso: el repositorio `paige-ai/Virchow` está restringido (gated); debe aceptarse sus términos en el Hub y configurar un token de Hugging Face para cargar el codificador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han publicado en la información disponible comparativas con otros modelos de clasificación de tejido colorrectal. Como referencia estructural, el único modelo relacionado documentado es el codificador base:

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Virchow-NCT-CRC | Clasificador de 9 clases de tejido CRC (cabeza lineal sobre Virchow) | no disponible | no aplica | Apache-2.0 (codigo y pesos); datos CC-BY-4.0 | Hub, requiere token por el codificador gated |
| paige-ai/Virchow (commit 19eebc84) | Codificador fundacional de patología, congelado en este pipeline | no disponible | no aplica | Apache-2.0 | Hub, repositorio gated |

## Limitaciones y advertencias
- Uso exclusivamente de investigación: la model card indica explícitamente «Research use only; not for diagnosis». No debe emplearse en decisiones clínicas.
- Las métricas declaradas en el `model-index` figuran como no verificadas (`verified: false`) y proceden del propio autor.
- Dependencia de un artefacto externo restringido: sin token de Hugging Face y sin aceptar los términos de `paige-ai/Virchow` el modelo no se puede cargar; además, la carga se ancla a un commit concreto y verifica su SHA-256, de modo que cualquier cambio en el repositorio original rompería la carga.
- El repositorio alojado no contiene los pesos del codificador, solo la cabeza lineal: no es un paquete autocontenido.
- Cobertura limitada a nueve clases de tejido colorrectal de NCT-CRC-HE; no se documenta generalización a otros órganos, tinciones o dominios de escáner.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de clasificación errónea en parches atípicos o artefactos; se recomienda umbralizar `cls:probs`.
- Restricciones de licencia: código y pesos Apache-2.0, datos de entrenamiento CC-BY-4.0; el uso clínico queda fuera de lo declarado por el autor.
- La receta de entrenamiento no registró un commit que contenga su código, lo que limita la reproducibilidad exacta del ajuste.
- Idiomas y contexto: no aplican; no hay soporte de texto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tysirai/Virchow-NCT-CRC
- Codificador original: https://huggingface.co/paige-ai/Virchow
- Pesos del codificador (commit fijado): https://huggingface.co/paige-ai/Virchow/resolve/19eebc84ae33e79f1b2d866e6ff90ae50e522f9a/model.safetensors
- Paper: Vorontsov et al., «A foundation model for clinical-grade computational pathology and rare cancers detection», Nature Medicine, 2024
- Resultados del leaderboard: https://huggingface.co/datasets/tysirai/Histopathology-CRC-Leaderboard-results/tree/2026.2
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/f18ccbf9986c298b134c1101a23945bb045215d2/src/tysirai/packs/histo/recipes/virchow-crc-v1.yaml
- Ejemplo de código y fichero de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/histo/colon.png
- README de los ejemplos y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
