# tysirai/TIAToolbox-ResNet18-PCam

## Resumen

TIAToolbox-ResNet18-PCam (v3) es un modelo de clasificación multiclase de imagen médica publicado por el usuario tysirai dentro del ecosistema TysirAI. Reempaqueta el clasificador ResNet18-PCam entrenado por TIAToolbox para detectar tejido metastásico en parches de PatchCamelyon (PCam) procedentes de secciones de ganglios linfáticos, con dos clases de salida: no tumor y tumor.

El modelo no introduce una arquitectura nueva: es un "rebuild" que expone los pesos originales de TIAToolbox (commit eb2f3115) mediante una interfaz declarativa de TysirAI (entrada `images`, salidas `cls:logits`, `cls:probs` y `cls:label`). Su utilidad radica en que permite ejecutar el pipeline de clasificación original con una API homogénea y reproducible, verificada con tolerancias de fidelidad (`atol` 1e-4 en logits y 1e-5 en probabilidades) frente al pipeline de referencia.

Los pesos se redistribuyen con licencia CC0-1.0 y el código con Apache-2.0, lo que facilita su reutilización en investigación. Se trata de un modelo de clasificación de imagen, no de un modelo de lenguaje: no tiene ventana de contexto, parámetros activos ni capacidades de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (CNN residual) para clasificación de imagen |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de 96 x 96 píxeles a 1.0 mpp) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imagen; etiquetas en inglés: no tumor, tumor) |
| Licencia | pesos CC0-1.0; código Apache-2.0; datos de entrenamiento CC0-1.0 |
| Formato de pesos | safetensors (model.safetensors generado en la carga; el primer load descarga el .pth original de Hugging Face) |

## Arquitectura y entrenamiento

El modelo es una ResNet18 de TIAToolbox especializada en clasificación binaria de parches de histopatología. La entrada es un parche RGB de 96 x 96 píxeles a 1.0 mpp (micrómetros por píxel); los parches de otro tamaño se redimensionan con interpolación bilineal y se recortan al centro a 96 x 96. El preprocesado reproduce el de TIAToolbox: escalado a [0, 1] con ToTensor y sin normalización posterior.

Los pesos provienen del repositorio TIACentre/TIAToolbox_pretrained_weights (commit eb2f3115) y se entrenaron sobre el conjunto tysirai/PatchCamelyon-Cls@v1, derivado de PatchCamelyon (Veeling et al., 2018). La salida sigue el orden de TIAToolbox y de histo/pcam: clase 0 = no tumor, clase 1 = tumor. La versión v3 no incluye copia local de los pesos: en la primera carga descarga el archivo original desde Hugging Face y genera el mismo model.safetensors (mismo SHA-256), por lo que requiere una release de TysirAI posterior a v0.1.6 (las anteriores cargan v2). No se documentan detalles de aumentado, función de pérdida, optimizador ni número de épocas.

## Capacidades

- Clasificación multiclase de parches histopatológicos en dos categorías (no tumor / tumor) a partir de imágenes RGB de 96 x 96 píxeles.
- Salida de logits por lote (`Tensor(B, C)`), probabilidades opcionales (`cls:probs`) y etiqueta predicha opcional (`cls:label`, int64).
- Procesamiento por lotes (dimensión B) en una única llamada.
- Redimensionado y recorte central automáticos para parches de tamaño distinto de 96 x 96.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni generación de texto.
- Sin capacidades multilingües, de visión general, audio o modo de razonamiento.

## Casos de uso

- Investigación en patología digital: clasificación automática de parches de ganglio linfático para estudiar la detección de metástasis en experimentos reproducibles, con la ventaja de que los pesos y los datos son CC0-1.0.
- Reproducción de resultados científicos: al coincidir las probabilidades con el pipeline original de TIAToolbox (tolerancia 1e-5), sirve para replicar experimentos publicados sobre PatchCamelyon sin depender del entorno original.
- Docencia y formación: ejemplo didáctico de pipeline completo (redimensionado, recorte central, ResNet18, softmax, etiqueta) con una interfaz mínima de tres salidas.
- Evaluación de pipelines de preprocesado: al permitir ejecutar el modelo con redimensionado bilineal y recorte central deterministas, es útil para medir el impacto de distintas estrategias de preprocesado en la precisión.
- Generación de puntuaciones de referencia: obtención de logits y probabilidades para construir un conjunto de referencia con el que comparar modelos propios de clasificación de parches PCam.
- Prototipado rápido de clasificadores histológicos: uso como línea base preentrenada antes de fine-tuning en conjuntos propios de patología.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad frente al pipeline original de TIAToolbox:

| Salida | atol | rtol |
|---|---|---|
| `cls:logits` | 0.0001 | 0 |
| `cls:probs` | 1e-05 | 0 |

La model card indica que las probabilidades coinciden con el pipeline original dentro de 0.0e+00 en el conjunto de fidelidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El tamaño del repositorio es de 0.0 GB y el recuento de parámetros no está verificado, por lo que no se puede inferir el tamaño de los pesos ni la VRAM necesaria a partir de los datos proporcionados.
- GPU recomendadas: no disponible en la documentación. Por la arquitectura (ResNet18 con entrada de 96 x 96 x 3) es un modelo pequeño de visión, pero no se publican requisitos concretos.
- Encaje en GPU de consumo: no confirmado en la información disponible; con toda probabilidad cabe en cualquier GPU de consumo actual, aunque el dato no está verificado.
- Opciones de despliegue: carga mediante la librería `tysirai` con `tysirai.load("hf://tysirai/TIAToolbox-ResNet18-PCam@v3")`; requiere una release de TysirAI posterior a v0.1.6 para usar v3. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificación de imagen.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han encontrado alternativas comparables documentadas en la información disponible.

| Modelo | Arquitectura | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/TIAToolbox-ResNet18-PCam v3 | ResNet18 (clasificación) | Parche RGB 96 x 96 a 1.0 mpp | CC0-1.0 (pesos), Apache-2.0 (código) | Hugging Face |
| ResNet18-PCam original de TIAToolbox | ResNet18 (clasificación) | Parche RGB 96 x 96 a 1.0 mpp | Sigue la licencia de los datos de entrenamiento según TIAToolbox | Repositorio TIAToolbox / Hugging Face (TIACentre) |
| Alternativas adicionales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivo en investigación: la model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse para diagnóstico clínico ni para decisiones médicas.
- Riesgo de alucinación y sesgos: no hay información sobre sesgos del conjunto de entrenamiento ni sobre tasas de falsos positivos o negativos en dominios distintos de PCam.
- Especialización estrecha: solo clasifica parches de ganglio linfático compatibles con PCam (96 x 96 píxeles a 1.0 mpp); no es un modelo de visión generalista.
- Contexto y dominio: no aplica ventana de contexto; la generalización a escala de resolución distinta depende del redimensionado bilineal y del recorte central, que pueden degradar la señal diagnóstico.
- Restricciones de licencia: pesos y datos de entrenamiento CC0-1.0, código Apache-2.0; aun así, la model card restringe el uso a investigación.
- Requisito de versión: la versión v3 descarga los pesos originales en la primera carga y necesita una release de TysirAI posterior a v0.1.6; releases anteriores cargan v2.
- Incertidumbre sobre parámetros y hardware: el recuento de parámetros no está verificado y el tamaño del repo es 0.0 GB, por lo que no deben asumirse cifras de memoria o latencia.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/TIAToolbox-ResNet18-PCam
- Paper de TIAToolbox (Pocock et al., Communications Medicine, 2022)
- Código original de TIAToolbox: https://github.com/TissueImageAnalytics/tiatoolbox
- Pesos originales: https://huggingface.co/TIACentre/TIAToolbox_pretrained_weights/resolve/eb2f3115704b53c8d96de18963d93d5bfc9545e6/resnet18-pcam.pth
- Conjunto de datos de entrenamiento: tysirai/PatchCamelyon-Cls@v1 (train)
- Documentación de pesos preentrenados de TIAToolbox: https://tia-toolbox.readthedocs.io/en/latest/pretrained.html
