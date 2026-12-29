# tysirai/H-optimus-0-PCam

## Resumen

H-optimus-0-PCam es un modelo de clasificación de imágenes histopatológicas publicado por TysirAI en diciembre de 2026. No es un modelo de fundación entrenado desde cero: reutiliza el codificador congelado H-optimus-0 de Bioptimus y le añade una regresión logística lineal entrenada para detectar tejido metastásico en el centro de parches de PCam (PatchCamelyon), tarea formulada como clasificación multiclase bajo la etiqueta `medical/classification/multiclass`.

El modelo resuelve una tarea acotada y bien definida: dada una imagen de parche histológico, devolver logits, probabilidades y etiqueta. Su relevancia ahora radica en que demuestra un patrón de reutilización barata de codificadores histopatológicos (un linear probe con C = 0,0001 ajustado sobre 262.144 parches del split de entrenamiento de PCam) con resultados declarados de 94,19 % de accuracy y 98,64 % de AUROC sobre el split de test.

El repositorio es de tipo `hosted` y solo contiene la cabeza lineal; el codificador se carga desde `bioptimus/H-optimus-0` en un commit fijado y verificado por SHA-256. La licencia es Apache-2.0 para código y pesos, y CC0-1.0 para los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador H-optimus-0 congelado (Bioptimus) + cabeza de regresion logistica lineal de scikit-learn sobre caracteristicas estandarizadas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (codigo y pesos); CC0-1.0 (datos de entrenamiento) |
| Formato de pesos | safetensors (repositorio); el codificador externo se carga desde `pytorch_model.bin` |

## Arquitectura y entrenamiento

El modelo es un pipeline de dos piezas. La primera es el codificador H-optimus-0 de Bioptimus (Saillard et al., 2024), que se mantiene congelado y sin cambios respecto al original (`tysirai/H-optimus-0@v1`). La segunda es una cabeza lineal de regresión logística de scikit-learn ajustada sobre las características `enc:features` producidas por el codificador. La estandarización de características está plegada dentro de la cabeza, de modo que en inferencia basta aplicar la regresión logística sobre la salida del codificador.

El ajuste siguió la receta `probe/1` (`hoptimus0-pcam-v1.yaml`) con los siguientes datos: 262.144 filas del split de entrenamiento de `tysirai/PatchCamelyon-Cls@v1`, regularización C = 0,0001 seleccionada entre {1e-05, 0,0001, 0,001, 0,01, 0,1, 1, 10} mediante accuracy sobre el split de validación (32.768 filas, accuracy 0,9317), semilla 0 y hardware AMD Radeon RX 7900 XTX con PyTorch 2.9.1+rocm7.2.1 y Python 3.12.0. La model card indica que no hubo RLHF ni ajuste adicional del codificador. Los pesos del codificador no están alojados en este repositorio: el grafo los descarga de `bioptimus/H-optimus-0` en el commit `c0891d98f28e4c6554bae192a6ddd71751e0c03b` y comprueba su SHA-256; ese repositorio está restringido (gated) y requiere aceptar sus términos y disponer de token de Hugging Face. La carpeta del modelo contiene únicamente la cabeza lineal.

## Capacidades

- Clasificación binaria efectiva sobre parches histológicos de ganglio linfático: tejido metastásico en el centro del parche frente a tejido no metastásico, expuesta en la interfaz como salida de clasificación (`cls:logits`, `cls:probs`, `cls:label`).
- Inferencia por lotes: la interfaz declara entradas de imagen con forma `(1, 3, H, W)` y salidas tensor `(B, C)`, por lo que admite procesamiento batch.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un clasificador de imágenes, no un modelo generativo).
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no dispone de modo thinking, visión generativa, audio ni generación de texto; la salida se limita a etiquetas y probabilidades de clase.

## Casos de uso

- Tamizado de biopsias de ganglio linfático en investigación: el modelo clasifica parches individuales con AUROC declarado de 98,64 %, lo que permite ordenar parches por probabilidad de metástasis para que un patólogo revise primero los candidatos. Se usa como cribado experimental, nunca como diagnóstico.
- Preetiquetado y curación de datasets histológicos: con 94,19 % de accuracy y 94,17 de F1 macro, es útil como etiquetador automático de primer paso para reducir el trabajo manual de anotación en conjuntos de investigación.
- Punto de referencia (baseline) para comparar codificadores: al ser un linear probe sobre H-optimus-0, sirve para medir cuánto aporta cambiar de codificador en la tarea PCam sin reentrenar la cabeza desde cero.
- Evaluación de técnicas de aumento de datos y normalización de tinción: el pipeline está congelado y es determinista respecto al codificador, de modo que cualquier variación de resultados en la tarea PCam es atribuible a los datos de entrada.
- Construcción de un sistema de clasificación de parches en la nube: el formato hosted y la carga por identificador (`hf://tysirai/H-optimus-0-PCam@v1`) permiten integrar el modelo en servicios de inferencia sin replicar los pesos del codificador.
- Auditoría de reproducibilidad: la combinación de commit fijado, SHA-256 y tolerancias de fidelidad (`cls:logits` atol 0,05; `cls:probs` atol 0,01) faculta al equipo a validar que su despliegue reproduce los resultados publicados antes de usarlo en estudios comparativos.
- Pruebas de conformidad en entornos clínicos de investigación: el modelo declara uso exclusivamente investigador, por lo que encaja en pipelines de validación metodológica previa a la evaluación regulatoria, no en producción asistencial.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados por un tercero):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| medical/classification/multiclass | PCam (`tysirai/PatchCamelyon-Cls`, split test, v1) | accuracy | 94,19 |
| medical/classification/multiclass | PCam (`tysirai/PatchCamelyon-Cls`, split test, v1) | auroc | 98,64 |
| medical/classification/multiclass | PCam (`tysirai/PatchCamelyon-Cls`, split test, v1) | balanced_accuracy | 94,18 |
| medical/classification/multiclass | PCam (`tysirai/PatchCamelyon-Cls`, split test, v1) | f1_macro | 94,17 |
| medical/classification/multiclass | histo/pcam@v1 average (`Histopathology-PCam-Leaderboard-results`, revisión 2026.2) | accuracy (media) | 94,19 |
| medical/classification/multiclass | histo/pcam@v1 average (`Histopathology-PCam-Leaderboard-results`, revisión 2026.2) | auroc (media) | 98,64 |
| medical/classification/multiclass | histo/pcam@v1 average (`Histopathology-PCam-Leaderboard-results`, revisión 2026.2) | balanced_accuracy (media) | 94,18 |
| medical/classification/multiclass | histo/pcam@v1 average (`Histopathology-PCam-Leaderboard-results`, revisión 2026.2) | f1_macro (media) | 94,17 |

Origen declarado: TysirAI histo-pcam board 2026.2, run bc75ca3572f7ce85. La model card añade intervalos de confianza del 95 % para accuracy: 0,939 a 0,944, y valida en el split oficial de validación una accuracy de 0,9317 (selección de C). Datos adicionales del dataset de entrenamiento: 262.144 filas en train y 32.768 en valid. No se han publicado resultados de benchmarks sobre otras tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamaño de los pesos del codificador no se declara en el repositorio (tamaño de repo 0,0 GB, ya que solo contiene la cabeza lineal); el codificador se descarga aparte desde `bioptimus/H-optimus-0`.
- GPU recomendadas: no disponibles. El único hardware documentado es el usado para ajustar la cabeza: AMD Radeon RX 7900 XTX con ROCm 7.2.1 y PyTorch 2.9.1. No se documenta el entrenamiento del codificador.
- ¿Cabe en GPU de consumo? El ajuste de la cabeza se ejecutó en una GPU de consumo de gama alta (RX 7900 XTX), pero la carga del codificador congelado requiere memoria adicional no cuantificada; no disponible determinar si cabe en GPU de consumo.
- Opciones de despliegue: el modelo se distribuye como paquete `tysirai` (librería `tysirai`, carga por `hf://tysirai/H-optimus-0-PCam@v1`) y no declara soporte para vLLM, llama.cpp, Ollama ni TGI. La única ruta documentada es la API de TysirAI con PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PCam | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/H-optimus-0-PCam | no disponible | no disponible | accuracy 94,19; AUROC 98,64 (declarado) | Apache-2.0 (pesos), CC0-1.0 (datos) | Hugging Face, hosted; require aceptar términos de bioptimus/H-optimus-0 |
| bioptimus/H-optimus-0 | no disponible | no disponible | no disponible (es el codificador base) | Apache-2.0 | Hugging Face, repositorio gated |
| tysirai/H-optimus-0 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros clasificadores de PCam | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos en la informacion disponible sobre otros modelos comparables de la misma categoría en el tablero `Histopathology-PCam-Leaderboard-results`, más allá de la propia entrada de este modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos del codificador ni del clasificador. El entrenamiento reutiliza un codificador cuyos datos de preentrenamiento están sin divulgar ("undisclosed pretraining slides of bioptimus/H-optimus-0"), por lo que no es posible auditar la composición y representatividad de los datos de preentrenamiento.
- Riesgo de alucinación: el modelo no genera texto, pero sí puede producir falsos positivos y falsos negativos en la clasificación. Con 94,19 % de accuracy declarada sobre el split de test, entre un 5 % y un 6 % de parches se classificarían mal en ese conjunto.
- Limitaciones de contexto o idioma: no aplica la ventana de contexto (modelo de imagen); no se declaran idiomas ni conjuntos fuera de la modalidad histológica.
- Restricciones de licencia: uso exclusivamente investigador; no destinado a diagnosis (research use only; not for diagnosis). El codificador subyacente es gated y exige aceptar sus términos y disponer de token de Hugging Face, por lo que el uso en producción requiere gestionar credenciales y verificar el cumplimiento de esos términos adicionales.
- Caveat importante para producción: los resultados de benchmarks están marcados como `verified: false` y provienen de la ejecución del propio autor; no se han replicado de forma independiente. La cabeza lineal se ajustó sin registrar un commit que contenga su código, según reconoce la propia model card ("The fit did not record a commit that holds its code"). Las tolerancias de fidelidad declaradas (`cls:logits` atol 0,05, `cls:probs` atol 0,01) dejan margen a diferencias numéricas en inferencia.
- Dependencia de terceros: los pesos del codificador no están alojados en el repositorio, sino que se descargan de `bioptimus/H-optimus-0` en un commit concreto con comprobación SHA-256. Un cambio o retirada de ese repositorio afecta directamente a la reproducibilidad del modelo.
- Ausencia de soporte de cuantización documentado y de datos de latencia o throughput, lo que dificulta justificar su despliegue en entornos de alto rendimiento sin una evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/H-optimus-0-PCam
- Codificador original: https://huggingface.co/bioptimus/H-optimus-0 (commit `c0891d98f28e4c6554bae192a6ddd71751e0c03b`)
- Pesos del codificador: https://huggingface.co/bioptimus/H-optimus-0/resolve/c0891d98f28e4c6554bae192a6ddd71751e0c03b/pytorch_model.bin
- Codigo original de Bioptimus: https://github.com/bioptimus/releases/tree/main/models/h-optimus/v0
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/f18ccbf9986c298b134c1101a23945bb045215d2/src/tysirai/packs/histo/recipes/hoptimus0-pcam-v1.yaml
- Tablero de resultados: https://huggingface.co/datasets/tysirai/Histopathology-PCam-Leaderboard-results/tree/2026.2
- Ejemplo de uso y muestra: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Imagen de ejemplo: https://raw.githubusercontent.com/tysirai/examples/samples-v1/samples/histo/lymph-node.png
