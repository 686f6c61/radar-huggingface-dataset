# w90q8j/CAMERA-Llama-3.2

## Resumen

CAMERA (Coverage-Aware Multimodal Enterprise Risk Assessment) es un adaptador multimodal construido sobre Llama 3.2 11B Vision Instruct, desarrollado por el usuario w90q8j, que estima el riesgo corporativo de empresas estadounidenses combinando registros financieros, noticias, imagenes y relaciones dirigidas entre companias. El modelo aborda dos tareas concretas de riesgo empresarial: la clasificacion de "going concern" (duda sobre la continuidad de la empresa) y la regresion del Altman Z-score, un indicador clasico de probabilidad de quiebra.

Tecnicamente no es un modelo completo, sino un conjunto de dos checkpoints (epoca 3) que incluyen un adaptador de grafo, pesos QLoRA de las capas superiores y una cabeza de prediccion especifica por tarea. El backbone se carga en cuantizacion 4-bit NF4, y las actualizaciones del grafo de empresas se devuelven al modelo Llama subyacente, combinando alineamiento selectivo texto-imagen con agregacion de evidencias tolerante a datos faltantes.

Su relevancia es acotada pero especifica: ofrece un ejemplo poco habitual de aplicacion de un modelo de vision-lenguaje a evaluacion de riesgo financiero con particiones fijas a nivel de empresa y metricas orientadas a la cobertura bajo limites de falsas alertas, lo que interesa a investigadores en finanzas computacionales y analisis de riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre Llama 3.2 11B Vision Instruct (transformer multimodal) con graph neural network y cabezas de prediccion por tarea |
| Parametros totales | no disponible (el backbone Llama 3.2 11B Vision Instruct tiene 11B; los parametros entrenables del adaptador no se detallan) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone Llama 3.2 Vision, no especificada en la model card) |
| Tipos de cuantizacion | 4-bit NF4 para el backbone (QLoRA) |
| Idiomas soportados | en |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | `.pt` (checkpoints de PyTorch con adaptador de grafo, pesos QLoRA y cabeza de prediccion) |

## Arquitectura y entrenamiento

CAMERA es un sistema multimodal que combina un backbone Llama 3.2 11B Vision Instruct en 4-bit NF4 con un adaptador de grafo dirigido entre empresas y una cabeza de prediccion especifica por tarea. El flujo descrito en la model card aplica alineamiento selectivo texto-imagen y agregacion de evidencias tolerante a la ausencia de datos (missingness-aware evidence pooling); posteriormente, las actualizaciones del grafo de companias se realimentan al backbone Llama. El entrenamiento emplea QLoRA sobre las capas superiores junto con el adaptador de grafo.

La evaluacion sigue un esquema temporal: se usan evidencias de 2023-2024 para predecir resultados del ejercicio fiscal 2025, con particiones fijas a nivel de empresa de aproximadamente 70% entrenamiento, 10% validacion y 20% test. Se publican los checkpoints de la epoca 3. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de going concern: emite una probabilidad de que una empresa reciba una marca de duda sobre su continuidad (softmax sobre dos logits, usando el segundo componente).
- Regresion del Altman Z-score: predice el Z-score en su escala original mediante la transformacion `Z = 30.66470152266 * s - 0.28315016010` sobre la salida estandarizada `s`.
- Procesamiento multimodal: integra texto (registros financieros, noticias) e imagenes mediante alineamiento selectivo texto-imagen.
- Modelado relacional: incorpora relaciones dirigidas entre empresas a traves de un adaptador de grafo.
- Tolerancia a datos faltantes: la agregacion de evidencias esta disenada para escenarios con informacion incompleta.
- Idioma: solo ingles.
- No se documentan capacidades de tool calling, agentes, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de riesgo de continuidad: introducir registros financieros y noticias de una empresa para obtener una probabilidad de going concern, util en procesos de auditoria y revision contable.
- Prediccion de quiebra: estimar el Altman Z-score de una compania para priorizar revisiones en carteras de credito o inversiones.
- Triaje de revision manual: usar Recall@100 para seleccionar las 100 empresas con mayor riesgo y asignar analistas humanos a esas cases.
- Monitorizacion de carteras: aplicar el modelo sobre el grafo de relaciones entre empresas para detectar riesgo contagioso entre proveedores y clientes.
- Investigacion en finanzas computacionales: reproducir el esquema temporal 2023-2024 a 2025 con particiones fijas para comparar metodologias de riesgo.
- Analisis con datos incompletos: emplear la agregacion tolerante a faltantes en empresas con cobertura informativa escasa.
- Filtrado bajo limite de falsas alertas: usar el umbral operativo derivado de Recall@5% FPR para sistemas de alerta temprana con presupuesto de revision limitado.

## Benchmarks y rendimiento

| Tarea | Empresas en test | Metricas reportadas |
|---|---|---|
| Going concern | 699 (74 positivos) | ROC-AUC 0.9336; precision 0.6333 con umbral 0.5; Recall@5% FPR 67.57%; Recall@100 74.32% |
| Altman Z-score | 565 | RMSE 29.8470; MAE 9.4717; MedAE 2.9484 |

Recall@5% FPR mide la cobertura bajo un limite habitual de falsas alertas; Recall@100 mide la cobertura entre las 100 empresas con mayor puntuacion para revision. No se proporcionan resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el backbone Llama 3.2 11B Vision Instruct en 4-bit NF4 requiere del orden de 7-9 GB para los pesos, mas memoria para el adaptador de grafo, la cabeza de prediccion y el contexto; el total exacto no esta disponible.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia comoda; GPUs consumer de 16-24 GB pueden ser suficientes con la cuantizacion 4-bit.
- Cabe en GPU consumer: previsiblemente si, en tarjetas de 16 GB o mas con cuantizacion 4-bit, aunque no se confirma en la model card.
- Opciones de despliegue: el codigo de evaluacion CAMERA con PyTorch y el backbone en 4-bit NF4; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el backbone es Llama 3.2 11B Vision Instruct (11B parametros, licencia llama3.2), sobre el que CAMERA anade adaptadores especificos de dominio; no se conocen alternativas publicas equivalentes de evaluacion de riesgo corporativo multimodal con las que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Especializacion estrecha: solo cubre going concern y Altman Z-score para empresas estadounidenses; no es un modelo de proposito general.
- Idioma: unicamente ingles.
- Riesgo de alucinacion y sesgo: al apoyarse en noticias y datos historicos, puede heredar sesgos de cobertura mediatica y de los registros financieros.
- Dependencia de datos: el rendimiento depende de la disponibilidad y calidad de evidencias 2023-2024; la agregacion tolera faltantes pero no los compensa por completo.
- Uso comercial: sujeto a la Llama 3.2 Community License; deben revisarse `LICENSE.txt` y `NOTICE` para obligaciones de atribucion.
- Metricas con clases desbalanceadas: solo 74 positivos en test de going concern, lo que limita la robustez de las estimaciones de precision.
- Sin datos de latencia, throughput ni contexto maximo, lo que dificulta planificar despliegues en produccion.
- Repositorio con 0 descargas y 1 like: madurez y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/w90q8j/CAMERA-Llama-3.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-11B-Vision-Instruct
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios o demos adicionales.
