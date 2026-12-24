# tysirai/Virchow-NCT-CRC

## Resumen

Virchow-NCT-CRC es un clasificador multiclase de tejido histopatológico de colon y recto publicado por TysirAI bajo el identificador `tysirai/Virchow-NCT-CRC`. No es un modelo entrenado desde cero: es un cabezal lineal (regresión logística de scikit-learn) montado sobre el codificador congelado `paige-ai/Virchow`, el modelo fundacional de patología computacional presentado por Vorontsov et al. en Nature Medicine en 2024. El objetivo es asignar cada parche de imagen H&E a una de las nueve clases tisulares del conjunto NCT-CRC-HE.

El modelo se distribuye como un paquete "hosted" de la librería `tysirai`: el repositorio solo contiene el cabezal lineal y el grafo que, en tiempo de carga, descarga los pesos del codificador Virchow desde su repositorio original en un commit fijado y verifica su SHA-256. El codificador está bloqueado (gated), por lo que es necesario aceptar los términos en el Hub y disponer de un token de Hugging Face.

Es relevante porque demuestra un patrón de reutilización eficiente de modelos fundacionales médicos: con tan solo 100.000 parches de entrenamiento, un cabezal logístico sobre características congeladas alcanza un 97,08 % de accuracy y un 95,94 % de balanced accuracy en CRC-VAL-HE-7K, resultados declarados por el autor y no verificados de forma independiente.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador ViT-B/16 congelado (timm, paige-ai/Virchow) más cabezal de regresión logística multiclase |
| Parámetros totales | No disponible (el recuento del Hub no está verificado y el repositorio pesa 0,0 GB al no alojar los pesos del codificador) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen por parche; no hay ventana de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (tarea de clasificación de imagen, sin salida textual) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors (cabezal lineal en el repo; codificador cargado desde `paige-ai/Virchow` en el commit `19eebc84ae33e79f1b2d866e6ff90ae50e522f9a`) |

## Arquitectura y entrenamiento

La arquitectura es una tubería de dos etapas. La primera es el codificador de imágenes `paige-ai/Virchow` en configuración ViT-B/16, que permanece congelado y se carga desde su propio repositorio en el commit fijado, con comprobación de SHA-256. La segunda es un cabezal lineal de regresión logística entrenado con scikit-learn sobre características estandarizadas; la estandarización está plegada dentro del propio cabezal. La configuración del cabezal es `C = 0.1`, valor seleccionado por balanced accuracy sobre un 10 % de retención del conjunto de entrenamiento.

El entrenamiento del cabezal usa los 100.000 parches de NCT-CRC-HE-100K, correspondientes a las nueve clases tisulares del corpus NCT-CRC-HE. El codificador procede del preentrenamiento de Virchow sobre diapositivas no divulgadas por paige-ai. No se describe en la información disponible ningún ajuste con RLHF, DPO o aprendizaje por refuerzo, ni el número de tokens o parches de preentrenamiento del codificador.

La receta de ajuste está publicada como `src/tysirai/packs/histo/recipes/virchow-crc-v1.yaml` dentro del proyecto TysirAI. El cabezal genera tres salidas: `cls:logits` (`Tensor(B, C)`), `cls:probs` (`Tensor(B, C)`, opcional) y `cls:label` (`Tensor(B)`, int64, opcional). La fidelidad declarada impone un `atol` de 0,05 sobre los logits y de 0,01 sobre las probabilidades.

## Capacidades

- Clasificación multiclase de parches histopatológicos en las nueve clases tisulares de NCT-CRC-HE.
- Salida de logits, probabilidades y etiqueta predicha por parche en lotes `(B, C)`.
- Reutilización de características de un modelo fundacional de patología ya preentrenado, sin coste de reentrenamiento del codificador.
- Carga desde el Hub con verificación de integridad criptográfica (SHA-256) del codificador externo.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imágenes.
- No incluye modo de razonamiento ni salidas de audio o vídeo.

## Casos de uso

- Investigación en patología computacional: obtener una línea base reproducible de clasificación de tejido colorrectal sobre CRC-VAL-HE-7K para comparar pipelines de parcheado o de preprocesamiento.
- Preetiquetado de parches en flujos de anotación: aplicar el modelo a parches extraídos de diapositivas WSI para preseleccionar tejido con clases mayoritarias y reducir la carga de revisión de un patólogo en un estudio de investigación.
- Agregación a nivel de diapositiva: clasificar cada parche y agregar los logits en el espacio de la diapositiva para construir mapas de densidad de clase en estudios de caracterización de tejido.
- Evaluación de estrategias de reducción de costes: al usar un codificador congelado y un cabezal logístico, el modelo sirve para medir cuánto rendimiento se obtiene sin ajuste fino del codificador.
- Docencia y desarrollo de métodos: ejemplo de pipeline de dos etapas (codificador fundacional congelado más cabezal lineal) con receta de selección de hiperparámetros publicada.
- Integración en cuadernos de análisis con la librería `tysirai`, cargando el modelo con `tysirai.load("hf://tysirai/Virchow-NCT-CRC@v1")` y pasando un lote de imágenes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, no verificados (`verified: false`):

| Conjunto | Métrica | Valor |
|---|---|---|
| CRC-VAL-HE-7K (test, revisión v1) | balanced_accuracy | 95,94 |
| CRC-VAL-HE-7K (test, revisión v1) | accuracy | 97,08 |
| CRC-VAL-HE-7K (test, revisión v1) | f1_macro | 95,57 |
| histo/crc@v1 average (leaderboard 2026.2) | accuracy | 97,08 |
| histo/crc@v1 average (leaderboard 2026.2) | balanced_accuracy | 95,94 |
| histo/crc@v1 average (leaderboard 2026.2) | f1_macro | 95,57 |

La model card añade un intervalo del 95 % para la balanced accuracy de 0,954 a 0,965. La fuente de los resultados es el tablero `tysirai/Histopathology-CRC-Leaderboard-results` (revisión 2026.2, ejecución `385cc0b39b6e6126`). No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a una tarea de clasificación de imagen) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. El codificador es un ViT-B/16 según la nota de la model card (timm ViT-B/16, torch 2.15), pero el tamaño de pesos no está publicado en esta ficha.
- GPU recomendadas: no disponible. La model card solo indica que el modelo está pensado para GPU.
- Cabe en GPU de consumo: no disponible, al no haberse publicado el tamaño de los pesos.
- CPU: el autor advierte de que en CPU el autocast en float16 fue unas diez veces más lento que float32 (timm ViT-B/16, torch 2.15) y que los kernels de precisión reducida de torch han provocado instrucciones ilegales en algunas CPU (issue #403). En CPU debe fijarse el `dtype` del nodo `enc` a float32.
- Opciones de despliegue: la interfaz documentada es la librería `tysirai` (`tysirai.load`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Virchow-NCT-CRC | Cabezal lineal sobre codificador congelado | No disponible (cabezal lineal; codificador ViT-B/16) | No aplica (imagen) | Apache-2.0 (datos CC-BY-4.0) | Hub, codificador con acceso restringido |
| paige-ai/Virchow | Modelo fundacional de patología (codificador ViT-B/16) | No disponible | No aplica (imagen) | Apache-2.0 | Hub, acceso restringido (gated) |
| Otros clasificadores de NCT-CRC-HE | No disponible | No disponible | No aplica | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card indica "research use only; not for diagnosis". No debe emplearse en diagnóstico clínico ni en decisiones sobre pacientes.
- Resultados no verificados: las métricas del model-index tienen `verified: false` y proceden del propio autor.
- Dependencia de un repositorio externo restringido: los pesos del codificador no se alojan en este repositorio; se cargan desde `paige-ai/Virchow` en el commit `19eebc84`, que está bloqueado. Es obligatorio aceptar sus términos en el Hub y configurar un token de Hugging Face, lo que puede romper despliegues reproducibles o en entornos sin credenciales.
- Cambios en el repositorio externo: aunque el commit y el SHA-256 están fijados, cualquier indisponibilidad o cambio de condiciones de `paige-ai/Virchow` afecta a la carga del modelo.
- Precisión reducida en CPU: los kernels de float16 en CPU pueden ser unas diez veces más lentos que float32 y han provocado fallos por instrucción ilegal en algunas CPU; debe forzarse float32 en el nodo `enc`.
- Alcance limitado a nueve clases tisulares de NCT-CRC-HE; no cubre otras patologías ni otras modalidades de imagen.
- Sesgos conocidos: no disponibles en la información proporcionada. Los datos de preentrenamiento del codificador no se han divulgado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en parches atípicos o de clases poco representadas.
- Licencia de datos: los pesos y el código son Apache-2.0, pero los datos de entrenamiento son CC-BY-4.0, lo que impone obligaciones de atribución si se redistribuyen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Virchow-NCT-CRC
- Codificador original: https://huggingface.co/paige-ai/Virchow
- Pesos del codificador (commit fijado): https://huggingface.co/paige-ai/Virchow/resolve/19eebc84ae33e79f1b2d866e6ff90ae50e522f9a/model.safetensors
- Tablero de resultados: https://huggingface.co/datasets/tysirai/Histopathology-CRC-Leaderboard-results/tree/2026.2
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/tysirai/NCT-CRC-HE-Cls
- Artículo de referencia: Vorontsov et al., "A foundation model for clinical-grade computational pathology and rare cancers detection", Nature Medicine, 2024.
