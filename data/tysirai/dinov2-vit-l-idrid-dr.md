# tysirai/DINOv2-ViT-L-IDRiD-DR

## Resumen

DINOv2-ViT-L-IDRiD-DR es un clasificador multiclase para la gradacion de retinopatia diabetica (escala 0 a 4) sobre el dataset IDRiD, publicado por TysirAI el 23 de diciembre de 2026. No es un modelo entrenado de extremo a extremo, sino un clasificador lineal (regresion logistica de scikit-learn con C = 0,01) montado sobre el encoder congelado DINOv2 ViT-L/14 de timm, con el escalado de caracteristicas integrado en la cabeza. La cabeza devuelve logits, probabilidades y etiqueta por imagen.

La pieza se distribuye como modelo "hosted" en el formato del framework tysirai: el repositorio solo contiene la cabeza lineal, mientras que los pesos del encoder se cargan en tiempo de ejecucion desde `timm/vit_large_patch14_dinov2.lvd142m` en el commit `4741e1ca`, con comprobacion de SHA-256. Es relevante porque documenta un protocolo reproducible de evaluacion sobre el split oficial de test de IDRiD, con intervalo de confianza y una comparativa agregada en la que se reportan exactamente las mismas metricas que en la evaluacion individual.

El rendimiento declarado es modesto: kappa cuadratica de 0,592 (intervalo del 95 %: 0,436 a 0,725), exactitud del 53,4 %, exactitud balanceada del 39,7 % y F1 macro del 39,7 %. Sirve como referencia base para clasificadores de retinopatia diabetica con caracteristicas DINOv2 congeladas, no como modelo de diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/14 (DINOv2, encoder congelado) + cabeza lineal de regresion logistica multiclase (5 clases) con estandarizacion integrada |
| Parametros totales | No disponible en la informacion proporcionada (el aviso de HF indica que el recuento de parametros no esta verificado y no debe inferirse el tamano a partir de el) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagenes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificacion de imagenes); no disponibles en la metadata |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: no publicos, IDRiD bajo CC-BY-4.0 |
| Formato de pesos | safetensors (solo la cabeza lineal en el repositorio; el encoder se descarga de `timm/vit_large_patch14_dinov2.lvd142m` en el commit `4741e1ca` con verificacion SHA-256) |

## Arquitectura y entrenamiento

El modelo reutiliza sin cambios el encoder DINOv2 ViT-L/14 (variante `lvd142m`) preentrenado sin supervisión sobre LVD-142M, imagenes naturales, segun Oquab et al., "DINOv2: Learning Robust Visual Features without Supervision" (TMLR 2024). Sobre ese encoder congelado se ajusta una regresion logistica de scikit-learn (C = 0,01) sobre caracteristicas estandarizadas, donde la estandarizacion se pliega dentro de la cabeza para que la inferencia sea una unica operacion lineal. La receta de entrenamiento es `probe/1` (`retina/recipes/dinov2-vitl-idrid-dr-v1.yaml`).

El ajuste usa las 413 imagenes del split oficial de entrenamiento de IDRiD, y el hiperparametro C se selecciona por kappa cuadratica sobre 41 de esas imagenes (semilla 0), dado que el split oficial no incluye particion de validacion. No se emplean tecnicas de RLHF ni DPO, al ser un modelo de clasificacion de imagenes. El modelo expone tres salidas: `cls:logits` (Tensor(B, C)), `cls:probs` (opcional) y `cls:label` (int64, opcional). La fidelidad de la exportacion se verifica con el conjunto `fidelity`, con tolerancias de atol 0,01 y rtol 0 para logits y atol 0,001 y rtol 0 para probabilidades.

## Capacidades

- Clasificacion multiclase de imagenes de retina en 5 grados de retinopatia diabetica (0 a 4) a partir de caracteristicas DINOv2 congeladas.
- Salida de logits por clase, probabilidades opcionales y etiqueta predicha.
- Entrada por lotes (dimensión B en los tensores de salida) para procesar imagenes en bloque.
- Extraccion de caracteristicas implicita a traves del encoder DINOv2 ViT-L/14, aunque el modelo empaquetado expone solo la cabeza de clasificacion.
- Carga declarativa desde Hugging Face mediante el cargador `tysirai.load("hf://tysirai/DINOv2-ViT-L-IDRiD-DR@v1")`.
- Sin soporte de tool calling, agentes, generacion de texto, razonamiento multi-paso ni capacidades multilingues propiamente dichas.
- No dispone de modo de razonamiento ni etiquetas think, por ser un modelo de vision.

## Casos de uso

- Triaje automatizado de retinografias en investigacion clinica: clasificar imagenes de fondo de ojo en los cinco grados de IDRiD para priorizar revision por un oftalmologo; kappa cuadratica de 0,592 lo hace adecuado solo como referencia y no como cribado autonomo.
- Linea base en estudios comparativos: sirve como modelo de control en trabajos que evalúen clasificadores propios sobre el protocolo `retina/idrid-dr@v1`, dado que la evaluacion individual y la media agregada coinciden exactamente y el split es reproducible.
- Evaluacion reproducible con encoder congelado: analizar el impacto de distintas cabezas lineales o de estrategias de extraccion de caracteristicas sin reentrenar el encoder.
- Protocolo de verificacion de artefactos: el modelo ilustra la carga de pesos externos con verificacion SHA-256, util para pipelines que auditan procedencia de modelos en entornos regulados.
- Demostracion de exploracion de caracteristicas DINOv2 en imagenes medicas: cuantificar cuanta senal de gradacion captura un encoder preentrenado en imagenes naturales sin ajuste fino.
- Integracion en pipelines de investigacion con el framework tysirai: probar interfaces de entrada/salida (`images` -> `cls:logits`, `cls:probs`, `cls:label`) en un entorno de experimentacion antes de escalar a clasificadores mas complejos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IDRiD (split test, `tysirai/IDRiD-Cls` v1) | quadratic_kappa | 0,59 (precisado en la model card: 0,592; IC 95 % 0,436-0,725) |
| IDRiD (split test) | accuracy | 53,4 |
| IDRiD (split test) | balanced_accuracy | 39,69 |
| IDRiD (split test) | f1_macro | 39,66 |
| `retina/idrid-dr@v1 average` (leaderboard 2026.1) | accuracy, average | 53,4 |
| `retina/idrid-dr@v1 average` | balanced_accuracy, average | 39,69 |
| `retina/idrid-dr@v1 average` | f1_macro, average | 39,66 |
| `retina/idrid-dr@v1 average` | quadratic_kappa, average | 0,59 |

No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks de texto, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 0,0 GB porque los pesos del encoder no estan alojados en el modelo; el aviso de la ficha de Hugging Face advierte de que no debe inferirse el tamano de pesos ni la VRAM a partir del recuento de parametros.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabida en GPU de consumo: no disponible; el encoder de referencia ViT-L/14 suele requerir recursos de GPU dedicada, pero no hay cifras oficiales en la informacion facilitada.
- Opciones de despliegue: el modelo esta pensado para el cargador del framework tysirai (`tysirai.load("hf://...")`), con descarga del encoder desde `timm/vit_large_patch14_dinov2.lvd142m` en el commit `4741e1ca`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un clasificador de vision.
- Latencia y throughput: no disponibles.
- Fidelidad de la exportacion: tolerancias de atol 0,01 y rtol 0 para `cls:logits`; atol 0,001 y rtol 0 para `cls:probs` sobre el conjunto `fidelity`.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de clasificacion de retinopatia diabetica ni resultados de otros modelos sobre el mismo protocolo `retina/idrid-dr@v1`.

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/DINOv2-ViT-L-IDRiD-DR | ViT-L/14 DINOv2 + cabeza lineal | No disponible | No aplica | Kappa 0,59; acc 53,4 % | Apache-2.0 (pesos y codigo); datos IDRiD CC-BY-4.0 | Hugging Face (head) + timm (encoder) |
| Alternativa comparable | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion; la model card indica explicitamente "research use only; not for diagnosis".
- Rendimiento modesto: exactitud balanceada del 39,7 % y F1 macro del 39,7 % implican un desequilibrio acentuado entre clases en un problema de cinco grados; el kappa cuadratica de 0,592 tiene un intervalo de confianza amplio (0,436-0,725).
- Riesgo de sobreajuste en la seleccion de hiperparametros: el parametro C se elige sobre 41 imagenes del propio conjunto de entrenamiento porque el split oficial no tiene validacion.
- La cabeza lineal se ajusta sobre 413 imagenes, una muestra reducida para cinco clases con probable solapamiento visual.
- Restriccion de licencia: el modelo y el codigo son Apache-2.0, pero los datos de entrenamiento (IDRiD) son CC-BY-4.0 y no publicos; cualquier uso que reutilice datos debe cumplir su licencia.
- Dependencia de pesos externos: la reproducibilidad exige fijar el commit `4741e1ca` de `timm/vit_large_patch14_dinov2.lvd142m` y verificar el SHA-256; un cambio en ese repositorio romperia la carga.
- No existe soporte de idioma, texto ni interaccion conversacional; la ficha de Hugging Face no declara idiomas.
- No se han publicado datos de sesgos, robustez frente a cambios de dominio (distintos equipos de retinografia) ni comportamiento ante imagenes fuera de distribucion.
- El pipeline de Hugging Face aparece como "no disponible", por lo que no puede usarse directamente con las abstracciones estandar de transformers.
- Descargas y popularidad muy bajas (68 descargas, 0 likes) en el momento de la consulta, lo que limita la evidencia de uso en la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-IDRiD-DR
- Encoder de referencia: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Dataset de resultados del leaderboard: https://huggingface.co/datasets/tysirai/Retina-IDRiD-DR-Leaderboard-results/tree/2026.1
- Dataset de entrenamiento: tysirai/IDRiD-Cls (v1), referenciado en la model card
- Paper DINOv2: Oquab et al., "DINOv2: Learning Robust Visual Features without Supervision", TMLR 2024
- Codigo original de DINOv2: https://github.com/facebookresearch/dinov2
- Receta de entrenamiento citada: `src/tysirai/packs/retina/recipes/dinov2-vitl-idrid-dr-v1.yaml` (no enlazada en la informacion disponible)
