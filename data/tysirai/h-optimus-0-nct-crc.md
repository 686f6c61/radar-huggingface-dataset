# tysirai/H-optimus-0-NCT-CRC

## Resumen

H-optimus-0-NCT-CRC es un clasificador de imagenes de histopatologia publicado por tysirai sobre el encoder H-optimus-0 de Bioptimus. El modelo resuelve una tarea de clasificacion multiclase (nueve clases de tejido) sobre parches de cancer colorrectal del conjunto NCT-CRC-HE, devolviendo logits, probabilidades y etiqueta a partir de una imagen RGB.

Tecnicamente no es un modelo entrenado de extremo a extremo: el encoder H-optimus-0 permanece congelado y sobre sus caracteristicas se ajusta una regresion logistica multiclase con estandarizacion incorporada en la cabeza, seleccionada con C = 0.1 entre cinco valores mediante validacion por balanced accuracy sobre un 10 % de las filas de entrenamiento (100.000 parches de NCT-CRC-HE-100K). El repositorio de tysirai solo aloja la cabeza lineal; los pesos del encoder se cargan desde el repositorio gated de Bioptimus con verificacion SHA-256.

Su relevancia practica es la reproducibilidad: la model card documenta la receta completa (semilla 0, hiperparametros, hardware AMD Radeon RX 7900 XTX con PyTorch 2.9.1+rocm7.2.1) y reporta 96,13 % de accuracy y 95,01 % de balanced accuracy en CRC-VAL-HE-7K, ademas de un conjunto de fidelidad con tolerancias explicitas para logits y probabilidades. El modelo se distribuye como hosted, es decir, se invoca mediante la libreria tysirai en lugar de descargar pesos y ejecutar inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder H-optimus-0 congelado (Bioptimus) mas cabeza lineal de regresion logistica multiclase sobre caracteristicas estandarizadas; 9 clases |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado y no se infiere el tamano a partir de el) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica: entrada de imagen (tensor B x 3 x H x W); el modelo no procesa texto |
| Tipos de cuantizacion | No disponible (modelo hosted; no se publican pesos cuantizados) |
| Idiomas soportados | No aplica: tarea de clasificacion de imagen; el Hub no lista idiomas |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | Solo cabeza lineal dentro del repositorio tysirai; el encoder se carga como pytorch_model.bin desde bioptimus/H-optimus-0 en el commit c0891d98f28e4c6554bae192a6ddd71751e0c03b. El repo de tysirai usa safetensors como tag de Hub |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de dos etapas. Primero, el encoder H-optimus-0 de Bioptimus (publicado en 2024, con codigo en el repositorio de releases de Bioptimus) extrae caracteristicas de cada parche de tejido; sus pesos son los del modelo original sin modificar y se cargan en tiempo de ejecucion desde el repositorio de Bioptimus, que es gated y exige aceptar sus terminos y disponer de token de Hugging Face. Segundo, una cabeza de regresion logistica de scikit-learn con las nueve clases de tejido de NCT-CRC-HE se ajusta sobre esas caracteristicas con estandarizacion plegada dentro de la cabeza.

El entrenamiento de la cabeza es un linear probe ajustado con la receta probe/1 de tysirai, documentada en `src/tysirai/packs/histo/recipes/hoptimus0-crc-v1.yaml`. Datos: 100.000 filas de la particion de entrenamiento de tysirai/NCT-CRC-HE-Cls@v1; regularizacion C = 0.1 elegida de una rejilla de {0.001, 0.01, 0.1, 1, 10} por balanced accuracy sobre un 10 % de holdout (10.000 filas, balanced accuracy 0.9988 en ese holdout), max_iter = 1000, batch_size = 64, semilla 0. El ajuste se realizo en una GPU AMD Radeon RX 7900 XTX con PyTorch 2.9.1+rocm7.2.1 y Python 3.12.0. El pretraining del encoder utilizo laminas de histopatologia no divulgadas de Bioptimus. No hubo RLHF, DPO ni ajuste fino del encoder.

## Capacidades

- Clasificacion multiclase de imagenes de histopatologia en las nueve clases de tejido de NCT-CRC-HE (cancer colorrectal).
- Entrada de imagen RGB por lotes (`images`, tensor B x 3 x H x W) y salida con logits (`cls:logits`), probabilidades opcionales (`cls:probs`) y etiqueta entera de 64 bits opcional (`cls:label`).
- Inferencia como modelo hosted a traves de `tysirai.load("hf://tysirai/H-optimus-0-NCT-CRC@v1")`; no requiere descargar los pesos del encoder manualmente si se cumple el requisito de acceso al repo gated.
- Verificacion de integridad de los pesos externos del encoder mediante SHA-256 en cada carga.
- Conjunto de fidelidad declarado con tolerancias: atol 0.05 para `cls:logits` y atol 0.01 para `cls:probs`.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, agentes, vision general fuera del dominio histopatologico ni procesamiento de audio.

## Casos de uso

- Investigacion en patologia computacional: servir como clasificador de referencia reproducible para comparar nuevas tecnicas de vision o nuevos encoders sobre NCT-CRC-HE, gracias a la receta documentada y a la semilla fija.
- Evaluacion rapida de encoders fundacionales: un equipo que entrenara su propio encoder puede usar este linear probe como linea base cuantitativa con la que contrastar su balanced accuracy en CRC-VAL-HE-7K.
- Prototipado de pipelines de analisis de laminas: extraer parches de tejido de una laminilla de colon, clasificarlos con este modelo por lotes y agregar las predicciones por region para generar perfiles de composicion tisular exploratorios.
- Validacion de infraestructura de despliegue medico: probar la carga de modelos hosted, la gestion de repos gated y la verificacion SHA-256 de pesos externos antes de integrar modelos propios en un entorno MLOps clinico.
- Docencia y formacion: demostrar el patron de transfer learning por linear probe (encoder congelado mas clasificador lineal) con un ejemplo real, medible y de bajo coste computacional de entrenamiento.
- Seleccion de conjuntos de datos: evaluar la calidad y la idoneidad de NCT-CRC-HE-Cls frente a otras particiones o aumentos de datos, midiendo el efecto en balanced accuracy y F1 macro.
- Auditoria de modelos publicados: comparar las metricas declaradas en la model card con una ejecucion propia sobre CRC-VAL-HE-7K, aprovechando que el autor no marco los resultados como verificados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por el Hub):

| Conjunto | Metrica | Valor |
|---|---|---|
| CRC-VAL-HE-7K (split test, tysirai/NCT-CRC-HE-Cls@v1, revision v1) | Balanced accuracy | 95.01 % (intervalo del 95 %: 94.4 % a 95.6 %) |
| CRC-VAL-HE-7K (split test) | Accuracy | 96.13 % |
| CRC-VAL-HE-7K (split test) | F1 macro | 94.79 % |
| histo/crc@v1 average (tysirai/Histopathology-CRC-Leaderboard-results, revision 2026.2) | Accuracy | 96.13 % |
| histo/crc@v1 average | Balanced accuracy | 95.01 % |
| histo/crc@v1 average | F1 macro | 94.79 % |

El holdout interno de la seleccion de C registro una balanced accuracy de 0.9988 sobre 10.000 filas, un dato de ajuste y no de evaluacion externa. No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo es hosted y la model card no declara el tamano del encoder ni el consumo de memoria. Dado que el recuento de parametros del Hub no esta verificado, no se debe inferir VRAM a partir de el.
- GPU recomendadas: no disponibles. El unico hardware documentado es el empleado para ajustar la cabeza lineal: AMD Radeon RX 7900 XTX (ROCm 7.2.1, PyTorch 2.9.1).
- Encaje en GPU de consumo: no disponible. La extraccion de caracteristicas con un encoder de vision fundacional suele requerir una GPU con memoria dedicada, pero el modelo no publica cifras que permitan confirmarlo.
- Opciones de despliegue: la via documentada es la libreria tysirai con `tysirai.load` sobre el identificador `hf://tysirai/H-optimus-0-NCT-CRC@v1`. Se requiere aceptar los terminos del repositorio gated bioptimus/H-optimus-0 y configurar un token de Hugging Face, ya que los pesos del encoder no se copian en este repositorio. No hay informacion sobre vLLM, llama.cpp, Ollama ni TGI, que en todo caso no aplican a un modelo de clasificacion de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de modelos alternativos para la misma tarea de clasificacion de tejido de cancer colorrectal, por lo que no es posible una comparacion cuantitativa de parametros, contexto, rendimiento ni licencia.

| Modelo | Tarea | Parametros | Contexto | Rendimiento (CRC-VAL-HE-7K) | Licencia |
|---|---|---|---|---|---|
| tysirai/H-optimus-0-NCT-CRC | Clasificacion multiclase de tejido | No disponible | No aplica | 96.13 % accuracy, 95.01 % balanced accuracy | Apache-2.0 |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion. La model card indica explicitamente "Research use only; not for diagnosis". La propia salida de ejemplo es codigo de software y no constituye un diagnostico.
- No estan verificados ni los parametros ni los resultados: las tres metricas del model-index aparecen con `verified: false` y provienen de un tablero propio del autor (TysirAI histo-crc board 2026.2, run 0e32af5b7c0eab1e).
- Dominio muy restringido: el modelo solo clasifica las nueve clases de tejido de NCT-CRC-HE en parches de colon. No esta entrenado para otras localizaciones anatomicas, otras tinciones ni para deteccion de lesiones a nivel de laminilla completa.
- Riesgo de alucinacion en el sentido de prediccion erronea con alta confianza: al tratarse de un modelo de clasificacion cerrada, siempre asigna una de las nueve clases aunque la imagen no pertenezca a ninguna de ellas. No se documentan umbrales de rechazo ni calibracion de probabilidades.
- Sesgos no documentados: no se publican analisis de sesgo por subpoblacion, tipo de escaner, laboratorio de origen ni centro de adquisicion, ni evaluaciones de robustez ante cambios de tincion o de dominio.
- Dependencia externa critica: los pesos del encoder viven en un repositorio gated de terceros. Si cambian los terminos de acceso, se revoca el token o el commit c0891d98 deja de estar disponible, el modelo no se puede cargar aunque el repositorio de tysirai siga publicado.
- Reproduccion incompleta del ajuste: la model card declara que la ejecucion que ajusto la cabeza no registro un commit que contenga su codigo; la receta YAML referenciada apunta a la version publicada del encoder, no a la copia local que se uso en el ajuste.
- Latencias no caracterizadas: no hay datos de latencia ni throughput, lo que impide saber si el modelo es apto para procesamiento de grandes volumenes de parches en produccion.
- Sin soporte multilingue ni capacidades generativas: cualquier espera de capacidades multimodales generales o de razonamiento sobre texto queda fuera del alcance de este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/H-optimus-0-NCT-CRC
- Encoder original H-optimus-0 (gated): https://huggingface.co/bioptimus/H-optimus-0
- Commit de pesos del encoder: https://huggingface.co/bioptimus/H-optimus-0/resolve/c0891d98f28e4c6554bae192a6ddd71751e0c03b/pytorch_model.bin
- Codigo original de H-optimus-0: https://github.com/bioptimus/releases/tree/main/models/h-optimus/v0
- Datos de entrenamiento (NCT-CRC-HE-Cls): https://huggingface.co/datasets/tysirai/NCT-CRC-HE-Cls
- Tablero de resultados de la tarea: https://huggingface.co/datasets/tysirai/Histopathology-CRC-Leaderboard-results/tree/2026.2
- Receta de ajuste (probe/1): https://github.com/tysirai/tysirai/blob/f18ccbf9986c298b134c1101a23945bb045215d2/src/tysirai/packs/histo/recipes/hoptimus0-crc-v1.yaml
- Ejemplo de entrada de imagen: https://github.com/tysirai/examples/blob/samples-v1/samples/histo/colon.png
- README de ejemplos y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
