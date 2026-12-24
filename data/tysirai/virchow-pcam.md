# tysirai/Virchow-PCam

## Resumen

Virchow-PCam es un modelo de clasificación multiclase de imágenes histopatológicas publicado por TysirAI bajo el identificador `tysirai/Virchow-PCam`. Reutiliza el encoder congelado del modelo fundacional de patología computacional Virchow (Paige AI / Vorontsov et al., Nature Medicine 2024) y le antepone una cabeza lineal para la detección de tejido metastásico en el centro de los parches del dataset PCam (PatchCamelyon), una tarea de dos clases.

El paquete se distribuye como modelo alojado ("hosted") mediante la librería `tysirai`: el repositorio solo contiene la cabeza lineal y el grafo que carga los pesos originales de `paige-ai/Virchow` en un commit concreto, verificando su SHA-256. El pipeline declarado es `medical/classification/multiclass`, la licencia es Apache-2.0 (código y pesos) y los datos de entrenamiento de la cabeza se publican como CC0-1.0.

Es relevante porque demuestra un patrón habitual en patología computacional: adaptar un backbone ViT grande y congelado a una tarea clínica concreta mediante un clasificador ligero entrenado sobre 262.144 parches, manteniendo el encoder intacto y una licencia permisiva. El autor reporta accuracy de 0,930 y AUROC de 0,982 en el split de test oficial de PCam, con una ventana de confianza del 95 % de 0,927 a 0,933 en accuracy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ViT congelado (paige-ai/Virchow, ViT-B/16 segun la model card) con cabeza de regresion logistica lineal |
| Parametros totales | no disponible (el repo pesa 0,0 GB; solo aloja la cabeza lineal, los pesos del encoder se cargan desde paige-ai/Virchow) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision por parches; no aplica contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no se reporta capa linguistica) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento CC0-1.0 |
| Formato de pesos | safetensors (encoder externo en paige-ai/Virchow; el repo contiene solo la cabeza) |

Interfaz declarada:

| Slot | Nombre | Tipo |
|---|---|---|
| In | `images` | image |
| Out | `cls:logits` | Tensor(B, C) [cls.logits] |
| Out | `cls:probs` | Tensor(B, C) [cls.probs] optional |
| Out | `cls:label` | Tensor(B) int64 [cls.label] optional |

## Arquitectura y entrenamiento

El modelo es un clasificador de imagen binario de dos clases (tejido metastásico en el centro del parche frente a tejido normal) construido sobre el encoder fundacional Virchow. El encoder es un Vision Transformer (la model card menciona ViT-B/16 en el contexto de los benchmarks de CPU) preentrenado por Paige AI sobre diapositivas digitales de patología de origen no divulgado, y se mantiene congelado durante el ajuste.

La cabeza es una regresión logística de scikit-learn entrenada sobre features estandarizadas (la estandarización va plegada dentro de la cabeza) con `C = 0.001`, sobre el split de entrenamiento oficial de PCam (262.144 parches). El valor de `C` se seleccionó maximizando la accuracy en el split de validación oficial. No se reporta RLHF, DPO ni ajuste fino del encoder; el protocolo se denomina `probe/1` y la receta vive en `src/tysirai/packs/histo/recipes/virchow-pcam-v1.yaml`. El modelo se publica como grafo de inferencia con slots de entrada y salida tipados (`cls:logits`, `cls:probs`, `cls:label`), lo que permite auditar la fidelidad numérica de la implementación: tolerancias de 0,05 en logits y 0,01 en probabilidades.

## Capacidades

- Clasificación binaria de parches histopatológicos de PCam en dos clases (metástasis en tejido central frente a normal).
- Devuelve logits, probabilidades opcionales y etiqueta predicha en un único grafo de inferencia.
- Extracción de features mediante el encoder Virchow congelado, reutilizable para otras tareas de patología si se accede a la salida del nodo `enc`.
- Procesamiento por lotes: la interfaz tipada `images` produce tensores con dimensión de batch `B`.
- Inferencia en GPU recomendada (autocast en float16); la model card informa de problemas de precisión reducida en CPU con algunas implementaciones de PyTorch.
- Soporte de `tool calling`, agentes, razonamiento multi-paso, modo de razonamiento (*thinking*) y capacidades multilingües, de audio o de texto: no disponibles; el modelo es exclusivamente de clasificación de imagen.

## Casos de uso

- Investigación en patología computacional con PCam: evaluación de clasificadores de parches sobre el split de test oficial para validar metodologías de detección de metástasis en ganglio linfático con métricas comparables (accuracy, AUROC, balanced accuracy, F1 macro).
- Preprocesado de diapositivas digitales completas (WSI): dado que PCam trabaja con parches de 96×96 píxeles ampliados a la escala de referencia, el modelo puede usarse para filtrar regiones candidatas antes de pasar a un modelo de mayor nivel, reduciendo el número de parches a inspeccionar.
- Aprendizaje por transferencia y sondas lineales: como ejemplo reproducible de congelar un backbone de Virchow y entrenar únicamente una regresión logística, sirve como referencia para diseñar nuevos experimentos de patología con datos propios y anotaciones densas.
- Verificación de pipelines de inferencia: los slots tipados y las tolerancias de fidelidad (atol 0,05/0,01) permiten comprobar que una reimplementación del grafo coincide numéricamente con la referencia en entornos de evaluación.
- Docencia y formación en patología digital: demostración práctica de un flujo completo de preentrenamiento masivo más ajuste ligero con licencia Apache-2.0 y datos de patología CC0-1.0, útil para proyectos de aula sin coste de licencias.
- Integración en herramientas de investigación que necesiten una cabeza binaria ligera sobre features de Virchow sin desplegar un clasificador completo desde cero; útil para pilotos internos controlados y para comparativas de modelos de clasificación de tejido metastásico.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| PCam (`tysirai/PatchCamelyon-Cls@v1`) | test | accuracy | 93,02 % |
| PCam (`tysirai/PatchCamelyon-Cls@v1`) | test | auroc | 98,17 % |
| PCam (`tysirai/PatchCamelyon-Cls@v1`) | test | balanced_accuracy | 93,02 % |
| PCam (`tysirai/PatchCamelyon-Cls@v1`) | test | f1_macro | 93,00 % |
| histo/pcam@v1 average (`Histopathology-PCam-Leaderboard-results@2026.2`) | test | accuracy (media) | 93,02 % |
| histo/pcam@v1 average (`Histopathology-PCam-Leaderboard-results@2026.2`) | test | auroc (media) | 98,17 % |
| histo/pcam@v1 average (`Histopathology-PCam-Leaderboard-results@2026.2`) | test | balanced_accuracy (media) | 93,02 % |
| histo/pcam@v1 average (`Histopathology-PCam-Leaderboard-results@2026.2`) | test | f1_macro (media) | 93,00 % |

La model card añade una ventana de confianza del 95 % para accuracy de 0,927 a 0,933. El resto de resultados de benchmark (MMLU, HumanEval, GSM8K y similares) no aplica o no está publicado; el run de referencia es `a78f4f4363e91a4f` del board `TysirAI histo-pcam board 2026.2`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un ViT-B/16 con cabeza lineal y parches pequeños, los requisitos dependen del encoder cargado desde `paige-ai/Virchow` y del tamaño de batch, no del repositorio del modelo (0,0 GB).
- GPU recomendadas: no disponible en la model card; el autor indica que el modelo está pensado para GPU y que en CPU la precisión float16 era unas diez veces más lenta que float32 en ViT-B/16 con torch 2.15.
- Cabeza en consumer GPU: la cabeza lineal es trivial; el cuello de botella es el encoder ViT que se descarga aparte y no se describe en la model card.
- Opciones de despliegue: la librería propia `tysirai` (`tysirai.load("hf://tysirai/Virchow-PCam@v1")`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y dado que es un clasificador de imagen no son aplicables.
- Latencia y throughput: no disponibles. Se menciona que en CPU con autocast float16 el encoder iba aproximadamente diez veces más lento que float32; el autor recomienda fijar `dtype` a float32 en el nodo `enc` cuando se ejecute en CPU y advierte de fallos por instrucción ilegal en algunos kernels de precisión reducida de PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PCam | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Virchow-PCam | no disponible | no disponible | accuracy 93,02 %, AUROC 98,17 % (datos del autor) | Apache-2.0 | Hub, carga externa de paige-ai/Virchow |
| paige-ai/Virchow (encoder fundacional) | no disponible | no disponible | no disponible | Apache-2.0 | Hub, acceso restringido (gated) |
| Otros modelos de PCam | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible |

No se han incluido cifras de modelos comparables porque la información proporcionada no las contiene. La comparación relevante es con el encoder original Virchow: Virchow-PCam reutiliza su representación congelada y añade una cabeza logística entrenada específicamente para PCam, sin modificar pesos del backbone.

## Limitaciones y advertencias

- Uso exclusivo de investigación: la model card indica explícitamente que no es para diagnóstico clínico ni para uso asistencial sin validación adicional.
- El repositorio no aloja los pesos del encoder: la carga se hace desde `paige-ai/Virchow` en el commit `19eebc84ae33e79f1b2d866e6ff90ae50e522f9a`, un repositorio con acceso controlado; hay que aceptar sus condiciones en el Hub y configurar un token de Hugging Face.
- Solo se publica la cabeza lineal; el entrenamiento y la evaluación completos requieren descargar el encoder externo y verificar su SHA-256, como hace el grafo de TysirAI.
- Sesgos y dominios: el entrenamiento de la cabeza se limita al split PCam de 262.144 parches, con dos clases y un protocolo concreto; el comportamiento fuera de ese dominio (otras coloraciones, otros aumentos o scanners) no está documentado.
- Calibración y métricas: el AUROC (0,982) es alto, pero accuracy y balanced accuracy coinciden en 0,930, lo que sugiere una distribución razonablemente equilibrada en test; no se reporta análisis de calibración ni de subgrupos.
- Rendimiento en CPU: la model card advierte de una desaceleración aproximada de diez veces con autocast float16 y de posibles cuelgues por instrucción ilegal en kernels de precisión reducida; usar float32 en el nodo `enc`.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero el clasificador puede producir falsos positivos o negativos en parches fronterizos; no está diseñado para cuantificar incertidumbre clínica sin calibración adicional.
- Datos de patología: los datos de entrenamiento de la cabeza son CC0-1.0, pero el preentrenamiento del encoder procede de diapositivas no divulgadas de Paige AI; conviene revisar sus términos antes de reutilizarlo en productos.
- Idiomas: no se declaran idiomas soportados; el modelo no procesa texto ni conversación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Virchow-PCam
- Encoder original Virchow (Paige AI): https://huggingface.co/paige-ai/Virchow
- Pesos del encoder en el commit fijado: https://huggingface.co/paige-ai/Virchow/resolve/19eebc84ae33e79f1b2d866e6ff90ae50e522f9a/model.safetensors
- Dataset de entrenamiento de la cabeza: https://huggingface.co/datasets/tysirai/PatchCamelyon-Cls
- Resultados del leaderboard PCam: https://huggingface.co/datasets/tysirai/Histopathology-PCam-Leaderboard-results/tree/2026.2
- Paper de referencia: Vorontsov et al., "A foundation model for clinical-grade computational pathology and rare cancers detection", Nature Medicine, 2024.
- Receta de ajuste (referenciada en la model card): `src/tysirai/packs/histo/recipes/virchow-pcam-v1.yaml`
