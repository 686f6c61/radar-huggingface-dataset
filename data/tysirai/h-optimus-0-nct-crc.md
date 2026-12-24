# tysirai/H-optimus-0-NCT-CRC

## Resumen

H-optimus-0-NCT-CRC es un clasificador de imagen histopatológica multclase publicado por el usuario tysirai (TysirAI) sobre el codificador H-optimus-0 de Bioptimus. Concretamente, el repositorio contiene una cabeza lineal (regresión logística de scikit-learn) ajustada sobre características extraídas de parches de tejido teñidos con hematoxilina y eosina, para las nueve clases tisulares del conjunto NCT-CRC-HE-100K. El codificador se mantiene congelado y sus pesos no se alojan en este repositorio: se cargan desde bioptimus/H-optimus-0 contra un commit y un hash SHA-256 fijados.

El modelo resuelve la tarea de clasificación de parches de cáncer colorrectal (medical/classification/multiclass) con una interfaz declarada de entrada de imagen y salidas de logits, probabilidades y etiqueta. Es relevante porque demuestra un patrón de reutilización de codificadores fundacionales de patología con cabezas ligeras ajustadas y trazables, y publica resultados reproducibles en el banco cytometry-histopatológico del propio autor (CRC-VAL-HE-7K). El tamaño de parámetros no está verificado en la ficha de Hugging Face y el tamaño del repositorio es de 0,0 GB, coherente con que solo se distribuye la cabeza.

La licencia es Apache-2.0 para código y pesos, con datos de entrenamiento bajo CC-BY-4.0. El modelo está etiquetado como de solo investigación y no para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ViT-B/16 (H-optimus-0 de Bioptimus) congelado más cabeza de regresión logística multiclase (scikit-learn) |
| Parametros totales | No disponible (recuento no verificado; el repositorio solo aloja la cabeza lineal) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imagen; no disponible como ventana de tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de clasificación de imagen) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors para la cabeza; el codificador se carga como pytorch_model.bin desde bioptimus/H-optimus-0 en el commit c0891d98f28e4c6554bae192a6ddd71751e0c03b |

## Arquitectura y entrenamiento

El modelo es un pipeline de dos etapas. La primera es el codificador H-optimus-0 de Bioptimus (descrito en la ficha como timm ViT-B/16), utilizado sin cambios y con pesos congelados cargados en tiempo de ejecución desde el repositorio bioptimus/H-optimus-0, verificando su SHA-256. La segunda es una cabeza lineal de regresión logística entrenada sobre características estandarizadas: la estandarización queda plegada dentro de la cabeza, con C = 0,1. La cabeza se ajustó sobre 100.000 parches de NCT-CRC-HE-100K, y el hiperparámetro C se seleccionó maximizando balanced accuracy sobre un 10 % de retención de ese mismo conjunto.

La receta de ajuste está documentada como probe/1 en src/tysirai/packs/histo/recipes/hoptimus0-crc-v1.yaml. No se describe en la documentación disponible el número de tokens ni la composición del dataset de preentrenamiento del codificador (los datos de preentrenamiento de Bioptimus aparecen como no divulgados), ni se indica uso de RLHF o DPO, algo que no aplica a un clasificador de imagen. La ficha declara una verificación de fidelidad numérica de las salidas: atol de 0,05 sin tolerancia relativa para cls:logits y atol de 0,01 sin tolerancia relativa para cls:probs.

## Capacidades

- Clasificación multiclase de parches histopatológicos de cáncer colorrectal en las nueve clases tisulares de NCT-CRC-HE.
- Salida de logits por clase (Tensor B×C), probabilidades opcionales (Tensor B×C) y etiqueta predicha opcional (Tensor B de int64).
- Procesamiento por lotes (dimensión B) de imágenes de entrada.
- Extracción de características mediante un codificador fundacional de patología congelado.
- Inferencia Mediante la librería tysirai y la receta tysirai.load("hf://tysirai/H-optimus-0-NCT-CRC@v1").
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión general ni audio.
- No se declara soporte multilingüe porque la tarea no es de lenguaje.

## Casos de uso

- Análisis de parches en pipelines de investigación histopatológica: el modelo recibe un lote de parches de una lámina completa y devuelve la etiqueta tisular de cada uno, de modo que el pipeline puede agregar después las predicciones para anotar la lámina.
- Evaluación comparativa de codificadores en patología: al usar H-optimus-0 congelado y una cabeza ligera, sirve como referencia reproducible para medir cuánto aporta un codificador frente a otro con la misma receta y el mismo conjunto de validación.
- Docencia y prototipos de clasificación tisular: la cabeza es una regresión logística de scikit-learn, lo que permite explicar el flujo completo (estandarización, hiperparámetro C, validación por balanced accuracy) sin entrenar un modelo profundo.
- Investigación sobre desbalance de clases: el hiperparámetro C se eligió por balanced accuracy sobre un 10 % de retención, y el modelo informa de balanced accuracy junto a accuracy y F1 macro, lo que facilita estudiar el efecto del desbalance en las nueve clases.
- Validación cuantitativa en un banco de evaluación: al declarar métricas en CRC-VAL-HE-7K y en el promedio histo/crc@v1, puede integrarse en comparativas automatizadas de modelos de histopatología.
- Despliegue en GPU dedicada para evaluación offline: la ficha advierte de que el modelo está pensado para GPU y el codificador es ViT-B/16, por lo que es adecuado para lotes de evaluación en un servidor con GPU y no para cálculo interactivo en CPU.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (procedentes del model-index de la model card; la ficha los marca como no verificados):

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| CRC-VAL-HE-7K (tysirai/NCT-CRC-HE-Cls, split test, revision v1) | balanced_accuracy | 95,01 |
| CRC-VAL-HE-7K (tysirai/NCT-CRC-HE-Cls, split test, revision v1) | accuracy | 96,13 |
| CRC-VAL-HE-7K (tysirai/NCT-CRC-HE-Cls, split test, revision v1) | f1_macro | 94,79 |
| histo/crc@v1 average (tysirai/Histopathology-CRC-Leaderboard-results, revision 2026.2) | accuracy (promedio) | 96,13 |
| histo/crc@v1 average (tysirai/Histopathology-CRC-Leaderboard-results, revision 2026.2) | balanced_accuracy (promedio) | 95,01 |
| histo/crc@v1 average (tysirai/Histopathology-CRC-Leaderboard-results, revision 2026.2) | f1_macro (promedio) | 94,79 |

La ficha del modelo añade un intervalo del 95 % para balanced accuracy en CRC-VAL-HE-7K de 0,944 a 0,956, y reporta 0,950, 0,961 y 0,948 para balanced accuracy, accuracy y macro F1 respectivamente, lo que coincide con las cifras del model-index redondeadas a tres decimales. No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño de parámetros no está verificado y el repositorio no contiene los pesos del codificador; el tamaño del repo es de 0,0 GB).
- GPU recomendadas: no disponible en la documentación; la ficha indica que el modelo está pensado para GPU y describe el codificador como timm ViT-B/16.
- Cabeza en consumer GPU: no disponible por falta de datos de tamaño de pesos.
- Precision y comportamiento en CPU: la ficha advierte de que, en CPU, la autocast en float16 fue unas diez veces más lenta que float32 (timm ViT-B/16, torch 2.15) y de que algunos kernels de precisión reducida de torch han provocado instrucciones ilegales en ciertas CPU (issue #403). En CPU debe fijarse el dtype del nodo enc a float32.
- Opciones de despliegue: la librería tysirai (tysirai.load con la ruta del Hub); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que es un clasificador de imagen.
- Requisito de acceso: el repositorio bioptimus/H-optimus-0 está restringido (gated), por lo que hay que aceptar sus términos en el Hub y configurar un token de Hugging Face; la carpeta del modelo solo contiene la cabeza lineal.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros clasificadores histopatológicos ni con otras cabezas ajustadas sobre codificadores de patología.

| Modelo | Parametros | Contexto | Rendimiento en CRC-VAL-HE-7K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/H-optimus-0-NCT-CRC | No disponible (no verificado) | No aplica (clasificacion de imagen) | Accuracy 96,13; balanced accuracy 95,01; F1 macro 94,79 (declarados por el autor) | Apache-2.0 (codigo y pesos); datos CC-BY-4.0 | Hub, con codificador gated en bioptimus/H-optimus-0 |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la ficha indica explícitamente que no es para diagnóstico. Cualquier uso clínico requeriría validación adicional y cumplimiento regulatorio.
- Resultados no verificados: las métricas del model-index y el intervalo de confianza procedural figuran como no verificadas (verified: false).
- Dependencia externa y acceso restringido: los pesos del codificador no se copian en el repositorio; se cargan desde bioptimus/H-optimus-0 en el commit c0891d98, y ese repositorio es gated, lo que exige aceptar términos y disponer de token de Hugging Face para ejecutar el modelo.
- Riesgo de fallo por cambio o alteración de la dependencia externa: aunque el commit y el SHA-256 están fijados, la cadena de ejecución depende de un tercero.
- Sesgos conocidos: no disponibles en la documentación; al entrenarse sobre NCT-CRC-HE-100K, el comportamiento fuera de la distribución de esas láminas y tinciones no está caracterizado.
- Riesgo de alucinación: no aplica en el sentido habitual, pero un clasificador puede asignar con alta confianza una etiqueta incorrecta a parches fuera de distribución; no se documentan umbrales de rechazo ni estimación de incertidumbre por entrada.
- Limitaciones del dominio: las clases se restringen a las nueve clases tisulares de NCT-CRC-HE y el modelo es un clasificador multiclase, no un generador de texto ni un sistema multimodal.
- Idiomas: no aplica, es un modelo de imagen; no se declaran.
- Precisión reducida en CPU: float16 en CPU fue unas diez veces más lento que float32 y provocó instrucciones ilegales en ciertas CPU; en CPU hay que usar float32 en el nodo enc.
- Tamaño de parámetros no verificado: la propia ficha advierte de que el recuento de parámetros no está verificado y de que no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Licencia de datos: los datos de entrenamiento se amparan en CC-BY-4.0, por lo que su reutilización debe respetar la atribución correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/H-optimus-0-NCT-CRC
- Codificador original: https://huggingface.co/bioptimus/H-optimus-0
- Pesos del codificador (commit fijado): https://huggingface.co/bioptimus/H-optimus-0/resolve/c0891d98f28e4c6554bae192a6ddd71751e0c03b/pytorch_model.bin
- Código original de H-optimus: https://github.com/bioptimus/releases/tree/main/models/h-optimus/v0
- Resultados del banco histo-crc (revision 2026.2): https://huggingface.co/datasets/tysirai/Histopathology-CRC-Leaderboard-results/tree/2026.2
- Referencia citada en la ficha: Saillard et al., H-optimus-0, Bioptimus, 2024 (software; sin paper)
