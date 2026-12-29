# tysirai/ViT-L-IN21k-IDRiD-DR

## Resumen

ViT-L-IN21k-IDRiD-DR es un clasificador de imagenes de retina para la gradacion de retinopatia diabetica en cinco clases (grados 0 a 4) sobre el conjunto IDRiD. Lo publica TysirAI (usuario tysirai) en Hugging Face y parte de un Vision Transformer grande (ViT-L) preentrenado en ImageNet-21k y ajustado en ImageNet-1k, sobre el que se ha entrenado una sonda lineal con el encoder congelado. El modelo no entrena el backbone: añade una regresion logistica estandarizada (C = 0,1) ajustada sobre las 413 imagenes del split de entrenamiento oficial de IDRiD.

El interes practico es la reproducibilidad: TysirAI distribuye el modelo como "hosted" dentro de su libreria `tysirai`, con una receta versionada y una comprobacion de integridad (SHA-256) de los pesos externos de `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`. El resultado reportado en el split de test es modesto (kappa cuadratico 0,54; accuracy 50,49 %), por lo que sirve como referencia de baseline y de evaluacion comparativa mas que como herramienta clinica. El propio autor advierte que un ejemplo publicado clasifica erróneamente un caso de retinopatia proliferativa como grado 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer large (ViT-L, patch 16, resolucion 224) con cabeza lineal de regresion logistica estandarizada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificacion de imagen, resolucion 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: ImageNet terms of access y CC-BY-4.0 (IDRiD) |
| Formato de pesos | safetensors (pesos del encoder cargados desde el repositorio timm en el commit 0930ab33); la carpeta del modelo solo contiene la cabeza lineal |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone ViT-L de `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`, entrenado primero en ImageNet-21k y despues en ImageNet-1k, segun el paper de Steiner et al. ("How to train your ViT?", TMLR 2022). Sobre ese encoder congelado, TysirAI entrena una sonda lineal: una regresion logistica con caracteristicas estandarizadas (estandarizacion absorbida en la cabeza), regularizacion C = 0,1, ajustada sobre las 413 imagenes del split oficial de entrenamiento de `tysirai/IDRiD-Cls@v1`.

El hiperparametro C se selecciona por kappa cuadratico sobre 41 imagenes del propio split de entrenamiento (semilla 0), ya que el split oficial no dispone de particion de validacion. No hay fine-tuning del backbone ni datos adicionales a los 413 ejemplos. Las muestras de salida son logits, probabilidades y etiqueta predicha (`cls:logits`, `cls:probs`, `cls:label`), con tolerancias de fidelidad definidas en atol 0,01 (logits) y 0,001 (probabilidades).

## Capacidades

- Clasificacion multiclass de imagenes de fondo de ojo en cinco grados de retinopatia diabetica (0 a 4).
- Devuelve logits y probabilidades por clase, ademas de la etiqueta predicha.
- Inferencia sobre un lote de imagenes (`Tensor(B, C)`) mediante la libreria `tysirai`.
- Verificacion de integridad de pesos externos por SHA-256 en tiempo de carga.
- No dispone de generacion de texto, vision generativa, tool calling, agentes, capacidades multilingues ni modo de razonamiento extendido.

## Casos de uso

- Baseline de investigacion en retinopatia diabetica: como referencia fija sobre el protocolo `retina/idrid-dr@v1` para comparar nuevas arquitecturas o recipes de entrenamiento dentro del leaderboard de TysirAI.
- Evaluacion de pipelines de carga de modelos "hosted": el ejemplo de carga remota con comprobacion de SHA-256 sirve para verificar la reproducibilidad de un despliegue antes de pasar a un modelo entrenado de forma completa.
- Pruebas de integracion en entornos CI: el modelo se carga desde `hf://tysirai/ViT-L-IN21k-IDRiD-DR@v1` y permite comprobar contratos de entrada/salida (`images` -> `cls:logits`, `cls:probs`, `cls:label`) con tolerancias de fidelidad definidas.
- Estudio de coste/beneficio de sonda lineal frente a fine-tuning completo: al usar el encoder congelado, permite cuantificar cuanta calidad se pierde al no ajustar el backbone en un dominio medico con solo 413 imagenes.
- Prototipado docente de clasificacion medica con Vision Transformers: muestra el flujo completo (preentrenamiento natural, transferencia a dominio medico, sonda lineal) con una receta publicada y reproducible.
- Screening exploratorio no diagnostico: con kappa 0,54 y balanced accuracy 37,9 %, solo es adecuado para triaje interno o generacion de hipotesis, nunca para uso clinico.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados por terceros; `verified: false`):

| Metrica | IDRiD test (`tysirai/IDRiD-Cls@v1`) | Promedio leaderboard (`retina/idrid-dr@v1`, 2026.1) |
|---|---|---|
| Quadratic kappa | 0,54 (en notas: 0,536; IC 95 % 0,383-0,663) | 0,54 |
| Accuracy | 50,49 | 50,49 |
| Balanced accuracy | 37,9 | 37,9 |
| F1 macro | 38,02 | 38,02 |

Origen de los resultados: run `e684a9e6fdffbb1b` del "TysirAI retina-idrid board 2026.1".

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño del repositorio es 0,0 GB porque solo aloja la cabeza lineal; los pesos del ViT-L se cargan desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`).
- GPU recomendadas: no disponible en la documentacion; el ejemplo publicado se ejecuto en CPU con `tysirai 0.1.8` el 29 de diciembre de 2026.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: libreria `tysirai` (carga via `hf://tysirai/ViT-L-IN21k-IDRiD-DR@v1`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Unico punto de referencia: el encoder base `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`, del que este modelo es un derivado con sonda lineal.

| Modelo | Tipo | Contexto/entrada | Rendimiento en IDRiD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ViT-L-IN21k-IDRiD-DR | Clasificador ViT-L + cabeza lineal | 224x224 | Kappa 0,54; accuracy 50,49 % | Apache-2.0 | Hugging Face (pesos externos en timm) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados son bajos para uso clinico: balanced accuracy 37,9 % y F1 macro 38,02 % indican un mal equilibrio entre clases, especialmente en las clases minoritarias.
- El autor declara explicitamente "research use only; not for diagnosis".
- El ejemplo publicado en la model card produce un resultado erroneo: clasifica como `grade_0` una imagen que muestra retinopatia diabetica proliferativa (`grade_4`), con probabilidad 0,9950 para la clase 0.
- Entrenado solo con 413 imagenes del split oficial, sin validacion independiente: C se eligio por kappa sobre 41 imagenes del propio entrenamiento, lo que introduce sesgo de seleccion.
- El encoder esta congelado, por lo que el modelo no puede adaptar las representaciones al dominio retinografico.
- No se publican sesgos demograficos, de iluminacion ni de camara, ni pruebas de robustez fuera de IDRiD.
- La licencia Apache-2.0 cubre codigo y pesos, pero los datos de entrenamiento tienen condiciones propias (ImageNet terms of access; IDRiD bajo CC-BY-4.0) que pueden afectar al uso comercial del modelo derivado.
- No hay cuantizaciones ni pesos GGUF publicados en este repositorio; el despliegue depende de resolver la carga externa del encoder desde timm.
- El tamaño de parametros no esta verificado segun Hugging Face, y el tamaño del repositorio (0,0 GB) no permite inferir los pesos reales.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-IDRiD-DR
- Dataset de entrenamiento: https://huggingface.co/datasets/tysirai/IDRiD-Cls
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/Retina-IDRiD-DR-Leaderboard-results/tree/2026.1
- Pesos del encoder (timm, commit 0930ab3308b84cb2ae091a4a80703c459412a4c7): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Codigo original del backbone: https://github.com/google-research/vision_transformer
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/3597db0bee40d5711dae50bff8b0a9d1a791afef/src/tysirai/packs/retina/recipes/vitl-in21k-idrid-dr-v1.yaml
- Ejemplos de la libreria tysirai: https://github.com/tysirai/examples
- Imagen de muestra: https://github.com/tysirai/examples/blob/samples-v1/samples/retina/diabetic-retinopathy.jpg
- Paper: Steiner et al., "How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers", TMLR 2022
