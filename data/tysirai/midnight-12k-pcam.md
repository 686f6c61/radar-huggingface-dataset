# tysirai/Midnight-12k-PCam

## Resumen

Midnight-12k-PCam es un clasificador de imagenes de patologia digital publicado por TysirAI, identificado en el repositorio como `tysirai/Midnight-12k-PCam` en su version v3. Se construye sobre el encoder congelado Kaiko Midnight-12k (paper de Karasikov et al., arXiv:2504.05186) y anade una cabeza lineal de clasificacion binaria para detectar tejido metastasico en el centro de un parche de PatchCamelyon (PCam). El resultado se expone en la libreria `tysirai` con la tarea `medical/classification/multiclass`.

La relevancia del modelo radica en que demuestra un flujo de trabajo de sonda lineal (linear probe) reproducible: el encoder no se reentrena y la cabeza se ajusta mediante regresion logistica de scikit-learn sobre caracteristicas estandarizadas, con 262.144 parches de entrenamiento y una seleccion de hiperparametro C por exactitud en el split de validacion oficial. El paquete completo ocupa 4,5 GB en el repositorio y la version v3 no almacena copia de los pesos originales, sino que los descarga de Hugging Face en la primera carga.

Se trata de un modelo de investigacion, no de un dispositivo medico: la propia model card indica explicitamente que no sirve para diagnostico. Su utilidad practica esta en experimentos de clasificacion de tejido en patologia computacional y como plantilla de evaluacion de encoders de patologia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de patologia Kaiko Midnight-12k congelado mas cabeza lineal (regresion logistica estandarizada, C = 0.0001) |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por parche; no se especifica resolucion de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); Apache-2.0 (codigo); CC0-1.0 (datos de entrenamiento) |
| Formato de pesos | safetensors (`model.safetensors` del modelo original y `head.safetensors` con los tensores adicionales) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imagenes por parche: un encoder de fundacion de patologia (Kaiko Midnight-12k) permanece congelado y expone la salida `enc:features`, sobre la cual se ajusta una regresion logistica con estandarizacion plegada en la cabeza y regularizacion C = 0.0001. La cabeza es binaria (`classes: 2`), orientada a distinguir tejido metastasico en el centro del parche. Las entradas son imagenes (tensor `(B, 3, H, W)`) y las salidas son logits `(B, C)`, probabilidades opcionales y etiqueta `(B)`.

El entrenamiento se realizo con la receta `probe/1` de TysirAI sobre el split train de `tysirai/PatchCamelyon-Cls@v1` (262.144 filas; 32.768 filas de validacion para elegir C), con `C` seleccionado por exactitud (0.9310 en validacion), semilla 0, `max_iter` 1000 y lote 64. El encoder se leyo de una copia local y la receta apunta al modelo publicado. La version v3 elimina la copia redundante de pesos y reconstruye el mismo `model.safetensors` (mismo SHA-256) a partir de la descarga de Hugging Face; `head.safetensors` contiene los tensores que no estaban en el archivo original. La carga de v3 requiere una version de TysirAI posterior a v0.1.6; las versiones anteriores cargan v2.

## Capacidades

- Clasificacion binaria de imagenes de patologia a partir de parches (logits, probabilidades y etiqueta).
- Generacion de caracteristicas de imagen mediante el encoder congelado (`enc:features`), reutilizables para sondas lineales adicionales.
- Inferencia por lotes (`B` variable) sobre tensores de imagen.
- Salida calibrada como probabilidades (`cls:probs`), con tolerancia de fidelidad declarada (`atol` 0,0001 en probabilidades, 0,001 en logits).
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente.
- No se documentan capacidades multilingues ni modulos de audio o vision mas alla de la clasificacion de imagen.

## Casos de uso

- Deteccion experimental de metastasis en parches de biopsia: se usa como sonda de referencia sobre PCam para validar pipelines y comparar encoders de patologia antes de invertir en modelos propios.
- Filtrado preliminar de parches en un flujo de investigacion: el modelo descarta regiones con baja probabilidad de tejido metastasis y permite priorizar la revision manual en conjuntos grandes.
- Extraccion de caracteristicas para tareas derivadas: `enc:features` sirve como base para entrenar clasificadores de otras tinciones o tejidos con conjuntos pequenos.
- Replicacion de resultados: al reproducir la receta `probe/1` con semilla 0 y C fijo se puede auditar la exactitud reportada (0,929 en test PCam) y comprobar la fidelidad del pipeline.
- Docencia e investigacion metodologica: sirve para demostrar el paradigma de encoder congelado mas cabeza lineal en patologia computacional, con metricas y protocolo explicitos.
- Integracion en cuadernos de analisis (`tysirai` + PyTorch): la carga via `hf://tysirai/Midnight-12k-PCam@v3` permite incorporar la clasificacion a scripts de evaluacion sin gestionar manualmente los pesos.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo / notas |
|---|---|---|
| Exactitud (test PCam) | 0,929 | Protocolo `histo/pcam@v1`; intervalo del 95 % de 0,926 a 0,932 |
| AUROC (test PCam) | 0,976 | Protocolo `histo/pcam@v1` |
| Exactitud balanceada (test PCam) | 0,929 | Protocolo `histo/pcam@v1` |
| Exactitud en validacion (seleccion de C) | 0,9310 | Split valid de `tysirai/PatchCamelyon-Cls@v1`, 32.768 filas |
| Referencia del autor del encoder | 0,931 en PCam | El README de Midnight no indica metrica ni sonda |

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repositorio pesa 4,5 GB, pero el recuento de parametros no esta confirmado, por lo que no se puede estimar la huella de inferencia con rigor.
- GPU recomendadas: no disponibles en la informacion proporcionada; el entrenamiento referencia PyTorch 2.14.1+cu130, lo que indica uso de CUDA, pero no se especifica el modelo de GPU.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la unica ruta documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/Midnight-12k-PCam@v3")`), con dependencia de PyTorch y torchvision; no se documentan exportaciones a GGUF, vLLM, Ollama, TGI ni ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Midnight-12k-PCam (este) | Sonda lineal sobre Midnight-12k congelado | Parches de imagen (resolucion no especificada) | 0,929 exactitud y 0,976 AUROC en test PCam | MIT (pesos) | Hugging Face y libreria `tysirai` |
| Kaiko Midnight-12k (`kaiko-ai/midnight`) | Encoder de patologia | Parches de imagen | 0,931 en PCam segun su README (metrica y sonda no indicadas) | No disponible en la informacion proporcionada | Hugging Face |
| PatchCamelyon-Cls@v1 (TysirAI) | Conjunto de datos, no modelo | 262.144 + 32.768 parches | No aplica | CC0-1.0 (datos de entrenamiento segun la card) | Hugging Face |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria con contexto, licencia y rendimiento verificables.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card advierte que no es un dispositivo medico ni sirve para diagnostico.
- La etiqueta de tarea es `medical/classification/multiclass`, pero la cabeza es binaria (`classes: 2`); puede haber confusion al reutilizar el modelo en tareas de mas de dos clases.
- La version v3 no incluye los pesos originales: la primera carga requiere acceso a red y descarga desde Hugging Face; en entornos sin conexion fallara.
- Requiere una version de TysirAI posterior a v0.1.6; versiones anteriores cargan v2 y no v3.
- Riesgo de alucinacion en el sentido de falsos positivos y negativos en la clasificacion: no se reportan matrices de confusion ni analisis de sesgo por centro o tincion.
- La receta de ajuste no registra un commit que contenga su codigo; la reproducibilidad exacta depende del YAML de la receta y de la version de las dependencias.
- El recuento de parametros del repositorio no esta verificado y el tamano de 4,5 GB no debe usarse para inferir requisitos de VRAM.
- No se documentan idiomas ni sesgos especificos; al ser un modelo de imagen, la limitacion linguistica no resulta relevante, pero tampoco se ha evaluado su robustez frente a dominios fuera de TCGA y PCam.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Midnight-12k-PCam
- Modelo original (Kaiko Midnight): https://huggingface.co/kaiko-ai/midnight
- Pesos originales: https://huggingface.co/kaiko-ai/midnight/resolve/adc6b15679c981cce6f9b018bbad09d16eeeda9f/model.safetensors
- Paper de referencia: https://arxiv.org/abs/2504.05186
- Receta de sonda: https://github.com/tysirai/tysirai/blob/6698ad611f24438726abac6807723765ad44cb3b/src/tysirai/packs/histo/recipes/midnight-pcam-v1.yaml
- Ejemplos y muestras: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Imagen de ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/histo/lymph-node.png
- Conjunto de datos PCam de TysirAI: https://huggingface.co/datasets/tysirai/PatchCamelyon-Cls
- Conjunto de datos TCGA: https://www.cancer.gov/ccg/research/genome-sequencing/tcga
