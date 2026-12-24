# tysirai/Hibou-L-PCam

## Resumen

Hibou-L-PCam es un modelo de clasificación multiclase de imágenes histopatológicas publicado por TysirAI sobre el codificador Hibou-L, una familia de Vision Transformers fundacionales para patología desarrollada por HistAI (Nechaev et al., arXiv:2406.05074). El modelo resuelve la tarea de detectar tejido metastásico en el centro de un parche de PCam (PatchCamelyon): recibe imágenes y devuelve logits, probabilidades y etiqueta por muestra.

Tecnicamente no es un modelo entrenado de cero: es un clasificador compuesto por el encoder Hibou-L congelado (cargado desde el repositorio `histai/hibou-L` en el commit `31a3b9fe`) más una cabeza lineal de regresión logística ajustada por el recetario `probe/1` de TysirAI sobre las 262.144 muestras del split de entrenamiento de PCam. El modelo se publica como "hosted": el repositorio solo contiene la cabeza lineal y el grafo descarga los pesos del encoder desde su propio repositorio con verificación SHA-256.

Su relevancia radica en que ofrece una referencia reproducible y de licencia permisiva (Apache-2.0 en código y pesos) para la clasificación de metástasis en ganglio linfático con métricas declaradas en la model card (94,56 % de accuracy y 98,63 de AUROC en el split de test). No obstante, el autor lo restringe a uso de investigación y lo desaconseja explícitamente para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (encoder Hibou-L congelado) + cabeza lineal de regresión logística sobre características estandarizadas |
| Parametros totales | no disponible (el modelo declarado no expone el recuento; el repositorio solo almacena la cabeza lineal) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen tipo parche PCam) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión, sin componente de texto) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento CC0-1.0 |
| Formato de pesos | safetensors (cabeza lineal en el repositorio; encoder en `histai/hibou-L` como `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de sonda lineal (linear probe) sobre un backbone congelado. El encoder es Hibou-L, un Vision Transformer fundacional para patología descrito en el artículo de Nechaev et al. (arXiv:2406.05074), cuyos pesos originales se cargan desde `histai/hibou-L` en el commit `31a3b9fee16554c8552cb643d311733bce8faf7c`. Sobre las características extraídas, TysirAI ajusta una regresión logística de scikit-learn con características estandarizadas (la estandarización se pliega dentro de la cabeza), regularización C = 0,0001 y dos clases (tejido metastásico en el centro del parche o no metastásico). El hiperparámetro C se seleccionó maximizando la accuracy en el split oficial de validación.

El entrenamiento de la cabeza se realizó sobre el split de entrenamiento de PCam (`tysirai/PatchCamelyon-Cls@v1`), con 262.144 parches, según la model card. Los datos de preentrenamiento del encoder son láminas histológicas no divulgadas por HistAI, y la model card declara que la receta no incluye una descripción detallada de composición de ese preentrenamiento. No hay RLHF ni DPO: es un clasificador supervisado clásico. La implementación expone la interfaz a través de la librería `tysirai` (`tysirai.load("hf://tysirai/Hibou-L-PCam@v1")`), con entradas `images` y salidas `cls:logits`, `cls:probs` (opcional) y `cls:label` (opcional), y define una comprobación de fidelidad numérica (`atol` 0,05 para logits, 0,01 para probabilidades, `rtol` 0).

## Capacidades

- Clasificación binaria de imagen histopatológica: distingue tejido metastásico en el centro de un parche de PCam frente a tejido sano.
- Salida de logits por clase (`Tensor(B, C)`), probabilidades opcionales (`cls:probs`) y etiqueta predicha (`cls:label`, entero int64).
- Procesamiento por lotes (dimensión de batch `B` en la interfaz).
- Verificación de integridad de los pesos del encoder mediante SHA-256 al cargar el grafo.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes; no hay modo de razonamiento ni modalidad de audio o vídeo.
- No se declaran capacidades multilingües ni componente de texto.

## Casos de uso

- Investigación en patología computacional: servir como baseline reproducible para evaluar nuevas arquitecturas o estrategias de aumento de datos sobre PCam, gracias a que la cabeza es una regresión logística simple y a que el modelo declara una comprobación de fidelidad numérica.
- Detección de metástasis en ganglios linfáticos en laboratorio: clasificar parches extraídos de láminas digitalizadas y generar una puntuación de sospecha (probabilidad de clase positiva) que priorice las zonas a revisar por un patólogo, usando el modelo como apoyo y no como diagnóstico.
- Control de calidad de conjuntos de datos histopatológicos: filtrar o marcar automáticamente parches no etiquetados con probabilidad alta de tejido metastásico para revisión manual, aprovechando la salida probabilística (`cls:probs`) y la AUROC declarada (98,63).
- Preprocesado en pipelines de patología digital: integrar el clasificador como etapa de filtrado que reduce el volumen de parches antes de un modelo más costoso o de una revisión humana, por lotes a través de la entrada `images`.
- Prototipado de sondas lineales sobre codificadores de patología: reutilizar la receta `probe/1` documentada (estandarización plegada, C = 0,0001, encoder congelado) como plantilla para entrenar clasificadores análogos en otras tareas histopatológicas.
- Evaluación de infraestructura de inferencia médica: medir latencia y estabilidad del encoder Hibou-L en GPU o CPU (la model card aporta observaciones sobre el uso en CPU con float16 frente a float32) antes de desplegar cualquier solución de análisis de láminas.
- Educación y formación: demostrar en cursos de IA aplicada el flujo completo de un encoder fundacional congelado más una sonda lineal, con métricas y protocolo declarados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la model card sobre el conjunto de test de PCam (protocolo `histo/pcam@v1`) y en el board oficial `Histopathology-PCam-Leaderboard-results`, revisión 2026.2, ejecución `994752b931ba50d3`.

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| PCam (test, `tysirai/PatchCamelyon-Cls@v1`) | accuracy | 94,56 | No |
| PCam (test, `tysirai/PatchCamelyon-Cls@v1`) | AUROC | 98,63 | No |
| PCam (test, `tysirai/PatchCamelyon-Cls@v1`) | balanced accuracy | 94,56 | No |
| PCam (test, `tysirai/PatchCamelyon-Cls@v1`) | F1 macro | 94,56 | No |
| PCam (`histo/pcam@v1` average) | accuracy | 94,56 | No |
| PCam (`histo/pcam@v1` average) | AUROC | 98,63 | No |
| PCam (`histo/pcam@v1` average) | balanced accuracy | 94,56 | No |
| PCam (`histo/pcam@v1` average) | F1 macro | 94,56 | No |

La model card precisa además, en el texto de notas, una accuracy de 0,946 con intervalo de confianza del 95 % de 0,943 a 0,948 y una balanced accuracy de 0,946. No se publican resultados de benchmarks en otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB porque solo almacena la cabeza lineal; el encoder completo se descarga de `histai/hibou-L` y su tamaño de pesos no está indicado en la información disponible. El recuento de parámetros tampoco se ha verificado y no debe inferirse.
- GPU recomendadas: no disponible de forma específica. La model card indica que el modelo está pensado para GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Uso en CPU: la model card advierte de que, en CPU, la autocastación a float16 resultó aproximadamente diez veces más lenta que float32 (medido con timm ViT-B/16 y torch 2.15) y que los kernels de precisión reducida de torch han provocado excepciones de instrucción ilegal en algunas CPUs (issue #403). En CPU debe fijarse el `dtype` del nodo `enc` a float32.
- Opciones de despliegue: librería `tysirai` (carga del grafo `hf://tysirai/Hibou-L-PCam@v1`). No se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia.
- Latencia y throughput: no disponibles más allá de la observación relativa de lentitud en CPU con float16.

## Comparativa con modelos similares

No se han publicado en la información disponible datos comparativos frente a otros modelos de la misma tarea. La cabecera del repositorio incluye únicamente la referencia al propio paper de Hibou (Nechaev et al.) como origen del encoder; no hay cifras de modelos alternativos en PCam ni tablas comparativas.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| tysirai/Hibou-L-PCam | no disponible | no aplica (visión) | Apache-2.0 | Publicado en el Hub, 292 descargas |
| Modelos alternativos comparables | no disponible | no disponible | no disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Uso de investigación únicamente: la model card indica explícitamente "Research use only; not for diagnosis", por lo que no debe emplearse en decisiones clínicas sin validación adicional y supervisión profesional.
- El repositorio del encoder (`histai/hibou-L`) está restringido (gated): es necesario aceptar sus términos en el Hub y configurar un token de Hugging Face para cargar los pesos; el grafo verifica su SHA-256.
- El modelo es una sonda lineal sobre un encoder congelado; su desempeño está acotado por el preentrenamiento de Hibou-L y por los 262.144 parches de entrenamiento de PCam, sin ajuste fino del encoder.
- Tarea limitada a clasificación binaria de parches de PCam; no extiende su evaluación a otras tareas histopatológicas ni a otras anatomías.
- Riesgo de alucinación: no aplica en sentido generativo (no produce texto), pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, con impacto potencialmente clínico.
- Sesgos conocidos: no disponibles. Los datos de preentrenamiento del encoder no se han divulgado, lo que impide evaluar su representatividad y posibles sesgos de dominio.
- Limitaciones de contexto o idioma: no aplican; el modelo es de visión y no maneja texto.
- Restricciones de licencia: código y pesos Apache-2.0 y datos de entrenamiento CC0-1.0, permisivos para uso comercial, pero sujetos a la restricción de uso exclusivamente investigador que impone la model card sobre el modelo publicado.
- Los resultados de benchmarks están declarados como no verificados y proceden del board del propio autor.
- Comportamiento en CPU problemático con precisión reducida (float16 más lento y riesgo de excepciones de instrucción ilegal en algunas CPUs): debe forzarse float32.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/tysirai/Hibou-L-PCam
- Repositorio del encoder Hibou-L: https://huggingface.co/histai/hibou-L
- Pesos originales del encoder (commit `31a3b9fe`): https://huggingface.co/histai/hibou-L/resolve/31a3b9fee16554c8552cb643d311733bce8faf7c/model.safetensors
- Código original de Hibou: https://github.com/HistAI/hibou
- Paper: https://arxiv.org/abs/2406.05074
- Conjunto de datos PCam utilizado: https://huggingface.co/datasets/tysirai/PatchCamelyon-Cls
- Resultados del leaderboard PCam (revisión 2026.2): https://huggingface.co/datasets/tysirai/Histopathology-PCam-Leaderboard-results/tree/2026.2
