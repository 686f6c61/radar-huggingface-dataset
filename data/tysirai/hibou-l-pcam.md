# tysirai/Hibou-L-PCam

## Resumen

Hibou-L-PCam es un clasificador de imagenes de histopatologia publicado por TysirAI sobre el encoder de vision Hibou-L, un Vision Transformer de proposito general para patologia desarrollado por HistAI. El modelo resuelve una tarea binaria de clasificacion de tejido metastasico en el centro de un parche de la base de datos PCam (PatchCamelyon): recibe una imagen RGB de un parche histologico y devuelve logits, probabilidades y etiqueta.

Tecnicamente no es un modelo entrenado desde cero, sino una sonda lineal (regresion logistica con estandarizacion integrada) ajustada sobre caracteristicas congeladas del encoder Hibou-L. El encoder se carga desde su repositorio original en Hugging Face (histai/hibou-L) en un commit fijo y verificando su SHA-256; el repositorio de TysirAI solo contiene la cabeza lineal. La licencia es Apache-2.0 para codigo y pesos, y CC0-1.0 para los datos de entrenamiento.

Es relevante porque muestra un patron de reutilizacion eficiente de encoders fundacionales de patologia: con un ajuste lineal barato (ejecutado en una GPU AMD Radeon RX 7900 XTX) se alcanzan 94,56 % de accuracy y 98,63 de AUROC en PCam, lo que permite evaluar rapidamente la calidad de las representaciones del encoder para tareas clinicas concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (encoder Hibou-L congelado) + cabeza lineal de regresion logistica |
| Parametros totales | No disponible (el recuento del Hub es de alcance sin verificar; el modelo publicado contiene solo la cabeza lineal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagen; no disponible el tamano de parche de entrada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors del encoder original; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de vision, sin componente textual) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento CC0-1.0 |
| Formato de pesos | safetensors (cabeza lineal en este repo; encoder en histai/hibou-L) |

## Arquitectura y entrenamiento

El modelo combina un encoder Vision Transformer (Hibou-L, de la familia Hibou descrita en Nechaev et al., arXiv:2406.05074) con una cabeza de clasificacion lineal. El encoder se mantiene congelado y se extraen las caracteristicas `enc:features`; sobre ellas se ajusta una regresion logistica de scikit-learn con caracteristicas estandarizadas (la estandarizacion queda integrada en la cabeza) y regularizacion C = 0,0001. El valor de C se eligio entre {1e-05, 0,0001, 0,001, 0,01, 0,1, 1, 10} maximizando accuracy en el split de validacion oficial, donde se obtuvo 0,9357.

El entrenamiento se realizo con la receta `probe/1` de TysirAI sobre 262.144 parches del split de train de `tysirai/PatchCamelyon-Cls@v1`, con semilla 0, usando una GPU AMD Radeon RX 7900 XTX con PyTorch 2.9.1+rocm7.2.1 y Python 3.12.0. No se documenta ningun proceso de RLHF, DPO ni ajuste fino del encoder; el pretraining de Hibou-L se realizo sobre laminas histologicas no divulgadas (undisclosed pretraining slides). La salida son dos clases (tejido metastasico en el centro del parche o no), lo que concuerda con el etiquetado binario de PCam pese a que la tarea se etiqueta como multiclass en el model-index.

## Capacidades

- Clasificacion binaria de imagenes histopatologicas: detecta presencia de tejido metastasico en el centro de un parche PCam.
- Salidas estructuradas: `cls:logits` (Tensor(B, C)), `cls:probs` opcional y `cls:label` opcional (Tensor(B) int64).
- Procesamiento por lotes: la interfaz acepta tensores (B, 3, H, W).
- Extraccion de caracteristicas del encoder (`enc:features`) reutilizable para otros ajustes lineales o tareas aguas abajo.
- Sin capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general fuera de patologia, tool calling ni agentes.
- Sin capacidades multilingues (no hay componente linguistico).

## Casos de uso

- Cribado de parches en pipelines de patologia digital: clasificar parches extraidos de una lamina completa para priorizar regiones sospechosas antes de la revision por un patologo, aprovechando el AUROC de 98,63 declarado en PCam.
- Evaluacion de encoders fundacionales: usar este modelo como referencia para medir la calidad de las representaciones de Hibou-L frente a otros encoders (UNI, Virchow, etc.) mediante una sonda lineal rapida.
- Transferencia a nuevas tareas con coste minimo: extraer `enc:features` con el encoder congelado y ajustar cabezas lineales para otras etiquetas histologicas sin reentrenar el encoder.
- Prototipado de investigacion en oncologia computacional: obtener una linea base reproducible (protocolo histo/pcam@v1) antes de desarrollar modelos mas complejos.
- Educacion y demostraciones tecnicas: el ejemplo oficial del repositorio (imagen `histo/lymph-node.png`) permite mostrar el flujo completo de carga del modelo y clasificacion de una imagen.
- Integracion en cuadernos de analisis de datos: al exponer logits y probabilidades, permite calcular umbrales de decision y curvas ROC propios para estudios de sensibilidad y especificidad.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el protocolo histo/pcam@v1, verificados en el leaderboard `tysirai/Histopathology-PCam-Leaderboard-results` (revision 2026.2, ejecucion 994752b931ba50d3):

| Metrica | Valor |
|---|---|
| Accuracy | 94,56 |
| AUROC | 98,63 |
| Balanced accuracy | 94,56 |
| F1 macro | 94,56 |

Intervalo de confianza del 95 % para accuracy: 0,943 a 0,948. El valor de accuracy coincide entre el split de test de `tysirai/PatchCamelyon-Cls` (v1) y el promedio del leaderboard histo/pcam@v1 (revision 2026.2). No se han publicado en la informacion disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 0,0 GB porque solo contiene la cabeza lineal; la memoria necesaria la determina el encoder Hibou-L cargado desde histai/hibou-L y depende del tamano de lote y resolucion de parche, datos no publicados.
- GPU recomendadas: no especificadas. El autor documento el ajuste en una GPU AMD Radeon RX 7900 XTX (24 GB de VRAM), lo que sugiere que la extraccion de caracteristicas del encoder cabe en una GPU consumer de gama alta.
- Compatibilidad con GPU consumer: probable en tarjetas con suficiente VRAM para el encoder (no hay confirmacion oficial para modelos concretos).
- Opciones de despliegue: la libreria `tysirai` (carga `hf://tysirai/Hibou-L-PCam@v1`) y PyTorch; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la informacion proporcionada. Como alternativas de la misma categoria (encoders fundacionales de patologia y modelos sobre PCam) cabria citar Hibou-B y Hibou-L (mismo encoder, distintos tamanos), UNI y Virchow, pero no hay resultados de benchmarks de dichos modelos en los datos disponibles para comparar parametros, contexto, rendimiento ni licencia. Comparativa: no disponible.

## Limitaciones y advertencias

- Uso unicamente en investigacion: la model card indica explicitamente "research use only; not for diagnosis". No debe emplearse como herramienta diagnostica.
- Sesgos no caracterizados: el encoder se preentreno con laminas histologicas no divulgadas y la sonda con PCam, por lo que no se documentan sesgos de dominio (tinciones, escaneres, centros).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos en la clasificacion; las metricas declaradas no estan verificadas (`verified: false`).
- Dependencia de un repositorio externo: los pesos del encoder no se alojan en este repositorio; histai/hibou-L esta restringido (gated) y requiere aceptar sus terminos y configurar un token de Hugging Face. Si el commit 31a3b9fe o el repositorio dejan de estar disponibles, el modelo no funcionara.
- Alcance limitado: solo clasifica presencia de metastasis en el centro de un parche PCam; no detecta otras patologias ni localiza regiones.
- Sin datos de cuantizacion ni de despliegue en produccion; no hay informacion sobre latencia ni requisitos de VRAM.
- Licencias: codigo y pesos Apache-2.0, datos de entrenamiento CC0-1.0; el uso comercial del encoder depende de los terminos de histai/hibou-L, que no se detallan aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Hibou-L-PCam
- Encoder original: https://huggingface.co/histai/hibou-L (commit 31a3b9fee16554c8552cb643d311733bce8faf7c)
- Paper Hibou: https://arxiv.org/abs/2406.05074
- Codigo original: https://github.com/HistAI/hibou
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/Histopathology-PCam-Leaderboard-results/tree/2026.2
- Dataset PCam de TysirAI: https://huggingface.co/datasets/tysirai/PatchCamelyon-Cls
- Receta de ajuste: https://github.com/tysirai/tysirai/blob/f18ccbf9986c298b134c1101a23945bb045215d2/src/tysirai/packs/histo/recipes/hibou-l-pcam-v1.yaml
- Ejemplo de inferencia: https://github.com/tysirai/examples/blob/samples-v1/samples/histo/lymph-node.png
