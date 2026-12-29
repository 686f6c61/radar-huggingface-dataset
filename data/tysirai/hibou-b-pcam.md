# tysirai/Hibou-B-PCam

## Resumen

Hibou-B-PCam es un modelo de clasificacion de imagenes histopatologicas publicado por TysirAI sobre el encoder Hibou-B, una familia de Vision Transformers fundacionales para patologia desarrollada por HistAI (Nechaev et al., arXiv:2406.05074). El modelo resuelve una tarea binaria concreta: determinar si el tejido en el centro de un parche de PCam (PatchCamelyon) contiene metastasis, devolviendo logits, probabilidades y etiqueta predicha.

No es un entrenamiento completo: TysirAI congela el encoder Hibou-B y le acopla una cabeza lineal (regresion logistica de scikit-learn con estandarizacion incorporada) ajustada sobre las 262.144 imagenes del split de entrenamiento de `tysirai/PatchCamelyon-Cls@v1`. El modelo se distribuye como una grafo "hosted" que carga los pesos del encoder original desde `histai/hibou-b` en un commit fijo, por lo que el repositorio solo contiene la cabeza lineal.

Su relevancia radica en que ofrece una referencia reproducible y ligera (licencia Apache-2.0, sin pesos propios pesados) para clasificacion de metastasis en patologia digital, con metricas declaradas por el autor de 93,46 % de accuracy y 98,4 % de AUROC en el split de test de PCam. Es un ejemplo de uso de modelos fundacionales de patologia como extractores de caracteristicas congelados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (encoder Hibou-B congelado) con cabeza lineal de regresion logistica (scikit-learn) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; el repo contiene solo la cabeza lineal, tamano 0.0 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen por parche) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento CC0-1.0 |
| Formato de pesos | safetensors (cabeza); el encoder se carga desde `histai/hibou-b` en safetensors |

## Arquitectura y entrenamiento

El modelo combina dos componentes. El primero es el encoder `histai/hibou-b`, un Vision Transformer fundacional para patologia descrito en arXiv:2406.05074, cuyos pesos se cargan de forma externa desde Hugging Face en el commit `7fdc8cce365ebfd9e7e60ee6ee9a8d4d59388f3c` (verificacion por SHA-256). El encoder permanece completamente congelado y actua como extractor de caracteristicas (`enc:features`). El segundo componente es una regresion logistica de scikit-learn sobre caracteristicas estandarizadas, cuyo pipeline de estandarizacion se pliega dentro de la cabeza. El coeficiente de regularizacion elegido es C = 0,0001, seleccionado mediante busqueda sobre accuracy en el split de validacion oficial (0,9289 de accuracy en 32.768 filas) entre los valores 1e-05, 0,0001, 0,001, 0,01, 0,1, 1 y 10.

El entrenamiento de la cabeza se realizo con la receta `probe/1` documentada como `hibou-b-pcam-v1.yaml`, sobre las 262.144 imagenes del split de entrenamiento de `tysirai/PatchCamelyon-Cls@v1` (etiquetas de metastasis en el centro del parche, 2 clases). Se fijo semilla 0 y se ejecuto en una GPU AMD Radeon RX 7900 XTX con PyTorch 2.9.1+rocm7.2.1 y Python 3.12.0. Los datos de pretraining del encoder Hibou-B no se detallan (laminas histopatologicas no divulgadas de HistAI). No hay indicios de RLHF, DPO ni otros ajustes por preferencias, al tratarse de un modelo discriminativo.

## Capacidades

- Clasificacion binaria de parches histopatologicos: distingue tejido con metastasis en el centro del parche frente a tejido sin metastasis.
- Devuelve tres salidas por lote: logits `cls:logits` (Tensor B×C), probabilidades `cls:probs` (opcional) y etiqueta `cls:label` (opcional, int64).
- Interfaz de entrada de imagen (`images`, tipo `image`) con preprocesado RGB estandar, compatible con transformaciones de torchvision.
- Funciona como extractor de caracteristicas congelado: puede reutilizarse el encoder para otras tareas de patologia con nuevas cabezas.
- Capacidad de verificar integridad de pesos externos mediante SHA-256 al cargar el encoder.
- No soporta generacion de texto, tool calling, agentes, vision general, audio ni razonamiento multi-paso; es un clasificador cerrado de dos clases.

## Casos de uso

- Deteccion de metastasis en ganglios linfaticos en investigacion preclinica: clasificar parches de PCam para validar pipelines de analisis de patologia digital antes de escalar a laminas completas.
- Referencia baseline en estudios comparativos: usar la combinacion encoder Hibou-B congelado y sonda lineal como linea base reproducible frente a clasificadores entrenados de extremo a extremo.
- Filtrado rapido en la generacion de conjuntos de datos de patologia: etiquetar parches candidatos y priorizar los que requieren revision manual, gracias a la AUROC declarada de 98,4 %.
- Control de calidad de pipelines histologicos: incorporar la cabeza como prueba de humo para detectar cambios en el preprocesado o en la extraccion de caracteristicas que degraden la clasificacion.
- Prototipado de sistemas de apoyo al patologo: integrar el modelo como componente de un flujo de investigacion que combine clasificacion por parches con agregacion a nivel de lamina.
- Extraccion de caracteristicas para transferencia: aprovechar el encoder Hibou-B congelado para entrenar otras cabezas (por ejemplo, subtipos tumorales) sobre el mismo espacio de representaciones.
- Benchmarking de modelos fundacionales de patologia: comparar frente a otros encoders (por ejemplo, UNI, CTransPath) bajo la misma receta de sonda lineal en la tarea PCam.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Dataset | Metrica | Valor |
|---|---|---|
| PCam (`tysirai/PatchCamelyon-Cls`, test v1) | accuracy | 93,46 % |
| PCam (test v1) | AUROC | 98,4 % |
| PCam (test v1) | balanced_accuracy | 93,46 % |
| PCam (test v1) | f1_macro | 93,45 % |
| histo/pcam@v1 average (board 2026.2) | accuracy (average) | 93,46 % |
| histo/pcam@v1 average (board 2026.2) | AUROC (average) | 98,4 % |
| histo/pcam@v1 average (board 2026.2) | balanced_accuracy (average) | 93,46 % |
| histo/pcam@v1 average (board 2026.2) | f1_macro (average) | 93,45 % |

La model card cita ademas un intervalo de confianza del 95 % para accuracy de 0,932 a 0,937 en el protocolo `histo/pcam@v1`. No se han publicado resultados comparativos con otros modelos en la informacion disponible; cualquier comparacion externa requeriria consultar los resultados del benchmark `Histopathology-PCam-Leaderboard-results`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio contiene solo la cabeza lineal (0.0 GB), pero la inferencia exige cargar el encoder `histai/hibou-b` desde Hugging Face, cuyos pesos no se incluyen en el repo.
- GPU recomendadas: no disponible para el encoder; el entrenamiento de la cabeza se ejecuto en una AMD Radeon RX 7900 XTX (ROCm), lo que sugiere que el encoder cabe en GPUs de gama alta de consumo.
- Encaje en GPU de consumo: probablemente si para el encoder Hibou-B en GPUs con al menos 16-24 GB (no confirmado en la documentacion disponible); la cabeza lineal es trivial.
- Opciones de despliegue: libreria `tysirai` (carga `hf://tysirai/Hibou-B-PCam@v1`), con soporte alternativo mediante PyTorch al cargar el encoder y aplicar la cabeza; no se documentan formatos GGUF, llama.cpp, vLLM ni Ollama.
- Latencia y throughput estimados: no disponible.
- Requisito adicional: el repositorio `histai/hibou-b` esta restringido; es necesario aceptar sus terminos en el Hub y configurar un token de Hugging Face para la carga.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Los modelos potencialmente comparables (otros encoders fundacionales de patologia como los de la familia Hibou, UNI o CTransPath, o clasificadores PCam entrenados de extremo a extremo) no aparecen con metricas en la documentacion proporcionada, por lo que no es posible construir una tabla rigurosa.

| Modelo | Task | Parametros | Contexto | Rendimiento PCam | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/Hibou-B-PCam | Clasificacion binaria de metastasis | No disponible | No disponible | accuracy 93,46 %, AUROC 98,4 % | Apache-2.0 | Hugging Face (requiere aceptar terminos del encoder) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso exclusivo en investigacion: la propia model card indica "Research use only; not for diagnosis". No debe usarse como herramienta diagnostica ni como sustituto de la valoracion de un patologo.
- Clases muy acotadas: clasifica solo metastasis en el centro de un parche PCam (2 clases); no es un modelo de proposito general en patologia.
- Dependencia de un modelo externo restringido: el encoder `histai/hibou-b` es un repositorio con acceso controlado; sin token y aceptacion de terminos la carga falla.
- Riesgo de sobreajuste al protocolo PCam: la cabeza se ajusto con regularizacion fuerte (C = 0,0001) y sobre un unico dataset; el rendimiento puede degradarse en laminas o distribuciones distintas.
- Sesgo de dominio desconocido: el pretraining del encoder no esta divulgado, lo que impide evaluar sesgos de poblacion, tipo de tejido o coloracion.
- Incertidumbre no verificada: las metricas provienen del model-index del autor y no han sido verificadas de forma independiente (marcadas como `verified: false`).
- Sin documentacion de robustez: no se detallan pruebas frente a cambios de tincion, artefactos de escaneo o desenfoque, habituales en imagen histopatologica.
- Dependencia de version: los pesos del encoder se fijan a un commit concreto (`7fdc8cce...`); actualizaciones de `histai/hibou-b` pueden invalidar la verificacion de integridad.
- Tolerancias de fidelidad documentadas (atol 0,05 en logits y 0,01 en probabilidades) implican que pequenas variaciones numericas son aceptables y pueden alterar predicciones borderline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Hibou-B-PCam
- Paper de Hibou: https://arxiv.org/abs/2406.05074
- Codigo original de Hibou: https://github.com/HistAI/hibou
- Pesos originales del encoder Hibou-B: https://huggingface.co/histai/hibou-b
- Commit fijo del encoder: https://huggingface.co/histai/hibou-b/resolve/7fdc8cce365ebfd9e7e60ee6ee9a8d4d59388f3c/model.safetensors
- Resultados del benchmark PCam: https://huggingface.co/datasets/tysirai/Histopathology-PCam-Leaderboard-results/tree/2026.2
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/f18ccbf9986c298b134c1101a23945bb045215d2/src/tysirai/packs/histo/recipes/hibou-b-pcam-v1.yaml
- Ejemplos de uso: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Imagen de ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/histo/lymph-node.png
