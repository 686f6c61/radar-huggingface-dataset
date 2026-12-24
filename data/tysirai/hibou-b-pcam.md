# tysirai/Hibou-B-PCam

## Resumen

Hibou-B-PCam es un modelo de clasificacion binaria de imagenes histopatologicas desarrollado por TysirAI sobre el encoder Hibou-B de HistAI. Concretamente, detecta tejido metastasico en el centro de un parche de la base de datos PatchCamelyon (PCam). El modelo combina un Vision Transformer B/16 preentrenado en laminas histopatologicas con una cabeza lineal de regresion logistica, y se publica como un paquete "hosted" en la libreria `tysirai`.

El modelo es relevante porque muestra un caso de uso muy concreto de reutilizacion de un encoder fundacional de patologia: el encoder permanece congelado y solo se ajusta una cabeza lineal sobre las 262.144 imagenes del split de entrenamiento de PCam. El resultado declarado es una accuracy de 93,46 % y un AUROC de 98,4 % en el split de test, con una licencia Apache-2.0 en codigo y pesos y un uso restringido a investigacion.

No se trata de un modelo generativo: su unica tarea es la clasificacion multiclase (en la practica, dos clases) de parches histopatologicos, con entradas de tipo imagen y salidas de logits, probabilidades y etiqueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16, encoder Hibou-B) con cabeza lineal de regresion logistica |
| Parametros totales | no disponible (el tamano del repo es 0.0 GB porque los pesos del encoder se cargan de forma externa) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision por parches) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no aplica) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento CC0-1.0 |
| Formato de pesos | safetensors (encoder externo en `histai/hibou-b`, commit `7fdc8cce`); la carpeta del modelo solo contiene la cabeza lineal |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder Hibou-B de HistAI (Nechaev et al., arXiv:2406.05074), un ViT-B/16 preentrenado en laminas histopatologicas. Sobre ese encoder congelado se ajusta una cabeza lineal: una regresion logistica de scikit-learn sobre caracteristicas estandarizadas, con la estandarizacion integrada en la cabeza, hiperparametro `C = 0.0001`, entrenada sobre el split de entrenamiento de PCam (262.144 parches). El valor de `C` se eligio maximizando la accuracy en el split de validacion oficial.

El encoder no se copia en el repositorio: el grafo lo carga desde `histai/hibou-b` en el commit `7fdc8cce` y verifica su SHA-256. Ese repositorio es de acceso restringido, por lo que es necesario aceptar sus terminos en Hugging Face y configurar un token. El modelo esta pensado para GPU: en CPU, el autocast en float16 resulto unas diez veces mas lento que float32, y los kernels de precision reducida de torch han provocado fallos por instruccion ilegal en algunas CPU (incidencia #403), por lo que en CPU conviene fijar el `dtype` del nodo `enc` a float32.

## Capacidades

- Clasificacion binaria de parches histopatologicos de PCam: deteccion de tejido metastasico en el centro del parche.
- Salidas de logits (`cls:logits`, tensor `(B, C)`), probabilidades opcionales (`cls:probs`) y etiqueta opcional (`cls:label`, int64).
- Entrada de tipo imagen; procesamiento por lotes (dimension `B`).
- No soporta generacion de texto, tool calling ni agentes: es un clasificador de vision puro.
- Capacidades multilingues: no aplica.

## Casos de uso

- Triaje de laminas en investigacion traslacional: prefiltrar regiones candidatas con sospecha de metastasis antes de la revision por un patologo, usando las probabilidades del modelo para priorizar casos.
- Construccion de pipelines de analisis de imagen completa (WSI): aplicar el clasificador parche a parche y agregar las predicciones para localizar zonas de interes en la lamina.
- Validacion de encoders fundacionales de patologia: usar el modelo como referencia de como se comporta Hibou-B en una tarea estandar de deteccion de metastasis, con cifras reproducibles sobre PCam.
- Docencia y formacion en patologia computacional: demostrar el flujo de ajuste de una cabeza lineal sobre un encoder congelado y evaluar su rendimiento con accuracy, AUROC, balanced accuracy y F1 macro.
- Generacion de etiquetas automaticas a gran escala en conjuntos histopatologicos no etiquetados, con revision humana posterior y umbral de confianza ajustable a partir de `cls:probs`.
- Experimentos de benchmarking de modelos de patologia: el modelo se integra en el board `TysirAI histo-pcam board 2026.2` y permite comparaciones con otros encoders evaluados bajo el mismo protocolo `histo/pcam@v1`.
- Deteccion de falsos negativos en conjuntos de control: aplicar el modelo a parches etiquetados como negativos para localizar posibles errores de anotacion en el conjunto de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card para la tarea `medical/classification/multiclass` sobre PCam (tipo `tysirai/PatchCamelyon-Cls`, split test, revision v1):

| Metrica | Valor | Verificado |
|---|---|---|
| Accuracy | 93,46 % | No |
| AUROC | 98,4 % | No |
| Balanced accuracy | 93,46 % | No |
| F1 macro | 93,45 % | No |

El autor indica ademas, en las notas de la model card, un intervalo de confianza del 95 % para la accuracy de 0,932 a 0,937 sobre el protocolo `histo/pcam@v1`.

## Requisitos de hardware

- El modelo esta pensado para GPU; en CPU el rendimiento cae de forma significativa (el autocast en float16 fue unas diez veces mas lento que float32 en ViT-B/16 con timm y torch 2.15).
- En CPU conviene fijar `dtype` a float32 por la incidencia #403 de kernels de precision reducida que han provocado fallos en algunas CPU.
- No disponible la VRAM estimada en la informacion proporcionada; el tamano de los pesos del encoder no se detalla en la ficha.
- No disponibles GPU recomendadas ni compatibilidad con consumer GPU en la informacion proporcionada.
- Opciones de despliegue: la libreria `tysirai` con `tysirai.load("hf://tysirai/Hibou-B-PCam@v1")`; requiere token de Hugging Face por el acceso restringido a `histai/hibou-b`. No se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no identifica modelos comparables con cifras bajo el mismo protocolo `histo/pcam@v1`.

## Limitaciones y advertencias

- Uso exclusivo en investigacion: la propia model card indica "Research use only; not for diagnosis". No debe usarse para diagnostico clinico.
- Riesgo de alucinacion y sesgos: no disponibles datos especificos; el modelo es un clasificador y puede fallar en dominios distintos al de PCam (preparaciones, tinciones o escaneres diferentes).
- Acceso restringido al encoder: los pesos de `histai/hibou-b` no estan alojados por TysirAI; hay que aceptar sus terminos en Hugging Face, configurar un token y validar el SHA-256 del commit `7fdc8cce`.
- Dependencia externa: si el repositorio `histai/hibou-b` o el commit cambian o desaparecen, la carga del modelo se rompe.
- La carpeta del modelo solo contiene la cabeza lineal; sin el encoder externo el modelo no es funcional.
- Licencia: Apache-2.0 en codigo y pesos; datos de entrenamiento CC0-1.0. No obstante, la clausula de uso solo en investigacion debe respetarse en produccion.
- Rendimiento en CPU pobre y propenso a fallos de precision reducida en algunas arquitecturas; se recomienda GPU o float32 en CPU.
- Los resultados de benchmarks declarados no estan verificados (`verified: false`), y el intervalo de accuracy del protocolo oficial no coincide exactamente con el valor puntual declarado.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Hibou-B-PCam
- Paper: Nechaev et al., Hibou: A Family of Foundational Vision Transformers for Pathology: https://arxiv.org/abs/2406.05074
- Codigo original: https://github.com/HistAI/hibou
- Pesos del encoder: https://huggingface.co/histai/hibou-b
- Dataset de evaluacion: https://huggingface.co/datasets/tysirai/Histopathology-PCam-Leaderboard-results (revision 2026.2)
- Repositorio de datos de entrenamiento: https://huggingface.co/datasets/tysirai/PatchCamelyon-Cls (revision v1)
