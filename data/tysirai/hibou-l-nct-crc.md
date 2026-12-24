# tysirai/Hibou-L-NCT-CRC

## Resumen
Hibou-L-NCT-CRC es un modelo de clasificación multiclase de imágenes histopatológicas de colon y recto, publicado por tysirai sobre el encoder vision transformer Hibou-L (HistAI). Clasifica parches de tejido en las nueve clases tisulares del conjunto NCT-CRC-HE y se distribuye como un grafo hospedado en el que solo se aloja la cabeza lineal, mientras que el encoder se carga externamente desde histai/hibou-L en un commit fijo con comprobación SHA-256.

La relevancia práctica es que empaqueta en una interfaz común (imagen de entrada, logits, probabilidades y etiqueta) un pipeline de patología computacional ya evaluado sobre CRC-VAL-HE-7K con una precisión del 94,18 % y una exactitud balanceada del 92,69 %. El entrenamiento es deliberadamente ligero: el encoder permanece congelado y la cabeza es una regresión logística de scikit-learn ajustada sobre 100.000 parches.

Se publica bajo Apache-2.0 para código y pesos, con datos de entrenamiento CC-BY-4.0, y está marcado por el autor como uso exclusivo en investigación, no para diagnóstico clínico. El repositorio tiene 285 descargas y 0 likes en el momento de la consulta, y su tamaño es de 0,0 GB porque no contiene los pesos del encoder.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision transformer (encoder Hibou-L congelado) más cabeza de clasificación lineal (regresión logística) |
| Parámetros totales | No disponible (el recuento no está verificado y el repo no aloja los pesos del encoder) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; el autor recomienda ejecutar en float32 sobre CPU y advierte de fallos con float16 en CPU |
| Idiomas soportados | No disponible (modelo de clasificación de imagen, sin interfaz de texto) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors (encoder externo) más cabeza lineal del paquete tysirai |
| Entrada | `images` (tipo image) |
| Salidas | `cls:logits` Tensor(B, C); `cls:probs` Tensor(B, C) opcional; `cls:label` Tensor(B) int64 opcional |
| Tarea | medical/classification/multiclass |
| Tolerancias de fidelidad | `cls:logits`: atol 0,05, rtol 0; `cls:probs`: atol 0,01, rtol 0 |

## Arquitectura y entrenamiento
El componente principal es el encoder Hibou-L, un vision transformer de la familia Hibou descrita en arXiv:2406.05074 (Nechaev et al.). En este despliegue el encoder se mantiene congelado y se carga desde el repositorio histai/hibou-L en el commit 31a3b9fee16554c8552cb643d311733bce8faf7c, con verificación de SHA-256; el repositorio de tysirai solo contiene la cabeza.

La cabeza es una regresión logística de scikit-learn sobre características estandarizadas (la estandarización está integrada en la cabeza), con C = 1, entrenada sobre NCT-CRC-HE-100K (100.000 parches). El valor de C se escogió maximizando la exactitud balanceada sobre un 10 % de retención del propio conjunto. El procedimiento corresponde a la receta `probe/1` del paquete tysirai (`src/tysirai/packs/histo/recipes/hibou-l-crc-v1.yaml`). No se documentan en la información disponible detalles de pretraining como número de tokens, composición del corpus ni fases de ajuste por preferencias.

## Capacidades
- Clasificación multiclase de parches de histopatología colorrectal en las nueve clases tisulares de NCT-CRC-HE (protocolo histo/crc@v1).
- Exposición de logits por clase para umbrales o postprocesado propio, y de probabilidades normalizadas (`cls:probs`).
- Salida directa de etiqueta predicha (`cls:label`, int64) para integración en pipelines sin lógica adicional.
- Procesamiento por lotes (tensor de forma B × C en las salidas).
- Carga declarativa mediante `tysirai.load("hf://tysirai/Hibou-L-NCT-CRC@v1")`.
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agente ni soporte multilingüe: es un clasificador de imagen de un solo paso.

## Casos de uso
- Triaje asistido de biopsias colorrectales: el modelo etiqueta cada parche con una de las nueve clases tisulares y devuelve probabilidades, lo que permite priorizar láminas de forma automática en laboratorios con volumen alto antes de la revisión del patólogo.
- Preetiquetado en anotación de datasets: al emitir `cls:label` y `cls:probs` por parche, acelera la revisión manual de nuevas colecciones histológicas y reduce el tiempo de etiquetado al concentrar la intervención humana en las predicciones de baja confianza.
- Control de calidad de digitalización: la clasificación por tejido permite detectar parches sin contenido tisular útil o zonas mal teñidas, filtrando las muestras antes de alimentar otros modelos.
- Investigación en cohortes retrospectivas: clasificar miles de parches de una colección para estratificar tejido sano frente a tejido tumoral y cruzar los resultados con datos clínicos, aprovechando que el entrenamiento no depende de etiquetas de paciente.
- Evaluación comparativa de encoders de patología: al haber sido entrenado por sondeo lineal sobre un encoder congelado, sirve como referencia y como componente reutilizable para comparar futuros encoders con la misma sonda y el mismo protocolo histo/crc@v1.
- Integración en un servicio de inferencia en GPU: el grafo se ejecuta en GPU con salidas batcheadas; en CPU el autor documenta que float16 es aproximadamente diez veces más lento que float32 (caso timm ViT-B/16 con torch 2.15), por lo que en CPU debe fijarse el tipo `dtype` del nodo `enc` a float32.

## Benchmarks y rendimiento
Resultados declarados por el autor en el model-index (no verificados de forma independiente). Ambos conjuntos reportan las mismas cifras: las del test CRC-VAL-HE-7K (split test, revisión v1) y la media del protocolo histo/crc@v1.

| Modelo | Dataset | Exactitud | Exactitud balanceada | F1 macro |
|---|---|---|---|---|
| tysirai/Hibou-L-NCT-CRC v1 | CRC-VAL-HE-7K (test) | 94,18 | 92,69 | 92,23 |
| tysirai/Hibou-L-NCT-CRC v1 | histo/crc@v1 (media) | 94,18 | 92,69 | 92,23 |

El autor añade un intervalo del 95 % para la exactitud balanceada de 0,920 a 0,933. La fuente declarada es el tablero TysirAI histo-crc board 2026.2, ejecución b4e55497b208ae69. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el repositorio no aloja los pesos del encoder y el recuento de parámetros no está verificado.
- El autor indica que el modelo está pensado para GPU. No especifica modelos de GPU concretos en la información disponible.
- En CPU el modelo funciona, pero con dos caveats documentados: la inferencia en float16 fue unas diez veces más lenta que en float32 (medido con timm ViT-B/16 y torch 2.15) y los kernels de precisión reducida de torch han provocado instrucciones ilegales en algunas CPU (issue #403). La recomendación explícita es fijar `dtype` del nodo `enc` a float32.
- Despliegue: la interfaz declarada es `tysirai.load("hf://tysirai/Hibou-L-NCT-CRC@v1")`, con carga externa verificada por SHA-256 de histai/hibou-L. No se documenta soporte directo para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de resultados de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de parámetros, contexto, rendimiento y licencia no está disponible.

| Aspecto | tysirai/Hibou-L-NCT-CRC | Alternativas |
|---|---|---|
| Tarea | Clasificación multiclase de histopatología CRC (9 clases) | No disponible |
| Encoder base | Hibou-L (histai/hibou-L, Apache-2.0) | No disponible |
| Exactitud balanceada | 92,69 (CRC-VAL-HE-7K) | No disponible |
| Licencia | Apache-2.0 | No disponible |
| Disponibilidad | Hub, con encoder en repositorio con acceso restringido que requiere token | No disponible |

## Limitaciones y advertencias
- Uso exclusivo en investigación: el autor indica explícitamente que no es apto para diagnóstico clínico. Cualquier uso asistencial requeriría validación regulatoria independiente y datos externos.
- El repositorio no contiene los pesos del encoder: habrá que aceptar los términos de histai/hibou-L en el Hub y disponer de un token de Hugging Face para cargar `model.safetensors` en el commit 31a3b9fe. Sin ese acceso el modelo no puede ejecutarse.
- Los resultados de benchmarks son declarados por el autor y constan como no verificados (`verified: false`); además, provienen de un único tablero de evaluación, no de una validación externa multi-centro.
- El entrenamiento se hizo sobre NCT-CRC-HE-100K con la cabeza lineal congelada el encoder: cualquier dominio distinto (otras tinciones, escáneres o laboratorios) puede degradar la exactitud sin que se documenten métricas de generalización cruzada.
- Los bytes de salida son logits, probabilidades y etiquetas; no hay calibración publicada ni umbrales recomendados por clase, y no se reportan matrices de confusión, por lo que los errores pueden concentrarse en clases concretas pese a la métrica macro.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí de falsos positivos y falsos negativos en la etiqueta predicha; la salida `cls:probs` debería usarse para filtrar casos inseguros.
- Idiomas y contexto: no disponible; no hay entrada textual.
- Licencias: código y pesos Apache-2.0, datos de entrenamiento CC-BY-4.0, lo que implica obligaciones de atribución sobre los datos en trabajos derivados.
- Advertencia de infraestructura: float16 en CPU puede ser diez veces más lento que float32 y ha causado instrucciones ilegales en algunas CPU; en producción sobre CPU, forzar float32 en el nodo `enc`.
- No se documenta cuantización soportada, por lo que no hay garantías de fidelidad fuera de float32 (las tolerancias de fidelidad publicadas son atol 0,05 en logits y atol 0,01 en probabilidades).

## Enlaces
- Hugging Face: https://huggingface.co/tysirai/Hibou-L-NCT-CRC
- Encoder original: https://huggingface.co/histai/hibou-L
- Pesos del encoder (commit fijado): https://huggingface.co/histai/hibou-L/resolve/31a3b9fee16554c8552cb643d311733bce8faf7c/model.safetensors
- Paper: https://arxiv.org/abs/2406.05074
- Código original: https://github.com/HistAI/hibou
- Dataset de entrenamiento: https://huggingface.co/datasets/tysirai/NCT-CRC-HE-Cls
- Resultados del tablero de evaluación: https://huggingface.co/datasets/tysirai/Histopathology-CRC-Leaderboard-results/tree/2026.2
