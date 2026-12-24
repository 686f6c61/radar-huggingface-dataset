# tysirai/H-optimus-0-PCam

## Resumen
H-optimus-0-PCam es un modelo de clasificacion multiclase de imagenes histopatologicas publicado por TysirAI (usuario tysirai en Hugging Face). Toma como entrada un lote de imagenes (parches de patologia) y devuelve logits, probabilidades y etiqueta predicha; es decir, es un pipeline completo de inferencia para clasificar parches de patologia.

El modelo no es un entrenamiento desde cero: reutiliza el encoder preentrenado H-optimus-0 de Bioptimus (2024, licencia Apache-2.0) congelado y anade una cabeza lineal (regresion logistica sobre caracteristicas estandarizadas, con C = 0.0001) ajustada sobre el split de entrenamiento de PCam (262.144 parches). El encoder se carga de forma externa desde su repositorio gated, y el repositorio de este modelo solo contiene la cabeza lineal.

Es relevante en diciembre de 2026 porque TysirAI publica resultados declarados para el benchmark histo/pcam@v1 (accuracy 94,19 %, AUROC 98,64 %, balanced accuracy 94,18 %, F1 macro 94,17 %), lo que lo convierte en una referencia replicable para quien trabaje con clasificacion de metastasis en parches de ganglios linfaticos. Las capacidades declaradas son exclusivamente de vision/clasificacion: no es un modelo de lenguaje, no tiene ventana de contexto y no dispone de datos publicos sobre arquitectura interna, parametros o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder H-optimus-0 (Bioptimus, ViT-B/16 segun notas) congelado + cabeza de regresion logistica lineal (scikit-learn) sobre caracteristicas estandarizadas; grafo `hosted` de la libreria `tysirai` |
| Parametros totales | No disponible (el recuento de parametros no esta verificado y no se infiere del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision tipo encoder) |
| Tipos de cuantizacion | No disponible (el autor solo documenta ejecucion en float32/float16; en CPU recomienda float32) |
| Idiomas soportados | No aplica / no disponibles (tarea de clasificacion de imagenes) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento CC0-1.0; encoder externo Apache-2.0 |
| Formato de pesos | safetensors en el repo (cabecera); el encoder se carga en `pytorch_model.bin` desde `bioptimus/H-optimus-0` en el commit `c0891d98f28e4c6554bae192a6ddd71751e0c03b` |

## Arquitectura y entrenamiento
El modelo se construye como un grafo de inferencia de la libreria `tysirai`: un nodo `enc` carga el encoder H-optimus-0 desde Bioptimus (commit `c0891d98f28e4c6554bae192a6ddd71751e0c03b`, repositorio gated, verificacion por SHA-256) y el modelo anade una cabeza lineal. La cabeza es una regresion logistica de scikit-learn entrenada sobre caracteristicas estandarizadas (la estandarizacion se absorbe en la propia cabeza), con hiperparametro C = 0.0001, ajustada sobre el split de entrenamiento de PCam (262.144 parches) y con C seleccionado por accuracy en el split oficial de validacion. El encoder permanece congelado, por lo que no hay aprendizaje end-to-end ni ajuste fino de la representacion visual. La receta concreta se documenta en `src/tysirai/packs/histo/recipes/hoptimus0-pcam-v1.yaml`.

No se publica informacion sobre el preentrenamiento del encoder en esta ficha: el material de entrenamiento del backbone son laminas no reveladas de Bioptimus. No hay datos de RLHF, DPO ni dietas de alineacion, ya que no es un modelo generativo. En cuanto a la ejecucion, el autor advierte que el modelo esta pensado para GPU; en CPU, la autocast en float16 resulto unas diez veces mas lenta que float32 con un ViT-B/16 de timm y torch 2.15, y los kernels de precision reducida de PyTorch han provocado fallos por instruccion ilegal en algunas CPU, por lo que en CPU debe fijarse el nodo `enc` en float32.

## Capacidades
- Clasificacion multiclase de imagenes histopatologicas: detecta tejido metastasico en el centro de un parche de PCam (2 clases segun las notas del autor).
- Salida por lote: `cls:logits` (tensor B x C), `cls:probs` (opcional) y `cls:label` (etiqueta entera, opcional).
- Interfaz programatica simple: carga con `tysirai.load("hf://tysirai/H-optimus-0-PCam@v1")` y llamada `model(images=images)`.
- Integracion con una verificacion de fidelidad declarada: tolerancias `atol` 0.05 en logits y 0.01 en probabilidades.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingue: el ambito es exclusivamente de vision/clasificacion.
- No hay modo de pensamiento ni capacidades de audio.

## Casos de uso
- Triaje de laminas de ganglios linfaticos: clasificar automaticamente parches de PCam para marcar regiones con alta probabilidad de metastasis antes de una revision manual, usando `cls:probs` como puntuacion de cribado.
- Priorizacion de casos en el flujo de anatomia patologica: ordenar las laminas por probabilidad depositiva para que el patologo revise primero los casos de mayor riesgo, aprovechando el AUROC de 98,64 % declarado.
- Precribado de datasets de investigacion: procesar lotes de parches (hasta 262.144 en el split de entrenamiento de PCam) para etiquetar conjunto de datos histologicos y entrenar modelos secundarios.
- Generacion de etiquetas preliminares en estudios retrospectivos: aplicar el clasificador a cohortes almacenadas y usar `cls:label` para analisis estadisticos agregados, con validacion posterior por patologo.
- Pruebas de fidelidad y auditoria de pipelines: las tolerancias `atol` y `rtol` documentadas permiten verificar la reproducibilidad de la inferencia tras cambios de entorno o de version de torch.
- Prototipado rapido en un entorno con GPU: servir el grafo `tysirai` detras de una API interna para prototipos de clasificacion histologica, manteniendo el encoder en float32 en CPU solo cuando no haya GPU disponible.
- Evaluacion comparativa sobre el benchmark histo/pcam@v1: incorporar el modelo como referencia en tablas de resultados de trading de patologia digital, gracias a los resultados declarados con intervalos de confianza (accuracy 0.942, IC 95 % 0.939-0.944).

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| medical/classification/multiclass | tysirai/PatchCamelyon-Cls, split test, revision v1 | accuracy | 94,19 |
| medical/classification/multiclass | tysirai/PatchCamelyon-Cls, split test, revision v1 | AUROC | 98,64 |
| medical/classification/multiclass | tysirai/PatchCamelyon-Cls, split test, revision v1 | balanced accuracy | 94,18 |
| medical/classification/multiclass | tysirai/PatchCamelyon-Cls, split test, revision v1 | F1 macro | 94,17 |
| medical/classification/multiclass | histo/pcam@v1 average (board 2026.2) | accuracy (average) | 94,19 |
| medical/classification/multiclass | histo/pcam@v1 average (board 2026.2) | AUROC (average) | 98,64 |
| medical/classification/multiclass | histo/pcam@v1 average (board 2026.2) | balanced accuracy (average) | 94,18 |
| medical/classification/multiclass | histo/pcam@v1 average (board 2026.2) | F1 macro (average) | 94,17 |

Fuente declarada: TysirAI histo-pcam board 2026.2, run `bc75ca3572f7ce85`, en `tysirai/Histopathology-PCam-Leaderboard-results/tree/2026.2`. No se han publicado en la informacion disponible resultados de benchmarks adicionales ni verificados de forma independiente.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. No se declara el numero de parametros del encoder ni el tamano de los pesos; el repositorio tiene un tamano de 0.0 GB porque solo contiene la cabeza lineal y el encoder se descarga aparte.
- GPU recomendadas: no disponibles de forma explicita; el autor indica unicamente que el modelo esta pensado para GPU y que en CPU la autocast en float16 es aproximadamente diez veces mas lenta que float32.
- Cabe en GPU de consumo: no disponible (no se especifica huella de memoria; el backbone es un ViT-B/16, pero no se confirma su requisito de VRAM).
- Opciones de despliegue: grafo `hosted` de la libreria `tysirai` con `tysirai.load("hf://tysirai/H-optimus-0-PCam@v1")`; requiere aceptar los terminos del repositorio gated `bioptimus/H-optimus-0` y disponer de un token de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se menciona la penalizacion relativa de float16 frente a float32 en CPU.

## Comparativa con modelos similares
No se dispone en la informacion proporcionada de resultados de otros modelos comparables sobre PCam, salvo el propio board histo/pcam@v1 que el autor referencia sin desglose por rival. Comparativa cualitativa con el backbone base:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/H-optimus-0-PCam | No disponible | No aplica | Clasificacion histopatologica (PCam) | Apache-2.0 | Hub de Hugging Face; encoder en repositorio gated |
| bioptimus/H-optimus-0 | No disponible | No aplica | Encoder visual de patologia (features) | Apache-2.0 | Hub de Hugging Face, gated |
| Otros clasificadores de PCam | No disponible | No disponible | Clasificacion histopatologica | No disponible | No disponible |

No hay datos suficientes para comparar rendimiento numerico frente a terceros.

## Limitaciones y advertencias
- Uso exclusivamente de investigacion: el autor indica explicitamente que el modelo no es para diagnostico.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos en la clasificacion; el propio modelo reporta accuracy de 94,19 % y AUROC de 98,64 %, con intervalos de confianza del 95 % en el rango 0.939-0.944 para accuracy.
- Sesgos conocidos: no disponibles. Los datos de entrenamiento del encoder no se han revelado y podrian introducir sesgos dependientes del dominio clinico.
- Limitaciones de contexto o idioma: no aplica; es un modelo de vision por parches, no multilenguaje ni conversacional.
- Dependencia externa: los pesos del encoder no se alojan en este repositorio; se cargan desde `bioptimus/H-optimus-0` en un commit concreto con verificacion SHA-256. El repositorio esta gated, por lo que se necesita aceptar terminos y token de Hugging Face.
- Problemas de ejecucion en CPU: con autocast float16 el author observa penalizacion de ~10x y avisos de crashes en algunas CPU (#403); debe fijarse `dtype` float32 en el nodo `enc`.
- Restricciones de licencia: codigo y pesos Apache-2.0 y datos de entrenamiento CC0-1.0, compatibles con uso comercial segun la tarjeta, aunque la propia tarjeta advierte que es solo para investigacion.
- Caveats de produccion: no hay informacion de cuantizacion, latencia, throughput ni de parametros, lo que limita la planificacion de capacidad. El pipeline `pipeline` figura como no disponible.

## Enlaces
- Hugging Face: https://huggingface.co/tysirai/H-optimus-0-PCam
- Repositorio del encoder: https://huggingface.co/bioptimus/H-optimus-0 (commit `c0891d98f28e4c6554bae192a6ddd71751e0c03b`)
- Pesos originales del encoder: https://huggingface.co/bioptimus/H-optimus-0/resolve/c0891d98f28e4c6554bae192a6ddd71751e0c03b/pytorch_model.bin
- Codigo original de Bioptimus (H-optimus v0): https://github.com/bioptimus/releases/tree/main/models/h-optimus/v0
- Resultados del board histo/pcam@v1 (revision 2026.2): https://huggingface.co/datasets/tysirai/Histopathology-PCam-Leaderboard-results/tree/2026.2
- Referencia citada en la tarjeta: Saillard et al., H-optimus-0, Bioptimus, 2024 (software, sin paper)
